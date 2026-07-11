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
- **Rule:** Invariants MUST be enforced inside the aggregate; a single transaction MUST modify at most one aggregate instance. Operations that modify state SHOULD state their post-conditions explicitly — as in-code assertions, or as automated tests where the language cannot express them.
- **Refines:** none

### CORE-5: One repository per aggregate root
- **Rule:** Each aggregate root SHALL have one repository that returns fully hydrated aggregates; partial loads MUST NOT leak.
- **Refines:** none

### CORE-6: Domain events are past-tense, dispatched post-persistence
- **Rule:** Domain events MUST be named in past tense, MUST be immutable, and SHOULD carry a timestamp and the identity of the entities involved; they MUST be dispatched only after the aggregate is persisted. Events consumed within a single bounded context (domain events) MUST be distinguished from events published across context boundaries (integration events); integration events MUST be asynchronous and dispatched only after the originating transaction commits.
- **Refines:** none
- **Check:** a domain event class exposing a setter or mutable field → warn

### CORE-7: Domain layer free of framework/infra deps
- **Rule:** The domain layer MUST NOT import framework or infrastructure packages (dependency inversion).
- **Refines:** none
- **Check:** domain-layer file importing a framework/infra package → warn

### CORE-8: Ubiquitous language in code
- **Rule:** Code identifiers MUST match the Ubiquitous Language of their bounded context, and MUST describe effect and purpose rather than implementation mechanism. The language is scoped per bounded context — a single term MAY carry different meanings in different contexts — so identifiers MUST NOT be forced onto one global glossary once more than one context exists.
- **Refines:** none
- **Check:** a domain identifier containing an implementation/mechanism token (e.g. Sql, Http, Json, Impl, Cache, Manager, Helper, Util) → warn

### CORE-9: Reference other aggregates by identity
- **Rule:** An aggregate MUST reference another aggregate only by that aggregate's identity (an id value object), never by holding a direct object reference to the other root.
- **Refines:** none
- **Check:** an aggregate/entity field whose type is another aggregate root (rather than an `*Id` value object) → warn

### CORE-10: Cross-aggregate consistency is eventual
- **Rule:** Consistency across aggregate boundaries MUST be achieved eventually — by publishing domain events to asynchronous subscribers that each update one aggregate in its own transaction — never by modifying multiple aggregates synchronously in one transaction.
- **Refines:** none
- **Check:** more than one aggregate-root repository persisted (save/add) within a single transaction → warn

### CORE-11: Domain services are stateless
- **Rule:** A significant domain operation that is not a natural responsibility of an entity or value object SHALL be modeled as a stateless domain service in the domain layer, named in the Ubiquitous Language; a domain service MUST NOT hold mutable entity/aggregate state, and MUST be distinguished from an application service (which orchestrates transactions and holds no business rules).
- **Refines:** none
- **Check:** a domain service class holding mutable instance state (entity/aggregate fields) → warn

### CORE-12: Separate commands from queries
- **Rule:** Domain operations MUST separate commands from queries: a query method MUST NOT produce observable state changes, and a command method that mutates state SHOULD NOT return domain data. All value-object operations MUST be side-effect-free.
- **Refines:** none
- **Check:** a query-named method (get/is/has/find) that mutates state, or a value-object method returning void → warn

### CORE-13: Standalone domain classes
- **Rule:** Domain classes SHOULD minimize conceptual coupling to other domain types, depending only on the concepts essential to their responsibility, so each can be understood largely in isolation.
- **Refines:** none
- **Check:** a domain class whose distinct domain-type dependencies (efferent coupling) exceed a configured threshold → warn
