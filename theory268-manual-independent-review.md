# Theory268 — independent operator manual and CLI review

Advisory read-only interface review; `automatic_promotions=0`.
The maintained manual, pointer and CLI are pinned in the companion JSON.
They are mutable operating surfaces, not frozen historical mathematics.

## Verdict and exact validation boundary

The six documented commands and their authority boundaries match the inspected
implementation. The revised eleven fixture tests pass. The separate native
review exercised thirteen real constructor requests and thirteen independent
test methods. Neither result is a six-command live test against an unpublished
Theory268 atlas. Final current-data publication and live smoke validation
remain the main integrator's closure gate.

This reviewer did not invoke a not-yet-published current configuration, alter
the CLI, run catalogue-building module mains, mutate canonical atlas files,
or install dependencies. The CLI owner made the two changes below after
receiving concrete independent findings.

## Findings resolved before this freeze

1. The earlier claim that all invalid input produces JSON was too broad:
   argparse command-line syntax errors produce usage text and exit two.
   The manual now distinguishes successful JSON results, JSON payload/config/
   dependency rejections, argparse syntax errors and help text.
2. Historical adapter parsing coerced costs through `int`, accepting negative,
   boolean, fractional or string costs before proposal budgeting. The CLI now
   validates literal nonnegative integer costs, exact row fields, distinct
   names, allowed non-hard axes and square/cube references before entering
   that parser. This was a proposal-budget boundary issue, not a theorem
   promotion or atlas-write exploit. A new fixture test covers it.

## Routing, execution authorization and writes

- `search-current.json` selects a local versioned live backend and explicit
  atlas, grammar, coordinate and source-role registry paths. Configured files
  must exist inside the repository. There is no fallback to an older atlas.
  `info` reports the actual configuration and pins; it does not run a source
  query or the backend's catalogue-building main function.
- `query` accesses advisory source retrieval only. `native` requires separate
  literal object occurrences and an interface request. Its default excludes
  the small native catalogue and produces an unexecuted plan.
- `--execute` additionally requires an independent expected-goal file,
  reviewer/evidence text and a declared checker budget. Execution-only options
  are rejected without that flag. The live instance rechecks its issued
  envelope, source pins, object bindings and independently supplied goal.
  Text naming a reviewer is not authentication or proof that review occurred;
  the manual says so.
- `chart` receives the configured atlas, not a hidden historical constant.
  Its queries, overlays and adapter declarations remain proposals. Declaring
  a commuting square or cube is not checking its mathematical content.
- `grammar` returns exact declarations and their source addresses; an old
  `semantic_executable` flag cannot trigger execution. `coordinates` requires
  typed selectors and retains live interpretation warnings and supplements;
  equal values do not identify carriers or coefficients.
- The CLI prints results and has no result-file or atlas-write switch. The
  inspected persistent index creates disposable SQLite caches under the system
  temporary directory. This is consistent with read-only canonical evidence,
  not a claim of zero filesystem activity.

## Truthful API surface and environment instructions

The advertised advanced callable names exist in the inspected modules:
`AtlasSearchQueryV3`, `CoherentAdaptiveAtlasSearchDriver.run`,
`V3SearchBackend`, `AdaptiveSpectralLoop.run`, `AdaptiveLoopConfig`,
`Constructor.solve`, `run_chart` and `run_feedback_v2`.
They require supplied objects, callbacks or diagnostic clients and are not
silently invoked by the ordinary retrieval/native commands. The feedback
implementation permits one first-layer-to-second-layer step in the same
round; later visibility depends on another retrieval round, as documented.
The four spectral modes and hypothetical-operator quarantine also match code.
Existence of those APIs is not a new correctness or performance theorem.

The manual correctly distinguishes the failed Theory267 lexical filter from
the installed deterministic token accumulation, and the Theory268 AC pilot
from a default search policy. Its capped exact-target caveat agrees with the
independent AC review. No speedup, capped completeness or held-out discovery
claim is smuggled into the operator defaults.

The environment recipe is material: default system Python lacks SymPy here;
the audited glibc-wrapper interpreter works but changes directory to `/`.
Absolute CLI and input paths are therefore required under that wrapper.
The default configuration path is already resolved relative to the script;
a supplied `--config` is not. Environment failures remain implementation
failures, not mathematical refusals.

## Tests, non-claims and remaining publication gate

Command run:

```
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -p test_search_manual.py -v
```

All eleven fixture tests passed. They cover planning-only defaults, explicit
execution fields, wrong external goals, retrieval without native proposal,
malformed requests/budgets, configured chart routing, typed coordinates and
errata, declaration-only grammar access, path/import restrictions, dependency
failure reporting and strict adapter costs. These tests deliberately mock the
large live index; they are not substituted for final live-data smoke checks.

Full historical source-role coverage is not full native inhabitance, all
record theorem verification, automatic record-to-port binding, or exhaustive
route search. The current pointer's publication-intent label is not itself a
successful smoke receipt. The main campaign must publish the configured data,
run the six commands on it, and freeze its matching manual/config snapshots.
Reopen this review after changed CLI behavior, routing, serialization,
execution authorization or concrete operator failure.
