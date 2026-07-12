### NEST:PERS-1: Keep framework decorators off domain classes
- **Rule:** Domain model classes MUST NOT carry NestJS/ORM decorators; persistence mapping lives in infrastructure.
- **Refines:** DEP-1
- **Check:** a domain query predicate (e.g. an "active"/window/lookup filter) defined as a static method on an ORM model class → warn

### NEST:PERS-2: Aggregate state crosses the boundary as serialized data
- **Rule:** Aggregate state MUST cross the persistence boundary as plain serialized data (e.g. a `toJSON()` projection), never as ORM model instances, and aggregates MUST be reconstituted through infrastructure rather than hydrated ORM rows entering the domain.
- **Refines:** DEP-1

### NEST:REPO-1: Repository port + adapter
- **Rule:** Repositories SHALL be defined as domain-layer interfaces (ports) and implemented as `@Injectable()` adapters; ORM repository types MUST NOT appear in the domain.
- **Refines:** REPO-2

### NEST:REPO-2: Backend chosen behind the port
- **Rule:** The active persistence backend MUST be selected at composition time behind the port; use-case, domain, and controller code MUST NOT import a concrete adapter/ORM type or branch on the active backend.
- **Refines:** REPO-2
- **Check:** a use-case, domain, or controller file importing from an `infra/` module or an ORM package → warn

### NEST:VO-1: Value objects as embedded/serialized columns
- **Rule:** Value objects SHOULD be persisted as embedded or serialized columns and MUST remain immutable (readonly, no setters).
- **Refines:** VO-2

### NEST:DI-1: Provider tokens for ports
- **Rule:** Repository/service ports MUST be wired via injection tokens, not concrete classes.
- **Refines:** none

### NEST:UOW-1: Unit of Work brackets state-changing use-cases
- **Rule:** A command handler that changes state MUST perform load → mutate → save → dispatch inside a single unit-of-work scope; the unit of work SHALL be a domain-layer port with framework-specific adapters (a transactional adapter and a pass-through adapter).
- **Refines:** AGG-5
- **Check:** a state-changing command handler that invokes a repository mutation outside a unit-of-work scope → warn
