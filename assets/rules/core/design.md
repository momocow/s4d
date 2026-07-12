### DEP-1: Domain layer free of framework/infra deps
- **Rule:** The domain layer MUST NOT import framework or infrastructure packages (dependency inversion).
- **Refines:** none
- **Check:** domain-layer file importing a framework/infra package → warn

### DEP-2: Standalone domain classes
- **Rule:** Domain classes SHOULD minimize conceptual coupling to other domain types, depending only on the concepts essential to their responsibility, so each can be understood largely in isolation.
- **Refines:** none
- **Check:** a domain class whose distinct domain-type dependencies (efferent coupling) exceed a configured threshold → warn

### LANG-1: Identifiers match the ubiquitous language
- **Rule:** Code identifiers MUST match the Ubiquitous Language of their bounded context.
- **Refines:** none

### LANG-2: Names describe purpose, not mechanism
- **Rule:** Identifiers MUST describe effect and purpose rather than implementation mechanism.
- **Refines:** none
- **Check:** a domain identifier containing an implementation/mechanism token (e.g. Sql, Http, Json, Impl, Cache, Manager, Helper, Util) → warn

### LANG-3: Ubiquitous language scoped per bounded context
- **Rule:** The Ubiquitous Language is scoped per bounded context — a single term MAY carry different meanings in different contexts — so identifiers MUST NOT be forced onto one global glossary once more than one context exists.
- **Refines:** none

### CQS-1: Queries are side-effect-free
- **Rule:** A query method MUST NOT produce observable state changes.
- **Refines:** none
- **Check:** a query-named method (get/is/has/find) that mutates state → warn

### CQS-2: Commands return no domain data
- **Rule:** A command method that mutates state SHOULD NOT return domain data.
- **Refines:** none

### CQS-3: Value-object operations are side-effect-free
- **Rule:** All value-object operations MUST be side-effect-free.
- **Refines:** none
- **Check:** a value-object method returning void → warn
