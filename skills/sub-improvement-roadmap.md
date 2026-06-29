---
name: sub-improvement-roadmap
description: (game-script-level-design-design-analyzer) Recommend balance, pacing and loop fixes prioritized by retention impact using evidence-based framework analysis.
---

# Sub-skill: Improvement Roadmap

## Purpose
Generate a prioritized improvement roadmap based on scoring results, recommending specific fixes for balance, pacing, core loop, and retention issues. Prioritization is driven by retention impact and implementation effort.

## When the Harness Calls This
Stage matching `sub-improvement-roadmap` in the `game-script-level-design-analyzer` main workflow.

## Inputs
- Scoring results from `sub-scoring-engine` (all 6 dimension scores)
- Difficulty curve map with anxiety/boredom zones
- Framework applications from earlier stages
- Genre classification and retention benchmarks

## Impact/Effort Matrix

### Impact Levels (Retention Effect)
- **High (H):** Expected to move D1 retention by ≥5 percentage points or D7 by ≥3 points
  - Examples: Fixing broken core loop, resolving major difficulty spikes, adding missing D7 hook
- **Medium (M):** Expected to move D1 retention by 2-4 points or D7 by 1-2 points
  - Examples: Improving pacing variety, enhancing feedback, minor balance tweaks
- **Low (L):** Expected to move D1 retention by <2 points or D7 by <1 point
  - Examples: Polish items, minor narrative improvements, UI tweaks

### Effort Levels (Implementation Cost)
- **High (H):** Requires systemic redesign or extensive new content (1-3 months)
  - Examples: Reworking core mechanics, adding new progression systems, redesigning multiple levels
- **Medium (M):** Requires targeted changes but no systemic overhaul (2-4 weeks)
  - Examples: Rebalancing specific encounters, adding feedback to one system, adjusting difficulty curve
- **Low (L):** Quick wins with minimal content creation (<1 week)
  - Examples: Tweaking variables, moving checkpoints, clarifying text

### Priority Calculation
```
Priority Score = Impact_Value × (1 / Effort_Value)
Where Impact_Value: H=3, M=2, L=1
And Effort_Value: H=3, M=2, L=1

Priority Quadrants:
- Quadrant 1 (Quick Wins): High Impact, Low Effort → DO FIRST
- Quadrant 2 (Major Projects): High Impact, High Effort → PLAN
- Quadrant 3 (Fill-ins): Low Impact, Low Effort → DO IF TIME
- Quadrant 4 (Avoid): Low Impact, High Effort → AVOID
```

## Dimension-Specific Recommendation Engine

### For Balance & Fairness Issues

**Score 0-1 (Critical/Unacceptable):**
- Impact: High | Effort: High | Recommendation: "Redesign balance systems to eliminate dominant strategies and ensure skill-based outcomes. Re-evaluate all power curves and player progression gates."
- Framework basis: MDA (Mechanics)

**Score 2 (Poor):**
- Impact: High | Effort: Medium | Recommendation: "Address identified imbalances through targeted tweaks. Add counter-play options for dominant strategies. Clarify risk/reward relationships."
- Framework basis: MDA (Mechanics), Flow Theory

**Score 3 (Fair):**
- Impact: Medium | Effort: Low | Recommendation: "Fine-tune balance outliers. Add transparency to unclear systems. Ensure no strategy is strictly dominant."
- Framework basis: MDA (Mechanics)

**Score 4-5 (Good/Excellent):**
- Impact: Low | Effort: Low | Recommendation: "Monitor balance through playtesting. Document current state for future iterations."
- Framework basis: MDA (Mechanics)

---

### For Difficulty Curve Issues

**Score 0-1 (Critical/Unacceptable):**
- Impact: High | Effort: High | Recommendation: "Rebuild difficulty progression from scratch. Map skill acquisition curve and align challenge scaling. Eliminate all anxiety and boredom zones."
- Framework basis: Flow Theory, Level-Pacing

**Score 2 (Poor):**
- Impact: High | Effort: Medium | Recommendation: "Smooth difficulty spikes. Add bridge content for skill jumps. Ensure tutorial skills apply to subsequent challenges."
- Framework basis: Flow Theory, Level-Pacing

**Score 3 (Fair):**
- Impact: Medium | Effort: Medium | Recommendation: "Identify and address specific difficulty spikes. Improve new mechanic introduction pacing."
- Framework basis: Flow Theory

**Score 4-5 (Good/Excellent):**
- Impact: Low | Effort: Low | Recommendation: "Continue monitoring flow state. Fine-tune individual challenge spikes."
- Framework basis: Flow Theory

---

### For Core-Loop Engagement Issues

**Score 0-1 (Critical/Unacceptable):**
- Impact: High | Effort: High | Recommendation: "Redesign core loop to be executable in <60 seconds with clear feedback. Ensure every iteration offers meaningful choices. Define reward structure."
- Framework basis: Core Loop Analysis, MDA (Dynamics)

**Score 2 (Poor):**
- Impact: High | Effort: Medium | Recommendation: "Shorten loop duration. Add immediate feedback for all player actions. Increase choice density in loops."
- Framework basis: Core Loop Analysis

**Score 3 (Fair):**
- Impact: Medium | Effort: Low | Recommendation: "Tighten loop timing. Clarify ambiguous feedback. Remove loops that feel like chores."
- Framework basis: Core Loop Analysis

**Score 4-5 (Good/Excellent):**
- Impact: Low | Effort: Low | Recommendation: "Document current loop metrics. Monitor for engagement degradation."
- Framework basis: Core Loop Analysis

---

### For Pacing & Rhythm Issues

**Score 0-1 (Critical/Unacceptable):**
- Impact: High | Effort: High | Recommendation: "Rebuild level structure with intentional beat variety. Establish tension/release arcs. Ensure every 5-minute window has pacing variance."
- Framework basis: Level-Pacing & Beat Charts

**Score 2 (Poor):**
- Impact: Medium | Effort: Medium | Recommendation: "Introduce beat variety in repetitive sections. Add pacing breaks in flat stretches. Improve climax setup."
- Framework basis: Level-Pacing

**Score 3 (Fair):**
- Impact: Medium | Effort: Low | Recommendation: "Address identified flat stretches. Improve climax-earnback in weak sections."
- Framework basis: Level-Pacing

**Score 4-5 (Good/Excellent):**
- Impact: Low | Effort: Low | Recommendation: "Continue monitoring pacing rhythm. Document successful beat patterns."
- Framework basis: Level-Pacing

---

### For Narrative & Motivation Issues

**Score 0-1 (Critical/Unacceptable):**
- Impact: High | Effort: High | Recommendation: "Rebuild narrative integration with mechanics. Clarify player motivation from first minute. Ensure player choices have consequences."
- Framework basis: Eight Kinds of Fun, Bartle Taxonomy

**Score 2 (Poor):**
- Impact: Medium | Effort: Medium | Recommendation: "Improve narrative-mechanic alignment. Clarify motivation statements. Add player agency to key story moments."
- Framework basis: Eight Kinds of Fun

**Score 3 (Fair):**
- Impact: Medium | Effort: Low | Recommendation: "Strengthen narrative connection to core loop. Address generic motivation elements."
- Framework basis: Eight Kinds of Fun

**Score 4-5 (Good/Excellent):**
- Impact: Low | Effort: Low | Recommendation: "Document narrative strengths. Consider expanding fun type coverage in future content."
- Framework basis: Eight Kinds of Fun

---

### For Retention/Progression Issues

**Score 0-1 (Critical/Unacceptable):**
- Impact: High | Effort: High | Recommendation: "Redesign progression systems with clear goal horizons. Add D7 retention hook. Define end-game content. Fix or remove exploitative monetization."
- Framework basis: Retention/Progression (D1/D7/D30)

**Score 2 (Poor):**
- Impact: High | Effort: Medium | Recommendation: "Clarify goal structure across session/week/lifetime horizons. Add visible progression markers. Identify weak D7 hook."
- Framework basis: Retention/Progression

**Score 3 (Fair):**
- Impact: Medium | Effort: Low | Recommendation: "Improve reward pacing in existing progression. Strengthen session goals. Address any monetization friction."
- Framework basis: Retention/Progression

**Score 4-5 (Good/Excellent):**
- Impact: Low | Effort: Low | Recommendation: "Monitor retention metrics. Document progression system strengths."
- Framework basis: Retention/Progression

---

## Procedure

1. **Receive Scoring Results**
   - Read all 6 dimension scores from previous stage
   - Review difficulty curve map and anxiety/boredom zones
   - Note genre-specific retention benchmarks

2. **Generate Dimension-Specific Recommendations**
   - For each dimension with score <4, select appropriate recommendation from above engine
   - Map recommendation to impact/effort levels
   - Calculate priority score

3. **Research Best Practices**
   - For each critical recommendation (score 0-2), search: "[dimension] improvement best practices", "[genre] [issue] fix"
   - WebFetch authoritative sources (post-mortems, GDC talks, design blogs)
   - Grade evidence by tier
   - Label fallbacks: `[FALLBACK: Local knowledge base]`

4. **Prioritize by Impact/Effort**
   - Sort all recommendations by priority score
   - Categorize into quadrants (Quick Wins, Major Projects, Fill-ins, Avoid)
   - Focus on Quick Wins first

5. **Address Anxiety/Boredom Zones**
   - From difficulty curve map, identify specific problem areas
   - Generate targeted fixes for each zone
   - Assign impact/effort based on zone severity

6. **Retention Projection**
   - Calculate potential D1/D7/D30 improvement if recommendations implemented
   - Compare against genre benchmarks
   - Identify highest-leverage changes for retention

## Outputs
Pass to next stage as structured markdown:

```markdown
## Improvement Roadmap

### Priority Matrix Summary
- **Quick Wins (H/L):** [N] recommendations → DO FIRST
- **Major Projects (H/H):** [N] recommendations → PLAN
- **Fill-ins (L/L):** [N] recommendations → DO IF TIME
- **Avoid (L/H):** [N] recommendations → SKIP

### Prioritized Recommendations

| # | Dimension | Recommendation | Impact | Effort | Priority Score | Framework Basis | Evidence |
|---|-----------|----------------|--------|--------|----------------|-----------------|----------|
| 1 | [Dimension] | [Specific fix] | H/M/L | H/M/L | [X.X] | [Framework] | [Source/Fallback] |
| 2 | [Dimension] | [Specific fix] | H/M/L | H/M/L | [X.X] | [Framework] | [Source/Fallback] |
| ... | ... | ... | ... | ... | ... | ... | ... |

### Difficulty Curve Fixes

**Anxiety Zones (challenge >> skill):**
| Location | Severity | Fix Recommendation | Impact | Effort |
|----------|----------|-------------------|--------|--------|
| [Checkpoint/time] | [High/Med/Low] | [Specific fix] | H/M/L | H/M/L |

**Boredom Zones (skill >> challenge):**
| Location | Severity | Fix Recommendation | Impact | Effort |
|----------|----------|-------------------|--------|--------|
| [Checkpoint/time] | [High/Med/Low] | [Specific fix] | H/M/L | H/M/L |

### Retention Impact Projection
**If all High Impact recommendations implemented:**
- **Current D1 projected:** [X]% → **Potential D1:** [Y]% (Δ+[Z]%)
- **Current D7 projected:** [X]% → **Potential D7:** [Y]% (Δ+[Z]%)
- **Current D30 projected:** [X]% → **Potential D30:** [Y]% (Δ+[Z]%)

**Highest-leverage single change:** [Recommendation #1] (expected +[X]% D1, +[Y]% D7)

### Implementation Sequence
**Week 1 (Quick Wins):**
1. [Recommendation #1]
2. [Recommendation #2]
...

**Month 1-3 (Major Projects):**
1. [Recommendation #A]
2. [Recommendation #B]
...

**If Time Permits (Fill-ins):**
1. [Recommendation #i]
2. [Recommendation #ii]
...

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
- [ ] All dimensions with score <4 have at least one recommendation
- [ ] Every recommendation has assigned Impact and Effort levels
- [ ] Priority scores are calculated and recommendations sorted
- [ ] Anxiety/boredom zones have specific fixes
- [ ] Retention projection is calculated with methodology explained
- [ ] Implementation sequence is provided
- [ ] Each recommendation cites framework basis
- [ ] Evidence sources are graded or labeled as fallback

## Integration Points
- **Receives from:** `sub-scoring-engine` (scores, difficulty map)
- **Passes to:** `sub-quality-reviewer` (recommendations for challenge phase)
- **Tools used:** Read, WebSearch, WebFetch, Write
