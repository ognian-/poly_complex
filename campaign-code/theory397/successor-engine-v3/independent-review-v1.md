# Independent review of Theory397 v6 and the Theory398 transition

Authority is engineering advice only. No current mathematical result, atlas
admission, campaign closure, or goal completion follows from these controls.

AST comparison of installed Theory397 v5 and proposed v6 finds exactly two
changed functions and one added import. All other top-level definitions and
function bodies are equal. `artifact_sizes` changes only the dirty/staged
inventory call to `changed_paths`; its clean committed-tree path, untracked
enumeration, all newly reachable blob checks, strict decimal 100MB cap, and
final clean-state rechecks are unchanged. `trajectory_check` delegates to the
new helper.

The trajectory helper changes behavior deliberately: it requires explicit
typed-state semantics, integer counts, exact policy terminal totals, equal
per-state allocated and actual checker budgets, raw trace arithmetic, and
ordered unique state identities. It distinguishes canonical states, traces,
checker calls, and executed mathematical families. It retains the zero-training,
zero-promotion, no-readiness and no-ranking-gain boundaries and requires holdout,
leakage, and bounded-no-path qualifications. These are stronger receipt checks;
they do not independently reproduce raw checker executions or verify an
unpinned model-card field.

The inventory optimization uses index-versus-baseline only when fresh
`git diff --quiet` checks before and after that inventory both report no
unstaged differences. An unstaged change or sampled worktree race falls back
to the original worktree-versus-baseline command. This is a bounded sampling
guard, not an atomic repository snapshot or a lock against concurrent index
and worktree mutation. Root's clean closure procedure remains necessary.

All 41 prior engineering controls were rerun from the actual current files.
They cover dynamic publication counts, root decisions, exact pins and source
prefixes, strict size boundaries, trajectory accounting, hostile inputs,
inventory fallbacks, and real temporary-Git inventory equivalence. Fourteen
additional transition tests pass. The latter check exact thirteen-role output,
eleven byte-identical publication modules, simultaneous campaign translation,
historical runtime preservation, fresh blind namespace, source/helper drift,
bad campaigns and paths, wrong closure declarations, clean/remote/goal gates,
and rejection before writes when closure prerequisites are absent.

A full in-memory capture fixture exercises the actual adapted renderer with
artificial one-record inputs. It proves dynamic serialization and retention of
an arbitrary selected-records v17 pin, both dependency maps, thirteen engine
roles plus capture, and computed next work number. It is explicitly a fixture;
it does not attest that Theory397 is closed or that its expected counts hold.

The predecessor v6 validation currently pins its own implementation but not
the imported helper. The successor adapter preserves that historical receipt
and captures the missing execution dependency explicitly. The reviewed source
manifest and capture carry exact v6/helper pins, and the preview rechecks them.
The final four-campaign goal implementation accepts a Theory398
`closure-prep/finish_campaign_v6.py` path. Its documentary v5 reference does not
constrain the operative path check.

Remaining inputs are actual root adoption and completion of Theory397; its
validated, committed, pushed actual clean closure; the resulting current role
map, selected revision, sources, service prefix and complete successor; then
fresh Theory398 blind evidence, full routing, mathematical scope and an active
same-goal root opening request. None are synthesized here.
