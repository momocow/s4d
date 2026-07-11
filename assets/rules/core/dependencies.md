### CORE-7: Domain layer free of framework/infra deps
- **Rule:** The domain layer MUST NOT import framework or infrastructure packages (dependency inversion).
- **Refines:** none
- **Check:** domain-layer file importing a framework/infra package → warn

### CORE-13: Standalone domain classes
- **Rule:** Domain classes SHOULD minimize conceptual coupling to other domain types, depending only on the concepts essential to their responsibility, so each can be understood largely in isolation.
- **Refines:** none
- **Check:** a domain class whose distinct domain-type dependencies (efferent coupling) exceed a configured threshold → warn
