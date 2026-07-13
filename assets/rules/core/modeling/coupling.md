### DEP-2: Standalone domain classes
- **Rule:** Domain classes SHOULD minimize conceptual coupling to other domain types, depending only on the concepts essential to their responsibility, so each can be understood largely in isolation.
- **Severity:** warn
- **Refines:** none
- **Check:** a domain class whose distinct domain-type dependency count (efferent coupling) falls in the top decile across the domain → warn (relative outlier, not an absolute limit)
- **Source:** Evans "Standalone Classes" supple-design pattern (*DDD* ch.10)
