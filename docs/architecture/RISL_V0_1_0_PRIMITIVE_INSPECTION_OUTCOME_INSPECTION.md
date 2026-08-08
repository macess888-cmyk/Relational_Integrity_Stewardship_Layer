# Relational Integrity & Stewardship Layer

## RISL v0.1.0 Primitive Inspection Outcome — Inspection

Document ID: RISL-V0.1.0-PIO-INS-001
Version: 0.1.0
Status: INSPECTION

---

# Purpose

This document inspects the semantic requirements for representing the condition of exactly one frozen RISL primitive.

The goal is to determine:

what exact outcome structure can represent one bounded primitive inspection without collapsing:

- relational condition;
- evidence sufficiency;
- uncertainty;
- scope;
- material degradation;
- absence;
- non-applicability;
- whole-relation judgment.

No code is authorized.

---

# Frozen Upstream Boundary

RISL v0.1.0 contains exactly ten frozen primitives:

1. Agency
2. Intent
3. Reciprocity
4. Non-Domination
5. Truthfulness
6. Fairness
7. Stewardship
8. Externality
9. Repairability
10. Future Freedom

Required:

Primitive
≠
Outcome

Primitive
≠
Inspection

Primitive
≠
Whole-Relation Judgment

---

# Core Question

What exact states are required to represent the condition of one RISL primitive while preserving:

- uncertainty;
- dimensional independence;
- non-compensation;
- bounded scope;
- observer-only posture?

---

# Existing Candidate Vocabulary

Previous candidate states included:

- PRESERVED
- PARTIALLY_PRESERVED
- MATERIALLY_COMPROMISED
- UNABLE_TO_DETERMINE

These were intentionally left:

UNFROZEN.

Reason:

PARTIALLY_PRESERVED may collapse distinct conditions.

Examples include:

- mixed evidence;
- partial degradation;
- limited scope;
- incomplete observation;
- genuine bounded preservation;
- unresolved contradiction.

Required:

partial evidence
≠
partial preservation automatically.

---

# First Major Boundary

Relational condition and evidence condition must remain distinct.

Candidate relational condition concepts:

- PRESERVED
- DEGRADED
- COMPROMISED

Candidate evidentiary concepts:

- SUFFICIENT
- PARTIAL
- UNAVAILABLE
- CONFLICTING
- UNABLE_TO_DETERMINE

These must not be collapsed automatically.

Required:

Evidence Partial
≠
Relation Partially Preserved

Evidence Sufficient
≠
Relation Preserved

Evidence Unavailable
≠
Relation Compromised

---

# Preservation Boundary

PRESERVED should mean:

the bounded inspection criterion for the primitive is satisfied sufficiently to support preservation within the admitted scope.

It must not mean:

- perfect;
- permanent;
- globally preserved;
- morally good;
- risk-free;
- future-proof.

Required:

Preserved
≠
Perfect

Preserved
≠
Permanent

Preserved
≠
Whole Relation Sound

---

# Degradation Boundary

DEGRADED is a candidate state for:

a material reduction in preservation without reaching the threshold for a stronger compromise finding.

Questions remain:

- must degradation be directional?
- can degradation be static?
- does degradation require a prior baseline?
- can degradation be inferred from current structure alone?

Disposition:

DEGRADATION SEMANTICS UNRESOLVED.

---

# Compromise Boundary

COMPROMISED is a candidate state for:

a materially relevant failure of the bounded primitive criterion.

It must not establish:

- moral blame;
- illegality;
- malicious intent;
- automatic remediation;
- whole-relation invalidity.

Required:

Primitive Compromised
≠
Person Bad

Primitive Compromised
≠
Relation Entirely Invalid

Primitive Compromised
≠
Intervention Authorized

---

# Uncertainty Boundary

UNABLE_TO_DETERMINE must remain available where evidence does not justify a determinate primitive finding.

Required:

Unknown
≠
Preserved

Unknown
≠
Compromised

Unknown
≠
Not Applicable

Uncertainty remains:

NON-COMPENSATORY.

---

# Non-Applicability Boundary

Some primitive questions may not meaningfully apply to every bounded relation.

Therefore inspect whether:

NOT_APPLICABLE

is required as a distinct state.

Required:

Not Applicable
≠
Unable To Determine

Required:

Not Applicable
≠
Preserved

Example:

an Agency inspection may not be applicable to an ecological object represented only as an affected system, while stewardship or externality may remain applicable.

Disposition:

NOT_APPLICABLE CANDIDATE.

---

# Scope Boundary

Every primitive outcome must be bounded to:

- one relation;
- one primitive;
- one criterion;
- one admitted scope.

A finding must not silently generalize beyond that boundary.

Required:

Local Preservation
≠
Global Preservation

Local Compromise
≠
Universal Compromise

---

# Temporal Boundary

Primitive condition may change over time.

Therefore:

current state
≠
historical state

and:

current preservation
≠
future preservation.

The first outcome model should not silently become a drift model.

Required:

Outcome
≠
Drift

Outcome
≠
Trajectory

---

# Whole-Relation Boundary

A finding for one primitive must remain dimensional.

Examples:

Agency: PRESERVED

does not establish:

Truthfulness: PRESERVED

or:

Whole Relation: PRESERVED.

Likewise:

Externality: COMPROMISED

does not automatically establish:

Whole Relation: INVALID.

Required:

Primitive Finding
≠
Aggregate Integrity Judgment.

---

# Non-Compensation Boundary

A positive finding in one primitive must not erase a negative finding in another.

Likewise:

multiple positive primitives

must not automatically override:

one materially compromised primitive.

Required:

Dimensional Strength
≠
Compensation for Dimensional Failure.

Aggregate scoring remains:

NOT AUTHORIZED.

---

# Candidate Outcome Structures

Current candidates include:

## Candidate A — Single State

- PRESERVED
- DEGRADED
- COMPROMISED
- NOT_APPLICABLE
- UNABLE_TO_DETERMINE

Risk:

may still mix evidence sufficiency with relational condition.

## Candidate B — Separate Condition and Evidence State

PrimitiveCondition:

- PRESERVED
- DEGRADED
- COMPROMISED
- NOT_APPLICABLE
- UNABLE_TO_DETERMINE

EvidenceState:

- SUFFICIENT
- PARTIAL
- UNAVAILABLE
- CONFLICTING

Risk:

UNABLE_TO_DETERMINE may need to remain classification-level rather than condition-level.

## Candidate C — Criterion Predicate + Evidence State + Outcome

CriterionOutcome:

- SATISFIED
- NOT_SATISFIED
- UNABLE_TO_DETERMINE

EvidenceState:

independent

PrimitiveOutcome:

derived but inspectable

Risk:

may be too complex for v0.1.0.

No candidate is selected.

---

# Key Design Question

Does RISL need:

one primitive outcome vocabulary

or:

a layered representation separating:

1. evidence sufficiency;
2. criterion satisfaction;
3. relational condition?

This must be resolved before code.

---

# Pressure-Test Questions

1. Is PRESERVED sufficiently precise?
2. Is DEGRADED structurally necessary?
3. Does DEGRADED require a prior baseline?
4. Is COMPROMISED distinct enough from NOT_SATISFIED?
5. Is NOT_APPLICABLE necessary?
6. Should UNABLE_TO_DETERMINE be a primitive state or evaluator result?
7. Must evidence sufficiency be represented independently?
8. Can conflicting evidence exist with a determinate primitive outcome?
9. Can sufficient evidence still yield UNABLE_TO_DETERMINE?
10. Can partial evidence ever justify a determinate finding?
11. Should one primitive inspection produce one condition only?
12. Does primitive inspection require criterion identity?
13. Does criterion evaluation remain external?
14. Does outcome require its own identity?
15. Should time remain external in v0.1.0?
16. Can whole-relation aggregation remain unopened?
17. Can scoring remain prohibited?
18. Can authority remain NONE?
19. Can intervention remain NONE?
20. Can remediation remain NONE?

---

# Current Inspection Disposition

Primitive outcome semantics:

UNRESOLVED

Evidence state separation:

STRONG CANDIDATE

Criterion outcome separation:

CANDIDATE

PRESERVED:

CANDIDATE

DEGRADED:

CANDIDATE / REQUIRES PRESSURE TEST

COMPROMISED:

CANDIDATE

NOT_APPLICABLE:

CANDIDATE

UNABLE_TO_DETERMINE:

REQUIRED SOMEWHERE IN THE MODEL

Whole-relation aggregation:

UNOPENED

Scoring:

NOT AUTHORIZED

Authority:

NONE

Intervention:

NONE

Remediation:

NONE

Code:

NOT AUTHORIZED

Current status:

READY_FOR_PRIMITIVE_OUTCOME_PRESSURE_TEST
