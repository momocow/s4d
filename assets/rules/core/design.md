### CORE-7: Domain layer free of framework/infra deps
- **Rule:** The domain layer MUST NOT import framework or infrastructure packages (dependency inversion).
- **Refines:** none
- **Check:** domain-layer file importing a framework/infra package → warn

### CORE-8: Ubiquitous language in code
- **Rule:** Code identifiers MUST match the Ubiquitous Language of their bounded context, and MUST describe effect and purpose rather than implementation mechanism. The language is scoped per bounded context — a single term MAY carry different meanings in different contexts — so identifiers MUST NOT be forced onto one global glossary once more than one context exists.
- **Refines:** none
- **Check:** a domain identifier containing an implementation/mechanism token (e.g. Sql, Http, Json, Impl, Cache, Manager, Helper, Util) → warn

### CORE-12: Separate commands from queries
- **Rule:** Domain operations MUST separate commands from queries: a query method MUST NOT produce observable state changes, and a command method that mutates state SHOULD NOT return domain data. All value-object operations MUST be side-effect-free.
- **Refines:** none
- **Check:** a query-named method (get/is/has/find) that mutates state, or a value-object method returning void → warn

### CORE-13: Standalone domain classes
- **Rule:** Domain classes SHOULD minimize conceptual coupling to other domain types, depending only on the concepts essential to their responsibility, so each can be understood largely in isolation.
- **Refines:** none
- **Check:** a domain class whose distinct domain-type dependencies (efferent coupling) exceed a configured threshold → warn
