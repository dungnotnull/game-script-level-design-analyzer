---
name: sub-evaluation-framework-selector
description: (game-script-level-design-analyzer) Classify genre and select the MDA/flow rubric and retention benchmarks with detailed intake analysis.
---

# Sub-skill: Evaluation Framework Selector

## Purpose
Classify game genre, select appropriate evaluation frameworks from the methodology catalog, and establish retention benchmarks based on genre norms and platform standards.

## When the Harness Calls This
Stage matching `sub-evaluation-framework-selector` in the `game-script-level-design-analyzer` main workflow.

## Inputs
- User's game script, level design document, or gameplay description
- Any prior context from intake phase
- Clarification answers from user (if gaps detected)

## Framework Catalog
This skill has access to 7 named evaluation frameworks:

1. **MDA Framework** (Mechanics-Dynamics-Aesthetics) — Hunicke, LeBlanc, Zubek (GDC 2001)
   - Use for: Core gameplay analysis, player experience mapping
   - Mechanics: rules, algorithms, data
   - Dynamics: run-time behavior, player-to-player/player-to-system interaction
   - Aesthetics: emotional response, player engagement

2. **Flow Theory** — Csikszentmihalyi
   - Use for: Difficulty curve analysis, challenge-skill balance
   - Key concept: Flow channel between anxiety and boredom
   - Application: Map difficulty spikes against skill progression

3. **Core Gameplay Loop Analysis**
   - Use for: Retention prediction, engagement quality assessment
   - Measures: Loop frequency, variety, reward clarity, progression

4. **Bartle Player Taxonomy** — Richard Bartle (1999)
   - Use for: Audience alignment, motivation analysis
   - Types: Achievers, Explorers, Socializers, Killers
   - Application: Score how well design serves each archetype

5. **Eight Kinds of Fun** — Marc LeBlanc (2004)
   - Use for: Engagement diversity, aesthetic coverage
   - Types: Sensation, Fantasy, Narrative, Challenge, Fellowship, Discovery, Expression, Submission
   - Application: Audit fun variety and identify gaps

6. **Retention/Progression Design** — D1/D7/D30 Framework
   - Use for: Churn prediction, progression pacing
   - Metrics: Day-1, Day-7, Day-30 retention benchmarks by genre
   - Application: Evaluate progression hooks and milestone spacing

7. **Level-Pacing & Beat Charts** — Schell, Game Design
   - Use for: Pacing analysis, level rhythm assessment
   - Application: Map tension/release arcs and identify flat/broken beats

## Intake Question Generator

When critical information is missing, ask targeted questions by category:

### Genre & Platform Classification
- **Primary genre(s)** (action, RPG, puzzle, strategy, simulation, etc.)
- **Sub-genre** (e.g., soulslike, metroidvania, idle clicker)
- **Platform** (mobile, PC, console, VR)
- **Target audience** (casual, mid-core, hardcore)
- **Session length expectation** (5 minutes vs. 2 hours)

### Core Loop Identification
- **Describe the core gameplay loop in 3 steps** (what player repeats)
- **Primary verbs** (jump, shoot, match, place, manage)
- **Loop frequency** (seconds, minutes, hours)

### Difficulty & Progression
- **Difficulty philosophy** (fixed difficulty, adaptive, player choice)
- **Progression systems** (levels, XP, gear, narrative chapters)
- **Failure punishment** (minimal, restart level, lose progress)

### Narrative & Motivation
- **Narrative integration** (integral, background, absent)
- **Player motivation** (mastery, completion, story, social)
- **End-game content** (yes/no, what kind)

## Genre-Specific Framework Selection

### Action Games (Platformer, Shooter, Beat 'em up)
**Primary frameworks:** MDA, Flow Theory, Level-Pacing
**Secondary:** Eight Kinds of Fun (Challenge, Sensation)
**Retention benchmarks:** D1: 35-45%, D7: 15-25%, D30: 5-10%

### Role-Playing Games (Action RPG, JRPG, CRPG)
**Primary frameworks:** MDA, Core Loop, Retention/Progression
**Secondary:** Bartle Taxonomy, Eight Kinds of Fun (Fantasy, Discovery)
**Retention benchmarks:** D1: 25-35%, D7: 12-20%, D30: 8-15%

### Strategy Games (RTS, 4X, Tower Defense)
**Primary frameworks:** MDA, Core Loop, Flow Theory
**Secondary:** Bartle Taxonomy (Achievers/Explorers)
**Retention benchmarks:** D1: 20-30%, D7: 10-18%, D30: 10-20%

### Puzzle Games (Match-3, Logic, Physics)
**Primary frameworks:** Flow Theory, Eight Kinds of Fun (Challenge)
**Secondary:** Level-Pacing
**Retention benchmarks:** D1: 40-50%, D7: 20-30%, D30: 8-12%

### Simulation Games (City builder, Farming, Life sim)
**Primary frameworks:** MDA, Core Loop, Retention/Progression
**Secondary:** Eight Kinds of Fun (Discovery, Expression)
**Retention benchmarks:** D1: 25-35%, D7: 15-25%, D30: 12-20%

## Procedure

1. **Intake Analysis**
   - Read the submitted artifact
   - Identify explicit genre, platform, and core loop statements
   - Flag missing critical information
   - If gaps exist, generate ≤5 targeted questions from Intake Question Generator
   - Wait for clarification before proceeding

2. **Genre Classification**
   - Classify primary genre based on dominant mechanics
   - Identify platform context (mobile vs. PC design norms differ significantly)
   - Determine target audience segment (casual/mid-core/hardcore)
   - Select genre-specific retention benchmarks from above table

3. **Framework Selection**
   - Select 2-3 primary frameworks appropriate to the genre
   - Select 1-2 secondary frameworks for complementary analysis
   - Document why each framework was chosen (link to genre characteristics)
   - Map frameworks to the 6 scoring dimensions:
     - Balance & fairness → MDA (Mechanics), Flow Theory
     - Difficulty curve → Flow Theory, Level-Pacing
     - Core-loop engagement → Core Loop Analysis, MDA (Dynamics)
     - Pacing & level rhythm → Level-Pacing, Flow Theory
     - Narrative & motivation → Eight Kinds of Fun (Fantasy, Narrative)
     - Retention/progression → Retention/Progression framework, Core Loop

4. **Benchmark Establishment**
   - Set retention expectations based on genre/platform
   - Identify difficulty curve norms for the genre
   - Note platform-specific constraints (mobile session length, etc.)

5. **Research Verification**
   - Use WebSearch to verify genre norms: "[genre] retention benchmarks", "[genre] difficulty design"
   - Use WebFetch to pull authoritative sources (Gamasutra post-mortems, GDC talks)
   - Grade evidence by tier (Systematic Review > Meta-Analysis > RCT > Cohort > Expert Opinion > Blog)
   - If research tools unavailable, fall back to SECOND-KNOWLEDGE-BRAIN.md and label: `[FALLBACK: Local knowledge base - may be outdated]`

## Outputs
Pass to next stage as structured markdown:

```markdown
## Evaluation Framework Selection

### Genre Classification
- **Primary genre:** [genre]
- **Platform:** [platform]
- **Target audience:** [casual/mid-core/hardcore]
- **Core loop:** [3-step description]

### Frameworks Applied
1. **[Framework name]** — [why chosen for this genre]
2. **[Framework name]** — [why chosen for this genre]
3. **[Framework name]** — [why chosen for this genre]

### Retention Benchmarks (Genre/Platform norms)
- **D1:** [X]% | **D7:** [Y]% | **D30:** [Z]%
- **Source:** [citation or fallback label]

### Dimension-Framework Mapping
| Dimension | Primary Framework | Secondary Framework |
|-----------|------------------|---------------------|
| Balance & fairness | MDA (Mechanics) | Flow Theory |
| Difficulty curve (flow) | Flow Theory | Level-Pacing |
| Core-loop engagement | Core Loop Analysis | MDA (Dynamics) |
| Pacing & level rhythm | Level-Pacing | Flow Theory |
| Narrative & motivation | Eight Kinds of Fun | Bartle Taxonomy |
| Retention/progression hooks | Retention/Progression | Core Loop Analysis |

### Intake Questions Asked (if any)
[Number and list of clarification questions issued]
```

## Quality Gate Checklist
Before passing to next stage, verify:
- [ ] Genre classification is explicit (not "uncategorized")
- [ ] At least 2 frameworks are selected with genre-specific justification
- [ ] Retention benchmarks are set with citation or labeled fallback
- [ ] All 6 dimensions are mapped to at least one framework
- [ ] If intake questions were asked, responses are incorporated
- [ ] Evidence sources are graded by tier or explicitly labeled as fallback

## Integration Points
- **Receives from:** User artifact, intake clarification answers
- **Passes to:** `sub-scoring-engine` (framework selection informs scoring rubric)
- **Tools used:** Read, WebSearch, WebFetch, Write
