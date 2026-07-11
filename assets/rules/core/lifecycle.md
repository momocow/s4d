### CORE-5: One repository per aggregate root
- **Rule:** Each aggregate root SHALL have one repository that returns fully hydrated aggregates; partial loads MUST NOT leak.
- **Refines:** none

### CORE-6: Domain events are past-tense, dispatched post-persistence
- **Rule:** Domain events MUST be named in past tense, MUST be immutable, and SHOULD carry a timestamp and the identity of the entities involved; they MUST be dispatched only after the aggregate is persisted. Events consumed within a single bounded context (domain events) MUST be distinguished from events published across context boundaries (integration events); integration events MUST be asynchronous and dispatched only after the originating transaction commits.
- **Refines:** none
- **Check:** a domain event class exposing a setter or mutable field → warn
