# Relational Integrity & Stewardship Layer

## RISL v0.1.0 Executable Model RED Test Plan

Document ID: RISL-V0.1.0-EXEC-RED-001
Version: 0.1.0
Status: RED_TEST_PLAN

---

# Purpose

This document defines the first executable-model RED-test scope for RISL v0.1.0.

The executable slice is limited to:

- frozen vocabulary representation;
- structural validation;
- immutability;
- hashability;
- structural equality;
- exact field semantics;
- criterion/finding consistency.

This plan does not authorize:

- primitive criterion evaluation;
- relation topology;
- relation drift;
- continuity determination;
- minimum viable relation;
- healthy separation;
- reality contact;
- remediation;
- scoring;
- authority;
- intervention.

Required:

Executable Representation
≠
Criterion Evaluation.

---

# Executable Models In Scope

Exactly six executable concepts are in scope:

1. RISLPrimitive
2. EvidenceState
3. PrimitiveCriterionOutcome
4. PrimitiveInspectionFinding
5. RelationBoundary
6. PrimitiveInspectionResult

No additional executable concept is authorized by this plan.

---

# 1 — RISLPrimitive

RISLPrimitive must contain exactly ten members:

- AGENCY
- INTENT
- RECIPROCITY
- NON_DOMINATION
- TRUTHFULNESS
- FAIRNESS
- STEWARDSHIP
- EXTERNALITY
- REPAIRABILITY
- FUTURE_FREEDOM

Tests must establish:

- exact member count: 10;
- exact values;
- string-compatible enum behavior;
- no implicit aliases;
- no additional members.

Required:

Executable Primitive Vocabulary
=
Frozen Primitive Vocabulary.

---

# 2 — EvidenceState

EvidenceState must contain exactly:

- SUFFICIENT
- PARTIAL
- UNAVAILABLE
- CONFLICTING

Tests must establish:

- exact member count: 4;
- exact string values;
- no UNABLE_TO_DETERMINE member;
- no additional members.

Required:

Evidence State
≠
Inspection Determinacy.

---

# 3 — PrimitiveCriterionOutcome

PrimitiveCriterionOutcome must contain exactly:

- SATISFIED
- NOT_SATISFIED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

Tests must establish:

- exact member count: 4;
- exact string values;
- no additional members.

Criterion evaluation remains:

EXTERNAL.

The enum represents:

supplied bounded criterion outcome only.

---

# 4 — PrimitiveInspectionFinding

PrimitiveInspectionFinding must contain exactly:

- PRESERVED
- COMPROMISED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

Tests must establish:

- exact member count: 4;
- exact string values;
- DEGRADED absent;
- no additional members.

Required:

DEGRADED
remains reserved for
future drift semantics.

---

# 5 — RelationBoundary

Frozen fields:

1. boundary_id
2. relation_id
3. participant_ids
4. interaction_scope
5. temporal_scope
6. affected_ids

All six fields are required.

---

# RelationBoundary — Immutability

RelationBoundary must be immutable.

Tests must establish:

- assignment after construction fails;
- tuple fields cannot be replaced;
- default dataclass frozen equality semantics remain available;
- object is hashable.

Required:

Boundary Revision
≠
Historical Mutation.

---

# RelationBoundary — boundary_id

boundary_id must reject:

- None;
- integers;
- floats;
- booleans;
- lists;
- tuples;
- arbitrary objects;
- empty string;
- whitespace-only string.

boundary_id must preserve:

exact supplied string.

No trimming.

No normalization.

No coercion.

---

# RelationBoundary — relation_id

relation_id must reject:

- non-string values;
- empty string;
- whitespace-only string.

relation_id must preserve:

exact supplied string.

Required:

Shared Relation ID
≠
Continuity Proven.

---

# RelationBoundary — participant_ids Type

participant_ids must be:

tuple.

Tests must reject:

- list;
- set;
- frozenset;
- dictionary;
- generator;
- string;
- arbitrary iterable.

Required:

Exact Immutable Collection
≠
Coerced Collection.

---

# RelationBoundary — participant_ids Cardinality

participant_ids must contain:

at least two members.

Reject:

- empty tuple;
- one-member tuple.

Accept:

- two members;
- more than two members.

Required:

Relation
≠
Pair Only.

---

# RelationBoundary — participant Identifier Validation

Every participant identifier must be:

- string;
- non-empty;
- non-whitespace.

Reject tuples containing:

- None;
- numbers;
- booleans;
- nested collections;
- empty strings;
- whitespace-only strings.

No member coercion.

---

# RelationBoundary — Duplicate Participants

Duplicate participant identifiers are:

INVALID INPUT.

Tests must reject:

("A", "A")

and larger tuples containing any repeated exact identifier.

Case-sensitive exactness is preserved unless otherwise explicitly frozen later.

No normalization is authorized.

---

# RelationBoundary — Participant Ordering

Caller-supplied tuple ordering must be preserved.

Tests must establish:

RelationBoundary(
    participant_ids=("A", "B"),
    ...
)

is structurally different from:

RelationBoundary(
    participant_ids=("B", "A"),
    ...
)

when every other field is identical.

Required:

Representation Order
≠
Authority Order.

---

# RelationBoundary — interaction_scope

interaction_scope must be:

- exact string;
- non-empty;
- non-whitespace;
- non-coercing.

Reject all invalid string forms and non-string values.

No parsing.

No classification.

---

# RelationBoundary — temporal_scope

temporal_scope must be:

- exact string;
- non-empty;
- non-whitespace;
- non-coercing.

No executable temporal semantics.

Tests must demonstrate acceptance of opaque values such as:

- "2026"
- "project-alpha-duration"
- "open-ended"
- "inspection-period-A"

without interpretation.

Required:

Temporal Scope
≠
Temporal Computation.

---

# RelationBoundary — affected_ids Type

affected_ids must be:

tuple.

The empty tuple is valid.

Reject:

- None;
- list;
- set;
- dictionary;
- generator;
- string;
- arbitrary iterable.

---

# RelationBoundary — affected Identifier Validation

Every affected identifier must be:

- string;
- non-empty;
- non-whitespace.

Reject invalid member types and blank strings.

---

# RelationBoundary — Duplicate Affected IDs

Duplicate affected identifiers are:

INVALID INPUT.

Tests must reject repeated exact affected IDs.

---

# RelationBoundary — Primary / Affected Overlap

Any exact identifier appearing in both:

participant_ids

and:

affected_ids

must cause construction failure.

Required:

Primary Participant
≠
Affected-Scope Position.

Future role semantics remain:

UNOPENED.

---

# RelationBoundary — Empty affected_ids

The following must be valid:

affected_ids=()

This does not establish:

absence of externality.

The model only validates representation.

---

# RelationBoundary — Structural Equality

Equality must use:

all six fields.

Tests must establish:

- identical structures compare equal;
- any one changed field creates inequality;
- boundary_id alone does not determine equality.

Required:

Identity Field
≠
Whole Structural Equality.

---

# RelationBoundary — Hashability

Equivalent immutable instances must have:

equal hashes.

Distinct structural instances may differ.

No custom hash behavior is authorized.

---

# 6 — PrimitiveInspectionResult

Aligned frozen fields:

1. inspection_id
2. boundary_id
3. relation_id
4. primitive
5. criterion_id
6. evidence_state
7. criterion_outcome
8. finding

All eight fields are required.

---

# PrimitiveInspectionResult — Identity Strings

The following fields must each be:

exact non-empty non-whitespace strings:

- inspection_id
- boundary_id
- relation_id
- criterion_id

Each must reject:

- non-string;
- empty string;
- whitespace-only string.

No normalization.

No coercion.

---

# PrimitiveInspectionResult — primitive

primitive must be:

RISLPrimitive.

Reject:

- raw strings;
- arbitrary Enum members;
- integers;
- None;
- coercible values.

Required:

Primitive Identity
=
Frozen Primitive Membership.

---

# PrimitiveInspectionResult — evidence_state

evidence_state must be:

EvidenceState.

Reject raw strings and foreign enum values.

No coercion.

---

# PrimitiveInspectionResult — criterion_outcome

criterion_outcome must be:

PrimitiveCriterionOutcome.

Reject raw strings and foreign enum values.

Criterion evaluation remains:

EXTERNAL.

---

# PrimitiveInspectionResult — finding

finding must be:

PrimitiveInspectionFinding.

Reject raw strings and foreign enum values.

---

# Frozen Criterion/Finding Mapping

Exactly four pairs are valid:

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

Every mismatched pair must be rejected.

Required:

Structural Inconsistency
≠
Epistemic Uncertainty.

Mismatch handling must not return:

UNABLE_TO_DETERMINE.

It must fail construction as:

INVALID INPUT.

---

# Evidence-State Independence

No universal evidence-state / criterion-outcome compatibility matrix is authorized.

Tests must demonstrate that the executable model does not reject valid structural combinations merely because they appear unusual.

Examples that should remain structurally permissible:

PARTIAL
+
SATISFIED

CONFLICTING
+
NOT_SATISFIED

SUFFICIENT
+
UNABLE_TO_DETERMINE

UNAVAILABLE
+
NOT_APPLICABLE

Required:

Evidence State
≠
Criterion Outcome.

---

# PrimitiveInspectionResult — Immutability

PrimitiveInspectionResult must be immutable.

Tests must establish:

- fields cannot be reassigned;
- object is hashable;
- full structural equality applies.

---

# PrimitiveInspectionResult — Structural Equality

Equality must involve all eight fields.

Changing any one field must create:

structural inequality.

inspection_id alone does not determine equality.

---

# PrimitiveInspectionResult — Boundary Traceability

The model must preserve both:

relation_id

and:

boundary_id.

No automatic verification that:

boundary_id belongs to relation_id

is authorized in this executable slice.

That requires:

repository / registry / relation resolution semantics

which remain:

UNOPENED.

Required:

Reference Presence
≠
Reference Resolution.

---

# Cross-Object Validation Boundary

PrimitiveInspectionResult does not automatically fetch or validate:

RelationBoundary.

RelationBoundary does not automatically know:

PrimitiveInspectionResult.

No registry exists yet.

No persistence layer exists yet.

No global referential integrity mechanism is authorized.

---

# Error Semantics

Structural validation errors should use:

TypeError

for wrong types.

ValueError

for structurally invalid values.

Examples:

wrong field type
→
TypeError

blank required string
→
ValueError

duplicate participant ID
→
ValueError

participant / affected overlap
→
ValueError

criterion / finding mismatch
→
ValueError

No custom exception hierarchy is authorized for this first slice.

---

# Non-Claims of Executable Slice

This executable slice does not:

- evaluate primitive criteria;
- decide whether evidence is truthful;
- inspect real-world relation health;
- determine continuity;
- infer consent;
- infer agency;
- resolve evidence conflict;
- calculate time;
- determine currentness;
- detect drift;
- classify relation topology;
- determine healthy separation;
- determine minimum viable relation;
- inspect reality contact;
- aggregate primitive findings;
- score integrity;
- create authority;
- intervene;
- remediate.

---

# Planned Source Files

Candidate source files:

src/risl/
    __init__.py
    risl_primitive.py
    evidence_state.py
    primitive_criterion_outcome.py
    primitive_inspection_finding.py
    relation_boundary.py
    primitive_inspection_result.py

Exact package initialization semantics remain minimal.

---

# Planned Test Files

tests/
    test_risl_primitive.py
    test_evidence_state.py
    test_primitive_criterion_outcome.py
    test_primitive_inspection_finding.py
    test_relation_boundary.py
    test_primitive_inspection_result.py

---

# RED-State Requirement

Before implementation:

all new tests must exist.

Running the focused new test set must fail because:

required executable modules do not yet exist.

Expected RED failure class:

ModuleNotFoundError / import collection failure.

Do not create placeholder implementation modules before establishing RED.

Required:

Tests First
→
RED
→
Minimal Implementation.

---

# Minimal Implementation Boundary

After RED is established:

implement only enough behavior to satisfy the frozen tests.

Do not introduce:

- registries;
- evaluators;
- services;
- persistence;
- serializers;
- CLI;
- API;
- scoring;
- topology;
- drift;
- continuity logic.

---

# Validation Sequence

After minimal implementation:

1. focused pytest;
2. Ruff;
3. Mypy;
4. full pytest suite;
5. git status inspection;
6. commit only after all gates are green.

---

# RED Test Plan Disposition

RISLPrimitive:

**AUTHORIZED FOR RED TESTS**

EvidenceState:

**AUTHORIZED FOR RED TESTS**

PrimitiveCriterionOutcome:

**AUTHORIZED FOR RED TESTS**

PrimitiveInspectionFinding:

**AUTHORIZED FOR RED TESTS**

RelationBoundary:

**AUTHORIZED FOR RED TESTS**

PrimitiveInspectionResult:

**AUTHORIZED FOR RED TESTS**

Criterion evaluation:

**NOT AUTHORIZED**

Relation registry:

**NOT AUTHORIZED**

Reference resolution:

**NOT AUTHORIZED**

Topology:

**NOT AUTHORIZED**

Drift:

**NOT AUTHORIZED**

Continuity:

**NOT AUTHORIZED**

Healthy separation:

**NOT AUTHORIZED**

Reality contact:

**NOT AUTHORIZED**

Scoring:

**NOT AUTHORIZED**

Authority:

**NONE**

Intervention:

**NONE**

Remediation:

**NONE**

Current status:

**READY_TO_WRITE_RED_TESTS**
