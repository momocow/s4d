### NEST:ENT-1: Explicit entity equality
- **Rule:** Entities MUST implement an explicit `equals(other)`; identity MUST NOT rely on the ORM identity map.
- **Refines:** ENT-1
- **Source:** Evans, *DDD* ch.5 "Entities"; ORM identity-map caveat — Fowler, PoEAA "Identity Map"

### NEST:AGG-1: Framework-agnostic aggregate root
- **Rule:** Domain aggregates MUST implement the CQRS `IAggregateRoot` contract on a domain-owned base class rather than extend the framework's concrete `AggregateRoot`; event-publishing capability MUST be grafted at the infrastructure boundary (e.g. `EventPublisher.mergeObjectContext` / `mergeClassContext`). Any reference to `IAggregateRoot` / `IEvent` MUST be a type-only import so no runtime framework dependency enters the domain.
- **Refines:** DEP-1
- **Check:** a domain file that `extends AggregateRoot` (the concrete class) or carries a value (non-type) import from `@nestjs/cqrs` → warn
- **Source:** NestJS CQRS "Flexible Aggregate Roots" (docs.nestjs.com/recipes/cqrs); Dependency Inversion Principle
