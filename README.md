# Game Script & Level Design Analyzer

**A production-grade Claude Skills framework for analyzing game design, balance, difficulty curves, and player retention.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Claude Skills](https://img.shields.io/badge/Claude-Skills-purple.svg)](https://github.com/anthropics/claude-code)
[![Phase: Production Ready](https://img.shields.io/badge/Phase-Production%20Ready-green.svg)](https://github.com/dungnotnull/game-script-level-design-analyzer)

---

## Overview

This skill analyzes game scripts, level designs, and gameplay mechanics through a rigorous, evidence-based framework. It evaluates designs across six dimensions, applies world-renowned game design frameworks, and generates prioritized improvement roadmaps based on retention impact.

### Key Features

- **Evidence-Based Analysis**: Every judgment grounded in citable frameworks or explicit fallback labels
- **Six-Dimension Scoring**: Balance, Difficulty Curve, Core-Loop Engagement, Pacing, Narrative, Retention
- **Seven Evaluation Frameworks**: MDA, Flow Theory, Core Loop Analysis, Bartle Taxonomy, Eight Kinds of Fun, Retention Design, Level-Pacing
- **Quality Gate Enforcement**: Refuses to emit output if validation criteria fail
- **Challenge Phase**: Devil's advocate review with edge player simulation
- **Self-Improving Knowledge Base**: Weekly automated knowledge updates via ArXiv and domain sources

---

## How It Works

### Analysis Pipeline

```
User Artifact
      ↓
[Intake & Scoping] → Genre classification, framework selection
      ↓
[Research & Evidence] → Authoritative sources, evidence grading
      ↓
[Scoring & Analysis] → Six dimensions, difficulty curve mapping
      ↓
[Challenge Phase] → Edge player simulation, counter-arguments
      ↓
[Roadmap Generation] → Prioritized recommendations by impact/effort
      ↓
Final Professional Report
```

### The Six Scoring Dimensions

| Dimension | Description | Primary Frameworks |
|-----------|-------------|-------------------|
| **Balance & Fairness** | No dominant strategies, skill-based outcomes | MDA (Mechanics), Flow Theory |
| **Difficulty Curve (Flow)** | Challenge scales with skill, no spikes | Flow Theory, Level-Pacing |
| **Core-Loop Engagement** | Loop under 60s, clear feedback, meaningful choices | Core Loop Analysis, MDA (Dynamics) |
| **Pacing & Rhythm** | Varied beats, earned climaxes | Level-Pacing, Flow Theory |
| **Narrative & Motivation** | Mechanics-narrative integration | Eight Kinds of Fun, Bartle Taxonomy |
| **Retention/Progression** | Clear goals, D7 hooks, end-game defined | Retention/Progression, Core Loop |

### The Seven Frameworks

1. **MDA Framework** (Mechanics-Dynamics-Aesthetics) — Hunicke, LeBlanc, Zubek (GDC 2001)
2. **Flow Theory** — Csikszentmihalyi (challenge-skill balance)
3. **Core Gameplay Loop Analysis** — Loop frequency, variety, reward clarity
4. **Bartle Player Taxonomy** — Achievers, Explorers, Socializers, Killers
5. **Eight Kinds of Fun** — Sensation, Fantasy, Narrative, Challenge, Fellowship, Discovery, Expression, Submission
6. **Retention/Progression Design** — D1/D7/D30 benchmarks and progression hooks
7. **Level-Pacing & Beat Charts** — Tension/release arcs and rhythm analysis

---

## Installation

### Prerequisites

- Python 3.7 or higher
- Claude Code or compatible Claude Skills runtime

### Setup

1. Clone the repository:
```bash
git clone https://github.com/dungnotnull/game-script-level-design-analyzer.git
cd game-script-level-design-analyzer
```

2. The skill uses no external dependencies for core functionality (Python standard library only).

3. For knowledge base updates (optional):
```bash
python tools/knowledge_updater.py --help
```

---

## Usage

### As a Claude Skill

Invoke the skill through Claude Code:

```
"Analyze my game level design using the game-script-level-design-analyzer skill"
```

Provide your artifact:
- Game design document
- Level design specification
- Gameplay description
- Script or narrative outline

### Example Input

```markdown
# Level Design Document: "The Crystal Caverns"

## Genre: Action-Platformer (Metroidvania)
## Platform: PC/Console
## Target Audience: Mid-core

## Core Gameplay Loop
1. Navigate platforming challenges
2. Defeat enemies with combat abilities
3. Collect power crystals to unlock areas
4. Return to hub to upgrade abilities
5. Repeat in new area with new ability

## Difficulty Progression
- Tutorial: Basic movement (Levels 1-3)
- Early Game: Enemy introduction (Levels 4-7)
- Mid Game: Complex platforming (Levels 8-12)
- Late Game: Mastery challenges (Levels 13-15)
```

### Example Output

The skill generates a comprehensive report including:

1. **Executive Summary** — Overall score, top strengths, priority fixes
2. **Scoring Table** — Six dimensions with scores, justifications, and evidence
3. **Difficulty Curve Analysis** — Checkpoint mapping, anxiety/boredom zones
4. **Detailed Findings** — Per-dimension analysis with citations
5. **Challenge Notes** — Devil's advocate review and revisions
6. **Prioritized Roadmap** — Recommendations ranked by impact/effort
7. **Sources & Evidence** — Numbered citations with evidence tiers

---

## Architecture

### Sub-Skills

The skill comprises four production-grade sub-skills:

1. **sub-evaluation-framework-selector** — Genre classification and framework selection
2. **sub-scoring-engine** — Dimension scoring with detailed rubrics
3. **sub-improvement-roadmap** — Impact/effort prioritized recommendations
4. **sub-quality-reviewer** — Edge player simulation and challenge phase

### Quality Gates

Ten mandatory quality gates ensure output validity:

- Every dimension scored with cited source or fallback label
- At least one framework explicitly applied per dimension
- Challenge phase documents three or more counter-arguments
- Roadmap items include impact and effort ratings
- Graceful degradation labeled if research unavailable
- Genre classification is explicit
- Core loop defined in three to five steps
- Difficulty curve mapped with ten or more checkpoints
- All six dimensions present in scoring table
- Overall score calculated with documented weights

**If any gate fails, the skill refuses to emit output.**

### Knowledge Pipeline

The `tools/knowledge_updater.py` script maintains a self-improving knowledge base:

- ArXiv cs.HC paper fetching with retry logic
- Entry scoring by recency and domain relevance
- Deduplication via content hashing
- Weekly automated updates
- Graceful fallback to offline mode

---

## Testing

### Run Test Suite

```bash
# Run all test scenarios
python tests/run_tests.py --all

# Run specific scenario
python tests/run_tests.py --scenario 1

# Validate output only
python tests/run_tests.py --validate

# Calibration mode
python tests/run_tests.py --calibrate
```

### Test Scenarios

1. **Happy-Path Full Evaluation** — Complete analysis with representative artifact
2. **Ambiguous/Incomplete Input** — Intake clarification path validation
3. **Degraded Research Mode** — Fallback behavior when research unavailable
4. **Challenge Phase Changes** — Score revision through counter-arguments
5. **Roadmap-Only Request** — Targeted recommendation output

---

## Documentation

- `PROJECT-detail.md` — Complete technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — Phase completion status
- `CLAUDE.md` — Skill behavior and usage guidelines
- `SECOND-KNOWLEDGE-BRAIN.md` — Self-improving knowledge base
- `docs/CROSS-SKILL-WIRING.md` — Cluster interoperability patterns
- `tests/test-scenarios.md` — Comprehensive test specification

---

## Cluster: Design, Creative & Media

This skill is part of the `design-creative-media` cluster and follows standardized patterns for:

- Sub-skill architecture and reusability
- Output formatting and quality gates
- Cross-skill interoperability
- Knowledge pipeline design

Future skills in this cluster can adopt the documented patterns for consistency and reduced duplication.

---

## Contributing

Contributions are welcome! The skill uses a comprehensive testing framework and quality gate system to maintain standards.

### Development Workflow

1. Fork the repository
2. Create a feature branch
3. Implement changes with corresponding tests
4. Run the test suite: `python tests/run_tests.py --all`
5. Ensure all quality gates pass
6. Submit a pull request

### Contribution Guidelines

- Follow the established sub-skill patterns
- Maintain evidence-based analysis standards
- Update documentation for API changes
- Add tests for new functionality
- Ensure calibration tolerance (±0.5 score variance)

---

## License

This project is licensed under the MIT License — see the LICENSE file for details.

---

## Acknowledgments

- **Frameworks**: MDA (Hunicke, LeBlanc, Zubek), Flow Theory (Csikszentmihalyi), Bartle Taxonomy, Eight Kinds of Fun (LeBlanc)
- **Research Sources**: ArXiv cs.HC, GDC Vault, Game Developer (Gamasutra)
- **Reference**: *The Art of Game Design* by Jesse Schell

---

## Citation

If you use this skill in your work or research, please cite:

```bibtex
@software{game_script_level_design_analyzer,
  title = {Game Script and Level Design Analyzer},
  author = {dungnotnull},
  year = {2026},
  url = {https://github.com/dungnotnull/game-script-level-design-analyzer},
  cluster = {design-creative-media}
}
```

---

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=dungnotnull/game-script-level-design-analyzer&type=Date)](https://star-history.com/#dungnotnull/game-script-level-design-analyzer&Date)

---

**Made with Claude Skills — Research-First, Evidence-Based, Production-Ready**

---

## Quick Links

- [Issue Tracker](https://github.com/dungnotnull/game-script-level-design-analyzer/issues)
- [Pull Requests](https://github.com/dungnotnull/game-script-level-design-analyzer/pulls)
- [Wiki](https://github.com/dungnotnull/game-script-level-design-analyzer/wiki)
- [Releases](https://github.com/dungnotnull/game-script-level-design-analyzer/releases)

---

**Status**: Production Ready | **Version**: 1.0.0 | **Last Updated**: 2026-06-29
