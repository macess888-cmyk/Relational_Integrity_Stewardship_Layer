# Relational Integrity & Stewardship Layer

## RISL v0.1.0 Primitive Inspection Outcome

Document ID: RISL-V0.1.0-PIO-001
Version: 0.1.0
Status: SEMANTIC_CANDIDATE

---

# Purpose

This document defines the bounded semantic candidate for representing:

one inspection
of
one frozen RISL primitive
within
one explicitly bounded relation.

The architecture preserves:

Evidence State
≠
Criterion Outcome
≠
Primitive Finding

and:

Primitive Finding
≠
Whole-Relation Judgment.

No code is authorized.

---

# Frozen Upstream Primitive Boundary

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

One primitive inspection concerns:

exactly one primitive.

Required:

One Inspection
=
One Primitive

No primitive inspection may silently aggregate:

multiple primitives.

---

# Layer 1 — Evidence State

Evidence State represents:

the condition of the admitted evidence supporting the bounded primitive inspection.

Candidate vocabulary:

- SUFFICIENT
- PARTIAL
- UNAVAILABLE
- CONFLICTING

Evidence State does not establish:

- criterion satisfaction;
- preservation;
- compromise;
- non-applicability;
- whole-relation condition.

Required:

Evidence State
≠
Criterion Outcome

Evidence State
≠
Primitive Finding

---

# Evidence State — SUFFICIENT

SUFFICIENT means:

the admitted evidence satisfies the evidentiary requirement defined for the bounded inspection.

It does not mean:

- criterion satisfied;
- primitive preserved;
- whole relation sound;
- certainty about all possible facts.

Required:

Evidence Sufficient
≠
Primitive Preserved Automatically.

---

# Evidence State — PARTIAL

PARTIAL means:

some materially relevant admitted evidence is available, but the evidentiary set is incomplete relative to the bounded inspection requirement.

PARTIAL may coexist with:

- SATISFIED;
- NOT_SATISFIED;
- UNABLE_TO_DETERMINE;

where the explicit criterion permits such determination.

Required:

Evidence Partial
≠
Primitive Partially Preserved.

Required:

Evidence Partial
≠
Unable To Determine Automatically.

---

# Evidence State — UNAVAILABLE

UNAVAILABLE means:

the evidence required by the bounded inspection is not available within the admitted inspection boundary.

UNAVAILABLE does not automatically establish:

UNABLE_TO_DETERMINE.

Reason:

criterion evaluation remains external.

A criterion may explicitly define behavior under unavailable evidence.

Required:

Evidence Unavailable
≠
Primitive Compromised.

Required:

Evidence Unavailable
≠
Unable To Determine Automatically.

---

# Evidence State — CONFLICTING

CONFLICTING means:

the admitted evidence contains materially relevant conflict within the bounded evidentiary set.

CONFLICTING does not automatically establish:

- criterion uncertainty;
- primitive compromise;
- source precedence;
- conflict resolution.

Required:

Evidence Conflicting
≠
Primitive Compromised Automatically.

Required:

Evidence Conflicting
≠
Unable To Determine Automatically.

Conflict resolution remains:

UNOPENED.

---

# Evidence Uncertainty Boundary

UNABLE_TO_DETERMINE is not an Evidence State.

Reason:

UNABLE_TO_DETERMINE concerns the ability to reach a bounded criterion or primitive conclusion.

Evidence State concerns:

what evidentiary condition is present.

Required:

Evidence Condition
≠
Inspection Determinacy.

---

# Layer 2 — Primitive Criterion Outcome

Primitive Criterion Outcome represents:

the explicit result of applying one bounded primitive criterion.

Candidate vocabulary:

- SATISFIED
- NOT_SATISFIED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

Criterion evaluation remains:

EXTERNAL.

RISL v0.1.0 does not yet define universal executable criteria for all ten primitives.

---

# Criterion Outcome — SATISFIED

SATISFIED means:

the explicitly identified primitive criterion is satisfied within the admitted relation and scope.

It may support:

Primitive Finding.PRESERVED.

Required:

Satisfied
≠
Global Preservation.

---

# Criterion Outcome — NOT_SATISFIED

NOT_SATISFIED means:

the explicitly identified primitive criterion is not satisfied within the admitted relation and scope.

It may support:

Primitive Finding.COMPROMISED.

Required:

Not Satisfied
≠
Moral Failure.

Required:

Not Satisfied
≠
Whole Relation Invalid.

---

# Criterion Outcome — UNABLE_TO_DETERMINE

UNABLE_TO_DETERMINE means:

the criterion is applicable or potentially applicable, but the bounded inspection does not justify a determinate satisfied / not-satisfied result.

Required:

Unknown
≠
Satisfied.

Required:

Unknown
≠
Not Satisfied.

Uncertainty is:

NON-COMPENSATORY.

---

# Criterion Outcome — NOT_APPLICABLE

NOT_APPLICABLE means:

the identified criterion does not meaningfully apply to the bounded primitive inspection.

Required:

Not Applicable
≠
Unable To Determine.

Required:

Not Applicable
≠
Satisfied.

Required:

Not Applicable
≠
Not Satisfied.

---

# Criterion Identity

Every bounded primitive inspection requires:

criterion_id.

criterion_id identifies:

which explicit criterion produced the criterion outcome.

criterion_id must not itself establish:

- criterion validity;
- criterion authority;
- universal applicability;
- moral legitimacy.

Required:

Criterion Identity
≠
Criterion Authority.

---

# Criterion Evaluation Boundary

Criterion evaluation remains:

EXTERNAL.

The RISL primitive inspection outcome layer consumes:

an explicit criterion outcome.

It does not:

- discover criteria;
- create criteria;
- evaluate universal ethics;
- infer criterion satisfaction from evidence state alone.

Required:

Evidence State
≠
Criterion Evaluation.

---

# Layer 3 — Primitive Inspection Finding

Primitive Inspection Finding represents:

the bounded relational finding justified by the criterion outcome.

Candidate vocabulary:

- PRESERVED
- COMPROMISED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

The finding concerns:

one primitive
within
one bounded relation
under
one explicit criterion.

---

# Finding — PRESERVED

PRESERVED means:

the explicit primitive preservation criterion is satisfied within the admitted relation and scope.

PRESERVED does not mean:

- perfect;
- permanent;
- globally preserved;
- future-proof;
- whole relation sound;
- morally good;
- safe in every dimension.

Required:

Primitive Preserved
≠
Whole Relation Preserved.

---

# Finding — COMPROMISED

COMPROMISED means:

the explicit primitive preservation criterion is not satisfied within the admitted relation and scope.

COMPROMISED does not establish:

- blame;
- malicious intent;
- illegality;
- irreparability;
- whole-relation invalidity;
- intervention authority;
- remediation requirement.

Required:

Primitive Compromised
≠
Person Bad.

Required:

Primitive Compromised
≠
Whole Relation Invalid.

---

# Finding — UNABLE_TO_DETERMINE

UNABLE_TO_DETERMINE means:

the bounded inspection does not justify either:

PRESERVED

or:

COMPROMISED.

Required:

Unknown
≠
Positive.

Required:

Unknown
≠
Negative.

This finding remains:

NON-COMPENSATORY.

---

# Finding — NOT_APPLICABLE

NOT_APPLICABLE means:

the identified primitive criterion does not apply to the bounded inspection.

It does not establish:

- relation safety;
- preservation;
- compromise;
- absence of externality.

Required:

Not Applicable
≠
Preserved.

Required:

Not Applicable
≠
Safe.

---

# Frozen Candidate Mapping

The candidate deterministic mapping from:

Primitive Criterion Outcome

to:

Primitive Inspection Finding

is:

SATISFIED
→
PRESERVED

NOT_SATISFIED
→
COMPROMISED

UNABLE_TO_DETERMINE
→
UNABLE_TO_DETERMINE

NOT_APPLICABLE
→
NOT_APPLICABLE

Evidence State does not directly alter this mapping.

---

# Direct Evidence-to-Finding Mapping

The following mappings are prohibited:

SUFFICIENT
→
PRESERVED

PARTIAL
→
COMPROMISED

UNAVAILABLE
→
UNABLE_TO_DETERMINE

CONFLICTING
→
COMPROMISED

Required:

Evidence State
≠
Primitive Finding.

---

# DEGRADED Boundary

DEGRADED is not part of the static Primitive Inspection Finding vocabulary.

Reason:

DEGRADED implies comparison against:

- prior state;
- baseline;
- reference state;
- temporal direction.

These belong to:

future Relation Drift / Temporal Inspection semantics.

Required:

Static Condition
≠
Temporal Change.

Required:

Compromised
≠
Degraded.

---

# Relation Identity

Every primitive inspection requires:

relation_id.

relation_id identifies:

the bounded relation under inspection.

The exact:

RelationBoundary

model remains:

UNOPENED.

Primitive Inspection Outcome semantics must not duplicate future RelationBoundary scope fields.

Required:

Relation Identity
≠
Complete Relation Boundary Representation.

---

# Inspection Identity

Every primitive inspection result requires:

inspection_id.

inspection_id identifies:

the bounded inspection record.

It remains distinct from:

- relation_id;
- primitive identity;
- criterion_id.

Required:

Inspection Identity
≠
Relation Identity.

---

# Primitive Identity

Every primitive inspection requires:

one primitive identity.

The primitive identity must refer to exactly one frozen RISL primitive.

No general free-form primitive name is authorized once executable semantics are introduced.

Candidate future representation:

RISLPrimitive

with exactly ten members.

This representation is:

CANDIDATE / NOT YET IMPLEMENTED.

---

# Candidate Primitive Inspection Result Shape

Strongest semantic candidate:

PrimitiveInspectionResult

with:

1. inspection_id
2. relation_id
3. primitive
4. criterion_id
5. evidence_state
6. criterion_outcome
7. finding

All seven fields are required.

Exact executable model name remains subject to freeze review.

---

# Field Boundary — inspection_id

inspection_id represents:

identity of the bounded inspection.

It does not establish:

- uniqueness beyond external repository policy;
- authority;
- precedence;
- correctness.

External uniqueness policy:

EXTERNAL.

---

# Field Boundary — relation_id

relation_id represents:

the relation to which the inspection belongs.

It does not itself encode:

- participants;
- time;
- externalities;
- interaction scope;
- relation topology.

Those belong to:

future RelationBoundary semantics.

---

# Field Boundary — primitive

primitive identifies:

exactly one frozen RISL primitive.

Required:

one result
=
one primitive.

No multi-primitive result.

---

# Field Boundary — criterion_id

criterion_id identifies:

the explicit criterion admitted for the bounded inspection.

It does not contain:

criterion logic.

It does not establish:

criterion authority.

---

# Field Boundary — evidence_state

evidence_state records:

the admitted evidentiary condition.

It must not be interpreted as:

the primitive finding.

---

# Field Boundary — criterion_outcome

criterion_outcome records:

the externally supplied bounded criterion result.

It must remain distinct from:

evidence_state.

---

# Field Boundary — finding

finding records:

the deterministic primitive finding corresponding to criterion_outcome.

Required:

finding
must align with
criterion_outcome.

Structural mismatch should not be silently accepted.

Exact validation behavior remains:

CANDIDATE.

---

# Consistency Boundary

Candidate valid pairs:

SATISFIED
↔
PRESERVED

NOT_SATISFIED
↔
COMPROMISED

UNABLE_TO_DETERMINE
↔
UNABLE_TO_DETERMINE

NOT_APPLICABLE
↔
NOT_APPLICABLE

A mismatched pair such as:

SATISFIED + COMPROMISED

should be:

INVALID INPUT

rather than:

UNABLE_TO_DETERMINE.

Required:

Structural Inconsistency
≠
Epistemic Uncertainty.

---

# Evidence / Criterion Independence

Any Evidence State may theoretically coexist with any Criterion Outcome where the external criterion permits it.

RISL v0.1.0 therefore does not encode a universal evidence-state precedence matrix.

Examples that may be valid:

PARTIAL + SATISFIED

CONFLICTING + NOT_SATISFIED

SUFFICIENT + UNABLE_TO_DETERMINE

UNAVAILABLE + NOT_APPLICABLE

Exact criterion-specific admissibility remains:

EXTERNAL.

---

# Temporal Boundary

PrimitiveInspectionResult contains no:

- timestamp;
- prior result;
- trajectory;
- drift direction.

Time remains:

EXTERNAL / FUTURE RELATION BOUNDARY OR DRIFT SEMANTICS.

Required:

Primitive Inspection
≠
Temporal Comparison.

---

# Whole-Relation Boundary

PrimitiveInspectionResult does not contain:

- aggregate score;
- relation-level PASS;
- relation-level FAIL;
- moral judgment;
- universal integrity state.

Required:

Primitive Finding
≠
Whole-Relation Judgment.

Whole-relation aggregation remains:

UNOPENED.

---

# Non-Compensation Boundary

No primitive result compensates for another primitive result.

Example:

Agency.PRESERVED

does not erase:

Externality.COMPROMISED.

Likewise:

nine PRESERVED findings

do not automatically override:

one COMPROMISED finding.

Required:

Dimensional Independence
≠
Compensatory Aggregation.

---

# Relation Continuity Boundary

The primitive outcome layer does not yet determine:

- relation viability;
- minimum viable relation;
- relational continuity;
- healthy separation;
- rupture;
- restoration.

Those remain future semantic layers.

Required:

Primitive Finding
≠
Relation Continuity State.

---

# Authority Boundary

Primitive findings create:

no authority.

They do not establish:

- legal authority;
- moral authority;
- intervention authority;
- precedence;
- ownership;
- permission.

Authority:

NONE.

---

# Intervention Boundary

Primitive findings do not authorize:

- intervention;
- coercion;
- punishment;
- forced repair;
- forced separation;
- forced cooperation.

Intervention:

NONE.

---

# Remediation Boundary

Primitive findings do not automatically require:

- repair;
- restoration;
- investigation;
- escalation;
- compensation.

Remediation:

NONE.

---

# Scoring Boundary

Aggregate scoring remains:

NOT AUTHORIZED.

No numerical or weighted integrity score is introduced.

---

# Person-Judgment Boundary

Primitive findings concern:

bounded relational conditions.

They do not establish:

person identity or worth.

Required:

Truthfulness Compromised
≠
Person Is Dishonest as Total Identity.

Required:

Agency Compromised
≠
Person Is Weak.

Person ranking:

PROHIBITED.

---

# Candidate Semantic Architecture

Relation
  ↓
one Primitive
  ↓
Evidence State
  ↓
external Criterion Evaluation
  ↓
Primitive Criterion Outcome
  ↓
deterministic bounded mapping
  ↓
Primitive Inspection Finding

The result remains:

dimensional;
bounded;
inspectable;
non-authoritative;
non-intervening.

---

# Semantic Candidate Disposition

Evidence State:

**REQUIRED**

Evidence State members:

**SUFFICIENT / PARTIAL / UNAVAILABLE / CONFLICTING**

UNABLE_TO_DETERMINE as Evidence State:

**EXCLUDED**

Primitive Criterion Outcome:

**REQUIRED**

Criterion Outcome members:

**SATISFIED / NOT_SATISFIED / UNABLE_TO_DETERMINE / NOT_APPLICABLE**

Primitive Inspection Finding:

**REQUIRED**

Finding members:

**PRESERVED / COMPROMISED / UNABLE_TO_DETERMINE / NOT_APPLICABLE**

DEGRADED:

**RESERVED FOR FUTURE DRIFT SEMANTICS**

criterion_id:

**REQUIRED**

relation_id:

**REQUIRED**

inspection_id:

**REQUIRED**

one primitive per inspection:

**REQUIRED**

criterion evaluation:

**EXTERNAL**

direct evidence-to-finding mapping:

**PROHIBITED**

criterion-to-finding mapping:

**DETERMINISTIC CANDIDATE**

mismatched criterion/finding pair:

**INVALID INPUT CANDIDATE**

RelationBoundary:

**NEXT STRUCTURAL DEPENDENCY / UNOPENED**

whole-relation aggregation:

**UNOPENED**

relation continuity state:

**UNOPENED**

scoring:

**NOT AUTHORIZED**

person ranking:

**PROHIBITED**

authority:

**NONE**

intervention:

**NONE**

remediation:

**NONE**

code:

**NOT AUTHORIZED**

Current status:

**READY_FOR_PRIMITIVE_OUTCOME_SEMANTIC_PRESSURE_TEST / FREEZE REVIEW**
