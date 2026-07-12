### DEP-1: Domain layer free of framework/infra deps
- **Rule:** The domain layer MUST NOT import framework or infrastructure packages (dependency inversion). A framework-agnostic domain-modeling kernel (a Shared Kernel of tactical DDD primitives — `Entity`/`ValueObject`/`Aggregate`/port interfaces) is NOT an infrastructure dependency; the prohibition is on framework, persistence, and transport packages.
- **Refines:** none
- **Check:** domain-layer file importing a framework/infra/persistence/transport package (a domain-modeling kernel is allowlisted) → warn
- **Source:** Evans, *DDD* ch.4 "Isolating the Domain / Layered Architecture"; Shared Kernel (*DDD* ch.14); Cockburn "Ports & Adapters"; Dependency Inversion Principle (Martin)

### DEP-2: Standalone domain classes
- **Rule:** Domain classes SHOULD minimize conceptual coupling to other domain types, depending only on the concepts essential to their responsibility, so each can be understood largely in isolation.
- **Refines:** none
- **Check:** a domain class whose distinct domain-type dependency count (efferent coupling) falls in the top decile across the domain → warn (relative outlier, not an absolute limit)
- **Source:** Evans "Standalone Classes" supple-design pattern (*DDD* ch.10)

### ACL-1: Foreign models enter the domain only through an anti-corruption layer
- **Rule:** When a bounded context depends on another context's model — its types, events, or API — it MUST access that model only through an anti-corruption layer that translates the foreign model into local terms; foreign types MUST NOT appear in the consuming context's domain.
- **Refines:** none
- **Check:** a domain-layer file referencing another bounded context's types (model, events, or client) → warn
- **Source:** Evans "Anticorruption Layer" (*DDD* ch.14, Context Mapping); Vernon, *Implementing DDD* ch.13 "Integrating Bounded Contexts"

### LANG-1: Identifiers match the ubiquitous language
- **Rule:** Code identifiers MUST match the Ubiquitous Language of their bounded context, as recorded in that context's `## Ubiquitous Language` spec section (the durable glossary, beside `## Purpose`).
- **Refines:** none
- **Check:** a domain identifier absent from (or conflicting with) the bounded context's `## Ubiquitous Language` spec glossary → warn
- **Source:** Evans, *DDD* ch.2 "Ubiquitous Language" / ch.3 "Model-Driven Design"

### LANG-2: Names describe purpose, not mechanism
- **Rule:** Identifiers MUST describe effect and purpose rather than implementation mechanism.
- **Refines:** none
- **Check:** a domain identifier containing an implementation/mechanism token (e.g. Sql, Http, Json, Impl, Cache, Manager, Helper, Util) → warn
- **Source:** Evans "Intention-Revealing Interfaces" supple-design pattern (*DDD* ch.10)

### LANG-3: Ubiquitous language scoped per bounded context
- **Rule:** The Ubiquitous Language is scoped per bounded context — a single term MAY carry different meanings in different contexts — so identifiers MUST NOT be forced onto one global glossary once more than one context exists.
- **Refines:** none
- **Source:** Evans, *DDD* ch.14 "Bounded Context"; Fowler, "BoundedContext" / "UbiquitousLanguage"

### CQS-1: Queries are side-effect-free
- **Rule:** A query method MUST NOT produce observable state changes.
- **Refines:** none
- **Check:** a query-named method (get/is/has/find) that mutates state → warn
- **Source:** Command-Query Separation (Meyer) — Fowler, "CommandQuerySeparation"; Evans "Side-Effect-Free Functions" (*DDD* ch.10)

### CQS-2: Commands return no domain data
- **Rule:** A command method that mutates state SHOULD NOT return domain data.
- **Refines:** none
- **Source:** Command-Query Separation (Meyer) — Fowler, "CommandQuerySeparation" (commands change state and return nothing)

### CQS-3: Value-object operations are side-effect-free
- **Rule:** All value-object operations MUST be side-effect-free.
- **Refines:** none
- **Check:** a value-object method returning void → warn
- **Source:** Evans "Side-Effect-Free Functions" supple-design pattern (*DDD* ch.10) — "all operations of a value object should be side-effect-free functions"
