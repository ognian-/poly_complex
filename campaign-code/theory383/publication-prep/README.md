# Theory383 publication preparation

Engineering migration of the reviewed Theory382 `publication-prep-v2` and
`closure-prep-v2` helpers. Root supplies and adjudicates every mathematical
input. Preparation and selfchecks publish no mathematics, replace no aliases,
append no ledger events, run no native-policy runner, and perform no commit,
push or goal operation. Theory383 is the third of five requested campaigns;
Theory384 and Theory385 remain after its actual closure.

`campaign_context_v1.py` reads the exact predecessor capture through the frozen
continuity adapter. The observed baseline is
`520e1d881b154f6eb9346ecc8641a5f84261555d`: 41 services, 1,860 ledger events,
first work 41,986, and opening/closing frontier manifests 46/47. These values are
derived from captured evidence, not serializer constants. The complete inherited
41-service object prefix is preserved, including the earlier 32-service prefix.
Root's publication contract supplies all new record, coordinate, work and
service counts; this engineering preparation invents none.

Root creates `../root/input-versions-v1.json` with schema
`Theory383RootInputVersions-v1`, `root_adjudicated:true`,
`automatic_promotions:0`, and an `inputs` object containing exactly these roles.
Every value is an exact `{path,bytes,sha256}` pin:

| Role | Conventional current filename |
| --- | --- |
| `selected_records` | `selected-records-input-v1.json` |
| `residual_decisions` | `root-residual-decisions-v1.json` |
| `residual_handoff` | `residual-handoff-v1.json` |
| `reviewed_mathematics` | `reviewed-mathematics-freeze-v1.json` |
| `local_debt_lifecycle` | `local-debt-lifecycle-v1.json` |
| `record_assembly` | `record-assembly-input-v2.json` |
| `successor_portfolio` | `successor-test-portfolio-v1.json` |

All paths are literal files immediately under `campaign-code/theory383/root/`.
The map accepts later positive integer versions of each exact role basename,
requiring exact hashes, root authority and the existing mathematical guards.
Zero, leading-zero, fractional, crossed-role, wrong-root and symlink paths
reject. No map means execution refuses; conventional names only guide
`--missing`. A later map must preserve frozen history and receive root review;
the helper never chooses or rewrites root versions. Each selected role retains
its original authority predicates, and all seven require zero automatic
promotions. Residual handoff authority is supplied by root's exact map, while
the five formerly root-adjudicated inputs and lifecycle retain their explicit
authority fields.

Historical namespaces are separate. The predecessor lifecycle is resolved from
capture → immutable Theory382 publication → its pinned seven-role map. Thus the
actual Theory382 v2 selected/residual/handoff/review/lifecycle/portfolio and v3
assembly remain the predecessor inputs. They are never downgraded to v1 by
campaign-name substitution. Publication, search, successor and closure pin the
current root input map.

Only root runs these commands with ordinary Python from the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory383/publication-prep/preflight_v1.py --missing
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory383/publication-prep/preflight_v1.py --stage publish
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory383/publication-prep/run_publication_v1.py all
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory383/publication-prep/run_publication_v1.py all --apply
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory383/publication-prep/run_publication_v1.py activate
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory383/publication-prep/run_publication_v1.py activate --apply
```

The individual `publish`, `assemble` and `continuity` stages are also available.
`all` computes all three in memory before installing anything. `--apply`
prechecks every immutable destination, installs identical-or-new files, then
atomically replaces the ledger with its exact opening bytes plus consecutive
root-reviewed events. Completed appends cannot repeat. An interrupted run before
the append can resume identically; after the append, inspect conservation and
proceed to activation. The Git-local lock serializes this runner; legacy writers
may not honor it. This is not a multi-file atomic transaction.

Activation requires the complete publication, source, halo, trajectory, works,
continuity and successor artifacts. All aliases must equal exact predecessor
or current bytes before any replacement. Interrupted activation is repeatable.
Historical ledger references continue to pin their original byte prefixes.

The inherited conservative policy remains: zero new native rules/interfaces,
zero automatic promotions, no broad-parent or new whole-binding closure, no
automatic pending companion facets, evaluation-only trajectory receipts, and
the read-only corpus mirror. New work groups must partition selected IDs once
into consecutive numbers starting at the captured work number. The manual
supports `{total}`, `{scoped}`, `{pending}`, `{new_records}`, `{new_services}`
and `{services}` substitutions. Complete scopes preserve historical question
fields and use references and compact JSON below the strict 100,000,000-byte
cap; preparation copies no complete scope.

Engineering checks cover actual captured pins, changed counts, later versions,
wrong roles/roots, authority and digest tampering, historical service objects,
immutable installation, duplicate/racing ledger appends, expected aliases,
decimal effort fractions and goal boundaries. Run the three `selfcheck*.py`
scripts here and `../closure-prep/selfcheck_v1.py`. The receipts are engineering
evidence only. Fresh mathematical, runtime and publication reviews, literal
manual execution, official continuity checks and actual clean Git closure
remain required before authoritative completion.
