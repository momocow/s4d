### CQS-1: Queries are side-effect-free
- **Rule:** A query method MUST NOT produce observable state changes.
- **Severity:** warn
- **Refines:** none
- **Check:** a query-named method (get/is/has/find) that mutates state → warn
- **Source:** Command-Query Separation (Meyer) — Fowler, "CommandQuerySeparation"; Evans "Side-Effect-Free Functions" (*DDD* ch.10)

### CQS-2: Commands return no domain data
- **Rule:** A command method that mutates state SHOULD NOT return domain data.
- **Severity:** info
- **Refines:** none
- **Source:** Command-Query Separation (Meyer) — Fowler, "CommandQuerySeparation" (commands change state and return nothing)

### CQS-3: Value-object operations are side-effect-free
- **Rule:** All value-object operations MUST be side-effect-free.
- **Severity:** warn
- **Refines:** none
- **Check:** a value-object method returning void → warn
- **Source:** Evans "Side-Effect-Free Functions" supple-design pattern (*DDD* ch.10) — "all operations of a value object should be side-effect-free functions"

### EVT-3: Domain events dispatched post-persistence
- **Rule:** Domain events MUST be dispatched only after the aggregate is persisted.
- **Severity:** info
- **Refines:** none
- **Source:** Vernon, *Implementing DDD* ch.8 "Domain Events" (publish once the model is persisted)

### AGG-4: Operations state explicit post-conditions
- **Rule:** Operations that modify aggregate state SHOULD state their post-conditions explicitly — as in-code assertions, or as automated tests where the language cannot express them.
- **Severity:** warn
- **Refines:** none
- **Check:** a public state-changing aggregate method with neither an in-code post-condition assertion nor a covering test → warn
- **Source:** Evans "Assertions" supple-design pattern (*DDD* ch.10 / *DDD Reference*)
