<!-- s4d:begin -->
Before implementing, read the DDD rule packs in this schema's `rules/` directory:
always apply the core pack — both `rules/core/modeling/*.md` and
`rules/core/implementation/*.md` (bare concept-prefixed ids such as ENT-1, VO-2,
AGG-5); apply each copied framework pack (`rules/<pack>/*.md` — namespaced ids such
as NEST:ENT-1). When a framework rule REFINES a core rule, the refinement takes
precedence.
<!-- s4d:end -->
