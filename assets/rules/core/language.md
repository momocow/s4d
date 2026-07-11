### CORE-8: Ubiquitous language in code
- **Rule:** Code identifiers MUST match the Ubiquitous Language of their bounded context, and MUST describe effect and purpose rather than implementation mechanism. The language is scoped per bounded context — a single term MAY carry different meanings in different contexts — so identifiers MUST NOT be forced onto one global glossary once more than one context exists.
- **Refines:** none
- **Check:** a domain identifier containing an implementation/mechanism token (e.g. Sql, Http, Json, Impl, Cache, Manager, Helper, Util) → warn
