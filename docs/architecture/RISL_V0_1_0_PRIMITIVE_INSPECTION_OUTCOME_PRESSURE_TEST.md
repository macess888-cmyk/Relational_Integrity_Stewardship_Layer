# Relational Integrity & Stewardship Layer

## RISL v0.1.0 Primitive Inspection Outcome — Pressure Test

Document ID: RISL-V0.1.0-PIO-PT-001
Version: 0.1.0
Status: PRESSURE_TEST

---

# Purpose

This document pressure-tests the candidate semantic structures for representing:

one bounded inspection of one frozen RISL primitive.

The pressure test must preserve:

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

# Pressure 1 — Can One Outcome Enum Carry Everything?

Candidate single-state vocabulary:

- PRESERVED
- DEGRADED
- COMPROMISED
- NOT_APPLICABLE
- UNABLE_TO_DETERMINE

This is insufficient.

Reason:

one state would be forced to represent multiple independent questions:

1. what evidence is available?
2. did the explicit criterion hold?
3. what bounded relational finding follows?

Examples:

partial evidence
does not establish
partial preservation.

conflicting evidence
does not automatically establish
relational compromise.

sufficient evidence
does not automatically establish
preservation.

Disposition:

**SINGLE_OUTCOME_MODEL_REJECTED**

---

# Pressure 2 — Evidence State Must Be Independent

Evidence quality and availability are upstream inspection conditions.

Candidate evidence states:

- SUFFICIENT
- PARTIAL
- UNAVAILABLE
- CONFLICTING

These describe:

the admitted evidence state.

They do not describe:

the primitive relational condition.

Required:

Evidence State
≠
Primitive Finding.

Disposition:

**EVIDENCE_STATE_SEPARATION_REQUIRED**

---

# Pressure 3 — Does Evidence Need UNABLE_TO_DETERMINE?

Probably not.

UNABLE_TO_DETERMINE describes:

failure to reach a determinate inspection conclusion.

That is different from:

what evidence is available.

Evidence may be:

SUFFICIENT

while the explicit criterion remains:

UNABLE_TO_DETERMINE.

Likewise evidence may be:

PARTIAL

yet still support a determinate criterion result where the criterion permits it.

Disposition:

**UNABLE_TO_DETERMINE_NOT_AN_EVIDENCE_STATE**

---

# Pressure 4 — Can Evidence Be CONFLICTING Yet Finding Determinate?

Yes.

Conflicting evidence does not always make classification impossible.

An explicit criterion may define:

what conflict is material;
what evidence controls within the admitted scope;
whether the conflict prevents a conclusion.

Required:

Evidence Conflicting
≠
Unable To Determine Automatically.

Disposition:

**CONFLICTING_EVIDENCE_NON-DETERMINATIVE**

---

# Pressure 5 — Can PARTIAL Evidence Support a Determinate Finding?

Yes, potentially.

The decisive question is not:

is every possible piece of evidence available?

The question is:

does the admitted evidence satisfy the explicit criterion sufficiently for the bounded inspection?

Therefore:

PARTIAL evidence
may coexist with
SATISFIED

or:

NOT_SATISFIED

where the criterion explicitly permits determination.

Required:

Partial Evidence
≠
Unable To Determine Automatically.

Disposition:

**PARTIAL_EVIDENCE_MAY_SUPPORT_DETERMINATE_CRITERION**

---

# Pressure 6 — Can SUFFICIENT Evidence Still Yield UNABLE_TO_DETERMINE?

Yes.

Evidence sufficiency means:

the admitted evidentiary requirement was met.

It does not guarantee:

the criterion itself produces a determinate answer.

Example:

the evidence may sufficiently establish that relevant facts remain genuinely indeterminate.

Required:

Evidence Sufficient
≠
Criterion Determinate Automatically.

Disposition:

**SUFFICIENT_EVIDENCE_CAN_COEXIST_WITH_CRITERION_UNCERTAINTY**

---

# Pressure 7 — Criterion Outcome Required

The primitive inspection requires an explicit criterion outcome.

Candidate states:

- SATISFIED
- NOT_SATISFIED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

This layer answers:

whether the explicit primitive inspection criterion applies and is satisfied.

Required:

Criterion Outcome
≠
Primitive Finding.

Disposition:

**CRITERION_OUTCOME_LAYER_REQUIRED**

---

# Pressure 8 — NOT_APPLICABLE Location

NOT_APPLICABLE belongs most naturally at the criterion layer.

Reason:

non-applicability means:

the explicit criterion does not meaningfully apply to the bounded relation / primitive inspection.

It is not:

lack of evidence.

It is not:

preservation.

It is not:

compromise.

The downstream primitive finding should preserve this state explicitly.

Disposition:

**NOT_APPLICABLE_CRITERION_STATE_REQUIRED**

---

# Pressure 9 — NOT_APPLICABLE vs UNABLE_TO_DETERMINE

These must remain distinct.

NOT_APPLICABLE:

criterion does not apply.

UNABLE_TO_DETERMINE:

criterion applies or may apply, but the inspection cannot reach a determinate conclusion.

Required:

Not Applicable
≠
Unable To Determine.

Disposition:

**NON_APPLICABILITY_DISTINCT_FROM_UNCERTAINTY**

---

# Pressure 10 — Primitive Finding Vocabulary

The bounded primitive finding should answer only:

what relational condition is justified by the criterion outcome?

Strongest candidate states:

- PRESERVED
- COMPROMISED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

These are sufficient for static v0.1.0 primitive inspection.

Disposition:

**FOUR_STATE_PRIMITIVE_FINDING_CANDIDATE**

---

# Pressure 11 — Is DEGRADED Required?

No, not in the static primitive finding model.

DEGRADED implies:

change relative to another state, baseline, or reference.

That introduces:

- temporal comparison;
- direction;
- prior state;
- trajectory.

Those belong to a future:

Relation Drift / Temporal Inspection layer.

Required:

Degraded
≠
Compromised.

Required:

Static Condition
≠
Temporal Change.

Disposition:

**DEGRADED_EXCLUDED_FROM_STATIC_V0_1_0_FINDING**

Future location:

**DRIFT SEMANTICS**

---

# Pressure 12 — PRESERVED

PRESERVED is supported if tightly bounded.

It means:

the explicit criterion is satisfied for the primitive within the admitted relation and scope.

It does not mean:

- perfect;
- permanent;
- globally preserved;
- risk-free;
- whole relation sound;
- morally good.

Disposition:

**PRESERVED_SUPPORTED**

---

# Pressure 13 — COMPROMISED

COMPROMISED is supported as the static negative condition.

It means:

the explicit primitive criterion is not satisfied within the admitted scope.

It does not mean:

- moral blame;
- malicious intent;
- illegality;
- irreparable harm;
- relation invalidity;
- intervention authority.

Disposition:

**COMPROMISED_SUPPORTED**

---

# Pressure 14 — Criterion NOT_SATISFIED to COMPROMISED

Candidate mapping:

criterion NOT_SATISFIED
→
primitive COMPROMISED.

Is this safe?

Yes, if:

the criterion is explicitly the bounded preservation criterion for the primitive.

Required:

criterion identity and scope must be explicit.

Without this boundary:

NOT_SATISFIED
could be semantically meaningless.

Disposition:

**NOT_SATISFIED_TO_COMPROMISED_SUPPORTED_WITH_EXPLICIT_CRITERION**

---

# Pressure 15 — Criterion SATISFIED to PRESERVED

Candidate mapping:

criterion SATISFIED
→
primitive PRESERVED.

This is safe only within:

- one primitive;
- one relation;
- one criterion;
- one admitted scope.

Required:

Satisfied
≠
Global Preservation.

Disposition:

**SATISFIED_TO_PRESERVED_SUPPORTED_WITH_BOUNDED_SCOPE**

---

# Pressure 16 — Criterion UNABLE_TO_DETERMINE

Candidate mapping:

criterion UNABLE_TO_DETERMINE
→
primitive UNABLE_TO_DETERMINE.

No positive or negative relational condition may be forced.

Required:

Unknown
≠
Preserved.

Required:

Unknown
≠
Compromised.

Disposition:

**UNCERTAINTY_PROPAGATION_REQUIRED**

---

# Pressure 17 — Criterion NOT_APPLICABLE

Candidate mapping:

criterion NOT_APPLICABLE
→
primitive NOT_APPLICABLE.

Required:

Not Applicable
≠
Preserved.

Required:

Not Applicable
≠
Compromised.

Disposition:

**NON_APPLICABILITY_PROPAGATION_REQUIRED**

---

# Pressure 18 — Evidence State Does Not Directly Map to Finding

No direct mapping is authorized:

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

Evidence state participates in criterion evaluation but does not independently determine the primitive finding.

Disposition:

**EVIDENCE_TO_FINDING_AUTOMATIC_MAPPING_PROHIBITED**

---

# Pressure 19 — Criterion Evaluation Location

Should RISL v0.1.0 internally determine criterion outcome?

Not yet.

Primitive criteria have not been defined for all ten primitives.

Therefore:

criterion evaluation should remain:

EXTERNAL

for this slice.

A future evaluator may consume:

- evidence state;
- explicit criterion;
- admitted evidence;

but that is not authorized here.

Disposition:

**CRITERION_EVALUATION_EXTERNAL**

---

# Pressure 20 — Criterion Identity

Every primitive inspection must identify:

which explicit criterion generated the criterion outcome.

Required:

criterion_id.

Without criterion identity:

SATISFIED

has no bounded semantic meaning.

Disposition:

**CRITERION_ID_REQUIRED**

---

# Pressure 21 — Primitive Identity

Every primitive inspection must identify:

exactly one frozen RISL primitive.

No inspection may silently cover:

multiple primitives.

Required:

one inspection
=
one primitive.

Disposition:

**ONE_PRIMITIVE_PER_INSPECTION**

---

# Pressure 22 — Relation Boundary

Every primitive inspection must reference:

one explicitly bounded relation.

A primitive finding without relation identity is not sufficiently bounded.

Disposition:

**RELATION_ID_REQUIRED**

Exact RelationBoundary model:

**UNOPENED**

---

# Pressure 23 — Scope

Should scope be represented directly in the primitive inspection?

Yes, but exact structure remains unresolved.

A bare relation ID may not fully express:

- time boundary;
- participant boundary;
- interaction boundary;
- admitted externality boundary.

However, the future RelationBoundary model should own this structure.

Therefore v0.1.0 primitive outcome semantics should reference:

relation identity

without inventing a duplicate scope model.

Disposition:

**SCOPE_OWNERSHIP_DEFERRED_TO_RELATION_BOUNDARY**

---

# Pressure 24 — Inspection Identity

A primitive inspection result should have its own identity.

Required:

inspection_id.

Inspection identity must remain distinct from:

- relation identity;
- primitive identity;
- criterion identity.

Disposition:

**INSPECTION_ID_REQUIRED**

---

# Pressure 25 — Time

Should primitive inspection include timestamp or temporal state now?

No.

Time semantics belong to:

future drift / temporal relation inspection.

The primitive inspection may later reference a bounded relation that itself includes temporal scope.

Required:

Primitive Finding
≠
Drift.

Disposition:

**TIME_FIELD_NOT_YET_JUSTIFIED**

---

# Pressure 26 — Whole-Relation Aggregation

No aggregate relation outcome is authorized.

Ten primitive findings may coexist without being collapsed into:

one integrity score;
one moral judgment;
one PASS / FAIL.

Disposition:

**WHOLE_RELATION_AGGREGATION_UNOPENED**

---

# Pressure 27 — Cross-Primitive Compensation

Positive findings must not erase:

negative;
unknown;
not-applicable

findings in other dimensions.

Required:

Primitive Independence
≠
Compensatory Aggregation.

Disposition:

**NON_COMPENSATION_PRESERVED**

---

# Pressure 28 — Person Judgment

Primitive findings describe:

bounded relational conditions.

They do not classify persons.

Required:

Agency Compromised
≠
Bad Person.

Truthfulness Compromised
≠
Dishonest Person as Total Identity.

Intent Finding
≠
Actor Worth.

Disposition:

**PERSON_JUDGMENT_PROHIBITED**

---

# Pressure 29 — Authority

No finding creates:

- permission;
- legal authority;
- moral authority;
- intervention authority;
- ownership;
- precedence.

Disposition:

**AUTHORITY_NONE**

---

# Pressure 30 — Remediation

COMPROMISED does not mean:

repair must occur.

PRESERVED does not mean:

no future care is needed.

UNABLE_TO_DETERMINE does not mean:

investigation is automatically mandated.

NOT_APPLICABLE does not mean:

the relation is safe.

Disposition:

**REMEDIATION_NONE**

---

# Pressure 31 — Strongest Layered Architecture

The strongest architecture after pressure testing is:

EvidenceState

independent from:

PrimitiveCriterionOutcome

which supports:

PrimitiveInspectionFinding.

Conceptually:

Evidence State
        ↓
external criterion evaluation
        ↓
Criterion Outcome
        ↓
bounded deterministic mapping
        ↓
Primitive Finding

with:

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

Evidence State does not map directly to Primitive Finding.

---

# Candidate Frozen Vocabularies

## Evidence State

- SUFFICIENT
- PARTIAL
- UNAVAILABLE
- CONFLICTING

## Primitive Criterion Outcome

- SATISFIED
- NOT_SATISFIED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

## Primitive Inspection Finding

- PRESERVED
- COMPROMISED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

DEGRADED is excluded from static primitive findings.

It is reserved for:

future drift semantics.

---

# Pressure-Test Disposition

Single-state architecture:

**REJECTED**

Layered architecture:

**SUPPORTED**

Evidence state separation:

**REQUIRED**

Criterion outcome separation:

**REQUIRED**

Primitive finding separation:

**REQUIRED**

PRESERVED:

**SUPPORTED**

COMPROMISED:

**SUPPORTED**

DEGRADED:

**EXCLUDED FROM STATIC FINDING**

NOT_APPLICABLE:

**SUPPORTED**

UNABLE_TO_DETERMINE:

**SUPPORTED**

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

time field:

**NOT YET JUSTIFIED**

RelationBoundary:

**NEXT STRUCTURAL DEPENDENCY / UNOPENED**

whole-relation aggregation:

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

**READY_FOR_PRIMITIVE_OUTCOME_SEMANTIC_DESIGN**
