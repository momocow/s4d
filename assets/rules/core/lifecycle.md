### REPO-1: One repository per aggregate root
- **Rule:** Each aggregate root SHALL have one repository that returns fully hydrated aggregates; partial loads MUST NOT leak.
- **Refines:** none
- **Source:** Evans, *DDD* ch.6 "Repositories" (provide repositories only for aggregate roots)

### REPO-2: Repository is a dependency-inverted port
- **Rule:** A repository SHALL be declared as an interface (port) in the domain layer and implemented in the infrastructure layer; the domain MUST depend only on the port, never on a concrete implementation.
- **Refines:** none
- **Check:** a domain-layer file referencing a concrete repository implementation (rather than the port) → warn
- **Source:** Evans, *DDD* ch.6 "Repositories" (repository interface stated in domain terms); Cockburn, "Hexagonal Architecture (Ports & Adapters)"

### EVT-1: Domain events are past-tense
- **Rule:** Domain events MUST be named in the past tense.
- **Refines:** none
- **Source:** Domain Events — Vernon, *Implementing DDD* ch.8; Fowler, "DomainEvent" (something that happened)

### EVT-2: Domain events are immutable
- **Rule:** Domain events MUST be immutable, and SHOULD carry a timestamp and the identity of the entities involved.
- **Refines:** none
- **Check:** a domain event class exposing a setter or mutable field → warn
- **Source:** Evans, *DDD Reference* "Domain Events" (immutable; carry a timestamp and the identities involved)

### EVT-3: Domain events dispatched post-persistence
- **Rule:** Domain events MUST be dispatched only after the aggregate is persisted.
- **Refines:** none
- **Source:** Vernon, *Implementing DDD* ch.8 "Domain Events" (publish once the model is persisted)

### EVT-4: Domain events distinguished from integration events
- **Rule:** Events consumed within a single bounded context (domain events) MUST be distinguished from events published across context boundaries (integration events); integration events MUST be asynchronous and dispatched only after the originating transaction commits.
- **Refines:** none
- **Source:** Domain vs integration events — Vernon, *Implementing DDD*; MS Learn ".NET microservices: Domain events design"

### EVT-5: Cross-boundary events are translated integration events
- **Rule:** A bounded context MUST NOT publish its internal domain events across its boundary; a cross-boundary event MUST be an integration event translated from the domain event — a versioned, serializable published-language contract that other contexts subscribe to.
- **Refines:** none
- **Check:** a domain-event type published or referenced across a bounded-context boundary → warn
- **Source:** Evans "Published Language" (*DDD* ch.14, Context Mapping); Vernon, *Implementing DDD* ch.13 "Integrating Bounded Contexts"; MS Learn ".NET microservices" (translate domain → integration events)
