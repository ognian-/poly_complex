"""Pin the complete clean predecessor; preserve every inherited question."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from datetime import datetime, timezone
import json, shutil, subprocess

R=Path(__file__).resolve().parents[3]
T='campaign-code/theory367/'
def read(p): return json.loads((R/p).read_text())
def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
def write(p,x):
    q=R/p; q.parent.mkdir(parents=True,exist_ok=True)
    assert not q.exists(),p
    q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')

head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
assert head.startswith('f6c172ddf')
cfg=read('search-current.json'); oldscope=read('planning/after-theory366/scope-v1.json')
assert (R/'search-current.json').read_bytes()==(R/'theory366-search-current-v2.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory366-search-manual-v2.md').read_bytes()
raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes()
assert pin('discovery-frontier/commitments-v1.jsonl')==oldscope['opening_prefix']
assert len(raw.splitlines())==oldscope['opening_event_count']==771
for name,src in [('configuration','search-current.json'),('manual','search-manual.md'),('frontier-pointer','research-frontier-current.json')]:
    q=R/(T+'baseline/'+name+Path(src).suffix)
    q.parent.mkdir(parents=True,exist_ok=True)
    assert not q.exists() or q.read_bytes()==(R/src).read_bytes()
    if not q.exists(): shutil.copyfile(R/src,q)
protocols=['AGENTS.md','research-continuity-protocol.md','benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','search-manual.md','global-relation-complex-roadmap.md','SETUP.md']
baseline=dict(schema='Theory367PinnedBaseline-v1',campaign=367,repository_commit=head,created_utc=datetime.now(timezone.utc).isoformat(),clean_tree_observed_before_agent_opening=True,clean_observation='Root actual git status --short empty before new goal/fresh agents. New opening and advisory files belong to Theory367.',complete_inherited_scope=pin('planning/after-theory366/scope-v1.json'),ledger_prefix=pin('discovery-frontier/commitments-v1.jsonl'),opening_event_count=771,current_configuration=pin('theory366-search-current-v2.json'),current_manual=pin('theory366-search-manual-v2.md'),atlas=pin(cfg['data']['atlas']),grammar=pin(cfg['data']['grammar']),coordinates=pin(cfg['data']['coordinates']),registry=pin(cfg['data']['registry']),runtime_dependencies=pin('theory365-runtime-dependencies.json'),search_revision_dependencies=pin('theory366-search-revision-dependencies.json'),source_context=pin('theory366-source-context-manifest-v2.json'),predecessor_closure=pin('theory366-closure-v1.json'),predecessor_validation=pin('theory366-validation.json'),predecessor_synthesis=pin('theory366-synthesis.md'),goal=pin('theory367-goal-v1.json'),protocols=[pin(p)for p in protocols],source_boundaries={'poly_assist':'../poly-assist READONLY','openai_math':'/home/ogi-agent/github/openai/math READONLY','selected_sources':'Pin exact physical version and selected passage BEFORE new receiver constructor selection.'},automatic_promotions=0)
write('theory367-baseline.json',baseline)
scope=deepcopy(oldscope)
scope.update(scope_id='theory367-complete-execution-v1',execution_status='prospective',parent_complete_scope=pin('planning/after-theory366/scope-v1.json'),historical_campaign_metadata={k:deepcopy(oldscope[k])for k in ['scope_id','execution_status','campaign_success_criteria','campaign_hostile_controls','campaign_nonclaims','primary_frontier','campaign_local_query_routing']if k in oldscope},clean_campaign_baseline=pin('theory367-baseline.json'),baseline=pin('theory367-baseline.json'),campaign_success_criteria=['Every carried parent, full facet and late complete test receives a substantive NEW receiver/source/prospective investigation and actual later current producer watch.','Actual receiver-local constructions, guarded adapters, useful executable ports or precise hostile separators advance the searchable typed atlas.','All historical variants, guards, source provenance, alternate paths, candidates and unfinished findings remain in a complete actionable successor.','Fresh blind/conditioned halo, primary/adaptor/orthogonal corpus roles and verifier-constrained trajectory lane run with honest no-op boundaries.','Root adjudicates; exact/source/independent checks and selective Lean where useful; complete current CLI/native guarded recipes tested.','Official coverage/closure, coherent phase commits, final synthesis/closure commit and actually clean tree.'],campaign_hostile_controls=['Retain all individual inherited hostile conditions and full facet guards.','Ordinary ring/topological inverse versus additive splitting; moment sphere class and lost rank80 ambient-boundary attachment data.','Uniform cube quantile versus geometric Jacobian law; square-phase original weighted receiver, branch, deck, ancilla and independent copies before heat mixture.','Written recipe versus genuinely finite typed executable; externally supplied source card is not a native input.','Family quotient removes ranking duplicates only; original distinct proofs, exact guards and all raw branches retained.','No inference from cohomological equality to Chow equality, same-open integral MHS, actual Hodge target map or benchmark discharge.'],campaign_nonclaims=['No automatic source/search/model promotion, broad parent closure from examples, universal no-path or invented native realization.','No learned gain/training without readiness; no replay for trust; mirrors unchanged.'],primary_frontier='Integrate all actual predecessor producers with the complete original-poly/object/Gamma/RDIC/Work2/Fold/EML/geometry frontier, including all new moment topology and law/state routes. Fresh sources and prospective search choose constructors; native ports only for independently checked literal finite operands.',campaign_local_query_routing={'configuration':pin('theory366-search-current-v2.json'),'manual':pin('theory366-search-manual-v2.md'),'parent_context':'theory366-question-context-v1.json','advisory_only':True,'full_original_contexts_required':True})
assert scope['questions']==oldscope['questions']
assert scope['opening_prefix']==oldscope['opening_prefix']
write(T+'execution-scope-v1.json',scope)
pointer=read('research-frontier-current.json')
pointer.update(active_campaign=367,active_baseline=pin('theory367-baseline.json'),active_execution_scope=pin(T+'execution-scope-v1.json'),status='Theory367 active from clean committed Theory366; complete after-Theory366 frontier carried. Current search remains Theory366 before root adjudication.')
(R/'research-frontier-current.json').write_text(json.dumps(pointer,sort_keys=True,indent=2)+'\n')
for d in ['discovery-prep','geometry','clock-object','higher-history','orthogonal','runtime-prep','review/math','review/runtime','recurrent','root/final','root/cli','postchange']:
    (R/(T+d)).mkdir(parents=True,exist_ok=True)
print('PASS Theory367 baseline and unchanged complete successor question bodies; ledger771 unchanged',flush=True)
