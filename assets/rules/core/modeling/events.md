### EVT-1: Domain events are past-tense
- **Rule:** Domain events MUST be named in the past tense.
- **Severity:** info
- **Refines:** none
- **Source:** Domain Events — Vernon, *Implementing DDD* ch.8; Fowler, "DomainEvent" (something that happened)

### EVT-2: Domain events are immutable
- **Rule:** Domain events MUST be immutable, and SHOULD carry a timestamp and the identity of the entities involved.
- **Severity:** error
- **Refines:** none
- **Check:** a domain event class exposing a setter or mutable field → warn
- **Source:** Evans, *DDD Reference* "Domain Events" (immutable; carry a timestamp and the identities involved)

### EVT-4: Domain events distinguished from integration events
- **Rule:** Events consumed within a single bounded context (domain events) MUST be distinguished from events published across context boundaries (integration events); integration events MUST be asynchronous and dispatched only after the originating transaction commits.
- **Severity:** info
- **Refines:** none
- **Source:** Domain vs integration events — Vernon, *Implementing DDD*; MS Learn ".NET microservices: Domain events design"

### EVT-5: Cross-boundary events are translated integration events
- **Rule:** A bounded context MUST NOT publish its internal domain events across its boundary; a cross-boundary event MUST be an integration event translated from the domain event — a versioned, serializable published-language contract that other contexts subscribe to.
- **Severity:** warn
- **Refines:** none
- **Check:** a domain-event type published or referenced across a bounded-context boundary → warn
- **Source:** Evans "Published Language" (*DDD* ch.14, Context Mapping); Vernon, *Implementing DDD* ch.13 "Integrating Bounded Contexts"; MS Learn ".NET microservices" (translate domain → integration events)
