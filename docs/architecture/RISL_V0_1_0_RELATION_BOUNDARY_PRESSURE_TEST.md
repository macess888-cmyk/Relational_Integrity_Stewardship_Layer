# Relational Integrity & Stewardship Layer

## RISL v0.1.0 RelationBoundary — Pressure Test

Document ID: RISL-V0.1.0-RB-PT-001
Version: 0.1.0
Status: PRESSURE_TEST

---

# Purpose

This document pressure-tests the candidate RelationBoundary semantics.

The goal is to determine the minimum structure required to represent:

one exact bounded view
of
one continuing relational referent

without collapsing:

- relation identity;
- boundary identity;
- participant identity;
- relational role;
- affected systems;
- interaction scope;
- temporal scope;
- relation topology;
- continuity;
- authority.

No code is authorized.

---

# Pressure 1 — Relation Identity vs Boundary Identity

Should relation_id and boundary_id be distinct?

Yes.

relation_id identifies:

the continuing relational referent.

boundary_id identifies:

one exact scoped representation of that relation.

This permits:

same relation
+
different boundaries

without:

rewriting historical scope.

Required:

Relation Identity
≠
Boundary Identity.

Disposition:

**TWO_LEVEL_IDENTITY_REQUIRED**

---

# Pressure 2 — Why relation_id Alone Is Insufficient

Suppose one continuing relation changes:

- participants;
- interaction scope;
- temporal scope;
- admitted affected systems.

If relation_id alone identifies both:

the relation

and:

the exact inspected boundary,

then changing scope risks overwriting historical meaning.

Disposition:

**RELATION_ID_ALONE_INSUFFICIENT_FOR EXACT BOUNDARY**

---

# Pressure 3 — Why boundary_id Alone Is Insufficient

If every scoped boundary receives only:

boundary_id

without a continuing:

relation_id,

RISL cannot safely represent:

multiple boundaries belonging to the same continuing relation.

That would weaken future:

- transformation;
- drift;
- continuity;
- separation;
- provenance.

Disposition:

**BOUNDARY_ID_ALONE_INSUFFICIENT_FOR CONTINUITY**

---

# Pressure 4 — Boundary Revision

A RelationBoundary must be immutable.

Changing:

- participant set;
- interaction scope;
- temporal scope;
- affected scope;

creates:

a new boundary record.

It must not mutate:

the prior boundary.

Required:

Boundary Revision
≠
Historical Rewrite.

Disposition:

**IMMUTABLE_BOUNDARY_REQUIRED**

---

# Pressure 5 — New Boundary vs New Relation

Does every boundary change create:

a new relation_id?

No.

A changed boundary may represent:

the same continuing relation.

Example:

collaboration
at period A

and:

the same collaboration
at period B.

Whether a changed relation should receive:

a new relation_id

belongs to future continuity / transformation semantics.

RelationBoundary itself must not decide this automatically.

Disposition:

**BOUNDARY_CHANGE_DOES_NOT_AUTOMATICALLY_CREATE_NEW_RELATION**

---

# Pressure 6 — Explicit Participant Set

Every boundary requires:

an explicit participant set.

Reason:

a relation cannot be bounded if the represented sides are unknown.

The set must contain:

at least two distinguishable relational positions.

Disposition:

**EXPLICIT_PARTICIPANT_SET_REQUIRED**

---

# Pressure 7 — Must All Participants Be Agents?

No.

A relation may include:

agentic participants

and:

affected non-agent systems.

Examples:

- industry ↔ watershed;
- activity ↔ ecosystem;
- organization ↔ shared infrastructure.

Required:

Participant Reference
≠
Agent Automatically.

Disposition:

**NON_AGENT PARTICIPATION SUPPORTED**

---

# Pressure 8 — Participant vs Affected System

Should primary participants and affected systems use one undifferentiated set?

No.

Doing so may falsely imply:

equal role;
agency;
consent;
decision participation.

The architecture should distinguish:

primary relational participants

from:

admitted affected systems / parties.

Required:

Affected
≠
Primary Participant.

Disposition:

**PRIMARY PARTICIPANT / AFFECTED-SCOPE DISTINCTION REQUIRED**

---

# Pressure 9 — Participant Roles

Are roles required in v0.1.0?

Not necessarily as a universal structured model.

Participant identity and role are clearly distinct.

However:

a full role ontology would introduce substantial semantics.

For v0.1.0, participant references may remain:

exact identifiers

while explicit role structure remains:

UNOPENED.

Disposition:

**PARTICIPANT ROLE MODEL DEFERRED**

Required:

Entity Identity
≠
Relational Role.

---

# Pressure 10 — Same Participant in Multiple Roles

Must the architecture eventually support one participant holding multiple roles?

Yes.

Examples:

one organization may be both:

supplier

and:

employer

within different relation boundaries.

Therefore no future role model may assume:

one participant
=
one universal role.

Disposition:

**MULTI_ROLE COMPATIBILITY REQUIRED**

---

# Pressure 11 — Interaction Scope

interaction_scope is required.

Reason:

the same participants may participate in multiple distinct relations.

Example:

A and B may simultaneously have:

- commercial relation;
- employment relation;
- shared property relation;
- research collaboration.

Required:

Same Participants
≠
Same Relation Automatically.

Disposition:

**INTERACTION_SCOPE_REQUIRED**

---

# Pressure 12 — interaction_scope Representation

Can interaction_scope remain:

an exact required string

for v0.1.0?

Yes.

A universal interaction ontology is not yet justified.

The field may record:

the exact represented interaction scope

without:

interpreting;
normalizing;
executing;
classifying it.

Disposition:

**INTERACTION_SCOPE_EXACT_STRING_SUPPORTED**

---

# Pressure 13 — Temporal Scope Required?

Yes.

Without temporal scope:

two boundaries with identical participants and interaction descriptions but different periods may be indistinguishable.

Temporal scope is necessary for:

historical traceability.

Disposition:

**TEMPORAL_SCOPE_REQUIRED**

---

# Pressure 14 — Executable Time Semantics?

Should v0.1.0 require timestamps, datetime ranges, or clock interpretation?

No.

That would prematurely open:

temporal execution;
drift;
continuity timing;
currentness.

A bounded opaque representation is safer.

Candidate:

temporal_scope

as:

exact non-empty string.

Required:

Temporal Scope
≠
Temporal Computation.

Disposition:

**OPAQUE TEMPORAL_SCOPE SUPPORTED**

---

# Pressure 15 — Open-Ended Relations

Can an opaque temporal_scope represent:

open-ended;
current;
historical;
project-bounded;
event-bounded

relations?

Yes.

The field records the represented temporal scope.

It does not interpret it.

Disposition:

**OPEN_ENDED RELATIONS SUPPORTED WITHOUT EXECUTABLE END TIME**

---

# Pressure 16 — Affected Scope

Is affected_scope required for every boundary?

Yes as a field.

But:

it may be empty.

Reason:

the distinction between:

no affected systems admitted

and:

affected-scope field absent

should remain explicit.

Required:

Empty Affected Scope
≠
Unknown Affected Scope Automatically.

Disposition:

**AFFECTED_SCOPE_FIELD_REQUIRED / EMPTY ALLOWED**

---

# Pressure 17 — Does Empty affected_scope Mean No Externalities?

No.

An empty affected scope means:

no affected party/system is explicitly admitted in this boundary record.

It does not establish:

no externalities exist.

Required:

No Admitted Affected System
≠
No Externality.

Disposition:

**EMPTY AFFECTED_SCOPE NON-DETERMINATIVE**

---

# Pressure 18 — affected_scope Representation

Should affected_scope initially be:

a tuple of exact participant/system identifiers?

Yes.

This is sufficient to preserve:

bounded admission

without creating:

a universal affected-system ontology.

Disposition:

**AFFECTED_SCOPE IDENTIFIER TUPLE SUPPORTED**

---

# Pressure 19 — Participant Representation

Should primary participants initially be:

a tuple of exact identifiers?

Yes.

This supports:

- plurality;
- deterministic equality;
- bounded membership;
- non-human references;

without inventing:

participant classes or authority.

Minimum length:

2.

Disposition:

**PARTICIPANT IDENTIFIER TUPLE SUPPORTED**

---

# Pressure 20 — Participant Ordering

Does tuple order establish:

rank;
priority;
authority?

No.

If tuple representation is used:

ordering is representational only unless explicitly modeled elsewhere.

However:

tuple structural equality means order would matter technically.

Should participant order be semantically meaningful?

Probably not.

Therefore canonical ordering or set-like representation requires consideration.

A frozenset would remove accidental ordering but loses duplicate detection transparency and deterministic presentation ordering.

Candidate strongest approach:

tuple
+
require caller-supplied exact order
+
explicitly state order creates no authority.

Disposition:

**PARTICIPANT ORDER NON-AUTHORITATIVE**

Exact equality semantics:

PRESSURE TESTED / ACCEPTABLE FOR v0.1.0 if frozen explicitly.

---

# Pressure 21 — Duplicate Participant IDs

Should duplicates be allowed?

No.

A boundary participant set must contain:

distinct participant references.

Required:

Repeated Reference
≠
Additional Participant.

Disposition:

**DUPLICATE PRIMARY PARTICIPANTS PROHIBITED**

---

# Pressure 22 — Duplicate Affected IDs

Should duplicate affected-scope identifiers be allowed?

No.

Duplicates add no semantic information.

Disposition:

**DUPLICATE AFFECTED REFERENCES PROHIBITED**

---

# Pressure 23 — Participant Also in affected_scope

Can one identifier appear as both:

primary participant

and:

affected scope?

Generally no for the same exact boundary representation.

Reason:

the categories represent different participation positions.

Allowing overlap would create ambiguity.

If one entity occupies both positions materially:

the boundary should represent that explicitly through a later role model rather than duplicate identity across categories.

Disposition:

**PRIMARY / AFFECTED OVERLAP PROHIBITED IN v0.1.0**

---

# Pressure 24 — Relation Form

Should relation_form be included?

No.

Relation form such as:

- hierarchical;
- competitive;
- transforming;
- separating;

already approaches:

topology and relation-state semantics.

Including it now risks premature classification.

Disposition:

**RELATION_FORM EXCLUDED FROM v0.1.0 BOUNDARY**

---

# Pressure 25 — boundary_basis

Is boundary_basis required?

Not for the minimal structural boundary.

It could explain why a scope was selected.

But without a governed basis model it becomes:

free-form reasoning

that may be mistaken for:

authority.

Traceability can later be added separately.

Disposition:

**BOUNDARY_BASIS EXCLUDED FROM MINIMAL v0.1.0 MODEL**

---

# Pressure 26 — Minimum Candidate Fields

Strongest minimal RelationBoundary structure:

1. boundary_id
2. relation_id
3. participant_ids
4. interaction_scope
5. temporal_scope
6. affected_ids

All six fields are required.

affected_ids may be:

empty.

participant_ids must contain:

at least two distinct identifiers.

---

# Pressure 27 — Identity String Semantics

boundary_id

relation_id

interaction_scope

temporal_scope

should be:

- exact strings;
- non-empty;
- non-whitespace;
- non-coercing.

No normalization.

Disposition:

**EXACT REQUIRED STRING SEMANTICS**

---

# Pressure 28 — Participant / Affected Identifier Semantics

Each identifier should be:

- exact string;
- non-empty;
- non-whitespace;
- non-coercing.

Collections should reject:

- lists where immutable tuple is required;
- sets;
- dictionaries;
- arbitrary iterables;
- coercion.

Disposition:

**EXACT IMMUTABLE IDENTIFIER COLLECTIONS**

---

# Pressure 29 — Boundary Immutability

RelationBoundary must be:

immutable.

Reason:

historical scope must remain reproducible.

Changes require:

a new boundary record.

Disposition:

**IMMUTABILITY REQUIRED**

---

# Pressure 30 — Boundary Equality

Equality should use:

full structural equality.

boundary_id alone should not define equality.

Required:

Identity Field
≠
Whole Structural Equality.

Disposition:

**FULL STRUCTURAL EQUALITY REQUIRED**

---

# Pressure 31 — Hashability

If all fields are immutable:

RelationBoundary should be hashable.

No custom hash appears necessary.

Disposition:

**DEFAULT FROZEN HASHABILITY SUPPORTED**

---

# Pressure 32 — Primitive Inspection Reference

Should PrimitiveInspectionResult reference:

relation_id only?

No.

That identifies the relational referent but not:

the exact boundary under which the finding was made.

Should it reference:

boundary_id only?

Also insufficient for convenient relation lineage.

Strongest architecture:

PrimitiveInspectionResult eventually references:

both:

relation_id

and:

boundary_id.

Disposition:

**PRIMITIVE INSPECTION SHOULD REFERENCE BOTH**

---

# Pressure 33 — Does This Reopen Frozen Primitive Outcome Semantics?

Yes, this requires an explicit dependency alignment.

The frozen candidate currently requires:

relation_id.

Adding:

boundary_id

must not be silent.

Required next action before code:

create a bounded alignment amendment / dependency note explicitly adding:

boundary_id

to the future executable PrimitiveInspectionResult shape.

Disposition:

**EXPLICIT UPSTREAM ALIGNMENT REQUIRED**

---

# Pressure 34 — Does boundary_id Create Authority?

No.

boundary_id identifies:

one scoped representation.

It does not establish:

- correctness;
- ownership;
- legitimacy;
- authority;
- priority.

Required:

Boundary Identity
≠
Boundary Authority.

Disposition:

**BOUNDARY_ID NON-AUTHORITATIVE**

---

# Pressure 35 — Transformation

Does RelationBoundary determine whether a changed boundary represents:

transformation?

No.

It only preserves:

the changed scope.

Transformation semantics remain:

UNOPENED.

Disposition:

**TRANSFORMATION UNOPENED**

---

# Pressure 36 — Continuity

Does shared relation_id prove:

the relation truly remained continuous?

No.

Shared relation_id records:

the supplied continuity referent.

It does not independently verify:

continuity.

Required:

Shared Relation ID
≠
Continuity Proven.

Disposition:

**CONTINUITY UNOPENED**

---

# Pressure 37 — Healthy Separation

Does a final boundary indicate:

healthy separation?

No.

Healthy separation requires:

future relation-state semantics.

Disposition:

**HEALTHY SEPARATION UNOPENED**

---

# Pressure 38 — Reality Contact

Does a well-formed RelationBoundary prove:

the represented relation corresponds to reality?

No.

Required:

Well-Formed Boundary
≠
Reality Contact.

Disposition:

**REALITY CONTACT UNOPENED**

---

# Pressure 39 — Consent

Does inclusion in participant_ids prove:

consent?

No.

Required:

Included
≠
Consented.

Agency remains:

an independently inspected primitive.

Disposition:

**CONSENT NOT INFERRED**

---

# Pressure 40 — Authority and Intervention

RelationBoundary creates:

no authority.

It does not authorize:

- participation;
- exclusion;
- continuation;
- separation;
- repair;
- punishment;
- control.

Disposition:

**AUTHORITY NONE**

**INTERVENTION NONE**

---

# Strongest Candidate Architecture

Relation
identified by:

relation_id

has one or more immutable scoped boundaries:

RelationBoundary
- boundary_id
- relation_id
- participant_ids
- interaction_scope
- temporal_scope
- affected_ids

Each downstream primitive inspection should eventually reference:

relation_id
+
boundary_id

so its result remains attached to:

the continuing relation

and:

the exact inspected boundary.

---

# Pressure-Test Disposition

RelationBoundary:

**SUPPORTED**

Two-level identity:

**REQUIRED**

boundary_id:

**REQUIRED**

relation_id:

**REQUIRED**

participant_ids:

**REQUIRED**

minimum participant count:

**2**

duplicate participant IDs:

**PROHIBITED**

affected_ids:

**REQUIRED FIELD / EMPTY ALLOWED**

duplicate affected IDs:

**PROHIBITED**

primary/affected overlap:

**PROHIBITED FOR v0.1.0**

interaction_scope:

**REQUIRED / EXACT STRING**

temporal_scope:

**REQUIRED / OPAQUE EXACT STRING**

relation_form:

**EXCLUDED**

boundary_basis:

**EXCLUDED**

participant role model:

**DEFERRED**

immutability:

**REQUIRED**

full structural equality:

**REQUIRED**

hashability:

**SUPPORTED**

boundary revision:

**NEW BOUNDARY RECORD**

shared relation_id:

**DOES NOT PROVE CONTINUITY**

primitive inspection relation reference:

**relation_id + boundary_id REQUIRED FUTURE ALIGNMENT**

transformation:

**UNOPENED**

continuity:

**UNOPENED**

minimum viable relation:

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

**READY_FOR_RELATIONBOUNDARY_SEMANTIC_DESIGN**
