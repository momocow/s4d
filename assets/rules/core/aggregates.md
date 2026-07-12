<!-- Rule entry format:
### <PREFIX>-<n>: <title>
  core packs use a bare concept prefix (e.g. ENT-1, AGG-3);
  framework packs namespace by pack id (e.g. NEST:ENT-1).
- **Rule:** <normative statement using SHALL/MUST>
- **Refines:** <rule-id | none>
- **Check:** <optional cheap automated signal>
-->

### AGG-1: Aggregate root is the sole entry point
- **Rule:** External code MUST reference an aggregate only via its root; internal entities MUST NOT be referenced from outside the boundary.
- **Refines:** none

### AGG-2: Invariants enforced inside the boundary
- **Rule:** Invariants MUST be enforced inside the aggregate boundary.
- **Refines:** none

### AGG-3: Aggregate rejects invalid state at construction
- **Rule:** An aggregate MUST enforce its invariants at creation, rejecting any attempt to construct it into a state that violates those invariants, so it never exists in an invalid state.
- **Refines:** none
- **Check:** an aggregate constructor or factory that assigns its fields with no invariant guard → warn

### AGG-4: Operations state explicit post-conditions
- **Rule:** Operations that modify aggregate state SHOULD state their post-conditions explicitly — as in-code assertions, or as automated tests where the language cannot express them.
- **Refines:** none
- **Check:** a public state-changing aggregate method with neither an in-code post-condition assertion nor a covering test → warn

### AGG-5: One aggregate per transaction
- **Rule:** A single transaction MUST modify at most one aggregate instance.
- **Refines:** none
- **Check:** more than one aggregate-root repository persisted (save/add) within a single transaction → warn

### AGG-6: Reference other aggregates by identity
- **Rule:** An aggregate MUST reference another aggregate only by that aggregate's identity (an id value object), never by holding a direct object reference to the other root.
- **Refines:** none
- **Check:** an aggregate/entity field whose type is another aggregate root (rather than an `*Id` value object) → warn

### AGG-7: Cross-aggregate consistency is eventual
- **Rule:** Consistency across aggregate boundaries MUST be achieved eventually — by publishing domain events to asynchronous subscribers that each update one aggregate in its own transaction — never by modifying multiple aggregates synchronously in one transaction.
- **Refines:** none
