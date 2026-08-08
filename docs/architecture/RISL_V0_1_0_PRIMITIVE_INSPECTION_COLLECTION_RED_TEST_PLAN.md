# Relational Integrity & Stewardship Layer

## RISL v0.1.0 PrimitiveInspectionCollection — RED Test Plan

Document ID: RISL-V0.1.0-PIC-RED-001
Version: 0.1.0
Status: RED_TEST_PLAN

---

# Purpose

This document defines the RED-test scope for implementing:

PrimitiveInspectionCollection.

The executable slice is limited to:

- exact four-field representation;
- structural validation;
- immutability;
- hashability;
- structural equality;
- exact string semantics;
- exact tuple semantics;
- duplicate rejection;
- relation/boundary consistency.

This plan does not authorize:

- aggregation;
- scoring;
- completeness inference;
- conflict resolution;
- collection status;
- topology;
- drift;
- continuity;
- reality contact;
- authority;
- intervention.

Required:

Executable Collection
≠
Aggregate Judgment.

---

# Executable Model In Scope

Exactly one new executable model is in scope:

PrimitiveInspectionCollection

No additional executable concept is authorized by this plan.

---

# Frozen Field Set

PrimitiveInspectionCollection contains exactly:

1. collection_id
2. boundary_id
3. relation_id
4. results

All four fields are required.

Candidate executable signature:

PrimitiveInspectionCollection(
    collection_id: str,
    boundary_id: str,
    relation_id: str,
    results: tuple[PrimitiveInspectionResult, ...],
)

---

# collection_id Tests

collection_id must be:

- string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

Reject:

- None;
- integers;
- floats;
- booleans;
- lists;
- tuples;
- arbitrary objects;
- empty string;
- whitespace-only string.

Preserve:

exact supplied string.

No trimming.

No normalization.

---

# boundary_id Tests

boundary_id must be:

- string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

Reject:

- non-string values;
- empty string;
- whitespace-only string.

Preserve:

exact supplied value.

Every contained result must later be checked against:

this exact boundary_id.

---

# relation_id Tests

relation_id must be:

- string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

Reject:

- non-string values;
- empty string;
- whitespace-only string.

Preserve:

exact supplied value.

Every contained result must later be checked against:

this exact relation_id.

---

# results Type Tests

results must be:

tuple.

Reject:

- list;
- set;
- frozenset;
- dictionary;
- generator;
- string;
- arbitrary iterable.

No collection coercion.

Required:

Exact Immutable Collection
≠
Coerced Collection.

---

# results Minimum Cardinality

results must contain:

at least one PrimitiveInspectionResult.

Reject:

()

Accept:

one result.

Accept:

multiple results.

Required:

Empty Collection
≠
No Problems Found.

---

# results Member Type Tests

Every member must be:

PrimitiveInspectionResult.

Reject members such as:

- None;
- string;
- dictionary;
- raw tuple;
- integer;
- arbitrary object;
- foreign dataclass.

No member coercion.

---

# Exact Duplicate Result Tests

The exact same PrimitiveInspectionResult must not appear more than once.

Reject:

(result_a, result_a)

Reject:

two structurally equal PrimitiveInspectionResult instances.

Required:

Repeated Exact Result
≠
Additional Inspection.

Exact duplicate detection must use:

structural equality.

---

# Same Primitive Multiple Results

The model must allow:

multiple structurally distinct results

for:

the same RISLPrimitive.

Example:

Agency result A

and:

Agency result B.

Required:

Same Primitive
≠
Duplicate Result Automatically.

---

# Same Criterion Multiple Results

The model must allow:

multiple structurally distinct results

with:

the same criterion_id.

No criterion-level uniqueness is authorized.

---

# Same Primitive + Same Criterion + Different Results

The model must allow:

same primitive
+
same criterion_id

where the PrimitiveInspectionResult records remain structurally distinct.

Potential differences may include:

- inspection_id;
- evidence_state;
- criterion_outcome;
- finding.

Required:

Plural Inspection
≠
Invalidity.

---

# Conflicting Findings

The model must allow:

structurally valid conflicting findings.

Example:

Agency / criterion-A / inspection-1
→
PRESERVED

Agency / criterion-A / inspection-2
→
COMPROMISED

The collection must not:

- resolve;
- reject;
- average;
- rank;
- convert to UNABLE_TO_DETERMINE.

Required:

Conflict Visible
≠
Conflict Resolved.

---

# NOT_APPLICABLE Tests

A contained PrimitiveInspectionResult with:

PrimitiveInspectionFinding.NOT_APPLICABLE

must remain valid.

It must not be:

removed;
ignored;
treated as absent.

---

# UNABLE_TO_DETERMINE Tests

A contained PrimitiveInspectionResult with:

PrimitiveInspectionFinding.UNABLE_TO_DETERMINE

must remain valid.

It must coexist with:

determinate results.

Required:

Unknown
≠
No Finding.

---

# Cross-Relation Validation

Every contained result must satisfy:

result.relation_id
==
collection.relation_id.

Reject:

any collection containing a result with a different relation_id.

Required:

One Collection
=
One relation_id.

No relation resolution is authorized.

---

# Cross-Boundary Validation

Every contained result must satisfy:

result.boundary_id
==
collection.boundary_id.

Reject:

any collection containing a result with a different boundary_id.

Required:

One Collection
=
One boundary_id.

No RelationBoundary fetch or resolution is authorized.

---

# Reference Resolution Boundary

Tests must not require:

- relation registry;
- RelationBoundary lookup;
- persistence;
- repository membership;
- reference resolution.

Required:

Reference Agreement
≠
Reference Resolution.

---

# Ordering Tests

Caller-supplied results tuple order must be:

preserved exactly.

Tests must establish that:

(result_a, result_b)

and:

(result_b, result_a)

are structurally different collections

when every other field is identical.

Required:

Representation Order
≠
Finding Priority.

No automatic sorting.

---

# Immutability Tests

PrimitiveInspectionCollection must be:

immutable.

Tests must establish:

- collection_id cannot be reassigned;
- boundary_id cannot be reassigned;
- relation_id cannot be reassigned;
- results cannot be reassigned.

A changed collection requires:

a new instance.

---

# Structural Equality Tests

Equality must use:

all four fields.

Tests must establish:

- identical structures compare equal;
- changing collection_id changes equality;
- changing boundary_id changes equality;
- changing relation_id changes equality;
- changing results changes equality;
- collection_id alone does not define equality.

Required:

Identity Field
≠
Whole Structural Equality.

---

# Hashability Tests

Equivalent immutable collections must have:

equal hashes.

No custom hash behavior is authorized.

---

# Completeness Non-Claims

Tests must not expect:

- all ten primitives;
- complete flag;
- coverage percentage;
- primitive count;
- expected count.

A one-result collection is valid.

Required:

Collection
≠
Complete Primitive Coverage.

---

# Absent Primitive Non-Claims

Tests must not infer any finding for:

a primitive absent from results.

Absence means only:

no result is contained.

Required:

Absent Result
≠
Primitive State.

---

# Aggregation Boundary

No executable property or method is authorized for:

- score;
- weighted score;
- average;
- majority;
- net integrity;
- dominant finding;
- aggregate status.

Tests should verify only:

representation and structural validation.

---

# Conflict Flag Boundary

No field or property such as:

has_conflict

is authorized.

Conflict classification remains:

UNOPENED.

---

# Collection Status Boundary

No executable status vocabulary such as:

PASS
FAIL
HOLD
MIXED
HEALTHY
UNHEALTHY

is authorized.

Required:

Collection
≠
Aggregate Status.

---

# Topology Boundary

No executable topology behavior is authorized.

The model must not classify:

- stable;
- strained;
- asymmetric;
- transforming;
- separating;
- ruptured.

Required:

Finding Pattern
≠
Topology State.

---

# Drift Boundary

The model must not compare:

multiple boundaries;
prior collections;
later collections;
temporal trajectories.

Required:

Collection
≠
Drift.

---

# Continuity Boundary

The model must not determine:

- relational continuity;
- minimum viable relation;
- restoration;
- healthy separation;
- continuing viability.

Continuity remains:

UNOPENED.

---

# Authority Boundary

The model creates:

no authority.

It must not determine:

- which result wins;
- which criterion controls;
- whose interpretation governs;
- who may act.

Authority:

NONE.

---

# Intervention Boundary

The model must not authorize:

- repair;
- remediation;
- punishment;
- escalation;
- continuation;
- separation;
- compensation;
- coercion.

Intervention:

NONE.

---

# Planned Source File

src/risl/primitive_inspection_collection.py

No additional source file is authorized.

---

# Planned Test File

tests/test_primitive_inspection_collection.py

No additional test module is required for this slice.

---

# Error Semantics

Use:

TypeError

for wrong types.

Use:

ValueError

for structurally invalid values.

Examples:

wrong collection_id type
→
TypeError

blank collection_id
→
ValueError

non-tuple results
→
TypeError

empty results
→
ValueError

non-PrimitiveInspectionResult member
→
TypeError

exact duplicate result
→
ValueError

relation_id mismatch
→
ValueError

boundary_id mismatch
→
ValueError

No custom exception hierarchy is authorized.

---

# RED-State Requirement

Before implementation:

the new test file must exist.

The focused test run must fail because:

risl.primitive_inspection_collection

does not yet exist.

Expected RED failure:

ModuleNotFoundError

during collection.

Do not create:

primitive_inspection_collection.py

before establishing RED.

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

- collection services;
- repositories;
- registries;
- serializers;
- evaluators;
- conflict detectors;
- coverage tools;
- topology inspectors;
- drift inspectors;
- continuity logic;
- APIs;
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

PrimitiveInspectionCollection:

**AUTHORIZED FOR RED TESTS**

source file:

**NOT YET CREATED**

test file:

**AUTHORIZED**

field count:

**4**

collection_id:

**REQUIRED**

boundary_id:

**REQUIRED**

relation_id:

**REQUIRED**

results:

**REQUIRED / EXACT TUPLE / MINIMUM 1**

exact duplicates:

**REJECT**

multiple results per primitive:

**ALLOW**

multiple results per criterion:

**ALLOW**

same primitive + same criterion + differing results:

**ALLOW**

cross-relation mismatch:

**REJECT**

cross-boundary mismatch:

**REJECT**

ordering:

**PRESERVE / STRUCTURALLY SIGNIFICANT**

immutability:

**REQUIRED**

structural equality:

**REQUIRED**

hashability:

**REQUIRED**

aggregation:

**NOT AUTHORIZED**

scoring:

**NOT AUTHORIZED**

conflict resolution:

**NOT AUTHORIZED**

topology:

**NOT AUTHORIZED**

drift:

**NOT AUTHORIZED**

continuity:

**NOT AUTHORIZED**

authority:

**NONE**

intervention:

**NONE**

Current status:

**READY_TO_WRITE_PRIMITIVE_INSPECTION_COLLECTION_RED_TESTS**
