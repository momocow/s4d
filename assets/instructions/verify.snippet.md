<!-- s4d:begin -->
### DDD conformance (severity-gated)
- Render every active rule id **with its severity** as a reviewer checklist: the
  core pack (`rules/core/modeling/*.md` + `rules/core/implementation/*.md`) plus
  each selected framework pack (`rules/<pack>/*.md`).
- Cheap checks are heuristic *signals*, not verdicts — e.g. a domain-layer file
  importing a framework/infra package (→ DEP-1), or a value-object class exposing a
  setter (→ VO-2). Confirm a real violation before acting, honoring each rule's
  allowlist (e.g. DEP-1 permits the domain-modeling kernel and type-only imports
  such as NEST:AGG-1's `IAggregateRoot`/`IEvent`).
- Enforcement: a **confirmed** violation of an `error`-severity rule BLOCKS verify;
  `warn`/`info` violations are reported but do NOT block.
<!-- s4d:end -->
