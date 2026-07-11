### NEST-1: Explicit entity equality
- **Rule:** Entities MUST implement an explicit `equals(other)`; identity MUST NOT rely on the ORM identity map.
- **Refines:** CORE-1

### NEST-2: Keep framework decorators off domain classes
- **Rule:** Domain model classes MUST NOT carry NestJS/ORM decorators; persistence mapping lives in infrastructure. Aggregate state MUST cross the persistence boundary as plain serialized data (e.g. a `toJSON()` projection), never as ORM model instances, and aggregates MUST be reconstituted through infrastructure rather than hydrated ORM rows entering the domain.
- **Refines:** CORE-7
- **Check:** a domain query predicate (e.g. an "active"/window/lookup filter) defined as a static method on an ORM model class → warn

### NEST-3: Repository port + adapter
- **Rule:** Repositories SHALL be defined as domain-layer interfaces (ports) and implemented as `@Injectable()` adapters; ORM repository types MUST NOT appear in the domain. The active persistence backend MUST be selected at composition time behind the port; use-case, domain, and controller code MUST NOT import a concrete adapter/ORM type or branch on the active backend.
- **Refines:** CORE-5
- **Check:** a use-case, domain, or controller file importing from an `infra/` module or an ORM package → warn

### NEST-4: Value objects as embedded/serialized columns
- **Rule:** Value objects SHOULD be persisted as embedded or serialized columns and MUST remain immutable (readonly, no setters).
- **Refines:** CORE-2

### NEST-5: Provider tokens for ports
- **Rule:** Repository/service ports MUST be wired via injection tokens, not concrete classes.
- **Refines:** none

### NEST-6: Domain events via post-commit dispatch
- **Rule:** Domain events SHALL be recorded on the aggregate (e.g. via `apply()`) and persisted before publication (`save()` precedes dispatch); dispatch MUST occur only after the surrounding transaction commits, via an outbox or an after-commit hook, never mid-transaction.
- **Refines:** CORE-6
- **Check:** an aggregate's `commit()` / event publication invoked inside a unit-of-work or transaction callback → warn

### NEST-7: Framework-agnostic aggregate root
- **Rule:** Domain aggregates MUST implement the CQRS `IAggregateRoot` contract on a domain-owned base class rather than extend the framework's concrete `AggregateRoot`; event-publishing capability MUST be grafted at the infrastructure boundary (e.g. `EventPublisher.mergeObjectContext` / `mergeClassContext`). Any reference to `IAggregateRoot` / `IEvent` MUST be a type-only import so no runtime framework dependency enters the domain.
- **Refines:** CORE-7
- **Check:** a domain file that `extends AggregateRoot` (the concrete class) or carries a value (non-type) import from `@nestjs/cqrs` → warn

### NEST-8: CQRS read/write port separation
- **Rule:** The write side MUST load and mutate aggregates through the aggregate repository (returning fully hydrated aggregates); the read side MUST use a separate query port that returns plain read-model DTOs and MUST NOT return domain aggregates or entities. Command handlers and query handlers MUST be distinct.
- **Refines:** CORE-5
- **Check:** a query handler or read-side port that returns a domain aggregate/entity, or constructs a write-model entity to source default values → warn

### NEST-9: Unit of Work brackets state-changing use-cases
- **Rule:** A command handler that changes state MUST perform load → mutate → save → dispatch inside a single unit-of-work scope; the unit of work SHALL be a domain-layer port with framework-specific adapters (a transactional adapter and a pass-through adapter).
- **Refines:** CORE-4
- **Check:** a state-changing command handler that invokes a repository mutation outside a unit-of-work scope → warn

### NEST-10: Event-driven cross-aggregate orchestration
- **Rule:** Bounded contexts MUST integrate through published domain events only (exposed via the context's public boundary), never by importing another context's aggregates or repositories; cross-aggregate workflows MUST be chained as event → saga → follow-up command, with each command mutating a single aggregate. Sagas MUST translate events into commands and MUST NOT mutate aggregates directly.
- **Refines:** CORE-10
- **Check:** a saga or command handler importing another bounded context's aggregate or repository → warn
