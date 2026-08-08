# Relational Integrity & Stewardship Layer

## RISL v0.1.0 RelationBoundary — Semantic Freeze

Document ID: RISL-V0.1.0-RB-FREEZE-001
Version: 0.1.0
Status: SEMANTIC_FREEZE

---

# Purpose

This document freezes the bounded semantic contract for:

RelationBoundary.

RelationBoundary represents:

one exact immutable scoped representation

of:

one supplied relational referent.

The frozen architecture preserves:

Relation Identity
≠
Boundary Identity

Boundary Representation
≠
Relation Topology

Boundary Membership
≠
Consent

Shared Relation ID
≠
Continuity Proven

Well-Formed Boundary
≠
Reality Contact.

No executable code is authorized by this document.

---

# Frozen Identity Architecture

RISL freezes two distinct identities:

relation_id

and:

boundary_id.

relation_id identifies:

the supplied relational referent.

boundary_id identifies:

one exact scoped representation of that referent.

One relation_id may be associated with:

multiple boundary_id values.

Required:

Relation Identity
≠
Boundary Identity.

---

# Historical Preservation

A change in boundary scope requires:

a new RelationBoundary record.

Existing boundaries must not be silently modified.

Required:

Boundary Revision
≠
Historical Rewrite.

A new boundary does not automatically establish:

a new relation.

A shared relation_id does not independently establish:

continuity.

---

# Frozen Field Set

RelationBoundary contains exactly six fields:

1. boundary_id
2. relation_id
3. participant_ids
4. interaction_scope
5. temporal_scope
6. affected_ids

All six fields are required.

No additional fields are authorized in v0.1.0 RelationBoundary.

---

# boundary_id

boundary_id identifies:

one exact RelationBoundary record.

It must be:

- a string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

No normalization is authorized.

boundary_id does not establish:

- correctness;
- legitimacy;
- ownership;
- authority;
- priority;
- continuity.

Required:

Boundary Identity
≠
Boundary Authority.

---

# relation_id

relation_id identifies:

the supplied relational referent associated with the boundary.

It must be:

- a string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

No normalization is authorized.

relation_id does not establish:

- continuity;
- legitimacy;
- ownership;
- health;
- persistence;
- authority.

Required:

Shared Relation ID
≠
Continuity Proven.

---

# participant_ids

participant_ids represents:

the primary relational participants admitted into the exact boundary.

Representation:

tuple of strings.

Requirements:

- tuple required;
- minimum length: 2;
- every member must be a string;
- every member must be exact;
- every member must be non-empty;
- every member must be non-whitespace;
- duplicates prohibited;
- coercion prohibited.

The following are not accepted as substitutes:

- list;
- set;
- dictionary;
- arbitrary iterable.

Required:

Repeated Reference
≠
Additional Participant.

---

# Participant Ordering

Caller-supplied tuple order is preserved exactly.

Tuple ordering participates in:

structural equality.

Ordering does not establish:

- rank;
- authority;
- precedence;
- dominance.

Required:

Representation Order
≠
Authority Order.

Canonical sorting:

NOT AUTHORIZED.

---

# Participant Ontology Boundary

participant_ids may reference bounded entities including:

- human persons;
- organizations;
- institutions;
- technical systems;
- ecological entities;
- other explicitly identified relational entities.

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

the exact represented interaction, dependency, exchange, connection, or shared condition in scope.

It must be:

- a string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

interaction_scope is recorded but not:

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

the represented temporal boundary associated with this exact RelationBoundary.

It must be:

- a string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

It remains:

OPAQUE.

RISL v0.1.0 does not:

- parse timestamps;
- compare dates;
- calculate intervals;
- determine currentness;
- infer drift;
- establish chronology.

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

affected_ids represents:

materially affected parties or systems explicitly admitted into the boundary

that are not represented as primary participants.

Representation:

tuple of strings.

The field is:

REQUIRED.

The tuple may be:

EMPTY.

Each member must be:

- a string;
- exact;
- non-empty;
- non-whitespace;
- non-coercing.

Duplicates are:

PROHIBITED.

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

The same exact identifier must not appear in both:

participant_ids

and:

affected_ids

within the same RelationBoundary.

For RISL v0.1.0 such overlap is:

INVALID INPUT.

Future multi-role semantics remain:

UNOPENED.

---

# Participant Roles

RelationBoundary does not contain:

participant-role semantics.

It does not classify participants as:

- employer;
- employee;
- supplier;
- dependent;
- caregiver;
- steward;
- authority;
- subordinate.

Required:

Entity Identity
≠
Relational Role.

Participant role semantics:

UNOPENED.

---

# Relation Form

RelationBoundary does not contain:

relation_form.

It does not classify a relation as:

- cooperative;
- competitive;
- hierarchical;
- dependent;
- transforming;
- separating;
- ruptured.

Required:

Boundary Representation
≠
Relation Topology.

Relation topology:

UNOPENED.

---

# boundary_basis

RelationBoundary does not contain:

boundary_basis.

No free-form justification field is authorized in the v0.1.0 minimal model.

Future provenance or boundary-basis semantics may be opened separately.

---

# Immutability

RelationBoundary is:

IMMUTABLE.

Any change to:

- boundary_id;
- relation_id;
- participant_ids;
- interaction_scope;
- temporal_scope;
- affected_ids;

creates:

a new record.

Required:

Boundary Revision
≠
Historical Mutation.

---

# Structural Equality

Equality is:

full structural equality.

All six fields participate.

boundary_id alone does not determine equality.

Required:

Identity Field
≠
Whole Structural Equality.

---

# Hashability

RelationBoundary is intended to be:

hashable

through frozen structural semantics.

No custom hash semantics are authorized.

---

# Frozen Validation Contract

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
- participant / affected overlap.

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

# Externality Boundary

affected_ids records:

admitted affected parties or systems.

It does not establish:

an Externality primitive finding.

Required:

Affected Scope
≠
Externality Finding.

An empty affected_ids tuple does not establish:

absence of externality.

---

# Consent Boundary

participant inclusion records:

inspection-boundary membership only.

It does not establish:

consent.

Required:

Inspection Membership
≠
Consent.

Agency remains:

independently inspectable.

---

# Cross-Domain Boundary

The RelationBoundary structure may represent bounded relations involving:

- humans;
- organizations;
- institutions;
- technical systems;
- ecological systems;
- infrastructure;
- shared spaces.

Required:

Shared Boundary Structure
≠
Identical Ontology.

---

# Continuity Boundary

RelationBoundary does not determine:

- relational continuity;
- transformation;
- replacement;
- rupture;
- minimum viable relation;
- healthy separation;
- restoration.

Required:

RelationBoundary
≠
Relation Continuity State.

Continuity semantics:

UNOPENED.

---

# Transformation Boundary

A changed RelationBoundary may belong to:

the same relation_id

without automatically proving:

transformation.

Likewise:

a changed boundary does not automatically prove:

continuity.

Transformation semantics:

UNOPENED.

---

# Reality Contact Boundary

A valid RelationBoundary records:

a bounded representation.

It does not prove:

that the represented relation corresponds to reality.

Required:

Well-Formed Boundary
≠
Reality Contact.

Reality Contact:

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
- right to exclude;
- right to continue;
- right to terminate.

Authority:

NONE.

---

# Intervention Boundary

RelationBoundary does not authorize:

- participation;
- exclusion;
- forced continuation;
- forced separation;
- repair;
- punishment;
- remediation;
- intervention.

Intervention:

NONE.

---

# Primitive Inspection Alignment

The aligned future PrimitiveInspectionResult structure must contain:

1. inspection_id
2. boundary_id
3. relation_id
4. primitive
5. criterion_id
6. evidence_state
7. criterion_outcome
8. finding

This alignment is:

STRUCTURAL ONLY.

The added:

boundary_id

provides traceability to:

the exact RelationBoundary under which the primitive finding was produced.

Required:

Relation Reference
≠
Boundary Reference.

---

# Alignment Preservation

Adding boundary_id changes none of the frozen:

- Evidence State vocabulary;
- Primitive Criterion Outcome vocabulary;
- Primitive Inspection Finding vocabulary;
- criterion-to-finding mapping;
- non-compensation semantics.

Criterion evaluation remains:

EXTERNAL.

---

# Historical Inspection Preservation

An earlier primitive finding remains bound to:

its exact boundary_id.

A later boundary must not retroactively redefine:

the earlier inspection scope.

Required:

Later Boundary
≠
Earlier Inspection Scope.

---

# Frozen Semantic Architecture

relation_id
    │
    ├── RelationBoundary
    │      boundary_id A
    │
    ├── RelationBoundary
    │      boundary_id B
    │
    └── RelationBoundary
           boundary_id C

Each RelationBoundary is:

- explicit;
- immutable;
- structurally inspectable;
- non-authoritative.

Future primitive findings bind to:

relation_id
+
boundary_id.

---

# Semantic Freeze Disposition

RelationBoundary:

**FROZEN**

Field count:

**6**

boundary_id:

**FROZEN / REQUIRED**

relation_id:

**FROZEN / REQUIRED**

participant_ids:

**FROZEN / REQUIRED / TUPLE / MINIMUM 2 / DISTINCT**

participant ordering:

**REPRESENTATIONAL / STRUCTURALLY SIGNIFICANT / NON-AUTHORITATIVE**

interaction_scope:

**FROZEN / REQUIRED / EXACT STRING**

temporal_scope:

**FROZEN / REQUIRED / OPAQUE EXACT STRING**

affected_ids:

**FROZEN / REQUIRED / TUPLE / EMPTY ALLOWED / DISTINCT**

primary / affected overlap:

**INVALID INPUT**

participant roles:

**UNOPENED**

relation_form:

**EXCLUDED**

boundary_basis:

**EXCLUDED**

immutability:

**FROZEN / REQUIRED**

structural equality:

**FROZEN / REQUIRED**

hashability:

**SUPPORTED**

boundary revision:

**NEW RECORD**

shared relation_id:

**DOES NOT PROVE CONTINUITY**

PrimitiveInspectionResult boundary_id alignment:

**FROZEN FOR FUTURE EXECUTABLE DESIGN**

continuity:

**UNOPENED**

transformation:

**UNOPENED**

minimum viable relation:

**UNOPENED**

healthy separation:

**UNOPENED**

relation topology:

**UNOPENED**

reality contact:

**UNOPENED**

authority:

**NONE**

intervention:

**NONE**

code:

**NOT YET AUTHORIZED**

Current status:

**RELATIONBOUNDARY SEMANTICS FROZEN / READY FOR EXECUTABLE-SCOPE DECISION**
