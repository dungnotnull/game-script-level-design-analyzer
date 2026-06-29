# CLAUDE.md — Game Script & Level Design Analyzer (balance, difficulty, retention)

**Skill name:** `game-script-level-design-analyzer`
**Tagline:** Game Script & Level Design Analyzer (balance, difficulty, retention)
**Source idea:** #84  |  **Cluster:** `design-creative-media` (Design, Creative & Media)
**Current phase:** Phase 2 complete (core sub-skills + harness + quality gates). Phase 3 knowledge pipeline scaffolded.

## Problem This Skill Solves
Games lose players to bad pacing, unfair difficulty and weak loops. This skill analyzes scripts/levels and scores balance, difficulty curve and retention against game-design frameworks.

## Harness Flow Summary
1. **Intake / scoping** → `sub-evaluation-framework-selector.md` gathers context and constraints.
2. **Framework selection** → `sub-scoring-engine.md` chooses the named evaluation frameworks for this case.
3. **Research / evidence** → WebSearch + WebFetch pull authoritative sources; fall back to SECOND-KNOWLEDGE-BRAIN.md if offline.
4. **Scoring / analysis** → `sub-improvement-roadmap.md` scores across the 6 dimensions.
5. **Challenge phase** → devil's-advocate review (`sub-quality-reviewer.md`).
6. **Synthesis** → main harness assembles the final professional deliverable (score + prioritized roadmap).

Standard quality gates apply (see Quality Gates below).

## Sub-skills
- `skills/sub-evaluation-framework-selector.md` — Classify genre and select the MDA/flow rubric and retention benchmarks.
- `skills/sub-scoring-engine.md` — Score the level/script across six dimensions, mapping the difficulty curve.
- `skills/sub-improvement-roadmap.md` — Recommend balance, pacing and loop fixes prioritized by retention impact.
- `skills/sub-quality-reviewer.md` — Playtest-simulate edge players (speedrunner/casual) to catch breakpoints before output.

## Tools Required
- WebSearch, WebFetch (research-first evidence gathering)
- Read, Write (deliverable assembly)
- Bash / Python (run `tools/knowledge_updater.py`)

## Knowledge Sources
- ArXiv categories: cs.HC
- Domain sources: GDC Vault talks, Game Developer (Gamasutra) articles, arXiv cs.HC games research, 'The Art of Game Design' (Schell), Steam/console analytics norms

## Supporting Python Tools
- `tools/knowledge_updater.py` — crawl4ai pipeline that refreshes `SECOND-KNOWLEDGE-BRAIN.md` weekly.

## Active Development Tasks
- [x] Scaffold folder + 8 required deliverables
- [x] Define 7 named evaluation frameworks
- [x] Implement 4 sub-skills (min 3)
- [ ] Wire shared cluster sub-skills across `design-creative-media`
- [ ] First live crawl to seed SECOND-KNOWLEDGE-BRAIN knowledge log

## Reference Docs
- `PROJECT-detail.md` — full technical spec
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — self-improving knowledge base
