### LANG-1: Identifiers match the ubiquitous language
- **Rule:** Code identifiers MUST match the Ubiquitous Language of their bounded context, as recorded in that context's `## Ubiquitous Language` spec section (the durable glossary, beside `## Purpose`).
- **Severity:** warn
- **Refines:** none
- **Check:** a domain identifier absent from (or conflicting with) the bounded context's `## Ubiquitous Language` spec glossary → warn
- **Source:** Evans, *DDD* ch.2 "Ubiquitous Language" / ch.3 "Model-Driven Design"

### LANG-2: Names describe purpose, not mechanism
- **Rule:** Identifiers MUST describe effect and purpose rather than implementation mechanism.
- **Severity:** warn
- **Refines:** none
- **Check:** a domain identifier containing an implementation/mechanism token (e.g. Sql, Http, Json, Impl, Cache, Manager, Helper, Util) → warn
- **Source:** Evans "Intention-Revealing Interfaces" supple-design pattern (*DDD* ch.10)

### LANG-3: Ubiquitous language scoped per bounded context
- **Rule:** The Ubiquitous Language is scoped per bounded context — a single term MAY carry different meanings in different contexts — so identifiers MUST NOT be forced onto one global glossary once more than one context exists.
- **Severity:** info
- **Refines:** none
- **Source:** Evans, *DDD* ch.14 "Bounded Context"; Fowler, "BoundedContext" / "UbiquitousLanguage"

### ACL-1: Foreign models enter the domain only through an anti-corruption layer
- **Rule:** When a bounded context depends on another context's model — its types, events, or API — it MUST access that model only through an anti-corruption layer that translates the foreign model into local terms; foreign types MUST NOT appear in the consuming context's domain.
- **Severity:** warn
- **Refines:** none
- **Check:** a domain-layer file referencing another bounded context's types (model, events, or client) → warn
- **Source:** Evans "Anticorruption Layer" (*DDD* ch.14, Context Mapping); Vernon, *Implementing DDD* ch.13 "Integrating Bounded Contexts"
