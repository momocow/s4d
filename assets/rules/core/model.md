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
