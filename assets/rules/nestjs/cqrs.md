### NEST:CQRS-1: CQRS read/write port separation
- **Rule:** The write side MUST load and mutate aggregates through the aggregate repository (returning fully hydrated aggregates); the read side MUST use a separate query port that returns plain read-model DTOs and MUST NOT return domain aggregates or entities. Command handlers and query handlers MUST be distinct.
- **Refines:** REPO-1
- **Check:** a query handler or read-side port that returns a domain aggregate/entity, or constructs a write-model entity to source default values → warn
- **Source:** CQRS — Fowler, "CQRS"; Greg Young; NestJS CQRS module (docs.nestjs.com/recipes/cqrs)

### NEST:CQRS-2: Command handlers return void or an identity
- **Rule:** A CQRS command handler (`@CommandHandler` / `ICommandHandler.execute`) SHOULD return `void` or at most the generated identity of a created aggregate; it MUST NOT return domain aggregates, entities, or read-model data — callers obtain state through the query side.
- **Refines:** CQS-2
- **Check:** a `@CommandHandler`'s `execute` returning a domain aggregate/entity or a read-model DTO → warn
- **Source:** Strict CQRS — Greg Young; Fowler, "CQRS"; NestJS CQRS `ICommandHandler` (docs.nestjs.com/recipes/cqrs)

### NEST:EVT-1: Domain events via post-commit dispatch
- **Rule:** Domain events SHALL be recorded on the aggregate (e.g. via `apply()`) and persisted before publication (`save()` precedes dispatch); dispatch MUST occur only after the surrounding transaction commits, via an outbox or an after-commit hook, never mid-transaction.
- **Refines:** EVT-3
- **Check:** an aggregate's `commit()` / event publication invoked inside a unit-of-work or transaction callback → warn
- **Source:** Transactional Outbox — microservices.io "Transactional Outbox"; Vernon, *Implementing DDD* ch.8

### NEST:EVT-2: Event-driven cross-aggregate orchestration
- **Rule:** Bounded contexts MUST integrate through each context's published integration events (its public event contract), never by importing another context's aggregates, repositories, or internal domain events; cross-aggregate workflows MUST be chained as event → saga → follow-up command, with each command mutating a single aggregate. Sagas MUST translate events into commands and MUST NOT mutate aggregates directly.
- **Refines:** AGG-7
- **Check:** a saga or handler importing another bounded context's internal domain event (`domain/*.event`), aggregate, or repository → warn
- **Source:** Event-driven long-running processes / sagas — Vernon, *Implementing DDD* ch.13 "Integrating Bounded Contexts"; NestJS CQRS Sagas (docs.nestjs.com/recipes/cqrs)

### NEST:EVT-3: Translate domain events to integration events at the boundary
- **Rule:** A context MUST NOT publish its internal domain events across its boundary; a boundary handler SHALL translate a domain event into a versioned integration event (a flat, serializable contract) that other contexts subscribe to.
- **Refines:** EVT-4
- **Check:** a raw domain-event class emitted onto an outward transport (broker / `ClientProxy.emit`) instead of a translated integration event → warn
- **Source:** Integration events — Vernon, *Implementing DDD* ch.13 "Integrating Bounded Contexts"; MS Learn ".NET microservices: Domain events" (translate domain → integration events)

### NEST:EVT-4: Integration events off the in-process domain-event bus
- **Rule:** Integration events MUST NOT be published on the in-process domain-event bus (`@nestjs/cqrs` `EventBus`); they MUST travel on a durable, asynchronous channel dispatched after the transaction commits — a transactional outbox drained to a broker, or an equivalent in-process post-commit relay.
- **Refines:** EVT-4
- **Check:** an integration event dispatched via the CQRS `EventBus` / `AggregateRoot.apply` rather than an outbox or broker relay → warn
- **Source:** Transactional Outbox — microservices.io "Transactional Outbox"; MS Learn ".NET microservices" (integration events are asynchronous)

### NEST:ACL-1: Consume foreign integration events through an anti-corruption layer
- **Rule:** A context consuming another context's integration events MUST translate them into its own vocabulary (normally a command) at a boundary adapter; the foreign integration-event type MUST NOT propagate into the context's sagas, handlers, or domain.
- **Refines:** ACL-1
- **Check:** a saga, handler, or domain file referencing another bounded context's integration-event type → warn
- **Source:** Evans "Anticorruption Layer" (*DDD* ch.14); Vernon, *Implementing DDD* ch.13 "Integrating Bounded Contexts"; inbound ACL adapter over the NestJS transport
