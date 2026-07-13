### ENT-1: Entity identity equality
- **Rule:** Entities MUST be considered equal by identity (id), never by reference or attribute values.
- **Severity:** info
- **Refines:** none
- **Source:** Evans, *DDD* ch.5 "Entities (a.k.a. Reference Objects)" (identity, not attributes)

### ENT-2: Entity rejects invalid state at construction
- **Rule:** An entity MUST enforce its invariants at creation, rejecting any attempt to construct it into a state that violates those invariants, so it never exists in an invalid state.
- **Severity:** warn
- **Refines:** none
- **Check:** an entity constructor or factory that assigns its fields with no invariant guard → warn
- **Source:** "Always-valid domain model" — Vernon, *Implementing DDD* ch.5 "Entities" (Validation, p.208); Evans "Assertions" supple-design pattern (*DDD* ch.10)

### VO-1: Value objects have no identity
- **Rule:** Value objects MUST have no identity.
- **Severity:** info
- **Refines:** none
- **Source:** Evans, *DDD* ch.5 "Value Objects" (no conceptual identity)

### VO-2: Value objects are immutable
- **Rule:** Value objects MUST be immutable.
- **Severity:** error
- **Refines:** none
- **Check:** value-object class exposing a setter → warn
- **Source:** Evans, *DDD* ch.5 "Value Objects" (immutable once created)

### VO-3: Value objects validate on construction
- **Rule:** Value objects MUST validate on construction, rejecting invalid input.
- **Severity:** warn
- **Refines:** none
- **Check:** a value-object constructor or factory that assigns its fields with no validation guard → warn
- **Source:** Self-validating value object — Evans, *DDD* ch.5; Evans "Assertions" (*DDD* ch.10)

### VO-4: Value objects compare by structural value
- **Rule:** Value objects MUST compare by structural value, not by identity.
- **Severity:** info
- **Refines:** none
- **Source:** Evans, *DDD* ch.5 "Value Objects" (equality by attribute value)

### SVC-1: Domain services are stateless
- **Rule:** A significant domain operation that is not a natural responsibility of an entity or value object SHALL be modeled as a stateless domain service in the domain layer, named in the Ubiquitous Language; a domain service MUST NOT hold mutable entity/aggregate state, and MUST be distinguished from an application service (which orchestrates transactions and holds no business rules).
- **Severity:** warn
- **Refines:** none
- **Check:** a domain service class holding mutable instance state (entity/aggregate fields) → warn
- **Source:** Evans, *DDD* ch.5 "Services" (stateless, named in the ubiquitous language); Fowler, "AnemicDomainModel" / EvansClassification
