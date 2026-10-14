"""Root's one-time complete opening; preserves prior scope and ledger prefix."""
from pathlib import Path
from hashlib import sha256
import json,sys
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory404/root/'
A='campaign-code/theory404/opening-continuity/'
sys.path.insert(0,str(R/'campaign-code/theory404/publication-prep'))
import publication_io_v1 as io
from compact_questions_v1 import resolve_questions,current_contexts,context_inventory
sys.path.insert(0,str(R/'apoly'))
import research_commitments as rc
plan={}
def read(p):return json.loads((R/p).read_bytes())
def raw(p):return plan[p] if p in plan else (R/p).read_bytes()
def pin(p):
 b=raw(p);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 assert not (R/p).exists(),p
 plan[p]=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
 io.PLAN[p]=plan[p]
 return pin(p)
def adopt(source,target):
 x=read(source);x.update(root_adjudicated=True,root_adopted=True,root_adoption_required=False,adjudicated_by='root',authority='root-adopted-complete-opening-obligations-not-execution',advisory_origin=pin(source),automatic_promotions=0)
 return x,put(target,x)
baseline=read('theory404-baseline.json');previous=read(D+'predecessor-current-pointer-v1.json')
contract=read(D+'prospective-research-contract-v1.json');inventory=read(A+'advisory-opening-inventory-v1.json')
assert baseline['repository_commit']==inventory['baseline_commit']
add,addref=adopt(A+'discussion-context-addenda-proposal-v1.json',D+'opening-question-addenda-v1.json')
op,opref=adopt(A+'operative-view-proposal-v1.json',D+'operative-opening-view-v1.json')
portfolio,portref=adopt(A+'execution-test-portfolio-v1.json',D+'execution-test-portfolio-v1.json')
routing,routeref=adopt(A+'lane-routing-v1.json',D+'routing-adjudication-v1.json')
assert len(portfolio['tests'])==89
oldportfolio=read(inventory['current_input_authority']['portfolio']['path'])
for i,(newtest,oldtest) in enumerate(zip(portfolio['tests'][:87],oldportfolio['tests'])):
 assert newtest==dict(oldtest,source=dict(manifest=inventory['current_input_authority']['portfolio'],json_pointer='/tests/'+str(i),full_record_preserved=True))
assert len(op['operative_pairs'])==len(set(map(tuple,op['operative_pairs'])))==2302
assert len(op['completed_local_pairs'])==128
scope=read(A+'merged-scope-proposal-v1.json')
scope['question_addenda'][-1]=addref
scope.update(scope_id='theory404-complete-execution-v1',root_adjudicated=True,root_adopted=True,root_adoption_required=False,adjudicated_by='root',authority='root-frozen-complete-execution-scope',operative_binding_view=opref,operative_view=opref,current_execution_test_portfolio=portref,root_routing_adjudication=routeref,campaign_goal=baseline['goal'],active_goal=baseline['goal'],actual_clean_baseline_commit=baseline['repository_commit'],current_search_configuration=baseline['current_search'],current_manual=baseline['current_manual'],execution_status='Open after root complete-scope adoption and frozen four-client blind pass',question_resolver=pin('campaign-code/theory404/publication-prep/compact_questions_v1.py'),question_resolution='Resolve all original records and cumulative accepted discussion annotations using the pinned Theory404 resolver.',historical_consumed_discussion_supplements=scope['consumed_discussion_supplements'],consumed_discussion_supplements=previous['pending_discussion_supplements'],pending_discussion_supplements=[],paper_to_execution_allocation=contract['planned_effort'],campaign_success_criteria=contract['success_criteria'],campaign_hostile_controls=contract['hostile_controls'],campaign_nonclaims=contract['nonclaims'],primary_frontier=contract['mathematical_priorities'],prospective_research_contract=pin(D+'prospective-research-contract-v1.json'),blind_halo=pin(D+'blind-adjudication-v1.json'),campaign_goal_status='active',enclosing_goal_still_active=True,goal_complete=False,goal_scope_achieved=False,campaign_scope_achieved=False,successor_campaign=405,successor_opened=False)
questions=resolve_questions(scope)
contexts=context_inventory(scope)
assert len(contexts['contexts'])==5353
assert sum(len(current_contexts(q)) for q in questions)==5353
advisory_contexts=read(A+'complete-context-inventory-proposal-v1.json')['contexts']
assert contexts['contexts'][:5344]==advisory_contexts[:5344]
assert {tuple(p) for p in op['operative_pairs']} <= {(q['commitment_id'],c['facet_id']) for q in questions for c in current_contexts(q)}
contexts.update(root_adjudicated=True,adjudicated_by='root',advisory_new_context_hash_qualification='New nine occurrence hashes are recomputed with publication io.canon including its newline. Historical5344 values and all context content/order are preserved.')
contextref=put(D+'complete-opening-context-inventory-v1.json',contexts)
scope['complete_theory404_opening_inventory']=contextref
ledger='discovery-frontier/commitments-v1.jsonl';old=(R/ledger).read_bytes()
assert len(old)==baseline['ledger_prefix']['bytes'] and sha256(old).hexdigest()==baseline['ledger_prefix']['sha256']
events=[json.loads(l) for l in old.splitlines()];assert len(events)==3209
supp=read(previous['pending_discussion_supplements'][0]['path'])
event=dict(schema='ResearchCommitmentEvent-v1',sequence=3210,event='change',scope_id=scope['scope_id'],reason='Root opens authorized Theory404, retaining87 complete inherited tests and adopting two accepted refinements as nine new pending bindings under existing parents. Scope registration is not mathematical execution.',evidence=[addref,portref,routeref],changes=dict(lines=['compiler','hodge','poly','work2','object-per-dimension','fold','rdic','gamma','fox-h','categorical-kahler','discrete-lie','condensed-perfectoid','search'],inputs=supp['mandatory_question_ids'],commitment_ids=supp['cross_line_parent_ids']),automatic_promotions=0)
projection=rc.project(events+[event]);assert sum(x['status']!='closed' for x in projection.values())==63
suffix=(json.dumps(event,sort_keys=True,separators=(',',':'))+'\n').encode();new=old+suffix
scope['opening_event_count']=3210;scope['opening_prefix']=dict(bytes=len(new),sha256=sha256(new).hexdigest())
scope['opening_evidence']=[pin('theory404-baseline.json'),pin(D+'blind-adjudication-v1.json'),contextref,addref,portref]
scoperef=put(D+'execution-scope-v1.json',scope)
qualification=put(D+'opening-qualification-v1.json',dict(schema='Theory404OpeningQualification-v1',status='PASS',root_adjudicated=True,adjudicated_by='root',execution_scope=scoperef,current_input_authority=inventory['current_input_authority'],counts=inventory['counts'],historical_fields_preserved=True,operative_fields_explicitly_routed=True,discussion_contexts_global_positions=list(range(5344,5353)),no_historical_occurrence_index_rewriting=True,automatic_promotions=0))
validation=put(D+'opening-validation-v1.json',dict(schema='Theory404OpeningValidation-v1',status='PASS',root_adjudicated=True,adjudicated_by='root',baseline=pin('theory404-baseline.json'),execution_scope=scoperef,qualification=qualification,counts=inventory['counts'],inherited87_test_fields_equal_with_exact_source_pointer_added=True,all_original_question_cores_preserved=True,all5353_contexts_preserved=True,new_bindings=9,operative_pending_bindings=2302,completed_inputs=128,parents_pending=63,opening_ledger_events=3210,automatic_promotions=0))
assert len(new)<100_000_000 and all(len(b)<100_000_000 for b in plan.values())
for p,b in plan.items():
 target=R/p;target.parent.mkdir(parents=True,exist_ok=True)
 with target.open('xb') as f:f.write(b)
assert (R/ledger).read_bytes()==old
with (R/ledger).open('ab') as f:f.write(suffix)
pointer=read('research-frontier-current.json')
pointer.update(active_campaign='Theory404',active_campaign_status='open',active_baseline=pin('theory404-baseline.json'),active_execution_scope=scoperef,current_opening_portfolio=portref,active_goal=baseline['goal'],campaign_goal=baseline['goal'],current_goal=baseline['goal'],goal_status_snapshot='active',goal_tool_is_authoritative=True,authorized_campaigns=[404],requested_campaign_count=1,campaign_scope_achieved=False,goal_scope_achieved=False,goal_complete=False,enclosing_goal_still_active=True,next_campaign_opened=True,status='Theory404 open with89 complete tests and both conic/original-marking refinements; published mathematical atlas remainsTheory403 until reviewed404publication.',pending_discussion_supplements=[],pending_discussion_mandatory_question_ids=[],incorporated_discussion_supplements=pointer['incorporated_discussion_supplements']+previous['pending_discussion_supplements'],theory404_current_execution_scope=scoperef,theory404_opening_qualification=qualification)
(R/'research-frontier-current.json').write_text(json.dumps(pointer,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='OPENED',scope=scoperef,validation=validation,tests=89,pending_bindings=2302,contexts=5353,automatic_promotions=0)))
