"""Root maintained defaults and immutable current-campaign manual snapshot."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[2]
cfg=json.loads((R/'search-current.json').read_text());cfg.update(backend='theory357_live_search_current',entrypoint='apoly/theory357_search.py',data=json.loads((R/'theory357-publication.json').read_text())['current'],status='Reviewed cross-lineage literal constructors, multi-mechanism source federation and persistent complete frontier;15standing hard gates open')
cfg['advisory_source_federation']=dict(default_enabled=True,module='theory357_literature',libraries=['literature/september-2026','literature/october-2026-high-value'],original_slots='literature/intake-backlog/theory356/manifest.json',ranking='exact arXiv-ID routing or AND-first/OR-fallback FTS5 BM25; distinct mechanism IDs retained',source_cards_composable=False,native_checker_calls=0,automatic_promotions=0)
cfg['reviewed_mechanism_service']=dict(module='theory357_mechanisms',class_name='ReviewedMechanismService',contracts=49,new_contracts=11,cli='mechanisms --state FILE --round-id ID [--abductive]',requires_explicit_typed_state=True,automatic_promotions=0)
cfg['manual_receiver_bindings']=dict(manifest='adjudication/theory357/manifest.json',records=27,native_interfaces=4,automatic_promotions=0,requires_supplied_literal_input=True,queries_execute_constructors=False)
for lib in [cfg['literature_intake'],*cfg['additional_literature_intakes']]:
 lib['default_enabled']=True;lib['default_route']='Theory357 guarded advisory federation; original standalone intake CLI remains callable';lib['ranking']=cfg['advisory_source_federation']['ranking']
cfg['relation_backlog']['default_enabled']=True;cfg['relation_backlog']['default_route']='Advisory original-slot substring questions attached to current query'
raw=json.dumps(cfg,indent=2,sort_keys=True)+'\n'
for p in ['search-current.json','theory357-search-current.json']:(R/p).write_text(raw)
head='''# Search operator manual — current Theory357

Default entrypoint: `apoly/theory357_search.py`; pointer `search-current.json`; frozen configuration `theory357-search-current.json`. The append-only delta adds58nodes,45grammar declarations and16coordinates. The inherited267 operational registry is supplemented by27 root-adjudicated named literal bindings in `adjudication/theory357/manifest.json`. Four new native interfaces preserve all historical ports and strict authority guards.

| Interface | Input sort | Output sort |
|---|---|---|
| gamma-tilted-observer-and-finite-ancilla | Theory357GammaReceiverInput | Theory357GammaReceiverConstruction |
| actual-diffuse-commutator-gamma | Theory357DiffuseGammaInput | Theory357DiffuseGammaConstruction |
| named-cross-lineage-construction | Theory357NamedCaseInput | Theory357NamedCaseConstruction |
| eml-recorder-and-smooth-routing | Theory357EMLFoldInput | Theory357EMLFoldConstruction |

Gamma has4modes, diffuse1, named cases15 and EML/Fold7. The exact27example triples are `search-examples/t357-FAMILY-PROFILE-{inputs,request,goal}.json`; the registry records every concrete path, receiver, proof and guard. Parameterized constructor resource bounds remain in each native schema. Native raw jets have explicit canonical axes(X,Y,t), independent of JSON key order. The recorder accepts an actual supplied finite machine table; a full universal machine or source forcing is a separate obligation. Named CM/Gale companions retain written geometric realization and marking authority separately from finite tensors. Source-premised point prismatic arguments remain written/imported schemas. All15standing benchmark gates remain open.

Current `query` automatically attaches guarded September/October mechanism candidates, cardless leads and original-slot questions. Multiple mechanism cards from one paper are retained; an exact bare arXiv ID routes directly. AND-first FTS5 BM25 falls back to OR only when needed. These are advisory suggestions with zero native checker calls and no composability or source-to-input cast. Empty results are bounded lexical retrieval outcomes. Queries also expose relevant root-adjudicated literal bindings; overlap does not infer inputs or execute them.

The reviewed mechanism service is an explicit callable proposal/probe/feedback operation on a supplied typed state. Its49contracts include11new selected-source-reviewed mechanisms. Strict and abductive searches retain applicability guards, missing producers and rejection feedback. It does not promote source-global theorems. The two corpus mirrors remain read-only. Complete original-slot accounting and selected mechanism reading do not imply whole-corpus semantic adjudication. Receiver questions and frozen proposal chronology remain in campaign-code/theory357.

Use the installed SymPy/Sage Python described in SETUP.md:

```bash
search357_repo=/home/ogi-agent/github/poly_complex
search357_loader=/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2
search357_libs=/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu:/home/ogi-agent/.local/sage-10.9/lib
search357_python=/home/ogi-agent/.local/sage-10.9/bin/python
search357() {
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$search357_repo/apoly:$search357_repo/tests" \\
    "$search357_loader" --library-path "$search357_libs" "$search357_python" \\
    "$search357_repo/apoly/theory357_search.py" "$@"
}
search357 info
search357 query 'Gamma kernel observer exponential tilt' --limit 4
search357 query '2609.16345' --limit 4
search357 grammar --output-sort Theory357EMLFoldConstruction --limit 2
search357 coordinates --id coord-t357-snc-weights --limit 2
search357 interfaces --output-sort Theory357EMLFoldConstruction \\
  --given search-examples/t357-computation-recorder-routing-inputs.json --limit 2
search357 native --request search-examples/t357-computation-recorder-routing-request.json \\
  --given search-examples/t357-computation-recorder-routing-inputs.json --execute \\
  --goal search-examples/t357-computation-recorder-routing-goal.json \\
  --reviewer 'Theory357 root' --evidence 'reviewed literal table, full-tail inverse and whole-box clearance' --checker-budget 1
search357 mechanisms --state campaign-code/theory357/mechanisms/cli-state.json \\
  --round-id T357.documented-recipe --limit 2
search357 --config theory357-search-current.json info
```

Without `--execute`, a native request only plans. Source cards fail all four native receivers. Incorrect coefficient, trace, domain, branch, authority flags or source realization reject locally; zero checker budget stops before execution. Literal results do not discharge wider benchmark or producer questions. The documented current recipes and independently executed bindings are preserved in `theory357-search-recipes.json` and campaign-code/theory357/review/runtime-*.json. Standard-library Python can run source federation and typed mechanism proposals; actual algebraic/Sage modes require the installed runtime above.

The historical policy occurrence resolver in theory357_policy checks the old AGENTS bytes at a named physical snapshot and current AGENTS separately. It changes no old mathematical pin, source hash, service activation, literal guard or345forcing rejection. Current native services freeze reviewed dependencies, then root changes one activation literal. Training is disabled: the trajectory lane compared deterministic baselines, and no temporal/whole-lineage holdout or learned advantage is claimed.

The persistent research pointer is `research-frontier-current.json`. `python3 apoly/research_commitments.py list` lists unfinished original questions and next actions; `validate --scope planning/after-theory357/scope-v1.json` checks the complete successor. `closure --scope campaign-code/theory357/execution-scope.json` checks this campaign's actual attempts, post-change revisits, publication and full residual handoff. These validators check coverage, not theorems. The mathematical authority and unchanged benchmark clients are explained in theory357-main-integration.md. The current manual and configuration are frozen in theory357-search-manual.md/theory357-search-current.json; the opening files are preserved in theory357-baseline-search-manual.md/theory357-baseline-search-current.json.

Historical versioned instructions follow; their current/default claims apply to their own snapshots. Use matching configurations and dependency environments when reproducing them.

'''
old=(R/'theory357-baseline-search-manual.md').read_text();manual=head+old
for p in ['search-manual.md','theory357-search-manual.md']:(R/p).write_text(manual)
