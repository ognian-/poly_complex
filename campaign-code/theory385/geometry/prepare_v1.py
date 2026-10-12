import json,sys,pathlib,hashlib,datetime
sys.path.insert(0,'campaign-code/theory381-385/continuation-prep')
from read_inventory_v1 import Adapter
P=pathlib.Path(__file__).parent; A=Adapter('campaign-code/theory385/continuity-prep/adapter-input-v1.json'); a=A.assignment('geometry')
def pin(p):
 p=pathlib.Path(p);return dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def save(n,d): (P/n).write_text(json.dumps(d,indent=2,ensure_ascii=False))
facets={};bindings=[]
for i in a['owned_incidence_indices']:
 e=A.inventory['incidences'][i];pair=A.pair(e);b=A.binding_payload(*pair)
 compact={k:b[k] for k in ['commitment_id','facet_id','all_context_refs','original_operative_reconstruction_chain','literal_parent_question_record_ref']}
 compact.update(inventory_index=i,latest_coverage_ref=b['latest_receiver']['latest_coverage_ref'],latest_residual_refs=[x['full_decision_ref']for x in b['latest_receiver']['latest_precise_residual_decisions']],completed_clause_refs=[x['full_clause_ref']for x in b['latest_receiver']['completed_partial_clauses_as_inputs']])
 bindings.append(compact)
 if pair[1]not in facets: facets[pair[1]]=dict(facet_id=pair[1],question=b['literal_historical_question'],original_operative_row=b['original_operative_row'],latest_residual=b['latest_receiver']['latest_root_current_residual'],bindings=[])
 facets[pair[1]]['bindings'].append(len(bindings)-1)
tests=[dict(ordinal=i,test_id=t['id'],experiment=t['experiment'],guard=t['exact_current_guard'],hostile=t['cheapest_falsifier'],full_test_ref=A.test_payload(i)['full_test_ref'])for i,t in enumerate(A.portfolio['tests'])if t.get('lane')=='geometry']
# Some portfolio versions store owner under another key: use exact geometry ordinal set.
if not tests:tests=[dict(ordinal=i,test_id=A.portfolio['tests'][i]['id'],experiment=A.portfolio['tests'][i]['experiment'],guard=A.portfolio['tests'][i]['exact_current_guard'],hostile=A.portfolio['tests'][i]['cheapest_falsifier'],full_test_ref=A.test_payload(i)['full_test_ref'])for i in list(range(15,26))+[30,33,34]]
save('compact-assignment-v1.json',dict(schema='Theory385GeometryCompactAssignment-v1',assignment=pin('campaign-code/theory385/continuity-prep/generated/assignment-geometry-v1.json'),documents=A.documents,bindings=bindings,facets=list(facets.values()),parents=[{k:v for k,v in A.parent_payload(cid).items() if k in ['commitment_id','question','completion_test','next_action','full_question_ref','all_literal_parent_fields_ref','full_parent_closed']}for cid in a['primary_parent_ids']],source_actions=[dict(inventory_ordinal=i,**A.actions[i])for i in a['owned_source_action_indices']],completed_input_refs=[dict(inventory_index=i,entry=A.inventory['incidences'][i])for i in a['completed_local_input_indices']],automatic_promotions=0))
save('before-search-v1.json',dict(schema='Theory385GeometryProspectiveFreeze-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline=pin('theory385-baseline.json'),scope=pin('campaign-code/theory385/root/mathematical-scope-v1.md'),assignment=pin(str(P/'compact-assignment-v1.json')),current_input_versions=pin('campaign-code/theory384/root/input-versions-v1.json'),tests=tests,facet_questions=[dict(facet_id=x['facet_id'],question=x['question'])for x in facets.values()],reverse_source_questions=['Kuga Satake Clifford rational symmetric matrices controlled perfect complex obstruction semiregularity','integral binomial cobar bilinear homotopy cubical power divided powers','CM abelian divisor integral saturation three factors','compactified Jacobian theta transverse boundary multiplicity','Picard modular surface theta lift rational H1 cup common cover','Rees proper elliptic supported correspondence logarithmic canonical','relative spin determinant holonomy immersed Floer curvature cancellation'],constructor_chosen=False,automatic_promotions=0))
print('FROZEN',len(bindings),len(facets),len(tests),len(a['owned_source_action_indices']))
