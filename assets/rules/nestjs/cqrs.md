### NEST-8: CQRS read/write port separation
- **Rule:** The write side MUST load and mutate aggregates through the aggregate repository (returning fully hydrated aggregates); the read side MUST use a separate query port that returns plain read-model DTOs and MUST NOT return domain aggregates or entities. Command handlers and query handlers MUST be distinct.
- **Refines:** CORE-5
- **Check:** a query handler or read-side port that returns a domain aggregate/entity, or constructs a write-model entity to source default values → warn
