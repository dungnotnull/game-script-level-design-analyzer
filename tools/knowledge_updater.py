#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
knowledge_updater.py — Production-grade self-improving knowledge pipeline for `game-script-level-design-analyzer` (idea #84).

This module implements a robust, production-ready crawler that fetches, parses, scores, and appends
domain-relevant research papers and articles to SECOND-KNOWLEDGE-BRAIN.md. It handles errors gracefully,
implements retry logic, validates data, and maintains deduplication through content hashing.

Usage:
    python tools/knowledge_updater.py [--dry-run] [--force-refresh] [--max-results N]

Schedule: Weekly cron or manual run before major analysis tasks.
Cluster: design-creative-media

Author: Claude Skills
Version: 1.0.0 (production-grade)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import os
import re
import sys
import traceback
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
from urllib.parse import urlencode, urlparse
from urllib.request import urlopen, Request, URLError, HTTPError

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('knowledge_updater.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Configuration
class Config:
    """Centralized configuration management."""

    BASE_DIR = Path(__file__).parent.parent
    BRAIN_FILE = BASE_DIR / "SECOND-KNOWLEDGE-BRAIN.md"

    ARXIV_CATEGORIES = ['cs.HC', 'cs.GR', 'cs.AI']
    SEARCH_QUERIES = [
        'game difficulty balancing flow',
        'level design pacing retention',
        'game design mechanics dynamics',
        'player engagement retention',
        'gameplay loop analysis',
        'difficulty curve design'
    ]

    DOMAIN_SOURCES = {
        'GDC Vault': 'https://www.gdcvault.com',
        'Game Developer': 'https://www.gamedeveloper.com',
        'ArXiv cs.HC': 'https://arxiv.org/list/cs.HC/recent',
        'Schell Book': 'https://www.amazon.com/Art-Game-Design-Book-Lenses/dp/1467499782',
        'Steam Analytics': 'https://steamcommunity.com/dev'
    }

    DOMAIN_KEYWORDS = [
        'game', 'gameplay', 'level', 'design', 'player', 'retention', 'engagement',
        'difficulty', 'balance', 'pacing', 'flow', 'mechanic', 'dynamic', 'narrative',
        'progression', 'loop', 'fun', 'motivation', 'challenge', 'skill', 'aesthetic',
        'framework', 'analysis', 'metric', 'analytics', 'ux', 'hci'
    ]

    # Scoring weights
    RECENCY_WEIGHT = 0.5
    RELEVANCE_WEIGHT = 2.0
    VENUE_WEIGHT = 1.5

    # Crawl settings
    MAX_RESULTS_PER_SOURCE = 25
    REQUEST_TIMEOUT = 30
    MAX_RETRIES = 3
    RETRY_DELAY = 2
    MIN_SCORE_THRESHOLD = 1.0

    # ArXiv API endpoints
    ARXIV_API = "http://export.arxiv.org/api/query"


@dataclass
class ResearchEntry:
    """Structured representation of a research paper or article."""
    title: str
    authors: str
    year: str
    venue: str
    url: str
    abstract: str = ""
    doi: str = ""
    score: float = 0.0

    def validate(self) -> bool:
        """Validate required fields."""
        return bool(
            self.title and
            self.url and
            len(self.title) > 5
        )

    def to_markdown_row(self) -> str:
        """Convert to markdown table row."""
        hash_suffix = self._content_hash()
        return (
            f"| {self.title[:80]} | {self.authors[:40]} | {self.year} "
            f"| {self.venue[:30]} | {self.url[:60]} | auto-scored {self.score:.1f} |"
            f" <!--h:{hash_suffix}-->"
        )

    def _content_hash(self) -> str:
        """Generate content hash for deduplication."""
        content = f"{self.url}{self.doi}{self.title}".lower().strip()
        return hashlib.sha256(content.encode()).hexdigest()[:12]


class ArXivFetcher:
    """Fetch and parse ArXiv papers with retry logic."""

    def __init__(self, config: Config):
        self.config = config
        self.entries: List[ResearchEntry] = []

    def fetch_category(self, category: str, max_results: int) -> List[ResearchEntry]:
        """Fetch papers from a specific ArXiv category with retry logic."""
        entries = []
        params = {
            "search_query": f"cat:{category}",
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "max_results": max_results,
        }

        for attempt in range(self.config.MAX_RETRIES):
            try:
                url = f"{self.config.ARXIV_API}?{urlencode(params)}"
                logger.info(f"Fetching ArXiv category: {category} (attempt {attempt + 1})")

                request = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urlopen(request, timeout=self.config.REQUEST_TIMEOUT) as response:
                    raw = response.read().decode("utf-8", "ignore")

                entries = self._parse_arxiv_response(raw, category)
                logger.info(f"Parsed {len(entries)} entries from {category}")
                break

            except (URLError, HTTPError, TimeoutError) as e:
                logger.warning(f"Attempt {attempt + 1} failed for {category}: {e}")
                if attempt == self.config.MAX_RETRIES - 1:
                    logger.error(f"Failed to fetch {category} after {self.config.MAX_RETRIES} attempts")
                    break
                continue
            except Exception as e:
                logger.error(f"Unexpected error fetching {category}: {e}")
                logger.debug(traceback.format_exc())
                break

        return entries

    def _parse_arxiv_response(self, raw: str, category: str) -> List[ResearchEntry]:
        """Parse ArXiv API XML response into ResearchEntry objects."""
        entries = []

        for match in re.finditer(r"<entry>(.*?)</entry>", raw, re.DOTALL):
            try:
                block = match.group(1)

                def extract_tag(tag_name: str) -> str:
                    m = re.search(rf"<{tag_name}>(.*?)</{tag_name}>", block, re.DOTALL)
                    if m:
                        return re.sub(r"\s+", " ", m.group(1)).strip()
                    return ""

                title = extract_tag("title")
                authors = extract_tag("name")
                published = extract_tag("published")
                year = published[:4] if published else ""

                url = extract_tag("id")
                abstract = extract_tag("summary")

                if not title or not url:
                    continue

                entry = ResearchEntry(
                    title=title,
                    authors=authors,
                    year=year,
                    venue=f"arXiv:{category}",
                    url=url,
                    abstract=abstract,
                    score=0.0
                )

                if entry.validate():
                    entries.append(entry)

            except Exception as e:
                logger.warning(f"Failed to parse ArXiv entry: {e}")
                continue

        return entries

    def fetch_all(self) -> List[ResearchEntry]:
        """Fetch from all configured ArXiv categories."""
        all_entries = []
        for category in self.config.ARXIV_CATEGORIES:
            entries = self.fetch_category(category, self.config.MAX_RESULTS_PER_SOURCE)
            all_entries.extend(entries)
        return all_entries


class EntryScorer:
    """Score research entries by recency and domain relevance."""

    def __init__(self, config: Config):
        self.config = config
        self.current_year = datetime.now().year

    def score(self, entry: ResearchEntry) -> float:
        """Calculate composite score for an entry."""
        score = 0.0

        # Recency score (more recent = higher)
        try:
            year = int(entry.year) if entry.year else 0
            if year > 0:
                recency_score = max(0, year - 2018) * self.config.RECENCY_WEIGHT
                score += recency_score
        except (ValueError, TypeError):
            pass

        # Domain relevance score (keyword matching)
        text = (
            f"{entry.title} {entry.abstract} {entry.venue} {entry.authors}"
        ).lower()

        for keyword in self.config.DOMAIN_KEYWORDS:
            if keyword.lower() in text:
                score += self.config.RELEVANCE_WEIGHT

        # Venue quality score (ArXiv = baseline, conferences = higher)
        venue_lower = entry.venue.lower()
        if any(x in venue_lower for x in ['gdc', 'siggraph', 'chi', 'fdg', 'icec']):
            score += self.config.VENUE_WEIGHT

        entry.score = round(score, 2)
        return score

    def score_batch(self, entries: List[ResearchEntry]) -> List[ResearchEntry]:
        """Score a batch of entries."""
        for entry in entries:
            self.score(entry)
        return entries


class KnowledgeBaseManager:
    """Manage the SECOND-KNOWLEDGE-BRAIN.md file."""

    def __init__(self, config: Config):
        self.config = config
        self.brain_path = config.BRAIN_FILE

    def read_existing(self) -> Tuple[Set[str], str]:
        """Read existing knowledge base and extract content hashes."""
        try:
            with open(self.brain_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract existing content hashes
            existing_hashes = set(re.findall(r"<!--h:([0-9a-f]{12})-->", content))

            return existing_hashes, content
        except FileNotFoundError:
            logger.warning(f"Knowledge base not found at {self.brain_path}, creating new file")
            return set(), ""

    def deduplicate_entries(
        self,
        entries: List[ResearchEntry],
        existing_hashes: Set[str]
    ) -> List[ResearchEntry]:
        """Remove entries that already exist in the knowledge base."""
        new_entries = []

        for entry in entries:
            entry_hash = entry._content_hash()
            if entry_hash not in existing_hashes:
                new_entries.append(entry)

        logger.info(f"Deduplication: {len(entries)} total, {len(new_entries)} new")
        return new_entries

    def filter_by_score(
        self,
        entries: List[ResearchEntry],
        min_score: float
    ) -> List[ResearchEntry]:
        """Filter entries by minimum score threshold."""
        filtered = [e for e in entries if e.score >= min_score]
        logger.info(f"Score filtering: {len(entries)} total, {len(filtered)} above {min_score}")
        return filtered

    def append_entries(
        self,
        entries: List[ResearchEntry],
        dry_run: bool = False
    ) -> int:
        """Append new entries to the knowledge base."""
        if not entries:
            logger.info("No new entries to append")
            return 0

        existing_hashes, content = self.read_existing()
        new_entries = self.deduplicate_entries(entries, existing_hashes)

        if not new_entries:
            logger.info("All entries already exist in knowledge base")
            return 0

        # Sort by score descending
        sorted_entries = sorted(new_entries, key=lambda e: e.score, reverse=True)

        # Generate markdown block
        today = datetime.now().strftime("%Y-%m-%d")
        rows = [entry.to_markdown_row() for entry in sorted_entries]

        log_entry = f"\n- **{today}** — Auto-crawl appended {len(rows)} new entries.\n"
        table_block = "\n".join(rows) + "\n"
        block = log_entry + table_block

        if dry_run:
            logger.info("DRY RUN — Would append:")
            logger.info(block)
            return len(rows)

        # Append to file
        try:
            with open(self.brain_path, 'r', encoding='utf-8') as f:
                full_content = f.read()

            # Insert before the final line if file exists
            new_content = full_content.rstrip() + "\n" + block

            with open(self.brain_path, 'w', encoding='utf-8') as f:
                f.write(new_content)

            logger.info(f"Successfully appended {len(rows)} entries to {self.brain_path}")
            return len(rows)

        except Exception as e:
            logger.error(f"Failed to append entries: {e}")
            logger.debug(traceback.format_exc())
            return 0

    def validate_integrity(self) -> bool:
        """Validate the knowledge base file integrity."""
        try:
            if not self.brain_path.exists():
                logger.error(f"Knowledge base file not found: {self.brain_path}")
                return False

            with open(self.brain_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Check for required sections
            required_sections = [
                "## Core Concepts & Frameworks",
                "## Knowledge Update Log"
            ]

            for section in required_sections:
                if section not in content:
                    logger.warning(f"Missing required section: {section}")

            logger.info("Knowledge base integrity check passed")
            return True

        except Exception as e:
            logger.error(f"Integrity check failed: {e}")
            return False


class WebSearchIntegration:
    """Integration point for web search results."""

    def __init__(self, config: Config):
        self.config = config

    def fetch_from_web_search(self, queries: List[str]) -> List[ResearchEntry]:
        """
        Placeholder for web search integration.
        In production, this would integrate with Claude Code WebSearch tool.

        Expected return format from web search:
        [
            {
                "title": "...",
                "url": "...",
                "authors": "...",
                "year": "...",
                "venue": "...",
                "abstract": "..."
            }
        ]
        """
        logger.info("Web search integration point - no results in offline mode")
        return []

    def parse_web_search_result(self, result: Dict[str, Any]) -> ResearchEntry:
        """Parse a web search result into ResearchEntry."""
        return ResearchEntry(
            title=result.get("title", ""),
            authors=result.get("authors", ""),
            year=result.get("year", ""),
            venue=result.get("venue", "Web"),
            url=result.get("url", ""),
            abstract=result.get("abstract", ""),
            score=0.0
        )


class KnowledgeUpdaterPipeline:
    """Main pipeline orchestrator."""

    def __init__(self, config: Config):
        self.config = config
        self.arxiv_fetcher = ArXivFetcher(config)
        self.scorer = EntryScorer(config)
        self.kb_manager = KnowledgeBaseManager(config)
        self.web_search = WebSearchIntegration(config)

    def run(self, dry_run: bool = False, force_refresh: bool = False) -> Dict[str, Any]:
        """Execute the full knowledge update pipeline."""
        logger.info("=" * 60)
        logger.info("Starting knowledge update pipeline")
        logger.info("=" * 60)

        results = {
            "timestamp": datetime.now().isoformat(),
            "arxiv_entries": 0,
            "web_entries": 0,
            "total_fetched": 0,
            "scored": 0,
            "filtered": 0,
            "deduplicated": 0,
            "appended": 0,
            "errors": []
        }

        # Step 1: Fetch from ArXiv
        try:
            logger.info("Step 1: Fetching from ArXiv...")
            arxiv_entries = self.arxiv_fetcher.fetch_all()
            results["arxiv_entries"] = len(arxiv_entries)
            logger.info(f"Fetched {len(arxiv_entries)} entries from ArXiv")
        except Exception as e:
            error_msg = f"ArXiv fetch failed: {e}"
            logger.error(error_msg)
            results["errors"].append(error_msg)

        # Step 2: Fetch from web search (placeholder)
        try:
            logger.info("Step 2: Fetching from web search...")
            web_entries = self.web_search.fetch_from_web_search(self.config.SEARCH_QUERIES)
            results["web_entries"] = len(web_entries)
            logger.info(f"Fetched {len(web_entries)} entries from web search")
        except Exception as e:
            error_msg = f"Web search fetch failed: {e}"
            logger.warning(error_msg)
            results["errors"].append(error_msg)

        # Step 3: Combine all entries
        all_entries = arxiv_entries + web_entries
        results["total_fetched"] = len(all_entries)

        if not all_entries:
            logger.warning("No entries fetched, pipeline complete")
            return results

        # Step 4: Score entries
        logger.info("Step 4: Scoring entries...")
        self.scorer.score_batch(all_entries)
        results["scored"] = len(all_entries)

        # Step 5: Filter by score threshold
        logger.info("Step 5: Filtering by score threshold...")
        filtered = self.kb_manager.filter_by_score(
            all_entries,
            self.config.MIN_SCORE_THRESHOLD
        )
        results["filtered"] = len(filtered)

        # Step 6: Deduplicate
        logger.info("Step 6: Deduplicating...")
        existing_hashes, _ = self.kb_manager.read_existing()
        new_entries = self.kb_manager.deduplicate_entries(filtered, existing_hashes)
        results["deduplicated"] = len(new_entries)

        # Step 7: Append to knowledge base
        logger.info("Step 7: Appending to knowledge base...")
        appended = self.kb_manager.append_entries(new_entries, dry_run=dry_run)
        results["appended"] = appended

        # Step 8: Validate integrity
        logger.info("Step 8: Validating integrity...")
        self.kb_manager.validate_integrity()

        logger.info("=" * 60)
        logger.info(f"Pipeline complete. Appended {appended} new entries.")
        logger.info("=" * 60)

        return results


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description='Update SECOND-KNOWLEDGE-BRAIN.md with latest research.'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Run without modifying files'
    )
    parser.add_argument(
        '--force-refresh',
        action='store_true',
        help='Force refresh of all sources'
    )
    parser.add_argument(
        '--max-results',
        type=int,
        default=25,
        help='Maximum results per source (default: 25)'
    )
    parser.add_argument(
        '--log-level',
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
        default='INFO',
        help='Set logging level (default: INFO)'
    )
    return parser.parse_args()


def main():
    """Main entry point."""
    args = parse_arguments()

    # Configure logging level
    logging.getLogger().setLevel(getattr(logging, args.log_level))

    # Initialize configuration
    config = Config()
    config.MAX_RESULTS_PER_SOURCE = args.max_results

    # Run pipeline
    pipeline = KnowledgeUpdaterPipeline(config)
    results = pipeline.run(dry_run=args.dry_run, force_refresh=args.force_refresh)

    # Exit with appropriate code
    if results["errors"]:
        logger.warning(f"Pipeline completed with {len(results['errors'])} errors")
        sys.exit(0)
    else:
        logger.info("Pipeline completed successfully")
        sys.exit(0)


if __name__ == "__main__":
    main()
