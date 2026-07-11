<!-- Rule entry format:
### CORE-<n>: <title>
- **Rule:** <normative statement using SHALL/MUST>
- **Refines:** <rule-id | none>
- **Check:** <optional cheap automated signal>
-->

### CORE-3: Aggregate root is the sole entry point
- **Rule:** External code MUST reference an aggregate only via its root; internal entities MUST NOT be referenced from outside the boundary.
- **Refines:** none

### CORE-4: Invariants inside the boundary; one aggregate per transaction
- **Rule:** Invariants MUST be enforced inside the aggregate; a single transaction MUST modify at most one aggregate instance. Operations that modify state SHOULD state their post-conditions explicitly — as in-code assertions, or as automated tests where the language cannot express them.
- **Refines:** none

### CORE-9: Reference other aggregates by identity
- **Rule:** An aggregate MUST reference another aggregate only by that aggregate's identity (an id value object), never by holding a direct object reference to the other root.
- **Refines:** none
- **Check:** an aggregate/entity field whose type is another aggregate root (rather than an `*Id` value object) → warn

### CORE-10: Cross-aggregate consistency is eventual
- **Rule:** Consistency across aggregate boundaries MUST be achieved eventually — by publishing domain events to asynchronous subscribers that each update one aggregate in its own transaction — never by modifying multiple aggregates synchronously in one transaction.
- **Refines:** none
- **Check:** more than one aggregate-root repository persisted (save/add) within a single transaction → warn
