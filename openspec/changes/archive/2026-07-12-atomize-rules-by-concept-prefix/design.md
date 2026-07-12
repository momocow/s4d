## Context

DDD rules use flat pack ids (`CORE-1..14`, `NEST-1..10`); several core rules
bundle multiple clauses. Refinement is by id, so bundled rules can't be refined
per-clause. This change re-keys every rule by concept and atomizes bundled rules.
Rule *content* is preserved (clauses split verbatim); the only new normative
content is a promoted core repository rule.

## Goals / Non-Goals

**Goals:** concept-prefixed ids (core bare, framework `<PACK>:…`); one atomic
clause per rule; files group prefixes by section; a core `REPO` dependency-
inversion rule; a validator that enforces namespacing + uniqueness + refines-
resolution rather than a derived pack prefix.

**Non-Goals:** no change to rule meaning beyond split boundaries + the new
`REPO-2`; no change to the folder/registry `dir` model; no `requires:` work.

## Decisions

### D1: Concept-prefixed ids
- **Choice:** core ids bare `<CONCEPT>-<n>`; framework ids `<PACK>:<CONCEPT>-<n>`
  (pack id uppercased, e.g. `NEST:ENT-1`). `Refines:` targets use the same ids.
- **Alternatives:** flat scatter or full renumber (rejected — the reason this
  change exists); all-namespaced incl. core (rejected — bare core is less noisy
  and marks the base pack).

### D2: Atomize bundled rules — full core inventory (28 rules, 9 prefixes)

| Prefix | id | clause | from |
|---|---|---|---|
| ENT | ENT-1 | identity equality | CORE-1 |
| ENT | ENT-2 | reject invalid state at construction | CORE-14 (entity) |
| VO | VO-1 | no identity | CORE-2 |
| VO | VO-2 | immutable | CORE-2 |
| VO | VO-3 | validate on construction | CORE-2 |
| VO | VO-4 | structural equality | CORE-2 |
| AGG | AGG-1 | root is sole entry point | CORE-3 |
| AGG | AGG-2 | invariants enforced inside the boundary | CORE-4 |
| AGG | AGG-3 | reject invalid state at construction | CORE-14 (aggregate) |
| AGG | AGG-4 | operations state explicit post-conditions | CORE-4 |
| AGG | AGG-5 | at most one aggregate modified per transaction | CORE-4 |
| AGG | AGG-6 | reference other aggregates by identity | CORE-9 |
| AGG | AGG-7 | cross-aggregate consistency is eventual | CORE-10 |
| REPO | REPO-1 | one repository per aggregate root, fully hydrated | CORE-5 |
| REPO | REPO-2 | repository is a domain port implemented in infra | **new** (was NEST-3) |
| EVT | EVT-1 | named in past tense | CORE-6 |
| EVT | EVT-2 | immutable, carry timestamp + involved identity | CORE-6 |
| EVT | EVT-3 | dispatched only after persistence | CORE-6 |
| EVT | EVT-4 | domain vs integration events distinguished | CORE-6 |
| SVC | SVC-1 | stateless domain service, UL-named | CORE-11 |
| DEP | DEP-1 | domain free of framework/infra imports | CORE-7 |
| DEP | DEP-2 | standalone classes / low intra-domain coupling | CORE-13 |
| LANG | LANG-1 | identifiers match the ubiquitous language | CORE-8 |
| LANG | LANG-2 | names describe purpose, not mechanism | CORE-8 |
| LANG | LANG-3 | language scoped per bounded context | CORE-8 |
| CQS | CQS-1 | queries have no observable side effects | CORE-12 |
| CQS | CQS-2 | commands return no domain data | CORE-12 |
| CQS | CQS-3 | value-object operations are side-effect-free | CORE-12 |

### D3: Framework inventory (nestjs, 12 rules) — `NEST:<CONCEPT>-<n>`

| id | clause | from | Refines |
|---|---|---|---|
| NEST:ENT-1 | explicit `equals`, not ORM identity map | NEST-1 | ENT-1 |
| NEST:AGG-1 | framework-agnostic aggregate root (`IAggregateRoot`) | NEST-7 | DEP-1 |
| NEST:PERS-1 | no NestJS/ORM decorators on domain classes | NEST-2 | DEP-1 |
| NEST:PERS-2 | aggregate state crosses boundary as serialized data | NEST-2 | DEP-1 |
| NEST:REPO-1 | repository port + `@Injectable()` adapter | NEST-3 | REPO-2 |
| NEST:REPO-2 | backend chosen behind the port; no infra imports above it | NEST-3 | REPO-2 |
| NEST:VO-1 | value objects as embedded/serialized columns | NEST-4 | VO-2 |
| NEST:DI-1 | ports wired via injection tokens | NEST-5 | none |
| NEST:UOW-1 | unit of work brackets state-changing use-cases | NEST-9 | AGG-5 |
| NEST:EVT-1 | events published post-commit (outbox/after-commit) | NEST-6 | EVT-3 |
| NEST:CQRS-1 | CQRS read/write port separation | NEST-8 | REPO-1 |
| NEST:EVT-2 | event-driven cross-aggregate orchestration (sagas) | NEST-10 | AGG-7 |

### D4: File layout (sections within files)
- `rules/core/model.md`: ENT · VO · SVC
- `rules/core/aggregates.md`: AGG (+ the `<!-- Rule entry format -->` comment)
- `rules/core/lifecycle.md`: REPO · EVT
- `rules/core/design.md`: DEP · LANG · CQS
- `rules/nestjs/`: `aggregate.md` (NEST:ENT, NEST:AGG), `persistence.md`
  (NEST:PERS, NEST:REPO, NEST:VO, NEST:DI, NEST:UOW), `cqrs.md` (NEST:CQRS, NEST:EVT)

### D5: Validator
- **Choice:** id header regex accepts optional `<PACK>:` namespace
  (`^### ((?:[A-Z]+:)?[A-Z]+-\d+):`). Drop pack-id→prefix derivation. Enforce:
  ids unique globally; every `Refines:` resolves; every id under a framework
  pack `dir` is namespaced `<PACKID-UPPER>:…`; every id under `rules/core/` is
  bare (no `:`).

## Risks / Trade-offs

- [Risk] A clause dropped or an id typo'd during the rename → Mitigation:
  `validate_rules.py` fails on dup/unknown-refines; diff clause count (28 core +
  12 nestjs = 40 rule headers) before/after; every old clause maps to exactly
  one new id per the tables above.
- [Trade-off] One-time rewrite of all ids + `Refines:` + the main spec → accepted;
  it is the point of the change.
- [Trade-off] `NEST:CONCEPT-n` is more verbose than `NEST-n` → accepted for the
  refinement clarity it buys.

## Migration Plan

Internal refactor, no runtime surface. 1) Rewrite core files with concept ids
(atomized) + new `REPO-2`. 2) Rewrite nestjs files with `NEST:` ids and updated
`Refines:`. 3) Update `validate_rules.py`. 4) Re-sync `ddd-rule-packs` main spec
wording. 5) `python3 assets/validate_rules.py` → `ok`. Rollback: revert commit(s).

## Open Questions

None — scheme (D1), inventory (D2/D3), layout (D4), validator (D5) all settled.
