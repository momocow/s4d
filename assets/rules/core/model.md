### CORE-1: Entity identity equality
- **Rule:** Entities MUST be considered equal by identity (id), never by reference or attribute values.
- **Refines:** none

### CORE-2: Value objects are immutable and id-less
- **Rule:** Value objects MUST have no identity, MUST be immutable, MUST validate on construction, and MUST compare by structural value.
- **Refines:** none
- **Check:** value-object class exposing a setter → warn

### CORE-11: Domain services are stateless
- **Rule:** A significant domain operation that is not a natural responsibility of an entity or value object SHALL be modeled as a stateless domain service in the domain layer, named in the Ubiquitous Language; a domain service MUST NOT hold mutable entity/aggregate state, and MUST be distinguished from an application service (which orchestrates transactions and holds no business rules).
- **Refines:** none
- **Check:** a domain service class holding mutable instance state (entity/aggregate fields) → warn

### CORE-14: Domain objects reject invalid state at construction
- **Rule:** Entities and aggregates MUST enforce their invariants at creation, rejecting any attempt to construct them into a state that violates those invariants, so a domain object never exists in an invalid state. (Value objects are covered by CORE-2.)
- **Refines:** none
- **Check:** an entity/aggregate constructor or factory that assigns its fields with no invariant guard → warn
