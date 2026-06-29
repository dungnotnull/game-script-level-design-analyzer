---
name: sub-quality-reviewer
description: (game-script-level-design-analyzer) Playtest-simulate edge players (speedrunner, casual, expert, critic) to catch breakpoints and challenge scoring assumptions before final output.
---

# Sub-skill: Quality Reviewer (Devil's Advocate)

## Purpose
Run a devil's advocate challenge phase by simulating edge player types (speedrunner, casual, expert, critic) to identify breakpoints, challenge scoring assumptions, and surface counter-arguments before final synthesis.

## When the Harness Calls This
Stage matching `sub-quality-reviewer` in the `game-script-level-design-analyzer` main workflow.

## Inputs
- Scoring results from `sub-scoring-engine` (all 6 dimension scores)
- Improvement roadmap from `sub-improvement-roadmap`
- Original artifact and context
- Framework applications

## Edge Player Simulation Profiles

### Player 1: The Speedrunner (Optimization-Focused)
**Characteristics:**
- Maximizes efficiency, seeks shortest path to victory
- Exploits mechanics, breaks intended sequences
- Values: Fast completion, frame-perfect inputs, glitch tolerance
- Frustrated by: Forced walking, unskippable content, RNG-heavy mechanics

**Challenge Questions:**
- Can this be broken by sequence breaks or glitch exploits?
- Are there unintended shortcuts that bypass content?
- Does difficulty scaling punish skill expression?
- Are there time-wasting barriers (forced walking, slow animations)?
- Is there reward for mastery beyond basic completion?

**Failure Modes to Detect:**
- Sequence breaks that trivialize challenge
- Glitches that create unfair advantages
- Time-gates that cannot be skipped even with mastery
- Difficulty that flattens under optimization

### Player 2: The Casual (Accessibility-Focused)
**Characteristics:**
- Plays for relaxation, not mastery
- Limited playtime (15-30 minute sessions)
- Values: Clear instructions, forgiving difficulty, positive feedback
- Frustrated by: Punitive failure, opaque systems, grinding requirements

**Challenge Questions:**
- Is the first 15 minutes welcoming or confusing?
- Are failure states forgiving or punishing?
- Is progression possible without grinding?
- Are systems explained or require external research?
- Is there positive feedback for modest achievements?

**Failure Modes to Detect:**
- Tutorial-skill gaps (game doesn't teach what it demands)
- Unforgiving failure (lose hours of progress)
- Required grinding (time-gates, not skill-gates)
- Systems opaque without external guides
- No positive reinforcement for modest play

### Player 3: The Expert (Depth-Seeking)
**Characteristics:**
- Seeks mechanical depth and strategic complexity
- Values: Meaningful choices, build variety, skill expression
- Frustrated by: Dominant strategies, lack of build variety, skill caps

**Challenge Questions:**
- Are there multiple viable strategies at high level?
- Does build variety exist or is there one optimal path?
- Is there skill expression beyond basic execution?
- Does difficulty scale with mastery or just inflate stats?
- Is there meaningful decision-making under pressure?

**Failure Modes to Detect:**
- Dominant meta that negates choice
- False build variety (all builds converge to same playstyle)
- Skill caps where additional mastery yields no advantage
- Stat inflation as difficulty (enemy HP ×10, same tactics work)
- Binary outcomes (either trivial or impossible)

### Player 4: The Critic (Experience-Focused)
**Characteristics:**
- Evaluates game as holistic experience
- Values: Emotional resonance, narrative coherence, artistic intent
- Frustrated by: Ludonarrative dissonance, missed potential, lazy design

**Challenge Questions:**
- Does the narrative justify the mechanics?
- Are there contradictions between story and gameplay?
- Does the game fulfill its artistic promise?
- Are there missed opportunities for emotional impact?
- Is the pacing intentional or accidental?

**Failure Modes to Detect:**
- Ludonarrative dissonance (story says one thing, gameplay does another)
- Mechanics that undermine emotional moments
- Wasted potential (interesting systems underutilized)
- Accidental pacing (not intentional design)
- Thematic inconsistency

## Challenge Framework

### Counter-Argument Generation
For each dimension score, generate ≥3 counter-arguments:

**Template:**
```
Dimension: [Name]
Current Score: [N/5]
Justification: [from scoring engine]

Counter-Argument 1 (Speedrunner perspective):
- Challenge: [Why the score might be too high/low]
- Evidence: [Specific example from artifact]
- Revision: [If valid, revise score to N/5]

Counter-Argument 2 (Casual perspective):
- Challenge: [Why the score might be too high/low]
- Evidence: [Specific example from artifact]
- Revision: [If valid, revise score to N/5]

Counter-Argument 3 (Expert/Critic perspective):
- Challenge: [Why the score might be too high/low]
- Evidence: [Specific example from artifact]
- Revision: [If valid, revise score to N/5]

Final Score: [N/5] (unchanged or revised)
Rationale: [Why final score is correct despite challenges]
```

### Roadmap Challenge
Challenge each roadmap recommendation:

**Template:**
```
Recommendation: [Text]
Impact: [H/M/L] | Effort: [H/M/L]

Challenge 1 (Feasibility):
- Question: Is this actually achievable with stated effort?
- Risk: [What could go wrong?]
- Revision: [Adjust impact/effort if needed]

Challenge 2 (Unintended Consequences):
- Question: What could this break elsewhere?
- Risk: [Identify side effects]
- Revision: [Adjust recommendation if needed]

Challenge 3 (Alternative Approach):
- Question: Is there a better way to achieve same goal?
- Alternative: [Describe alternative]
- Comparison: [Why original is better/worse]
```

## Procedure

1. **Simulate Edge Players**
   - For each player profile (Speedrunner, Casual, Expert, Critic):
     - "Play" the game/design from their perspective
     - Identify breakpoints and frustration points
     - Document where the design fails for that profile
     - Generate specific counter-arguments to scoring

2. **Challenge Dimension Scores**
   - For each of the 6 dimensions:
     - Generate ≥3 counter-arguments from different player perspectives
     - Evaluate each counter-argument for validity
     - If counter-argument is valid and significant (±1 score point), revise score
     - Document rationale for final score

3. **Challenge Roadmap Recommendations**
   - For each recommendation in roadmap:
     - Question feasibility (can it really be done with stated effort?)
     - Identify unintended consequences (what else could break?)
     - Consider alternative approaches (is there a better way?)
     - Adjust impact/effort if challenges reveal issues

4. **Research Verification**
   - For each valid challenge, search for supporting evidence
   - WebFetch authoritative sources that validate the counter-argument
   - Grade evidence by tier
   - Label fallbacks: `[FALLBACK: Local knowledge base]`

5. **Synthesis Preparation**
   - Identify which scores were revised and why
   - Highlight which recommendations survived challenge
   - Note any patterns in challenges (e.g., "Casual perspective challenges all scores")
   - Prepare summary of challenge phase for final output

## Challenge Quality Gates

Before passing to synthesis, verify:
- [ ] ≥3 counter-arguments generated per dimension
- [ ] ≥2 counter-arguments generated per roadmap recommendation
- [ ] At least one score was challenged (even if not revised)
- [ ] All challenges evaluated for validity
- [ ] Revised scores documented with rationale
- [ ] Surviving recommendations marked as "challenge-tested"

## Outputs
Pass to final synthesis as structured markdown:

```markdown
## Quality Reviewer (Challenge Phase) Results

### Edge Player Simulation Summary
**Speedrunner perspective:** [Summary of findings, key breakpoints identified]
**Casual perspective:** [Summary of findings, accessibility issues noted]
**Expert perspective:** [Summary of findings, depth/build variety issues]
**Critic perspective:** [Summary of findings, narrative/experience issues]

### Dimension Score Challenges

#### Dimension 1: Balance & Fairness
**Initial score:** [N/5]
**Justification:** [from scoring engine]

**Counter-arguments:**
1. [Speedrunner]: [Challenge] → [Valid/Invalid] → [Revised/Unchanged]
2. [Casual]: [Challenge] → [Valid/Invalid] → [Revised/Unchanged]
3. [Expert]: [Challenge] → [Valid/Invalid] → [Revised/Unchanged]

**Final score:** [N/5]
**Rationale:** [Why final score is correct]

[Repeat for all 6 dimensions]

### Roadmap Recommendation Challenges

#### Recommendation 1: [Text]
**Initial assessment:** Impact [H/M/L], Effort [H/M/L]

**Challenges:**
1. [Feasibility]: [Challenge] → [Valid/Invalid] → [Adjustment if any]
2. [Unintended consequences]: [Challenge] → [Valid/Invalid] → [Adjustment if any]
3. [Alternative approach]: [Challenge] → [Preferred/Rejected] → [Reason]

**Final assessment:** Impact [H/M/L], Effort [H/M/L] [Status: Survived/Modified/Rejected]

[Repeat for all recommendations]

### Score Revision Summary
**Dimensions revised:** [N] of 6
- [Dimension]: [X/5] → [Y/5] ([reason])
- [Dimension]: [X/5] → [Y/5] ([reason])

**Overall score change:** [X.X] → [Y.Y] (Δ[±Z.Z])

### Challenge Phase Insights
**Key pattern:** [e.g., "Casual perspective challenges revealed accessibility gaps across 4 dimensions"]
**Most contested dimension:** [Name] ([N] valid challenges)
**Least contested dimension:** [Name] ([N] valid challenges)
**Recommendations surviving challenge:** [N] of [M] ([X]%)

### Evidence Tier Summary
- Tier 1 (Systematic Review): [N] sources
- Tier 2 (Meta-Analysis): [N] sources
- Tier 3 (RCT): [N] sources
- Tier 4 (Cohort): [N] sources
- Tier 5 (Expert Opinion): [N] sources
- Tier 6 (Blog): [N] sources
- Fallbacks: [N]
```

## Integration Points
- **Receives from:** `sub-improvement-roadmap` (recommendations for challenge)
- **Passes to:** Main harness (final synthesis with challenge-tested results)
- **Tools used:** Read, WebSearch, WebFetch, Write
