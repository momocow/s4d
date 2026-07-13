### DEP-1: Domain layer free of framework/infra deps
- **Rule:** The domain layer MUST NOT import framework or infrastructure packages (dependency inversion). A framework-agnostic domain-modeling kernel (a Shared Kernel of tactical DDD primitives — `Entity`/`ValueObject`/`Aggregate`/port interfaces) is NOT an infrastructure dependency; the prohibition is on framework, persistence, and transport packages.
- **Severity:** error
- **Refines:** none
- **Check:** domain-layer file importing a framework/infra/persistence/transport package (a domain-modeling kernel is allowlisted) → warn
- **Source:** Evans, *DDD* ch.4 "Isolating the Domain / Layered Architecture"; Shared Kernel (*DDD* ch.14); Cockburn "Ports & Adapters"; Dependency Inversion Principle (Martin)

### REPO-2: Repository is a dependency-inverted port
- **Rule:** A repository SHALL be declared as an interface (port) in the domain layer and implemented in the infrastructure layer; the domain MUST depend only on the port, never on a concrete implementation.
- **Severity:** error
- **Refines:** none
- **Check:** a domain-layer file referencing a concrete repository implementation (rather than the port) → warn
- **Source:** Evans, *DDD* ch.6 "Repositories" (repository interface stated in domain terms); Cockburn, "Hexagonal Architecture (Ports & Adapters)"
