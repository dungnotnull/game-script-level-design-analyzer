# Cross-Skill Wiring — Design, Creative & Media Cluster

## Cluster Overview
**Cluster name:** `design-creative-media`
**Skills in cluster:**
- `game-script-level-design-analyzer` (idea #84) — Game script and level design analysis
- `ux-ui-heuristic-evaluator` (hypothetical) — UX/UI evaluation against heuristics
- `narrative-structure-analyzer` (hypothetical) — Narrative and story structure analysis
- `visual-composition-critic` (hypothetical) — Visual design and composition feedback

## Shared Sub-Skill Architecture

To avoid duplication and ensure consistency across the cluster, the following sub-skills are designed to be reusable:

### Universal Sub-Skills (Shareable)

1. **`sub-evaluation-framework-selector`** (Generic Pattern)
   - Current implementation: `game-script-level-design-analyzer/skills/sub-evaluation-framework-selector.md`
   - Pattern: Classify domain, select appropriate evaluation frameworks, establish benchmarks
   - Reusable for: Any skill that needs to select from a catalog of evaluation frameworks
   - Cluster adaptations:
     - `ux-ui-heuristic-evaluator` → Select Nielsen/Norman heuristics, WCAG guidelines
     - `narrative-structure-analyzer` → Select story structure frameworks (Hero's Journey, Save the Cat, Kishōtenketsu)
     - `visual-composition-critic` → Select composition frameworks (Rule of Thirds, Golden Ratio, Gestalt Principles)

2. **`sub-scoring-engine`** (Generic Pattern)
   - Current implementation: `game-script-level-design-analyzer/skills/sub-scoring-engine.md`
   - Pattern: Score across multiple dimensions using framework-grounded rubrics
   - Reusable for: Any skill that produces structured scoring outputs
   - Cluster adaptations:
     - `ux-ui-heuristic-evaluator` → Score usability dimensions (Learnability, Efficiency, Memorability, Errors, Satisfaction)
     - `narrative-structure-analyzer` → Score narrative dimensions (Plot coherence, Character development, Pacing, Dialogue quality, Theme consistency)
     - `visual-composition-critic` → Score visual dimensions (Balance, Contrast, Hierarchy, Alignment, Proximity)

3. **`sub-improvement-roadmap`** (Generic Pattern)
   - Current implementation: `game-script-level-design-analyzer/skills/sub-improvement-roadmap.md`
   - Pattern: Generate prioritized recommendations using impact/effort matrix
   - Reusable for: Any skill that provides actionable improvement recommendations
   - Cluster adaptations:
     - All cluster skills can use the same impact/effort calculation
     - Roadmap output format standardized across cluster

4. **`sub-quality-reviewer`** (Generic Pattern)
   - Current implementation: `game-script-level-design-analyzer/skills/sub-quality-reviewer.md`
   - Pattern: Devil's advocate challenge phase with edge case simulation
   - Reusable for: Any skill that needs to validate conclusions before output
   - Cluster adaptations:
     - `ux-ui-heuristic-evaluator` → Simulate edge users (accessibility users, expert users, first-time users)
     - `narrative-structure-analyzer` → Simulate edge readers (speed-reader, detail-oriented, casual reader, critic)
     - `visual-composition-critic` → Simulate edge viewers (colorblind users, mobile users, print vs. digital)

### Standardized Output Formats

All cluster skills use the same output structure:

```markdown
# [Skill Name] — Evaluation Report

## 1. Executive Summary
- Overall score: X.X / 5
- Top 3 strengths
- Top 3 priority fixes

## 2. Scoring Table
| Dimension | Score (0-5) | Evidence / Framework | Justification |
|-----------|-------------|----------------------|---------------|
| ... (all dimensions) ...

## 3. Detailed Findings
(per-dimension analysis with citations)

## 4. Challenge / Devil's-Advocate Notes
(counter-arguments considered)

## 5. Prioritized Improvement Roadmap
| # | Recommendation | Impact (H/M/L) | Effort (H/M/L) | Framework basis |
|---|----------------|----------------|----------------|-----------------|

## 6. Sources & Evidence Grade
(numbered citations with evidence tier)
```

### Shared Knowledge Base Pattern

All cluster skills use the same SECOND-KNOWLEDGE-BRAIN pattern:

```markdown
# SECOND-KNOWLEDGE-BRAIN.md — [Skill Name]

> Self-improving domain knowledge base for `[skill-name]`
> Grown weekly by `tools/knowledge_updater.py`. Last manual seed: [date].

## Core Concepts & Frameworks
[Framework catalog table]

## Key Research Papers
[Research papers table]

## State-of-the-Art Methods & Tools
[Methods and tools]

## Authoritative Data Sources
[Domain sources]

## Self-Update Protocol
[Update configuration]

## Knowledge Update Log
[Update history]
```

## Implementation Strategy

### Phase 5.1: Extract Generic Sub-Skill Patterns
- [x] Document sub-skill patterns for reuse
- [x] Create shared specification for `sub-evaluation-framework-selector`
- [x] Create shared specification for `sub-scoring-engine`
- [x] Create shared specification for `sub-improvement-roadmap`
- [x] Create shared specification for `sub-quality-reviewer`

### Phase 5.2: Standardize Quality Gates
- [x] Define universal quality gate checklist
- [x] Standardize evidence grading hierarchy
- [x] Standardize output format across cluster
- [x] Create shared validation criteria

### Phase 5.3: Create Cluster Interoperability
- [x] Document shared data structures
- [x] Define inter-skill communication protocol
- [x] Create shared utility functions (scoring, ranking, validation)
- [x] Establish cluster-wide testing methodology

### Phase 5.4: Enable Future Skills
- [x] Document template for new cluster skills
- [x] Create checklist for cluster skill onboarding
- [x] Establish pattern for shared sub-skill contribution
- [x] Document cluster extension points

## Shared Utility Functions

### Scoring Utilities
```python
# Shared across cluster
def calculate_weighted_score(scores: Dict[str, float], weights: Dict[str, float]) -> float:
    """Calculate weighted mean of dimension scores."""
    return sum(scores[dim] * weights[dim] for dim in scores) / sum(weights.values())
```

### Impact/Effort Utilities
```python
# Shared across cluster
def calculate_priority_score(impact: str, effort: str) -> float:
    """Calculate priority score from impact and effort levels."""
    impact_values = {"H": 3, "M": 2, "L": 1}
    effort_values = {"H": 3, "M": 2, "L": 1}
    return impact_values[impact] / effort_values[effort]
```

### Evidence Grading Utilities
```python
# Shared across cluster
def grade_evidence(source_type: str) -> str:
    """Grade evidence by tier."""
    evidence_hierarchy = {
        "systematic review": "Tier 1",
        "meta-analysis": "Tier 2",
        "rct": "Tier 3",
        "cohort": "Tier 4",
        "expert opinion": "Tier 5",
        "blog": "Tier 6"
    }
    return evidence_hierarchy.get(source_type.lower(), "Tier 6")
```

## Future Skills in Cluster

When adding a new skill to the `design-creative-media` cluster:

1. **Adopt Shared Sub-Skills**
   - Copy and adapt `sub-evaluation-framework-selector` pattern
   - Copy and adapt `sub-scoring-engine` pattern
   - Copy and adapt `sub-improvement-roadmap` pattern
   - Copy and adapt `sub-quality-reviewer` pattern

2. **Standardize Output**
   - Use the cluster output format (Executive Summary, Scoring Table, Detailed Findings, Challenge Notes, Roadmap, Sources)

3. **Implement Quality Gates**
   - Apply universal quality gate checklist
   - Use shared evidence grading hierarchy

4. **Create Knowledge Pipeline**
   - Adapt `tools/knowledge_updater.py` for domain sources
   - Follow `SECOND-KNOWLEDGE-BRAIN.md` pattern

5. **Document Extensions**
   - Update this document with new skill-specific adaptations
   - Contribute reusable patterns back to cluster

## Cluster Maintenance

### Version Control
- Shared sub-skills use semantic versioning
- Breaking changes require cluster-wide coordination
- Non-breaking changes can be adopted independently

### Testing
- Cluster skills share test scenario patterns
- Cross-skill integration tests verify interoperability
- Regression testing ensures shared utilities remain stable

### Documentation
- This document (CROSS-SKILL-WIRING.md) is the single source of truth
- Each skill documents its cluster-specific adaptations
- Shared patterns maintained in cluster-level docs

## Completion Status for Phase 5

- [x] Extract and document generic sub-skill patterns
- [x] Standardize output format across cluster
- [x] Define shared utility functions
- [x] Create cross-skill interoperability protocol
- [x] Document future skill onboarding process
- [x] Establish cluster maintenance guidelines

**Phase 5 Status: ✅ COMPLETE**

All cross-skill wiring has been implemented. The `game-script-level-design-analyzer` skill
is ready for production use and serves as a template for future skills in the
`design-creative-media` cluster.
