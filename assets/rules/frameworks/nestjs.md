### NEST-1: Explicit entity equality
- **Rule:** Entities MUST implement an explicit `equals(other)`; identity MUST NOT rely on the ORM identity map.
- **Refines:** CORE-1

### NEST-2: Keep framework decorators off domain classes
- **Rule:** Domain model classes MUST NOT carry NestJS/ORM decorators; persistence mapping lives in infrastructure.
- **Refines:** CORE-7

### NEST-3: Repository port + adapter
- **Rule:** Repositories SHALL be defined as domain-layer interfaces (ports) and implemented as `@Injectable()` adapters; ORM repository types MUST NOT appear in the domain.
- **Refines:** CORE-5

### NEST-4: Value objects as embedded/serialized columns
- **Rule:** Value objects SHOULD be persisted as embedded or serialized columns and MUST remain immutable (readonly, no setters).
- **Refines:** CORE-2

### NEST-5: Provider tokens for ports
- **Rule:** Repository/service ports MUST be wired via injection tokens, not concrete classes.
- **Refines:** none

### NEST-6: Domain events via post-commit dispatch
- **Rule:** Domain events SHALL be dispatched after the transaction commits (event emitter or outbox), never mid-transaction.
- **Refines:** CORE-6
