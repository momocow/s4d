### NEST-6: Domain events via post-commit dispatch
- **Rule:** Domain events SHALL be recorded on the aggregate (e.g. via `apply()`) and persisted before publication (`save()` precedes dispatch); dispatch MUST occur only after the surrounding transaction commits, via an outbox or an after-commit hook, never mid-transaction.
- **Refines:** CORE-6
- **Check:** an aggregate's `commit()` / event publication invoked inside a unit-of-work or transaction callback → warn

### NEST-10: Event-driven cross-aggregate orchestration
- **Rule:** Bounded contexts MUST integrate through published domain events only (exposed via the context's public boundary), never by importing another context's aggregates or repositories; cross-aggregate workflows MUST be chained as event → saga → follow-up command, with each command mutating a single aggregate. Sagas MUST translate events into commands and MUST NOT mutate aggregates directly.
- **Refines:** CORE-10
