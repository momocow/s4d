<!-- Rule entry format:
### CORE-<n>: <title>
- **Rule:** <normative statement using SHALL/MUST>
- **Refines:** <rule-id | none>
- **Check:** <optional cheap automated signal>
-->

### CORE-1: Entity identity equality
- **Rule:** Entities MUST be considered equal by identity (id), never by reference or attribute values.
- **Refines:** none

### CORE-2: Value objects are immutable and id-less
- **Rule:** Value objects MUST have no identity, MUST be immutable, MUST validate on construction, and MUST compare by structural value.
- **Refines:** none
- **Check:** value-object class exposing a setter → warn

### CORE-3: Aggregate root is the sole entry point
- **Rule:** External code MUST reference an aggregate only via its root; internal entities MUST NOT be referenced from outside the boundary.
- **Refines:** none

### CORE-4: Invariants inside the boundary; one aggregate per transaction
- **Rule:** Invariants MUST be enforced inside the aggregate; a single transaction MUST modify at most one aggregate instance.
- **Refines:** none

### CORE-5: One repository per aggregate root
- **Rule:** Each aggregate root SHALL have one repository that returns fully hydrated aggregates; partial loads MUST NOT leak.
- **Refines:** none

### CORE-6: Domain events are past-tense, dispatched post-persistence
- **Rule:** Domain events MUST be named in past tense and dispatched only after the aggregate is persisted.
- **Refines:** none

### CORE-7: Domain layer free of framework/infra deps
- **Rule:** The domain layer MUST NOT import framework or infrastructure packages (dependency inversion).
- **Refines:** none
- **Check:** domain-layer file importing a framework/infra package → warn

### CORE-8: Ubiquitous language in code
- **Rule:** Code identifiers MUST match the design's Ubiquitous Language glossary.
- **Refines:** none
