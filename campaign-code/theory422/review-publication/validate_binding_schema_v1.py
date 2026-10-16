"""Independent exact schema/partition check; no mathematical claims added."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,importlib.util,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
CACHE={}
def read(p):
 if p not in CACHE:
  b=(R/p).read_bytes();CACHE[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return CACHE[p]
def pin(p):
 p=str(p.relative_to(R))if isinstance(p,Path)else p;b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def load(r):
 assert pin(r['path'])==r,r['path'];return read(r['path'])
def put(name,x):
 p=D/name;b=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b
 if not p.exists():p.write_bytes(b)
 return pin(p)
def pairs(rows,records=False):
 a=[(r['commitment_id'],r['facet_id'])if records else tuple(r)for r in rows];assert len(a)==len(set(a));return set(a)
def resolve(ref):
 value=load(ref['manifest']);assert ref['full_record_preserved']is True
 for bit in ref['json_pointer'].split('/')[1:]:
  bit=bit.replace('~1','/').replace('~0','~');value=value[int(bit)]if isinstance(value,list)else value[bit]
 return value

def main():
 rawpath='campaign-code/theory422/review-continuity-independent/local-binding-review-v1.json';raw=read(rawpath)
 packetpath='campaign-code/theory422/review-continuity/advisory-packet-v2.json';packet=read(packetpath)
 scopepath='campaign-code/theory422/root/execution-scope-v1.json';scope=read(scopepath)
 selectedref=raw['selected_records'];selected=load(selectedref);openingref=scope['operative_binding_view'];opening=load(openingref)
 assert raw['status']=='PASS-ADVISORY'and raw['independent_of_primary']is True and raw['root_adjudicated']is False and raw['automatic_promotions']==0
 assert raw['accepted_bindings']==[]and raw['literal_decision_pending']is False and raw['final_review']is True
 assert packet['root_selected']==selectedref and packet['local_binding_review']==pin(rawpath)
 assert selected['whole_binding_closures_proposed']==selected['whole_parent_closures_proposed']==0
 assert len(selected['records'])==89 and all(r['full_original_predicate_closed']is False and r['full_parent_closed']is False for r in selected['records'])
 old=pairs(opening['completed_local_pairs']);pending=pairs(opening['operative_pairs']);history=pairs(opening['all_historical_pairs'])
 assert len(old)==158 and len(pending)==2272 and len(history)==2430 and not old&pending and old|pending==history
 assert opening['historical_contexts_preserved']is True and opening['scoped_results_are_inputs']is True
 prevlife=load(scope['local_debt_lifecycle']);life=load(packet['local_debt_lifecycle'])
 assert life['completed_bindings']==prevlife['completed_bindings']and pairs(life['completed_bindings'],True)==old
 assert life['preserve_all_historical_contexts']is True and life['all_broad_original_parents_pending']is True and life['new_whole_binding_closures']==0
 assert len(life['parent_lifecycle'])==63 and all(x['status']=='pending'for x in life['parent_lifecycle'])
 current=load(packet['complete_binding_supplement']);assert pairs(current['rows'],True)==pending
 exactfields=['commitment_id','facet_id','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','all_context_indices']
 fieldchecks=0
 for row in current['rows']:
  assert row['successor_pending']is True and all(row[k]is False for k in ['facet_closed','full_literal_completion_supported','full_parent_closed','broader_parent_closed'])
  inherited=resolve(row['historical_binding'])
  for key in exactfields:
   assert row[key]==inherited[key],(row['commitment_id'],row['facet_id'],key);fieldchecks+=1
  assert row['original_required_producer_is_historical_and_current_completed_inputs_take_precedence']is True
 portfolio=load(packet['successor_test_portfolio']);assert len(portfolio['tests'])==89 and portfolio['successor_opened']is False and portfolio['successor_campaign']==423
 assert all(t['completed_results_are_inputs']is True and t['replay_completed_proofs_as_new_work']is False and t['broader_parents_remain_open']is True for t in portfolio['tests'])
 assert {r['id']for r in selected['records']}<={x for t in portfolio['tests']for x in t['consumes_record_ids']}
 provenance=[pin(rawpath),pin(packetpath),pin(scopepath),selectedref,openingref,scope['local_debt_lifecycle'],packet['local_debt_lifecycle'],packet['complete_binding_supplement'],packet['successor_test_portfolio']]
 result=dict(schema='Theory422IndependentExactBindingReview-v1',status='PASS-ADVISORY',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,recommendation='RETAIN-ALL-COMPOUND-BINDINGS-WITH-COMPLETED-SUBCLAUSE-INPUTS',opening_operative_view=openingref,selected_records=selectedref,new_whole_binding_closures=0,broad_parent_closures=0,accepted_bindings=[],bindings=[],record_ids=[],new_producers=[],pending_bindings=len(pending),old_completed_inputs=len(old),total_completed_inputs=len(old),completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,raw_independent_literal_review=pin(rawpath),exact_preservation_evidence=provenance,verification=dict(historical_pairs=len(history),pending_pairs=len(pending),completed_pairs=len(old),completed_rows_equal_previous=True,pending_original_fields_exact=fieldchecks,selected_records_not_whole_closures=89,successor_tests=89,broad_parents_pending=63,scoped_inputs_preserved=True),scope='Independent operational schema and exact preservation review. The pinned prior independent mathematical/literal review supplies the scope adjudications; this packet supplies no new mathematical proof or closure.',scope_adjudications=raw['mathematical_boundary_reviews'],implementation=pin(Path(__file__)),substantive_research_effort=0,protected_paper_to_execution_effort=0)
 ref=put('local-binding-review-v1.json',result)
 helper='campaign-code/theory422/publication-engineering/review_count_view_v2.py';spec=importlib.util.spec_from_file_location('review_count422',R/helper);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 view,projection=mod.review_count_view(result,ref,openingref,selectedref,read,pin)
 assert view['old_completed_inputs']==view['total_completed_inputs']==158 and view['new_whole_binding_closures']==0 and view['recommendation']=='PRESERVE-EXACT-COMPLETED-PREFIX'
 assert projection['original_review_bytes_unchanged']is True and projection['mathematical_claims_and_exact_binding_partition_unchanged']is True
 # These are in-memory hostile schema fixtures. Actual frozen files are never changed.
 hostiles=[]
 for name,key,value in [('false-preservation','completed_prefix_exactly_preserved',False),('hidden-whole-producer','new_producers',['fake']),('nonzero-closure','new_whole_binding_closures',1),('parent-closure','broad_parent_closures',1),('wrong-old-count','old_completed_inputs',159),('wrong-total-count','total_completed_inputs',159),('wrong-pending-count','pending_bindings',2271),('boolean-promotion','automatic_promotions',False)]:
  bad=copy.deepcopy(result);bad[key]=value;b=(json.dumps(bad,indent=2,sort_keys=True)+'\n').encode();badref=dict(path=ref['path'],bytes=len(b),sha256=sha256(b).hexdigest())
  def fixture_read(path):return bad if path==ref['path']else read(path)
  def fixture_pin(path):return badref if path==ref['path']else pin(path)
  try:mod.review_count_view(bad,badref,openingref,selectedref,fixture_read,fixture_pin)
  except ValueError as e:hostiles.append(dict(name=name,rejected=True,reason=str(e)))
  else:raise AssertionError('Hostile accepted: '+name)
 schema=dict(schema='Theory422IndependentClosureSchemaReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,exact_local_binding_review=ref,raw_literal_review=pin(rawpath),opening_operative_view=openingref,selected_records=selectedref,operative_count_view=pin(helper),implementation=pin(Path(__file__)),exact_pending_pairs=2272,exact_completed_prefix=158,exact_historical_pairs=2430,whole_binding_closures=0,whole_parent_closures=0,derived_view_counts=dict(old_completed_inputs=view['old_completed_inputs'],total_completed_inputs=view['total_completed_inputs']),projection=projection,actual_original_review_bytes_preserved=pin(rawpath)==provenance[0],schema_hostiles=hostiles,hostile_rejections=len(hostiles),scope='Current exact binding-review/count-view compatibility and literal partition preservation only. Global closure helper execution, public runtime, official commitment checks and root adoption remain separate.',substantive_research_effort=0,protected_paper_to_execution_effort=0)
 sr=put('binding-schema-review-v1.json',schema)
 print(json.dumps(dict(status='PASS-ADVISORY',review=ref,closure_schema_review=sr,exact_pending_pairs=2272,completed_prefix=158,original_field_checks=fieldchecks,hostiles=len(hostiles))))
if __name__=='__main__':main()
