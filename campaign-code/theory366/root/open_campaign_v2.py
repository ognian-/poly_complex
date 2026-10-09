"""Pin the entire clean predecessor and qualify opening metadata, not old mathematics."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from datetime import datetime, timezone
import json, shutil, subprocess

R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')

head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
assert head=='039562861ec27550506721d2eba2b16a821e0649'
cfg=read('theory365-search-current-v3.json');scope=read('planning/after-theory365/scope-v2.json')
assert(R/'search-current.json').read_bytes()==(R/'theory365-search-current-v3.json').read_bytes()
assert(R/'search-manual.md').read_bytes()==(R/'theory365-search-manual-v3.md').read_bytes()
ledger=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();events=[json.loads(s)for s in ledger.splitlines()]
assert len(events)==707 and events[-1]['sequence']==707
assert pin('discovery-frontier/commitments-v1.jsonl')==scope['opening_prefix']
advice=read('campaign-code/theory366/continuity/opening-advisory-packet-v1.json')
assert advice['status']=='PASS' and advice['counts']['parents']==63 and advice['counts']['facet_ids']==148 and advice['counts']['full_variants']==362
oldpointer=read('research-frontier-current.json')
for label,src in [('configuration','search-current.json'),('manual','search-manual.md'),('frontier-pointer','research-frontier-current.json')]:
 q=R/('campaign-code/theory366/baseline/'+label+Path(src).suffix);q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists() or q.read_bytes()==(R/src).read_bytes();
 if not q.exists():shutil.copyfile(R/src,q)
protocols=['AGENTS.md','research-continuity-protocol.md','benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','search-manual.md','global-relation-complex-roadmap.md','SETUP.md']
baseline=dict(schema='Theory366PinnedBaseline-v1',campaign=366,repository_commit=head,created_utc=datetime.now(timezone.utc).isoformat(),
 clean_tree_observed_before_agent_opening=True,clean_observation='Root initial actual git status --short was empty before goal creation and fresh agents. Opening files are new campaign artifacts, not predecessor dirt.',
 complete_inherited_scope=pin('planning/after-theory365/scope-v2.json'),opening_event_count=707,ledger_prefix=pin('discovery-frontier/commitments-v1.jsonl'),
 current_configuration=pin('theory365-search-current-v3.json'),current_manual=pin('theory365-search-manual-v3.md'),
 atlas=pin(cfg['data']['atlas']),grammar=pin(cfg['data']['grammar']),coordinates=pin(cfg['data']['coordinates']),registry=pin(cfg['data']['registry']),
 runtime_dependencies=pin('theory365-runtime-dependencies.json'),search_revision_dependencies=pin('theory365-search-revision-dependencies.json'),
 predecessor_closure=pin('theory365-closure-v1.json'),predecessor_validation=pin('theory365-validation.json'),predecessor_synthesis=pin('theory365-synthesis.md'),
 inherited_counts=advice['counts'],protocols=[pin(p)for p in protocols],goal=pin('theory366-goal-v1.json'),
 original_frontier_pointer_snapshot=pin('campaign-code/theory366/baseline/frontier-pointer.json'),
 source_boundaries=dict(poly_assist_read_only='../poly-assist',openai_math_read_only='/home/ogi-agent/github/openai/math',selected_primary_versions='Pin individually before actual source consumption; catalogue/source scope never grants theorem authority'),automatic_promotions=0)
if (R/'theory366-baseline.json').exists():
 oldbaseline=read('theory366-baseline.json');assert {k:v for k,v in oldbaseline.items()if k!='created_utc'}=={k:v for k,v in baseline.items()if k!='created_utc'};baseline=oldbaseline
else:write('theory366-baseline.json',baseline)

oldmetadata={k:deepcopy(scope[k])for k in ['scope_id','execution_status','clean_campaign_baseline','campaign_success_criteria','campaign_hostile_controls','campaign_nonclaims','execution_batches','primary_frontier','campaign_local_query_routing']if k in scope}
x=deepcopy(scope)
x.update(scope_id='theory366-complete-execution-v1',execution_status='prospective',historical_campaign_metadata=oldmetadata,
 parent_complete_scope=pin('planning/after-theory365/scope-v2.json'),clean_campaign_baseline=pin('theory366-baseline.json'),baseline=pin('theory366-baseline.json'),
 campaign_success_criteria=['Every original parent/full facet receives a substantive new source/receiver pass and actual later watch; broadened parents remain partial unless full registered tests answered.',
 'New exact receiver-local constructions, guarded source adapters or precise hostile separators advance the atlas; root alone admits and publishes.',
 'All inherited/new variants, sources, guards, alternate proofs, candidates, CP/P/actions and pending routes retained in complete actionable successor.',
 'Fresh blind/conditioned halo, read-only primary/adapter/surprise corpus and verifier-constrained trajectory lanes run; no automatic promotion or ungated training.',
 'Appropriate exact/source/hostile/independent checks and selective formal kernels; maintained actual search/manual and independent live goals tested when changed.',
 'Complete coverage/closure checks, coherent mathematical phase commits, final synthesis/closure and actual clean tree before goal completion.'],
 campaign_hostile_controls=['Literal source/receiver dimension, coefficient, grading, branch and variance mismatches.',
 'Genus3 versus genus2 universal Jacobian, abstract/rational versus integral physical/native/MHS, finite arithmetic versus analytic/random/theorem execution.',
 'Integral wrap2 nonunit versus changed F3 local system; truncated native cube versus auxiliary fullT4; property-T/building not Z4.',
 'Closed moment relative topology/Maslov versus actual m0/HF with brane/Novikov/continuation and two fixed components.',
 'Heavy-tail/entropy-continuity, prescribed versus chosen force, full history versus finite truncation, flat smooth versus analytic germ.',
 'Every full historical facet retains its own exact hostile guards; this list is additional, not exhaustive.'],
 campaign_nonclaims=['No automatic source/search/model promotion, benchmark discharge, universal impossibility or broad-parent closure from a local example.',
 'No deeper native geometric/analytic realization from written schemas; no learned gain/training without readiness; no old trust replay.'],
 primary_frontier='Use all Theory365 actual producers as new inputs to the complete inherited frontier. Fresh searches and source reads choose next receiver-local tests, including both pending cross-line constructions.',
 execution_batches=[dict(name=name,commitment_ids=rec['primary_parents'],all_current_facet_interpretations_mandatory=True,advisory_origin=pin('campaign-code/theory366/continuity/opening-advisory-packet-v1.json'))for name,rec in advice['recommended_clusters'].items()],
 campaign_local_query_routing=dict(configuration=pin('theory365-search-current-v3.json'),manual=pin('theory365-search-manual-v3.md'),parent_context='theory365-question-context-v1.json',advisory_only=True,full_scope_records_required=True),
 opening_metadata_qualifications=advice['metadata_findings'],independent_opening_inventory=advice['inventory'],independent_assignment_crosswalk=advice['crosswalk'])
assert x['questions']==scope['questions'] and x['opening_prefix']==scope['opening_prefix']
write('campaign-code/theory366/execution-scope-v1.json',x)
write('theory366-opening-qualification-v1.json',dict(schema='Theory366RootOpeningQualification-v1',adjudicated_by='root',original_pointer=baseline['original_frontier_pointer_snapshot'],
 historical_closure_pointer=oldpointer['campaign_closure'],correct_predecessor_closure=pin('theory365-closure-v1.json'),historical_scope_baseline=scope['clean_campaign_baseline'],
 current_baseline=pin('theory366-baseline.json'),execution_scope=pin('campaign-code/theory366/execution-scope-v1.json'),
 qualifications=advice['metadata_findings'],mathematical_records_and_ledger_unchanged=True,new_mathematical_producer=False,source_replay_required=False,automatic_promotions=0))
pointer=deepcopy(oldpointer);pointer.update(campaign_closure=pin('theory365-closure-v1.json'),active_campaign=366,
 active_execution_scope=pin('campaign-code/theory366/execution-scope-v1.json'),active_baseline=pin('theory366-baseline.json'),
 opening_qualification=pin('theory366-opening-qualification-v1.json'),status='Theory366 active from committed clean Theory365; complete after-Theory365 frontier carried. Current search data remain Theory365 until new root admission.')
(R/'research-frontier-current.json').write_text(json.dumps(pointer,indent=2,sort_keys=True)+'\n')
for d in ['geometry','clock-object','higher-history','orthogonal','review/math','review/runtime','recurrent','root/final','root/cli','runtime-prep','postchange']:(R/('campaign-code/theory366/'+d)).mkdir(parents=True,exist_ok=True)
print('Pinned Theory366 clean predecessor, all63 full records and entire148/362 frontier; ledger707 unchanged')
