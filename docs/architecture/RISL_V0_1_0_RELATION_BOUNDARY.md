# Relational Integrity & Stewardship Layer

## RISL v0.1.0 RelationBoundary

Document ID: RISL-V0.1.0-RB-001
Version: 0.1.0
Status: SEMANTIC_CANDIDATE

---

# Purpose

This document defines the bounded semantic candidate for:

RelationBoundary.

RelationBoundary represents:

one exact immutable scoped view
of
one supplied relational referent.

It preserves:

Relation Identity
≠
Boundary Identity.

No code is authorized.

---

# Core Architecture

A continuing relational referent is identified by:

relation_id.

One exact scoped representation of that relation is identified by:

boundary_id.

Therefore:

one relation_id

may be associated with:

multiple distinct boundary_id values.

Required:

Relation Identity
≠
Boundary Identity.

Required:

Boundary Change
≠
Historical Rewrite.

---

# Frozen Candidate Fields

RelationBoundary contains exactly:

1. boundary_id
2. relation_id
3. participant_ids
4. interaction_scope
5. temporal_scope
6. affected_ids

All six fields are required.

No additional field is currently authorized.

---

# boundary_id

boundary_id identifies:

one exact RelationBoundary record.

It does not establish:

- correctness;
- authority;
- ownership;
- legitimacy;
- priority;
- continuity.

boundary_id must be:

- an exact string;
- non-empty;
- non-whitespace;
- non-coercing.

No normalization.

---

# relation_id

relation_id identifies:

the supplied continuing relational referent.

It does not independently prove:

- continuity;
- legitimacy;
- ownership;
- relationship health;
- relationship persistence.

relation_id must be:

- an exact string;
- non-empty;
- non-whitespace;
- non-coercing.

Required:

Shared Relation ID
≠
Continuity Proven.

---

# participant_ids

participant_ids identifies:

the primary relational participants admitted into this exact boundary.

Representation:

tuple of exact strings.

Requirements:

- tuple required;
- minimum length 2;
- every member exact string;
- every member non-empty;
- every member non-whitespace;
- no duplicate identifiers;
- no coercion.

Lists are not accepted as tuple substitutes.

Sets are not accepted.

Arbitrary iterables are not accepted.

Required:

Repeated Reference
≠
Additional Participant.

---

# Participant Ordering

Tuple order is:

representational.

It does not establish:

- rank;
- authority;
- precedence;
- dominance.

For v0.1.0:

caller-supplied tuple order is preserved exactly.

Structural equality therefore includes:

tuple ordering.

Required:

Representation Order
≠
Authority Order.

No canonical sorting is performed.

---

# Participant Agency Boundary

participant_ids may reference:

- human persons;
- organizations;
- technical systems;
- institutions;
- ecological or other bounded relational entities.

Inclusion does not establish:

agency.

Required:

Participant Reference
≠
Agent Automatically.

Inclusion does not establish:

consent.

Required:

Included
≠
Consented.

---

# interaction_scope

interaction_scope identifies:

what interaction, dependency, exchange, shared condition, or connection is represented by the boundary.

It must be:

- exact string;
- non-empty;
- non-whitespace;
- non-coercing.

It is recorded but not:

- interpreted;
- normalized;
- classified;
- executed.

Required:

Same Participants
≠
Same Relation Automatically.

Required:

Relation Identity
≠
Interaction Scope.

---

# temporal_scope

temporal_scope records:

the represented temporal boundary relevant to this exact relation boundary.

It must be:

- exact string;
- non-empty;
- non-whitespace;
- non-coercing.

It may represent:

- open-ended scope;
- historical scope;
- project scope;
- event scope;
- current represented scope.

RISL v0.1.0 does not:

- parse timestamps;
- compare dates;
- determine currentness;
- calculate intervals;
- infer drift.

Required:

Temporal Scope
≠
Temporal Computation.

Required:

Temporal Scope
≠
Drift.

---

# affected_ids

affected_ids identifies:

materially affected parties or systems explicitly admitted into this exact boundary

that are not represented as primary participants.

Representation:

tuple of exact strings.

The field is:

REQUIRED.

The tuple may be:

EMPTY.

Each member must be:

- exact string;
- non-empty;
- non-whitespace;
- non-coercing.

Duplicates are prohibited.

Required:

Empty Affected Scope
≠
No Externality.

Required:

Affected
≠
Primary Participant.

---

# Primary / Affected Overlap

An exact identifier must not appear in both:

participant_ids

and:

affected_ids

within the same RelationBoundary.

Reason:

the two collections represent distinct relational positions.

For v0.1.0:

primary / affected overlap is:

INVALID INPUT.

Future multi-role semantics remain:

UNOPENED.

---

# Role Boundary

RelationBoundary does not contain:

participant role objects.

It does not classify a participant as:

- employer;
- employee;
- supplier;
- caregiver;
- authority;
- dependent;
- steward.

Role semantics remain:

UNOPENED.

Required:

Entity Identity
≠
Relational Role.

---

# Relation Form Boundary

RelationBoundary does not contain:

relation_form.

It does not classify the represented relation as:

- hierarchical;
- competitive;
- cooperative;
- transforming;
- separating;
- dependent.

These belong to later:

topology / relation-state semantics.

Required:

Boundary Representation
≠
Relation Topology.

---

# boundary_basis Boundary

RelationBoundary does not contain:

boundary_basis.

Reason:

a free-form justification field could be mistaken for:

authority;
legitimacy;
governed criterion.

Future provenance or boundary-basis semantics may be opened separately.

---

# Immutability

RelationBoundary is:

immutable.

Any change to:

- participants;
- interaction scope;
- temporal scope;
- affected scope;
- identifiers;

requires:

a new RelationBoundary record.

Required:

Boundary Revision
≠
Historical Mutation.

---

# Boundary Revision

A new boundary record does not automatically create:

a new relation.

Likewise:

shared relation_id

does not prove:

continuity.

Whether two boundaries represent:

continuity;
transformation;
separation;
replacement;

remains:

UNOPENED.

---

# Structural Equality

RelationBoundary equality is:

full structural equality.

Every field participates.

boundary_id alone does not determine equality.

Required:

Identity Field
≠
Whole Structural Equality.

---

# Hashability

Because RelationBoundary is immutable and contains immutable fields:

default frozen structural hashability is supported.

No custom hash semantics are authorized.

---

# Candidate Validation Rules

Construction must reject:

- non-string boundary_id;
- blank boundary_id;
- non-string relation_id;
- blank relation_id;
- non-tuple participant_ids;
- fewer than two participant_ids;
- duplicate participant_ids;
- non-string participant IDs;
- blank participant IDs;
- non-string interaction_scope;
- blank interaction_scope;
- non-string temporal_scope;
- blank temporal_scope;
- non-tuple affected_ids;
- duplicate affected_ids;
- non-string affected IDs;
- blank affected IDs;
- participant / affected identifier overlap.

Structural invalidity is:

INVALID INPUT.

Required:

Structural Invalidity
≠
Relational Compromise.

Required:

Structural Invalidity
≠
Epistemic Uncertainty.

---

# Cross-Domain Boundary

RelationBoundary supports bounded representation across:

- human relations;
- organizations;
- institutions;
- technical systems;
- ecological systems;
- shared infrastructure;
- shared spaces.

Required:

Shared Boundary Structure
≠
Identical Ontology.

---

# Consent Boundary

RelationBoundary does not determine:

consent.

Participant inclusion records:

boundary membership for inspection only.

Required:

Inspection Membership
≠
Consent.

Agency remains:

independently inspectable.

---

# Externality Boundary

affected_ids records:

admitted affected parties / systems.

It does not establish:

Externality.COMPROMISED.

Likewise:

an empty affected_ids tuple

does not establish:

absence of externalities.

Required:

Affected Scope
≠
Externality Finding.

---

# Continuity Boundary

RelationBoundary does not determine:

- relational continuity;
- minimum viable relation;
- transformation;
- rupture;
- healthy separation;
- restoration.

Required:

RelationBoundary
≠
Relation Continuity State.

---

# Reality Contact Boundary

A structurally valid RelationBoundary does not prove:

that the represented relation corresponds to reality.

Required:

Well-Formed Boundary
≠
Reality Contact.

Reality Contact remains:

UNOPENED.

---

# Authority Boundary

RelationBoundary creates:

no authority.

It does not establish:

- ownership;
- permission;
- control;
- moral standing;
- priority;
- right to include;
- right to exclude.

Authority:

NONE.

---

# Intervention Boundary

RelationBoundary does not authorize:

- participation;
- exclusion;
- forced continuation;
- forced exit;
- repair;
- punishment;
- intervention.

Intervention:

NONE.

---

# Candidate Semantic Architecture

relation_id
    │
    ├── RelationBoundary A
    │     boundary_id
    │
    ├── RelationBoundary B
    │     boundary_id
    │
    └── RelationBoundary C
          boundary_id

Each boundary preserves:

one exact scoped representation

without rewriting:

prior boundaries.

---

# Primitive Inspection Dependency

Future PrimitiveInspectionResult must identify:

relation_id

and:

boundary_id.

Reason:

relation_id identifies:

the continuing relational referent.

boundary_id identifies:

the exact boundary under which the primitive finding was made.

Required:

Primitive Finding
must remain traceable to
Exact Boundary.

This requires:

an explicit dependency alignment amendment

before executable PrimitiveInspectionResult semantics are implemented.

---

# Semantic Candidate Disposition

RelationBoundary:

**SUPPORTED**

Fields:

**boundary_id / relation_id / participant_ids / interaction_scope / temporal_scope / affected_ids**

All six fields:

**REQUIRED**

boundary_id:

**EXACT REQUIRED STRING**

relation_id:

**EXACT REQUIRED STRING**

participant_ids:

**EXACT TUPLE / MINIMUM 2 / DISTINCT**

interaction_scope:

**EXACT REQUIRED STRING**

temporal_scope:

**EXACT REQUIRED OPAQUE STRING**

affected_ids:

**EXACT TUPLE / EMPTY ALLOWED / DISTINCT**

primary / affected overlap:

**INVALID INPUT**

participant roles:

**UNOPENED**

relation_form:

**EXCLUDED**

boundary_basis:

**EXCLUDED**

immutability:

**REQUIRED**

structural equality:

**REQUIRED**

hashability:

**SUPPORTED**

boundary revision:

**NEW RECORD**

shared relation_id:

**DOES NOT PROVE CONTINUITY**

transformation:

**UNOPENED**

continuity:

**UNOPENED**

healthy separation:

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

**READY_FOR_RELATIONBOUNDARY_FREEZE REVIEW**
