"""Root maintain current routes and freeze old/current manual configuration bytes."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
R=Path(__file__).resolve().parents[2]
base=json.loads((R/'theory356-baseline.json').read_text());pub=json.loads((R/'theory356-publication.json').read_text())
for name in ('search-current.json','search-manual.md'):
 raw=subprocess.check_output(['git','show',base['commit']+':'+name],cwd=R)
 (R/('theory356-baseline-'+name)).write_bytes(raw)
conf=json.loads((R/'theory356-baseline-search-current.json').read_text());conf.update(backend='theory356_live_search_current',entrypoint='apoly/theory356_search.py',data=pub['current'],status='Literal cubic/affine producers and seven finite component ports; full source-relation accounting; standing15gates open')
conf['relation_backlog']=dict(entrypoint='apoly/theory356_intake_backlog.py',manifest='literature/intake-backlog/theory356/manifest.json',default_enabled=False,authority='advisory original-slot questions; semantic mapping pending',composable=False,automatic_promotions=0,coverage_command='coverage',query_command='query QUERY --limit N',completion={'original_slot_accounting_complete':True,'manual_semantic_mapping_complete':False,'required_source_reading_complete':False,'receiver_local_adjudication_complete':False},counts={'receipt_references':3131,'distinct_exact_ids':2861,'slot_references':22135})
raw=json.dumps(conf,indent=2,sort_keys=True)+'\n'
for name in ('search-current.json','theory356-search-current.json'):(R/name).write_text(raw)
new='''# Search operator manual — current Theory356

Default entrypoint: `apoly/theory356_search.py`; current pointer `search-current.json`; frozen version `theory356-search-current.json`. The new delta contains23nodes,5grammar declarations and10coordinates. The inherited operational registry remains267; literature is advisory and cannot provide native operands. Two new interfaces execute9separate literal modes, with no automatic promotions.

| Interface | Input sort | Output sort |
|---|---|---|
| named-geometric-producer | Theory356GeometricProducerInput | Theory356GeometricProducerConstruction |
| finite-computation-component | Theory356ComputationComponentInput | Theory356ComputationComponentConstruction |

Geometry modes: `residual-scroll`, `affine-cube-cover`. Computation modes: `eml-affine-jet`, `rdic-normalized-core`, `poly-oriented-box`, `object-retained-transition`, `fold-full-tail-history`, `compiler-volume-transport`, `work2-prism-chain`. The former returns the actual dependent scroll or the named cover, with no arbitrary cycle solver. The latter constructs generic base5 components, with no source recorder/PDE or native original C4 cast. Coefficient/domain/branch/variance/orientation/history/source/native-realization guards are in [theory356-main-integration.md](theory356-main-integration.md).

Each geometry mode takes canonical exact rational point strings, at most32bits; each computation mode takes three independent canonical rational tails in[0,1], at most32bits. Both require integer `automatic_promotions=0`. Wrong receiver, coefficients, full-Hodge/universal-machine claims, flags and precision context are rejected. The current service checks both envelope and result promotion flags and all frozen dependencies. EML outputs carry a Lean-checked macro identity and234-node DAG, with the raw jet evaluator explicitly uncompleted. Learned training is disabled; all15standing hard gates remain open.

Use the installed Python/SymPy environment:

```bash
search356_repo=/home/ogi-agent/github/poly_complex
search356_loader=/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2
search356_libs=/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu:/home/ogi-agent/.local/sage-10.9/lib
search356_python=/home/ogi-agent/.local/sage-10.9/bin/python
search356() {
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$search356_repo/apoly:$search356_repo/tests" \\
    "$search356_loader" --library-path "$search356_libs" "$search356_python" \\
    "$search356_repo/apoly/theory356_search.py" "$@"
}
search356 info
search356 query "Actual cubic/affine producers, seven retained computation ports and complete source-relation recovery" --limit 2
search356 grammar --output-sort Theory356ComputationComponentConstruction --limit 2
search356 coordinates --id coord-t356-residual-class --limit 2
search356 interfaces --output-sort Theory356ComputationComponentConstruction \\
  --given search-examples/t356-computation-eml-affine-jet-inputs.json --limit 2
search356 native --request search-examples/t356-computation-eml-affine-jet-request.json \\
  --given search-examples/t356-computation-eml-affine-jet-inputs.json --execute \\
  --goal search-examples/t356-computation-eml-affine-jet-goal.json \\
  --reviewer 'Theory356 root' --evidence 'actual receiver, written proof and independent reconstruction' --checker-budget 1
search356 --config theory356-search-current.json info
```

All9modes have `search-examples/t356-{geometry,computation}-MODE-{inputs,request,goal}.json` triples. Without `--execute`, native requests only produce a plan. The actual backend recipes and output hashes are retained in `theory356-search-recipes.json`; the full native-mode probes are in `theory356-native-probes.json`.

The new literature backlog is a separate explicit advisory service, using the host standard-library Python. It contains3131library receipts/2861exactIDs/22135original statement-proof slots, including all post-takeover September readings, waves44/45 and722OpenAI manuscripts. Original-slot accounting is complete; semantic mapping, required proof reading, theorem verification and receiver realization remain open. Existing card references do not imply slot-to-card coverage. The query is literal case-folded substring matching on original payloads/titles; no semantic ranking or native construction is claimed.

```bash
python apoly/theory356_intake_backlog.py coverage
python apoly/theory356_intake_backlog.py query 'filtration' --paper-id 2609.38002 --kind proof_map --limit 1
python apoly/theory356_intake_backlog.py query 'Ricci flow' --limit 5
python apoly/theory356_intake_backlog.py validate
python apoly/theory356_intake_backlog.py validate --source-bytes
python campaign-code/theory356/frontier.py list --line poly
python campaign-code/theory356/frontier.py validate
```

`resolve SLOT_ID` validates the frozen physical row and original slot. Hashing source bytes does not add reading depth; archive-member pins distinguish member text from raw archive hashes. Later intake publications require a new joined view; they do not retrospectively rewrite this one. Empty lexical results are bounded retrieval outcomes, with no mathematical no-path assertion. Both mirrors remain read-only. The old intake services remain callable with their explicit library roots and frozen authority boundaries.

Historical instructions follow. Run historical recipes with their matching versioned configuration; their old descriptions of current defaults refer to their own snapshots. Theory355 manual/configuration bytes remain in `theory356-baseline-search-manual.md` / `theory356-baseline-search-current.json` and their original versioned files. The v1 frontier’s search/manual pins are checked against its historical baseline; the current version2 view is `discovery-frontier/manifest-v2.json` / `research-frontier-current.json`.

'''
old=(R/'theory356-baseline-search-manual.md').read_text()
for name in ('search-manual.md','theory356-search-manual.md'):(R/name).write_text(new+old)
print('maintained current356 routes; historical/current snapshots frozen')
