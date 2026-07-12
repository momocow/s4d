### NEST:CQRS-1: CQRS read/write port separation
- **Rule:** The write side MUST load and mutate aggregates through the aggregate repository (returning fully hydrated aggregates); the read side MUST use a separate query port that returns plain read-model DTOs and MUST NOT return domain aggregates or entities. Command handlers and query handlers MUST be distinct.
- **Refines:** REPO-1
- **Check:** a query handler or read-side port that returns a domain aggregate/entity, or constructs a write-model entity to source default values → warn
- **Source:** CQRS — Fowler, "CQRS"; Greg Young; NestJS CQRS module (docs.nestjs.com/recipes/cqrs)

### NEST:EVT-1: Domain events via post-commit dispatch
- **Rule:** Domain events SHALL be recorded on the aggregate (e.g. via `apply()`) and persisted before publication (`save()` precedes dispatch); dispatch MUST occur only after the surrounding transaction commits, via an outbox or an after-commit hook, never mid-transaction.
- **Refines:** EVT-3
- **Check:** an aggregate's `commit()` / event publication invoked inside a unit-of-work or transaction callback → warn
- **Source:** Transactional Outbox — microservices.io "Transactional Outbox"; Vernon, *Implementing DDD* ch.8

### NEST:EVT-2: Event-driven cross-aggregate orchestration
- **Rule:** Bounded contexts MUST integrate through published domain events only (exposed via the context's public boundary), never by importing another context's aggregates or repositories; cross-aggregate workflows MUST be chained as event → saga → follow-up command, with each command mutating a single aggregate. Sagas MUST translate events into commands and MUST NOT mutate aggregates directly.
- **Refines:** AGG-7
- **Source:** Event-driven long-running processes / sagas — Vernon, *Implementing DDD* ch.13 "Integrating Bounded Contexts"; NestJS CQRS Sagas (docs.nestjs.com/recipes/cqrs)
