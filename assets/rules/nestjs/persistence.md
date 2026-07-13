### NEST:PERS-1: Keep framework decorators off domain classes
- **Rule:** Domain model classes MUST NOT carry NestJS/ORM decorators; persistence mapping lives in infrastructure.
- **Severity:** warn
- **Refines:** DEP-1
- **Check:** a domain query predicate (e.g. an "active"/window/lookup filter) defined as a static method on an ORM model class → warn
- **Source:** Separate persistence model from domain model — Vernon, *Implementing DDD* ch.12 "Repositories"; Fowler, PoEAA "Data Mapper"

### NEST:PERS-2: Aggregate state crosses the boundary as serialized data
- **Rule:** Aggregate state MUST cross the persistence boundary as plain serialized data (e.g. a `toJSON()` projection), never as ORM model instances, and aggregates MUST be reconstituted through infrastructure rather than hydrated ORM rows entering the domain.
- **Severity:** info
- **Refines:** DEP-1
- **Source:** Data Mapper / persistence model — Fowler, PoEAA "Data Mapper"; Vernon, *Implementing DDD* ch.12 "Repositories"

### NEST:REPO-1: Repository port + adapter
- **Rule:** Repositories SHALL be defined as domain-layer interfaces (ports) and implemented as `@Injectable()` adapters; ORM repository types MUST NOT appear in the domain.
- **Severity:** info
- **Refines:** REPO-2
- **Source:** Cockburn, "Hexagonal Architecture (Ports & Adapters)"; NestJS providers (docs.nestjs.com/providers)

### NEST:REPO-2: Backend chosen behind the port
- **Rule:** The active persistence backend MUST be selected at composition time behind the port; use-case, domain, and controller code MUST NOT import a concrete adapter/ORM type or branch on the active backend.
- **Severity:** error
- **Refines:** REPO-2
- **Check:** a use-case, domain, or controller file importing from an `infra/` module or an ORM package → warn
- **Source:** Composition Root (Seemann, *Dependency Injection*); NestJS `ConditionalModule` (docs.nestjs.com/modules)

### NEST:VO-1: Value objects as embedded/serialized columns
- **Rule:** Value objects SHOULD be persisted as embedded or serialized columns and MUST remain immutable (readonly, no setters).
- **Severity:** info
- **Refines:** VO-2
- **Source:** Value-object persistence — Vernon, *Implementing DDD* ch.6 (mapping value objects to columns); Fowler, PoEAA "Embedded Value"

### NEST:VO-2: Value objects self-validate in the constructor, not via class-validator
- **Rule:** A value object MUST validate its inputs in its own constructor, throwing domain errors, and MUST NOT rely on `class-validator` (or similar decorator-based) annotations; `class-validator` belongs on boundary DTOs.
- **Severity:** warn
- **Refines:** VO-3
- **Check:** a `class-validator` import or decorator on a value object under `domain/` → warn
- **Source:** Self-validating value object — Evans, *DDD* ch.5 "Value Objects"; Vernon, *Implementing DDD* ch.6; boundary validation via NestJS `ValidationPipe`

### NEST:DI-1: Provider tokens for ports
- **Rule:** Repository/service ports MUST be wired via injection tokens, not concrete classes.
- **Severity:** info
- **Refines:** none
- **Source:** NestJS custom providers / injection tokens (docs.nestjs.com/fundamentals/custom-providers)

### NEST:UOW-1: Unit of Work brackets state-changing use-cases
- **Rule:** A command handler that changes state MUST perform load → mutate → save within a single unit-of-work scope, so the aggregate's changes (and any staged outbox rows) commit atomically; the unit of work SHALL be a domain-layer port with framework-specific adapters (a transactional adapter and a pass-through adapter). Event dispatch happens *after* the unit of work commits (see EVT-3 / NEST:EVT-1), never inside the scope.
- **Severity:** warn
- **Refines:** AGG-5
- **Check:** a state-changing command handler that invokes a repository mutation outside a unit-of-work scope → warn
- **Source:** Unit of Work — Fowler, PoEAA "Unit of Work"
