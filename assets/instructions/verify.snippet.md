<!-- s4d:begin -->
### DDD conformance (severity-gated)
- Render every active rule id **with its severity** as a reviewer checklist: the
  core pack (`rules/core/modeling/*.md` + `rules/core/implementation/*.md`) plus
  each selected framework pack (`rules/<pack>/*.md`).
- Cheap checks: domain-layer file importing a framework/infra package → DEP-1;
  value-object class exposing a setter → VO-2.
- Enforcement: a detected violation of an `error`-severity rule BLOCKS verify;
  `warn`/`info` violations are reported but do NOT block.
<!-- s4d:end -->
