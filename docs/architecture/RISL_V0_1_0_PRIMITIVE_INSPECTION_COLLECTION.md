# Relational Integrity & Stewardship Layer

## RISL v0.1.0 PrimitiveInspectionCollection

Document ID: RISL-V0.1.0-PIC-001
Version: 0.1.0
Status: SEMANTIC_CANDIDATE

---

# Purpose

This document defines the bounded semantic candidate for:

PrimitiveInspectionCollection.

PrimitiveInspectionCollection represents:

one immutable collection
of
one or more PrimitiveInspectionResult records

associated with:

one exact relation_id

and:

one exact boundary_id.

The collection preserves:

dimensional plurality

without creating:

- aggregation;
- scoring;
- precedence;
- conflict resolution;
- completeness claims;
- whole-relation judgment;
- authority;
- intervention.

No code is authorized.

---

# Foundational Reduction

Collection
≠
Aggregation

Collection
≠
Verdict

Collection
≠
Resolution

Collection
≠
Completeness

Many Findings
≠
One Finding

Pattern Visibility
≠
Topology

Conflict Visibility
≠
Conflict Resolution.

---

# Candidate Field Set

PrimitiveInspectionCollection contains exactly:

1. collection_id
2. boundary_id
3. relation_id
4. results

All four fields are required.

No additional fields are currently authorized.

---

# collection_id

collection_id identifies:

one exact PrimitiveInspectionCollection record.

It must be:

- a string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

No normalization is authorized.

collection_id does not establish:

- authority;
- completeness;
- correctness;
- canonicality;
- precedence;
- whole-relation status.

Required:

Collection Identity
≠
Collection Authority.

---

# boundary_id

boundary_id identifies:

the exact RelationBoundary associated with the collection.

It must be:

- a string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

Every contained PrimitiveInspectionResult must contain:

the same exact boundary_id.

Required:

One Collection
=
One Exact Boundary Reference.

Reference agreement does not prove:

that the referenced RelationBoundary exists.

Required:

Reference Agreement
≠
Reference Resolution.

---

# relation_id

relation_id identifies:

the supplied relational referent associated with the collection.

It must be:

- a string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

Every contained PrimitiveInspectionResult must contain:

the same exact relation_id.

Required:

One Collection
=
One Relation Reference.

Shared relation_id does not prove:

continuity.

---

# results

results contains:

one or more PrimitiveInspectionResult records.

Representation:

tuple[PrimitiveInspectionResult, ...]

Requirements:

- tuple required;
- minimum length: 1;
- every member must be PrimitiveInspectionResult;
- exact structural duplicate results prohibited;
- no coercion;
- caller-supplied order preserved.

Lists are not accepted.

Sets are not accepted.

Dictionaries are not accepted.

Generators are not accepted.

Arbitrary iterable coercion is not authorized.

---

# Empty Collection Boundary

results must not be empty.

Reason:

an empty collection would create unresolved ambiguity among:

- no inspection performed;
- no available inspections;
- placeholder allocation;
- absent findings;
- complete absence of evidence.

Those semantics are not opened.

Required:

Empty Collection
≠
No Problems Found.

Empty results:

INVALID INPUT.

---

# Complete Primitive Coverage Boundary

PrimitiveInspectionCollection does not require:

all ten RISL primitives.

A valid collection may contain:

one result

or:

multiple results

covering any subset of the frozen primitive vocabulary.

Required:

Valid Collection
≠
Complete Primitive Coverage.

---

# Absent Primitive Boundary

If a primitive is not represented in results:

the collection states only:

no contained result exists for that primitive.

Absence does not establish:

- PRESERVED;
- COMPROMISED;
- UNABLE_TO_DETERMINE;
- NOT_APPLICABLE.

Required:

Absent Result
≠
Primitive State.

Absence remains:

SEMANTICALLY SILENT.

---

# Multiple Results Per Primitive

Multiple PrimitiveInspectionResult records for:

the same primitive

are allowed.

Potential reasons include:

- different criterion_id values;
- independent inspections;
- different evidence conditions;
- plural inspection outcomes.

Required:

Same Primitive
≠
Duplicate Result Automatically.

No primitive-level uniqueness rule is authorized.

---

# Multiple Results Per Criterion

Multiple results may use:

the same criterion_id.

criterion_id does not establish:

one canonical inspection result.

Required:

Shared Criterion ID
≠
Canonical Result.

No criterion-level uniqueness rule is authorized.

---

# Same Primitive + Same Criterion + Different Results

The collection may contain:

multiple structurally distinct results

with:

the same primitive

and:

the same criterion_id.

The collection must not:

- choose one;
- rank one;
- overwrite one;
- reject one merely because findings differ.

Required:

Plural Inspection
≠
Invalidity.

---

# Exact Duplicate Result

The exact same PrimitiveInspectionResult must not appear more than once.

Because PrimitiveInspectionResult already has:

full structural identity,

an exact duplicate adds:

no additional represented inspection.

Required:

Repeated Exact Result
≠
Additional Inspection.

Exact duplicate result:

INVALID INPUT.

---

# inspection_id Uniqueness Boundary

PrimitiveInspectionCollection does not enforce:

global uniqueness of inspection_id.

Two structurally different results may share:

inspection_id.

Whether this is valid at repository level remains:

EXTERNAL.

Required:

Shared inspection_id
≠
Exact Duplicate Automatically.

Inspection identity uniqueness:

EXTERNAL.

---

# Conflicting Findings

The collection may contain findings that appear materially inconsistent.

Example:

same primitive
+
criterion A
→
PRESERVED

and:

same primitive
+
criterion B
→
COMPROMISED.

The collection must preserve:

both.

It must not:

- resolve;
- rank;
- average;
- discard;
- compensate;
- convert conflict into UNABLE_TO_DETERMINE automatically.

Required:

Conflict Visible
≠
Conflict Resolved.

---

# NOT_APPLICABLE Preservation

NOT_APPLICABLE findings remain:

fully represented results.

They must not be:

ignored;
discarded;
treated as absent.

Required:

Not Applicable
≠
Absent.

---

# UNABLE_TO_DETERMINE Preservation

UNABLE_TO_DETERMINE remains:

non-compensatory.

It must remain visible even where:

other results are determinate.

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

Mismatch is:

INVALID INPUT.

Required:

Collection Scope
=
One relation_id.

This validation is structural only.

It does not prove:

the relation exists.

---

# Cross-Boundary Validation

Every contained result must satisfy:

result.boundary_id
==
collection.boundary_id.

Mismatch is:

INVALID INPUT.

Required:

Collection Scope
=
One boundary_id.

This validation is structural only.

It does not resolve:

RelationBoundary.

---

# Reference Resolution Boundary

PrimitiveInspectionCollection does not:

- fetch RelationBoundary;
- fetch PrimitiveInspectionResult from storage;
- resolve relation_id;
- verify repository membership;
- establish referential integrity.

Required:

Reference Presence
≠
Reference Resolution.

Reference resolution:

UNOPENED.

---

# Ordering

Caller-supplied results tuple ordering is preserved exactly.

Ordering participates in:

structural equality.

Ordering does not establish:

- priority;
- authority;
- weight;
- correctness;
- temporal precedence;
- inspection precedence.

Required:

Representation Order
≠
Finding Priority.

Automatic sorting:

PROHIBITED.

---

# Immutability

PrimitiveInspectionCollection is:

immutable.

Any change to:

- collection_id;
- boundary_id;
- relation_id;
- results;
- result ordering;

requires:

a new collection record.

Required:

Collection Revision
≠
Historical Mutation.

---

# Structural Equality

Equality is:

full structural equality.

All four fields participate.

collection_id alone does not determine equality.

Required:

Identity Field
≠
Whole Structural Equality.

---

# Hashability

Because:

- the collection is immutable;
- results is a tuple;
- PrimitiveInspectionResult is hashable;

default frozen structural hashability is supported.

No custom hash semantics are authorized.

---

# Non-Compensation Boundary

PrimitiveInspectionCollection must not calculate:

- weighted outcomes;
- majority outcomes;
- averages;
- dominant findings;
- net integrity;
- offsets.

Example:

nine PRESERVED findings

plus:

one COMPROMISED finding

remains:

nine PRESERVED findings
+
one COMPROMISED finding.

Required:

Collection
≠
Compensatory Aggregation.

Aggregation:

PROHIBITED.

---

# Completeness Boundary

PrimitiveInspectionCollection does not contain:

- complete;
- completeness_status;
- coverage_percentage;
- primitive_count;
- expected_count.

Reason:

completeness depends on semantics not yet opened.

Required:

Contained Results
≠
Complete Inspection Universe.

Coverage semantics:

UNOPENED.

---

# Conflict Classification Boundary

PrimitiveInspectionCollection does not contain:

has_conflict

or any equivalent derived field.

Reason:

detecting and classifying conflicts is:

downstream semantic interpretation.

Required:

Conflicting Contents
≠
Conflict Classification Automatically.

Conflict inspection:

UNOPENED.

---

# Collection Status Boundary

PrimitiveInspectionCollection does not contain:

- PASS;
- FAIL;
- HOLD;
- MIXED;
- HEALTHY;
- UNHEALTHY;
- SAFE;
- UNSAFE.

Required:

Collection
≠
Aggregate Status.

Collection status:

PROHIBITED.

---

# Whole-Relation Boundary

PrimitiveInspectionCollection does not determine:

- whole-relation integrity;
- viability;
- health;
- safety;
- legitimacy;
- continuation;
- failure.

Required:

Primitive Collection
≠
Whole-Relation Judgment.

Whole-relation judgment:

UNOPENED.

---

# Topology Boundary

PrimitiveInspectionCollection may later serve as:

input

to a future topology inspector.

It does not itself determine:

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

Topology:

UNOPENED.

---

# Drift Boundary

PrimitiveInspectionCollection represents:

one exact RelationBoundary.

It does not compare:

multiple boundaries;
multiple temporal scopes;
prior and later collections.

Required:

Collection
≠
Drift.

Drift:

UNOPENED.

---

# Continuity Boundary

PrimitiveInspectionCollection does not determine:

- relational continuity;
- minimum viable relation;
- restoration;
- healthy separation;
- continuing viability.

Continuity:

UNOPENED.

---

# Reality Contact Boundary

A structurally valid PrimitiveInspectionCollection does not establish:

that its findings correspond to external reality.

Required:

Well-Formed Collection
≠
Reality Contact.

Reality Contact:

UNOPENED.

---

# Authority Boundary

PrimitiveInspectionCollection creates:

no authority.

It does not establish:

- which result wins;
- which criterion controls;
- who may act;
- who is correct;
- intervention rights;
- moral authority;
- legal authority.

Authority:

NONE.

---

# Intervention Boundary

PrimitiveInspectionCollection does not authorize:

- repair;
- escalation;
- coercion;
- punishment;
- separation;
- continuation;
- compensation;
- remediation.

Intervention:

NONE.

---

# Candidate Validation Contract

Construction must reject:

- non-string collection_id;
- blank collection_id;
- non-string boundary_id;
- blank boundary_id;
- non-string relation_id;
- blank relation_id;
- non-tuple results;
- empty results;
- non-PrimitiveInspectionResult members;
- exact duplicate structural results;
- contained result relation_id mismatch;
- contained result boundary_id mismatch.

Construction must allow:

- exactly one result;
- fewer than ten primitives;
- multiple results for one primitive;
- multiple results for one criterion;
- same primitive and criterion with structurally different results;
- conflicting PRESERVED / COMPROMISED findings;
- UNABLE_TO_DETERMINE;
- NOT_APPLICABLE;
- caller-supplied ordering.

Structural invalidity is:

INVALID INPUT.

Required:

Structural Invalidity
≠
Relational Compromise.

Required:

Structural Invalidity
≠
Conflict Resolution.

---

# Candidate Executable Shape

PrimitiveInspectionCollection:

collection_id: str
boundary_id: str
relation_id: str
results: tuple[PrimitiveInspectionResult, ...]

Candidate behavior:

- immutable;
- hashable;
- full structural equality;
- exact string semantics;
- exact tuple semantics;
- minimum one result;
- exact duplicates prohibited;
- cross-boundary mismatch rejected;
- no aggregation.

---

# Semantic Candidate Disposition

PrimitiveInspectionCollection:

**SUPPORTED**

field count:

**4**

collection_id:

**REQUIRED**

boundary_id:

**REQUIRED**

relation_id:

**REQUIRED**

results:

**REQUIRED / EXACT TUPLE**

minimum result count:

**1**

empty collection:

**INVALID**

complete primitive coverage:

**NOT REQUIRED**

absent primitive:

**SEMANTICALLY SILENT**

multiple results per primitive:

**ALLOWED**

multiple results per criterion:

**ALLOWED**

same primitive + same criterion + differing results:

**ALLOWED**

exact duplicate structural result:

**INVALID**

inspection_id uniqueness:

**EXTERNAL**

cross-relation mismatch:

**INVALID**

cross-boundary mismatch:

**INVALID**

ordering:

**STRUCTURALLY SIGNIFICANT / NON-AUTHORITATIVE**

automatic sorting:

**PROHIBITED**

immutability:

**REQUIRED**

structural equality:

**REQUIRED**

hashability:

**SUPPORTED**

completeness metadata:

**EXCLUDED**

coverage metadata:

**EXCLUDED**

conflict flag:

**EXCLUDED**

collection status:

**PROHIBITED**

aggregation:

**PROHIBITED**

scoring:

**NOT AUTHORIZED**

conflict resolution:

**NOT AUTHORIZED**

whole-relation judgment:

**UNOPENED**

topology:

**UNOPENED**

drift:

**UNOPENED**

continuity:

**UNOPENED**

reality contact:

**UNOPENED**

authority:

**NONE**

intervention:

**NONE**

code:

**NOT AUTHORIZED**

Current status:

**READY_FOR_PRIMITIVE_INSPECTION_COLLECTION_FREEZE REVIEW**
