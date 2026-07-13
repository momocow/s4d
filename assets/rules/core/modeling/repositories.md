### REPO-1: One repository per aggregate root
- **Rule:** Each aggregate root SHALL have one repository that returns fully hydrated aggregates; partial loads MUST NOT leak.
- **Severity:** info
- **Refines:** none
- **Source:** Evans, *DDD* ch.6 "Repositories" (provide repositories only for aggregate roots)
