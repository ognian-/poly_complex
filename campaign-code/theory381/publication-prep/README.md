# Theory381 publication preparation

These serializers preserve root-reviewed decisions. They make no mathematical
admission, broad-parent closure, native constructor or goal-completion claim.
The Theory381–385 goal remains active after this intermediate campaign.

The predecessor is Theory380 at `a049d86accf36138889b15e9bdcd4ffb3eda8065`:
604 reviewed entries (359 scoped,245 pending),24 checked services,427 native
rules/439 interfaces,63 parents,557 operative facets,2298 bindings,46 literal
source actions,5307 historical contexts,1732 ledger events. These are opening
conservation sentinels. New result, coordinate, service and work counts come
from the root publication contract. New work numbers start41968.

Run from the repository root with ordinary Python, never `python -O`:

```bash
python3 campaign-code/theory381/publication-prep/preflight_v1.py --missing
python3 campaign-code/theory381/publication-prep/preflight_v1.py --stage publish
python3 campaign-code/theory381/publication-prep/run_publication_v1.py all
python3 campaign-code/theory381/publication-prep/run_publication_v1.py all --apply
python3 campaign-code/theory381/publication-prep/run_publication_v1.py activate
python3 campaign-code/theory381/publication-prep/run_publication_v1.py activate --apply
```

`all` computes publication, assembly and continuity outputs in memory before
writing anything. Without `--apply` it leaves authoritative files unchanged.
The runner uses a Git-local lock; no other agent may write the ledger during an
apply. The three stages can also run separately as `publish`, `assemble`, and
`continuity`; use those only when preceding immutable artifacts already exist.
Individual serializer files deliberately refuse direct invocation.

Apply prechecks every existing destination, installs identical-or-new immutable
files, then replaces the ledger atomically with the exact original prefix plus
the reviewed events. It rechecks the prefix before installation and before the
ledger replacement. A completed append makes a second continuity run fail
safely. If interrupted before the ledger replacement, an identical rerun can
finish. If interrupted afterward, do not rerun continuity; inspect conservation
and proceed to activation. Historical ledger pins continue to designate their
original byte prefix. Legacy writers do not honor this runner's lock.

Activation waits for assembled source, halo and trajectory manifests and the
complete successor. Each alias replacement is atomic. An interruption between
the two aliases is repaired by rerunning `activate`; the command accepts each
alias only at the exact parent or new immutable bytes. The complete multi-file
publication is not one atomic transaction.

Root inputs follow Theory380's reviewed schemas, under
`campaign-code/theory381/root/`. `preflight_v1.py --missing` gives the full list.
In particular:

- `publication-contract-v1.json` must have `root_adjudicated:true`,
  `automatic_promotions:0`, explicit integer `record_count`, `coordinate_count`,
  `work_count`, `new_checked_services`, zero new native counts, and optionally
  `first_work_number:41968`.
- Selected records are distinct scoped results with full evidence, authority,
  guards, remaining operands and existing parent bindings. The registry's first
  24 service objects remain exactly equal to Theory380, including implementation
  and evidence pins. Root service decisions cover every service exactly once.
- Complete receiver coverage and residual decisions address the actual opening
  operative view. All old question fields and historical context arrays survive
  exactly. Whole-binding completions require explicit root lifecycle decisions;
  a completed binding cannot simultaneously retain a residual.
- The successor test portfolio, source-action reviews, fresh mathematical and
  runtime reviews, root blind adjudication, and complete residual handoff must
  be frozen before publishing. The assembly input partitions selected record IDs
  once across consecutive work groups and names the four halo clients with all
  15 gates still open.
- Trajectory input at `review-runtime/trajectory/evaluation-v1.json` retains the
  evaluation-only schema: no training or learned inference,zero training ESS,
  explicit temporal/whole-lineage holdouts, leakage audit, useful partials,
  bounded no-path and equal-budget policy results. A changed readiness gate
  requires a separately reviewed serializer.
- `manual-input-v1.md` supports `{total}`, `{scoped}`, `{pending}`,
  `{new_records}`, `{new_services}`, `{services}` substitutions.

The97.48MB opening scope is conserved with reference fields for new result,
next-action, receiver evidence and portfolio data. The complete scopes use
compact JSON and must remain strictly below100,000,000 bytes. Result counts do
not cause copied per-binding payloads or automatic pending companion facets.

Root still performs independent publication audit, the official commitment
closure/coverage checks, literal public manual execution, effort reconciliation,
synthesis and clean Git closure. Run those after activation. This directory
does not commit, push, update `research-frontier-current.json`, create frontier
manifests or close the tool goal. A prepared successor is not an actual clean
campaign closure.

Theory380 hazards addressed here: stale README finalizer v1 reference; hardcoded
15-service prefix and41960 work start; alias switch before assembly; unchecked
optimized execution; no dry run; non-atomic ledger append. Theory380's separate
`finish_campaign_v1.py` also hardcodes359/604/24/25/1732 and literal command
counts, then sets `goal_complete:true` at clean observation. Do not copy those
closure values. Derive them from the current publication/conservation/manual
receipts and retain `goal_complete:false` through Theory384. Root chooses the
next append-only frontier manifest number from the current opening manifest.

For382–385 reuse the serializers' small IO layer and root input schemas; make a
single reviewed campaign-path/baseline migration per campaign, with new pinned
parent evidence and first work number. Keep counts in root contracts, use the
same current-scope reference fields, and retain campaign-specific frozen code
or exact code pins. There is no need for separate prose or tests per binding,
new closure frameworks, duplicate proof payloads or historical experiment replay.

`selfcheck_v1.py` tests the changed file/ledger mechanics in a temporary
repository. Its receipt covers engineering only. Full381 publication dry-run
awaits the actual root-reviewed inputs.
