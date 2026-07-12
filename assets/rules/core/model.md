### ENT-1: Entity identity equality
- **Rule:** Entities MUST be considered equal by identity (id), never by reference or attribute values.
- **Refines:** none

### ENT-2: Entity rejects invalid state at construction
- **Rule:** An entity MUST enforce its invariants at creation, rejecting any attempt to construct it into a state that violates those invariants, so it never exists in an invalid state.
- **Refines:** none
- **Check:** an entity constructor or factory that assigns its fields with no invariant guard → warn

### VO-1: Value objects have no identity
- **Rule:** Value objects MUST have no identity.
- **Refines:** none

### VO-2: Value objects are immutable
- **Rule:** Value objects MUST be immutable.
- **Refines:** none
- **Check:** value-object class exposing a setter → warn

### VO-3: Value objects validate on construction
- **Rule:** Value objects MUST validate on construction, rejecting invalid input.
- **Refines:** none

### VO-4: Value objects compare by structural value
- **Rule:** Value objects MUST compare by structural value, not by identity.
- **Refines:** none

### SVC-1: Domain services are stateless
- **Rule:** A significant domain operation that is not a natural responsibility of an entity or value object SHALL be modeled as a stateless domain service in the domain layer, named in the Ubiquitous Language; a domain service MUST NOT hold mutable entity/aggregate state, and MUST be distinguished from an application service (which orchestrates transactions and holds no business rules).
- **Refines:** none
- **Check:** a domain service class holding mutable instance state (entity/aggregate fields) → warn
