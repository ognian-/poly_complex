"""Maintained current documents, with immutable campaign snapshots."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest(),bytes=(R/p).stat().st_size)
x=read('theory359-search-current-v3.json');p=read('theory360-publication.json');rows=read('theory360-commitment-adjudication-v2.json')['rows']
x.update(backend='theory360_live_search_current',entrypoint='apoly/theory360_search.py',data=p['current'],status='Theory360 fullrational84periods and integraldeck/support/nonabelian intermediates;63fullparents partial,15standinggates open')
x['manual_receiver_bindings'].update(manifest='adjudication/theory360/manifest.json',records=69,new_native_interfaces=6,native_interfaces=16)
x['retained_question_context'].update(manifest='theory360-question-context-v2.json',source_files=62,fresh_source_files=49,source_identities=81,source_parent_associations=sum(len(r['source_ids'])for r in rows))
x['reviewed_portable_native_contracts'].update(manifest='theory360-mechanism-contracts.json',contracts=14,new_contracts=9)
x['runtime_revision']=dict(version=1,actual_native_ports_changed=True,new_ports=6,new_profiles=10,goal_convention='constructed+obstructed; eachpositivefixturemustconstruct',receiver_scope='actualdomain and remainingdebt separate',inherited359_scope_refinement_preserved=True)
x['documentation_revision']=dict(version=1,manual_snapshot='theory360-search-manual.md',executed_closure_descriptor='campaign-code/theory360/execution-scope-v2.json',previous_configuration=pin('theory359-search-current-v3.json'),history_manual='theory359-search-manual-v3.md',operational_backend_and_data_changed=True)
for field in ['literature_intake']:
 x[field]['default_route']='Theory360 guarded advisoryfederation; standaloneintake remainscallable'
for item in x['additional_literature_intakes']:item['default_route']='Theory360 guarded advisoryfederation; standaloneintake remainscallable'
x['recurrent_lanes']=dict(blind='campaign-code/theory360/blind/freeze-manifest-v2.json',conditioned='halo-deltas/theory360/manifest.json',trajectory='theory360-policy-lane.json',readiness='closed',automatic_promotions=0)
raw=json.dumps(x,sort_keys=True,indent=2)+'\n';(R/'theory360-search-current.json').write_text(raw);(R/'search-current.json').write_text(raw)
manual='''# Search operator manual — current Theory360

Use `apoly/theory360_search.py` and `search-current.json`. Immutable campaign
snapshots are `theory360-search-current.json` and `theory360-search-manual.md`.
The current append-only atlas has29343 nodes,45737 grammar declarations and
1443 coordinates. Native inventory is412 rules/424 interfaces;69 literal
bindings retain the exact59 predecessor rows and add10 profiles through six
new ports. All15 standing hard gates and63 broad full questions remain open.

From the repository root, use the installed Sage wrapper documented in SETUP.md:

```bash
./campaign-code/theory358/run-python.sh apoly/theory360_search.py info
./campaign-code/theory358/run-python.sh apoly/theory360_search.py query 'actual triple Pochhammer integral period' --limit 4
./campaign-code/theory358/run-python.sh apoly/theory360_search.py query '2610.00335' --limit 4
./campaign-code/theory358/run-python.sh apoly/theory360_search.py grammar --output-sort ActualTriplePochhammerConstruction360 --limit 2
./campaign-code/theory358/run-python.sh apoly/theory360_search.py coordinates --id coord-t360-full-period-ranks --limit 2
./campaign-code/theory358/run-python.sh apoly/theory360_search.py interfaces --output-sort ActualTriplePochhammerConstruction360 --given search-examples/t360-triple-projective-inputs.json --limit 2
./campaign-code/theory358/run-python.sh apoly/theory360_search.py native --request search-examples/t360-triple-projective-request.json --given search-examples/t360-triple-projective-inputs.json --execute --goal search-examples/t360-triple-projective-goal.json --reviewer 'Theory360 root' --evidence 'actual closed64piece contour, branches, oriented linking and all80 residue periods' --checker-budget 1
./campaign-code/theory358/run-python.sh apoly/theory360_search.py mechanisms --state campaign-code/theory358/search/cli-state-pinned-v2.json --round-id T360.documented-recipe --limit 2
./campaign-code/theory358/run-python.sh apoly/theory359_search_v2.py --config theory359-search-current-v3.json info
```

Without `--execute`, native only plans. Ordinary `query` retrieves advisory
source cards, original-slot questions and root-reviewed literal binding
references; it executes no checkers and infers no operands. New profiles
cover actual triple-Pochhammer cycles, balanced two-star correction, integral
D8 filtration/based cover, original-clock Mellin tail circuits and complex
entangled support data. Their triples are indexed in
`adjudication/theory360/records.jsonl`. The supplied actual input, coefficient,
branch, orientation, marking, time, trace and domain guards are mandatory.
Source cards, wrong sorts/outputs and standing-target casts reject.

Explicit intent is declared in query text or through input_sort/output_sort/
interface kwargs on `theory360_adjudication.query`; CLI query has no sort flags.
Conflicting or unsupported declarations reject before federation. The frozen
359 intent wrapper is bypassed only by routing through its inherited358
federation; the complete69 registry owns current intent and inherited359
metadata clarification stays applied. Receiver-aware rounds and sibling
references are lexical visibility tools, not semantic proofs. Original-slot
queries retain the32 unique shlex-token bound. Short context queries stay
separate from the verbatim original question.

Exact original questions expose `retained_question_context` from
`theory360-question-context-v2.json`, including all81 historical/fresh source
identities across62 physical paths, original actions, historical passages,
current local facets and final root disposition. Forty-nine physical files
and59 new passages were freshly read. Matching a changed query does not infer
an original context. V1 source/context/adjudication packets remain historical;
v2 unions accepted-facet/parent identities and separates historical source
advice from current debt. Whole-paper theorem review remains incomplete.

Actual period rank84 does not remove producer index729 or the distinct3^73
integral deck-equivariant pure-weight splitting obstruction. RationalSNC/
Griffiths premises remain explicit, ordinary integral complements survive,
and no Hodge correspondence is supplied. Mellin receivers return exact
parameter/tail circuits; they do not numerically evaluate the contour or
identify Fox-H. Complex support logs use the admitted finite family and its
rank81 expectation; initial production is infinite, positive-time support
production finite. General complex densities and optimal constants remain
pending. Written prism/groupoid/conditional/EML/source routes do not execute
missing native adapters or standing target maps.

The proposal service retains56 reviewed contracts and requires a state
prepared by `ReviewedMechanismService.pin_question`. Missing/stale/late pins
reject. `apoly/theory358_mechanisms.py pin --state FILE` emits a pinned state
which must be saved before proposals. Fourteen written portable contracts
in `theory360-mechanism-contracts.json` retain the five predecessor contracts
and nine new guarded transfer questions; they do not extend the56-contract
proposal service or automatically adapt receivers.

Dependency verification pins immutable mathematical/source/atlas/grammar/
registry/manual/configuration files and the reviewed PENDING service draft.
Root activates only its declared digest literal after independent draft
review. Maintained manual/config/frontier/roadmap files are not immutable
runtime dependencies. Both source mirrors are read-only. Exact computations,
written analytic/source premises and four elementary Lean kernels retain
separate authority. Automatic promotions remain zero.

`research-frontier-current.json` selects the complete successor. Use
`python3 apoly/research_commitments.py list`,
`validate --scope planning/after-theory360/scope-v1.json`, or
`closure --scope campaign-code/theory360/execution-scope-v2.json` after closure.
These validate coverage, conservation and actual watched passes, not theorems.
Every17 new discovery has explicit parent attachments; priorities never drop
other facets. Current trajectory evaluation groups companion profiles into
five mathematical families, uses equal symbolic/checker budgets and exact
hostile rejection, and trains no model. Temporal/whole-lineage holdout scores
and learned advantage are unclaimed; readiness remains closed.

Historical operational evidence is frozen in
[the preceding manual](theory359-search-manual-v3.md) and campaign-local
snapshots. Reproduce historical recipes with their matching configuration.
The current manual keeps the active recipes here; prior evidence stays intact.
'''
(R/'theory360-search-manual.md').write_text(manual);(R/'search-manual.md').write_text(manual)
print('Current manual/config snapshots prepared;9 documentedrecipes;mutablepointersunfrozen')
