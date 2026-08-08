# Relational Integrity & Stewardship Layer

## RISL v0.1.0 RelationTopology — RED Test Plan

Document ID: RISL-V0.1.0-RT-RED-001
Version: 0.1.0
Status: RED_TEST_PLAN

---

# Purpose

This document defines the RED-test scope for the first executable:

RelationTopology

slice.

The executable scope is limited to:

- TopologyCriterionOutcome;
- RelationTopologyInspectionResult;
- exact frozen field representation;
- exact string validation;
- enum membership validation;
- immutability;
- hashability;
- full structural equality.

This plan does not authorize:

- topology criterion evaluation;
- universal topology states;
- participant topology;
- cross-boundary topology;
- conflict resolution;
- severity;
- causality;
- transformation;
- separation;
- rupture;
- drift;
- continuity;
- whole-relation verdicts;
- scoring;
- authority;
- intervention.

Required:

Executable Topology Representation
≠
Topology Evaluation.

---

# Executable Concepts In Scope

Exactly two executable concepts are in scope:

1. TopologyCriterionOutcome
2. RelationTopologyInspectionResult

No additional executable concept is authorized.

---

# 1 — TopologyCriterionOutcome

TopologyCriterionOutcome must contain exactly:

- SATISFIED
- NOT_SATISFIED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

Tests must establish:

- StrEnum behavior;
- exact member count: 4;
- exact member values;
- no aliases;
- no additional members.

Required:

Executable Vocabulary
=
Frozen Vocabulary.

---

# TopologyCriterionOutcome — SATISFIED

SATISFIED remains:

a criterion outcome only.

Tests must not infer or require:

- STABLE;
- HEALTHY;
- SAFE;
- GOOD;
- PASS.

Required:

SATISFIED
≠
Whole-Relation Verdict.

---

# TopologyCriterionOutcome — NOT_SATISFIED

NOT_SATISFIED remains:

a criterion outcome only.

Tests must not infer or require:

- FAILED;
- UNHEALTHY;
- UNSAFE;
- BAD;
- FAIL.

Required:

NOT_SATISFIED
≠
Relation Failure.

---

# UNABLE_TO_DETERMINE

UNABLE_TO_DETERMINE must remain:

an explicit enum member.

It must not be:

collapsed into;
aliased to;
treated as;

NOT_SATISFIED.

Required:

Unknown
≠
Negative.

---

# NOT_APPLICABLE

NOT_APPLICABLE must remain:

distinct from:

UNABLE_TO_DETERMINE;
SATISFIED;
NOT_SATISFIED.

Required:

Not Applicable
≠
Unknown.

---

# Universal Topology State Exclusion

TopologyCriterionOutcome must not contain:

- STABLE;
- STRAINED;
- ASYMMETRIC;
- SYMMETRIC;
- TRANSFORMING;
- SEPARATING;
- RUPTURED.

Tests should verify these are absent.

---

# Universal Finding-Pattern Label Exclusion

TopologyCriterionOutcome must not contain:

- UNIFORM_FINDING_PATTERN;
- MIXED_FINDING_PATTERN;
- DIVERGENT_FINDING_PATTERN;
- CONCENTRATED_PRIMITIVE_PATTERN;
- DISTRIBUTED_PRIMITIVE_PATTERN.

These remain:

DEFERRED.

---

# 2 — RelationTopologyInspectionResult

Frozen fields:

1. topology_inspection_id
2. collection_id
3. boundary_id
4. relation_id
5. topology_criterion_id
6. outcome

All six fields are required.

Candidate executable signature:

RelationTopologyInspectionResult(
    topology_inspection_id: str,
    collection_id: str,
    boundary_id: str,
    relation_id: str,
    topology_criterion_id: str,
    outcome: TopologyCriterionOutcome,
)

---

# Required String Fields

The following must each be:

exact;
non-empty;
non-whitespace;
non-coercing strings:

- topology_inspection_id
- collection_id
- boundary_id
- relation_id
- topology_criterion_id

Each must reject:

- None;
- integer;
- float;
- boolean;
- list;
- tuple;
- dictionary;
- arbitrary object.

Wrong type:

TypeError.

---

# Blank String Validation

Each required string field must reject:

- "";
- " ";
- "\t";
- "\n";
- other whitespace-only strings.

Blank value:

ValueError.

---

# Exact String Preservation

Tests must establish that values such as:

"  topology-001  "

are preserved exactly.

No:

- stripping;
- trimming;
- normalization;
- case conversion.

Required:

Validation
≠
Normalization.

---

# outcome Type

outcome must be:

TopologyCriterionOutcome.

Reject:

- raw strings;
- integers;
- None;
- foreign Enum or StrEnum members;
- arbitrary objects.

Wrong outcome type:

TypeError.

No coercion.

---

# All Four Outcomes Valid

Construction must accept each exact outcome:

- SATISFIED
- NOT_SATISFIED
- UNABLE_TO_DETERMINE
- NOT_APPLICABLE

No additional compatibility matrix exists.

---

# Reference Presence Boundary

RelationTopologyInspectionResult records:

collection_id;
boundary_id;
relation_id.

It does not:

- fetch PrimitiveInspectionCollection;
- fetch RelationBoundary;
- resolve references;
- verify repository membership.

Tests must not require:

cross-object lookup.

Required:

Reference Presence
≠
Reference Resolution.

---

# No Cross-Object Alignment Service

The model does not receive:

PrimitiveInspectionCollection

as an object.

Therefore it cannot automatically verify:

that collection_id belongs to relation_id;
that collection_id belongs to boundary_id;
that boundary_id belongs to relation_id.

These remain:

EXTERNAL / UNOPENED.

Tests must not create hidden referential validation.

---

# Criterion Identity Boundary

topology_criterion_id records:

criterion identity only.

Tests must not require:

- criterion implementation;
- criterion registry;
- criterion authority;
- criterion validity resolution.

Required:

Criterion Identity
≠
Criterion Authority.

---

# Criterion Evaluation Boundary

No evaluator is authorized.

The executable slice must not contain:

- evaluate();
- inspect();
- classify();
- derive_outcome();
- infer_topology();

or equivalent topology criterion execution behavior.

Required:

Result Representation
≠
Criterion Evaluation.

---

# Primitive Evidence Boundary

No executable topology behavior may:

re-evaluate EvidenceState.

Tests must not require:

PrimitiveInspectionResult evidence analysis.

---

# Primitive Criterion Boundary

No executable topology behavior may:

re-evaluate PrimitiveCriterionOutcome.

Tests must not require:

primitive criterion execution.

---

# Participant Topology Boundary

No fields or behavior are authorized for:

- participant roles;
- directional edges;
- centrality;
- dominance;
- symmetry;
- asymmetry.

Required:

Finding-Level Topology
≠
Participant Geometry.

---

# Cross-Boundary Boundary

No fields or behavior are authorized for:

- previous_boundary_id;
- next_boundary_id;
- prior_collection_id;
- later_collection_id.

Cross-boundary comparison remains:

DEFERRED.

---

# Transformation / Separation / Rupture Boundary

No executable state or method may represent:

- TRANSFORMING;
- SEPARATING;
- RUPTURED.

Required:

Static Topology
≠
Temporal Relation Change.

---

# Drift Boundary

No:

drift;
trajectory;
direction;
change score;

field or method is authorized.

Drift remains:

DEFERRED.

---

# Continuity Boundary

No executable field or method may determine:

- continuity;
- viability;
- minimum viable relation;
- restoration;
- healthy separation;
- persistence.

Required:

Topology
≠
Continuity.

---

# Severity Boundary

No field or vocabulary may represent:

- mild;
- moderate;
- severe;
- critical.

Required:

Topology Criterion Outcome
≠
Severity.

---

# Causality Boundary

No field or method may represent:

- cause;
- reason;
- causal actor;
- causal mechanism.

Required:

Pattern
≠
Cause.

---

# Whole-Relation Verdict Boundary

RelationTopologyInspectionResult must not contain:

- PASS;
- FAIL;
- HEALTHY;
- UNHEALTHY;
- SAFE;
- UNSAFE;
- GOOD;
- BAD.

No aggregate verdict field is authorized.

---

# Scoring Boundary

No field or method may expose:

- score;
- weight;
- percentage;
- majority;
- net_value;
- aggregate_status.

Scoring:

NOT AUTHORIZED.

---

# Authority Boundary

No field or method may establish:

- authority;
- permission;
- action_required;
- action_permitted;
- governing_result.

Authority:

NONE.

---

# Intervention Boundary

No field or method may authorize:

- remediation;
- coercion;
- punishment;
- separation;
- continuation;
- escalation.

Intervention:

NONE.

---

# Immutability

RelationTopologyInspectionResult must be:

immutable.

Tests must establish:

- fields cannot be reassigned;
- any attempted mutation raises FrozenInstanceError.

Required:

Inspection Revision
≠
Historical Mutation.

---

# Structural Equality

Equality must use:

all six fields.

Tests must establish:

- identical structures compare equal;
- changing any one field produces inequality;
- topology_inspection_id alone does not determine equality.

Required:

Identity Field
≠
Whole Structural Equality.

---

# Hashability

Equivalent frozen instances must have:

equal hashes.

No custom hash semantics are authorized.

---

# Forbidden Aggregate / Topology Fields

Tests should verify absence of fields or attributes such as:

- topology_state;
- topology_label;
- stable;
- strained;
- asymmetric;
- symmetric;
- transforming;
- separating;
- ruptured;
- severity;
- score;
- aggregate_status;
- action_required;
- has_conflict.

This test verifies only:

the frozen surface remains bounded.

---

# Planned Source Files

Exactly:

src/risl/topology_criterion_outcome.py
src/risl/relation_topology_inspection_result.py

No evaluator source file is authorized.

---

# Planned Test Files

Exactly:

tests/test_topology_criterion_outcome.py
tests/test_relation_topology_inspection_result.py

---

# Error Semantics

Use:

TypeError

for:

wrong types.

Use:

ValueError

for:

blank required strings.

No custom exception hierarchy is authorized.

---

# RED-State Requirement

Before implementation:

both new test files must exist.

The focused test run must fail because:

risl.topology_criterion_outcome

and/or:

risl.relation_topology_inspection_result

do not yet exist.

Expected RED failure:

ModuleNotFoundError

during collection.

Do not create implementation modules before:

RED is established.

Required:

Tests First
→
RED
→
Minimal Implementation.

---

# Minimal Implementation Boundary

After RED is established:

implement only enough behavior to satisfy:

the frozen tests.

Do not add:

- evaluator;
- inspector service;
- topology registry;
- criterion registry;
- serializers;
- persistence;
- conflict detector;
- scoring;
- topology labels;
- participant topology;
- drift logic;
- continuity logic;
- API;
- CLI.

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

TopologyCriterionOutcome:

**AUTHORIZED FOR RED TESTS**

RelationTopologyInspectionResult:

**AUTHORIZED FOR RED TESTS**

TopologyCriterionOutcome members:

**SATISFIED / NOT_SATISFIED / UNABLE_TO_DETERMINE / NOT_APPLICABLE**

RelationTopologyInspectionResult field count:

**6**

topology_inspection_id:

**REQUIRED**

collection_id:

**REQUIRED**

boundary_id:

**REQUIRED**

relation_id:

**REQUIRED**

topology_criterion_id:

**REQUIRED**

outcome:

**REQUIRED**

immutability:

**REQUIRED**

structural equality:

**REQUIRED**

hashability:

**REQUIRED**

universal topology states:

**NOT AUTHORIZED**

topology evaluation:

**NOT AUTHORIZED**

participant topology:

**NOT AUTHORIZED**

cross-boundary topology:

**NOT AUTHORIZED**

severity:

**NOT AUTHORIZED**

causality:

**NOT AUTHORIZED**

transformation:

**NOT AUTHORIZED**

separation:

**NOT AUTHORIZED**

rupture:

**NOT AUTHORIZED**

drift:

**NOT AUTHORIZED**

continuity:

**NOT AUTHORIZED**

whole-relation verdict:

**PROHIBITED**

scoring:

**NOT AUTHORIZED**

authority:

**NONE**

intervention:

**NONE**

Current status:

**READY_TO_WRITE_RELATION_TOPOLOGY_RED_TESTS**
