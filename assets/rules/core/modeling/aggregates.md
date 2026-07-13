<!-- Rule entry format:
### <PREFIX>-<n>: <title>
  core packs use a bare concept prefix (e.g. ENT-1, AGG-3);
  framework packs namespace by pack id (e.g. NEST:ENT-1).
- **Rule:** <normative statement using SHALL/MUST>
- **Severity:** <error | warn | info>   (required; `error` blocks verify, `warn`/`info` advisory)
- **Refines:** <rule-id | none>
- **Check:** <optional cheap *detection* signal only — describe what to look for, not an outcome; the `Severity` field governs whether a detected violation blocks (`error`) or is advisory (`warn`/`info`)>
- **Source:** <authoritative origin — book/chapter, essay, or article>
-->

### AGG-1: Aggregate root is the sole entry point
- **Rule:** External code MUST reference an aggregate only via its root; internal entities MUST NOT be referenced from outside the boundary.
- **Severity:** info
- **Refines:** none
- **Source:** Evans, *DDD* ch.6 "Aggregates" (the root is the only member outside code may hold a reference to)

### AGG-2: Invariants enforced inside the boundary
- **Rule:** Invariants MUST be enforced inside the aggregate boundary.
- **Severity:** info
- **Refines:** none
- **Source:** Evans, *DDD* ch.6 "Aggregates"; Vernon, *Effective Aggregate Design* Part I ("Model True Invariants in Consistency Boundaries")

### AGG-3: Aggregate rejects invalid state at construction
- **Rule:** An aggregate MUST enforce its invariants at creation, rejecting any attempt to construct it into a state that violates those invariants, so it never exists in an invalid state.
- **Severity:** warn
- **Refines:** none
- **Check:** an aggregate constructor or factory that assigns its fields with no invariant guard
- **Source:** "Always-valid domain model" — Vernon, *Implementing DDD* ch.5 "Entities" (Validation, p.208); Evans "Assertions" supple-design pattern (*DDD* ch.10)

### AGG-5: One aggregate per transaction
- **Rule:** A single transaction MUST modify at most one aggregate instance.
- **Severity:** warn
- **Refines:** none
- **Check:** more than one aggregate-root repository persisted (save/add) within a single transaction
- **Source:** Vernon, *Effective Aggregate Design* Part II ("Rule: modify one Aggregate instance per transaction")

### AGG-6: Reference other aggregates by identity
- **Rule:** An aggregate MUST reference another aggregate only by that aggregate's identity (an id value object), never by holding a direct object reference to the other root.
- **Severity:** error
- **Refines:** none
- **Check:** an aggregate/entity field whose type is another aggregate root (rather than an `*Id` value object)
- **Source:** Vernon, *Effective Aggregate Design* Part II ("Rule: Reference Other Aggregates by Identity")

### AGG-7: Cross-aggregate consistency is eventual
- **Rule:** Consistency across aggregate boundaries MUST be achieved eventually — by publishing domain events to asynchronous subscribers that each update one aggregate in its own transaction — never by modifying multiple aggregates synchronously in one transaction.
- **Severity:** info
- **Refines:** none
- **Source:** Vernon, *Effective Aggregate Design* Part II ("Rule: Use Eventual Consistency Outside the Boundary"); Evans, *DDD* p.128
