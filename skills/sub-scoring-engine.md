---
name: sub-scoring-engine
description: (game-script-level-design-analyzer) Score the level/script across six dimensions with detailed rubrics, framework application, and evidence-based justification.
---

# Sub-skill: Scoring Engine

## Purpose
Score the game script or level design across six dimensions using framework-grounded rubrics, map the difficulty curve, and provide evidence-based justifications for each score.

## When the Harness Calls This
Stage matching `sub-scoring-engine` in the `game-script-level-design-analyzer` main workflow.

## Inputs
- User's game script, level design document, or gameplay description
- Framework selection from `sub-evaluation-framework-selector`
- Genre classification and retention benchmarks
- Scoring context (platform, audience, core loop definition)

## Scoring Dimensions

### Dimension 1: Balance & Fairness (0-5)
**Framework:** MDA (Mechanics), Flow Theory

**Score rubric:**
- **5 (Excellent):** No dominant strategies; all viable options have trade-offs; skill determines outcome; no unfair deaths; transparent rules
- **4 (Good):** Minor balance issues that don't break play; clear counter-play exists; rare unfair moments
- **3 (Fair):** Some imbalances but playable; optimal strategy exists but alternatives viable; occasional unfair situations
- **2 (Poor):** Clear meta that negates choice; frequent unfair deaths; significant skill-to-power ratio issues
- **1 (Critical):** Broken balance; only one viable path; frequent unavoidable failures
- **0 (Unacceptable):** Unwinnable without exploits or luck; core systems fundamentally unfair

**Evaluation criteria:**
- Variety of viable strategies (count distinct optimal approaches)
- Counter-play availability (can player respond to threats?)
- Skill-to-power ratio (does skill or time-investment dominate?)
- Risk/reward clarity (consequences predictable?)
- Win/lose conditions transparency

**Evidence sources:** Game balance literature (Schell), multiplayer balance case studies, difficulty fairness research

---

### Dimension 2: Difficulty Curve (Flow) (0-5)
**Framework:** Flow Theory, Level-Pacing

**Score rubric:**
- **5 (Excellent):** Perfect flow channel alignment; difficulty scales with player skill; no spikes >15% above trend; anxiety/boredom zones <10% of playtime
- **4 (Good):** Mostly smooth curve; 1-2 minor spikes that reset quickly; flow maintained 80%+ of time
- **3 (Fair):** Noticeable difficulty fluctuations; some anxiety/boredom zones; learning curves present but uneven
- **2 (Poor):** Frequent difficulty spikes; lengthy boring sections; learning curve broken (tutorial vs. reality gap)
- **1 (Critical):** Random difficulty; no correlation between progression and challenge; flow impossible
- **0 (Unacceptable):** First minute harder than last hour; or impossibility barriers; zero flow

**Evaluation criteria:**
- Challenge-to-skill ratio tracking (map at 5-minute intervals)
- Difficulty spike analysis (identify >1 standard deviation jumps)
- Tutorial-to-game continuity (do tutorial skills apply?)
- New mechanic introduction pacing (overwhelmed vs. bored?)
- End-game difficulty inflation (stat gating vs. skill mastery)

**Difficulty curve mapping method:**
1. Divide content into 10-15 progression checkpoints
2. Assess skill required at each checkpoint (on 1-10 scale)
3. Plot curve; calculate variance from ideal linear/logarithmic growth
4. Identify anxiety (skill << challenge) and boredom (skill >> challenge) zones

**Evidence sources:** Csikszentmihalyi flow research, difficulty curve post-mortems (Dark Souls, Celeste)

---

### Dimension 3: Core-Loop Engagement (0-5)
**Framework:** Core Gameplay Loop Analysis, MDA (Dynamics)

**Score rubric:**
- **5 (Excellent):** Loop executes in <30 seconds; clear feedback every cycle; meaningful choices each iteration; variety in execution without changing core rules
- **4 (Good):** Loop <60 seconds; feedback mostly clear; meaningful choices in 80%+ of loops
- **3 (Fair):** Loop functional but can drag; occasional meaningless loops; some feedback ambiguity
- **2 (Poor):** Loop >90 seconds; feedback delayed or unclear; many loops feel like chores
- **1 (Critical):** Loop undefined or >2 minutes; feedback missing; player unsure what to do
- **0 (Unacceptable):** No identifiable loop; player actions disconnected from outcomes

**Evaluation criteria:**
- Loop duration (seconds from initiation to resolution)
- Feedback immediacy (response <100ms for input, <3 seconds for action)
- Choice density (meaningful decisions per loop)
- Loop variety (same core rules, fresh emergent situations)
- Reward clarity (player understands what they gained)

**Core loop analysis template:**
```
Loop: [Action] → [Feedback] → [Reward] → [New Choice]
Duration: [X] seconds
Choices per loop: [N]
Feedback clarity: [rating]
```

**Evidence sources:** Core loop design patterns (Schell), engagement metrics research, retention correlation studies

---

### Dimension 4: Pacing & Level Rhythm (0-5)
**Framework:** Level-Pacing & Beat Charts

**Score rubric:**
- **5 (Excellent):** Clear tension/release arcs; varied beat types (exploration, combat, puzzle, story); no flat stretches >5 minutes; climaxes earn buildup
- **4 (Good):** Mostly varied pacing; occasional flat sections; climaxes generally satisfying
- **3 (Fair):** Repetitive rhythm; some flat stretches; climaxes underwhelming
- **2 (Poor):** Monotonous pacing; flat sections common; poor climax setup
- **1 (Critical):** Pacing broken; either constant chaos or no tension ever
- **0 (Unacceptable):** No intentional pacing; level structure incomprehensible

**Evaluation criteria:**
- Beat variety distribution (exploration vs. challenge vs. narrative)
- Tension arc mapping (build → peak → release cycle)
- Flat stretch detection (consecutive 3-minute windows with no variance)
- Climax-earnback analysis (does final challenge feel earned?)
- Rhythm consistency (can player predict when breaks occur?)

**Beat chart template:**
| Time | Beat Type | Intensity | Notes |
|------|-----------|-----------|-------|
| 0:00-2:00 | Exploration | Low | Tutorial mechanics |
| 2:00-5:00 | Combat | Medium | First enemy encounter |
| 5:00-7:00 | Puzzle | High | New mechanic gate |
| ... | ... | ... | ... |

**Evidence sources:** Level design beat chart theory, pacing psychology, narrative pacing research

---

### Dimension 5: Narrative & Motivation (0-5)
**Framework:** Eight Kinds of Fun (Fantasy, Narrative), Bartle Taxonomy

**Score rubric:**
- **5 (Excellent):** Narrative integrates with mechanics; player motivation clear; choices have story consequences; emotional investment sustained; multiple player types served
- **4 (Good):** Narrative coherent; motivation clear though generic; some mechanical integration
- **3 (Fair):** Narrative present but disconnected; motivation clichéd; limited player agency
- **2 (Poor):** Narrative intrusive or absent; motivation unclear; player actions meaningless to story
- **1 (Critical):** Narrative contradicts mechanics; no player motivation; story breaks immersion
- **0 (Unacceptable):** No narrative (in game requiring it); or story actively hostile to player experience

**Evaluation criteria:**
- Narrative-mechanic integration (do story and gameplay align?)
- Player motivation clarity (why is the player doing this?)
- Agency and consequence (do choices matter?)
- Emotional arc tracking (does story have beats?)
- Player type coverage (Achievers, Explorers, Socializers, Killers)

**Fun type audit (Eight Kinds of Fun):**
- Sensation: [yes/no + example]
- Fantasy: [yes/no + example]
- Narrative: [yes/no + example]
- Challenge: [yes/no + example]
- Fellowship: [yes/no + example]
- Discovery: [yes/no + example]
- Expression: [yes/no + example]
- Submission: [yes/no + example]

**Evidence sources:** Narrative design theory, player motivation research, Bartle taxonomy validation

---

### Dimension 6: Retention/Progression Hooks (0-5)
**Framework:** Retention/Progression (D1/D7/D30), Core Loop Analysis

**Score rubric:**
- **5 (Excellent):** Clear short/medium/long-term goals; progression visible and rewarding; D7 hook present; end-game defined; monetization (if any) non-exploitative
- **4 (Good):** Goals mostly clear; progression satisfying; D7 hook exists; minor monetization friction
- **3 (Fair):** Goals present but generic; progression functional; weak D7 hook; some retention gaps
- **2 (Poor):** Goals unclear; progression unrewarding; no D7 hook; or exploitative monetization
- **1 (Critical):** No progression; or progression actively pushes players away
- **0 (Unacceptable):** Progression broken/unwinnable; or predatory design

**Evaluation criteria:**
- Goal horizon structure (immediate, session, lifetime goals)
- Progression visibility (can player see advancement?)
- Reward pacing (are milestones satisfyingly spaced?)
- Day-7 hook presence (what brings players back after a week?)
- End-game definition (is there a reason to keep playing after "winning"?)
- Monetization alignment (if present, does it enhance or exploit?)

**Retention hook audit:**
- Session 1 (0-1 hour): [What keeps them playing the first hour?]
- Session 2-5 (1-10 hours): [What brings them back?]
- Session 6+ (10+ hours): [What sustains long-term engagement?]
- End-game: [What happens after primary content is exhausted?]

**Evidence sources:** Retention analytics research, D1/D7/D30 benchmark studies, progression design patterns

---

## Overall Score Calculation

### Weight Assignment
Based on genre and platform (from `sub-evaluation-framework-selector`), assign dimension weights:

**Default weights (action/adventure games):**
- Balance & fairness: 15%
- Difficulty curve (flow): 20%
- Core-loop engagement: 20%
- Pacing & level rhythm: 15%
- Narrative & motivation: 15%
- Retention/progression hooks: 15%

**Genre-specific weight adjustments:**
- **Puzzle games:** Difficulty curve +5%, Core-loop +5%, Pacing +5%, Narrative -10%, Retention -5%
- **RPG games:** Narrative +10%, Retention +10%, Difficulty -5%, Pacing -5%
- **Strategy games:** Balance +10%, Core-loop +5%, Difficulty +5%, Narrative -10%, Pacing -10%
- **Simulation games:** Core-loop +10%, Retention +10%, Difficulty -5%, Pacing -5%

### Calculation
```
Overall Score = Σ(Dimension_Score × Dimension_Weight)
Where Dimension_Score is 0-5 and weights sum to 1.0
```

## Procedure

1. **Review Context**
   - Read framework selection from previous stage
   - Confirm genre classification and retention benchmarks
   - Note dimension weights for this genre

2. **Score Each Dimension**
   - Apply the dimension's rubric to the artifact
   - Use WebSearch to verify scoring criteria against genre norms
   - For each score, provide:
     - Numeric score (0-5)
     - One-sentence justification
     - Framework(s) applied
     - Evidence source or fallback label

3. **Map Difficulty Curve**
   - Create checkpoint-based difficulty assessment
   - Plot skill requirements over progression
   - Identify anxiety and boredom zones
   - Calculate variance from ideal curve

4. **Calculate Overall Score**
   - Apply genre-specific weights
   - Compute weighted mean
   - Compare against genre benchmarks (if available)

5. **Research Verification**
   - For each score, search: "[genre] [dimension] best practices", "[dimension] game design principles"
   - WebFetch authoritative sources
   - Grade evidence by tier
   - Label fallbacks explicitly: `[FALLBACK: Local knowledge base]`

## Outputs
Pass to next stage as structured markdown:

```markdown
## Scoring Engine Results

### Dimension Scores
| Dimension | Score (0-5) | Weight | Framework(s) Applied | Justification | Evidence |
|-----------|-------------|--------|---------------------|----------------|----------|
| Balance & fairness | [N/5] | [X%] | MDA (Mechanics) | [one sentence] | [source/fallback] |
| Difficulty curve (flow) | [N/5] | [X%] | Flow Theory | [one sentence] | [source/fallback] |
| Core-loop engagement | [N/5] | [X%] | Core Loop Analysis | [one sentence] | [source/fallback] |
| Pacing & level rhythm | [N/5] | [X%] | Level-Pacing | [one sentence] | [source/fallback] |
| Narrative & motivation | [N/5] | [X%] | Eight Kinds of Fun | [one sentence] | [source/fallback] |
| Retention/progression hooks | [N/5] | [X%] | Retention/Progression | [one sentence] | [source/fallback] |

**Overall Score: [X.X] / 5**

### Difficulty Curve Map
[Checkpoint-by-checkpoint difficulty analysis]
[Anxiety zone identification]
[Boredom zone identification]
[Variance from ideal calculation]

### Dimension Weight Justification
[Why these weights for this genre/platform]

### Evidence Tier Summary
- Tier 1 (Systematic Review): [N] sources
- Tier 2 (Meta-Analysis): [N] sources
- Tier 3 (RCT): [N] sources
- Tier 4 (Cohort): [N] sources
- Tier 5 (Expert Opinion): [N] sources
- Tier 6 (Blog): [N] sources
- Fallbacks: [N]
```

## Quality Gate Checklist
Before passing to next stage, verify:
- [ ] All 6 dimensions scored (no blank scores)
- [ ] Each score has a one-sentence justification
- [ ] Each score cites at least one framework
- [ ] Each score has an evidence source or explicit fallback label
- [ ] Difficulty curve is mapped with checkpoints
- [ ] Overall score is calculated with documented weights
- [ ] Evidence is graded by tier
- [ ] At least one framework is explicitly applied per dimension

## Integration Points
- **Receives from:** `sub-evaluation-framework-selector` (framework selection, genre classification)
- **Passes to:** `sub-improvement-roadmap` (scores inform prioritization)
- **Tools used:** Read, WebSearch, WebFetch, Write
