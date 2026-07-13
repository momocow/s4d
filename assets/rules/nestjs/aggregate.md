### NEST:ENT-1: Explicit entity equality
- **Rule:** Entities MUST implement an explicit `equals(other)`; identity MUST NOT rely on the ORM identity map.
- **Severity:** info
- **Refines:** ENT-1
- **Source:** Evans, *DDD* ch.5 "Entities"; ORM identity-map caveat — Fowler, PoEAA "Identity Map"

### NEST:ENT-2: Entities self-validate in the constructor, not via class-validator
- **Rule:** An entity MUST enforce its invariants in its own constructor/factory, throwing domain errors, and MUST NOT rely on `class-validator` (or similar decorator-based) annotations for those invariants; `class-validator` belongs on boundary DTOs, not domain models.
- **Severity:** warn
- **Refines:** ENT-2
- **Check:** a `class-validator` import or decorator on an entity under `domain/` → warn
- **Source:** Always-valid domain model — Vernon, *Implementing DDD* ch.5 "Entities" (Validation, p.208); boundary validation via NestJS `ValidationPipe` (docs.nestjs.com/techniques/validation)

### NEST:AGG-1: Framework-agnostic aggregate root
- **Rule:** Domain aggregates MUST implement the CQRS `IAggregateRoot` contract on a domain-owned base class rather than extend the framework's concrete `AggregateRoot`; event-publishing capability MUST be grafted at the infrastructure boundary (e.g. `EventPublisher.mergeObjectContext` / `mergeClassContext`). Any reference to `IAggregateRoot` / `IEvent` MUST be a type-only import so no runtime framework dependency enters the domain.
- **Severity:** error
- **Refines:** DEP-1
- **Check:** a domain file that `extends AggregateRoot` (the concrete class) or carries a value (non-type) import from `@nestjs/cqrs` → warn
- **Source:** NestJS CQRS "Flexible Aggregate Roots" (docs.nestjs.com/recipes/cqrs); Dependency Inversion Principle

### NEST:AGG-2: Aggregates self-validate in the constructor, not via class-validator
- **Rule:** An aggregate MUST enforce its invariants in its own constructor/factory, throwing domain errors, and MUST NOT rely on `class-validator` (or similar decorator-based) annotations; `class-validator` belongs on boundary DTOs.
- **Severity:** warn
- **Refines:** AGG-3
- **Check:** a `class-validator` import or decorator on an aggregate under `domain/` → warn
- **Source:** Always-valid aggregate — Vernon, *Implementing DDD* ch.10 "Aggregates"; boundary validation via NestJS `ValidationPipe`
