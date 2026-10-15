"""Fresh final420 closure serialization check; never invokes publication or closure writes."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json,importlib.util,sys
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
D='campaign-code/theory420/';H=D+'root/'
cache={};pins={}
def read(path):
 if path not in cache:
  p=R/path;b=p.read_bytes();cache[path]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
 return cache[path]
def pin(path):
 if path not in pins:
  b=(R/path).read_bytes();pins[path]=dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
 return pins[path]
def pinned(ref):
 assert pin(ref['path'])=={k:ref[k]for k in ('path','bytes','sha256')},ref['path']
 return read(ref['path'])
helper=D+'publication-engineering/finish_campaign_v7.py'
spec=importlib.util.spec_from_file_location('review420_closure',R/helper);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
roles=m.validate_input_versions(R)['inputs'];opening=read(H+'execution-scope-v1.json')
oldview=pinned(opening['operative_binding_view']);oldlife=pinned(opening['local_debt_lifecycle'])
life=pinned(roles['local_debt_lifecycle']);residual=pinned(roles['residual_decisions'])
con=read(H+'continuity-conservation-v1.json');view=pinned(con['operative_view']);local=read(H+'local-binding-completion-v1.json')
reviewpath=D+'review-continuity-independent/local-binding-review-v1.json';review=read(reviewpath)
projected,projection=m.review_count_view(review,pin(reviewpath),opening['operative_binding_view'],roles['selected_records'],read,pin)
partition=m.exact_partition(oldlife,life,oldview,view,local,projected,residual)
assert partition==dict(parents=63,facets=557,bindings=2272,completed_inputs=158,new_whole_binding_closures=0)
assert life['completed_bindings']==oldlife['completed_bindings']
assert view['operative_pairs']==oldview['operative_pairs']and view['completed_local_pairs']==oldview['completed_local_pairs']
hist=m.context_inventory(opening);coverage=read(H+'complete-receiver-coverage-v1.json.gz')
counts=m.derive_counts(hist,coverage,oldview,None,life)
expected=dict(historical_bindings=2430,historical_contexts=5353,opening_investigated_bindings=2272,opening_investigated_contexts=5067,inherited_completed_bindings=158,inherited_completed_contexts=286,new_completed_bindings=0,new_completed_contexts=0,successor_pending_bindings=2272,successor_pending_facets=557,successor_active_contexts=5067,successor_completed_bindings=158,successor_completed_contexts=286)
assert counts==expected
q=read(H+'count-semantics-qualification-v1.json');qc=pinned(q['qualified_coverage']);m.checked_pin_tree(q)
assert m.qualified_coverage_counts(q,coverage,qc,hist,oldview,life,None)==counts
hostiles=[]
for name in ('dropped-pending-binding','rewritten-completed-evidence','unsupported-new-whole-closure'):
 sv=copy.deepcopy(view);lc=copy.deepcopy(life);lo=copy.deepcopy(local)
 if name=='dropped-pending-binding':sv['operative_pairs'].pop()
 elif name=='rewritten-completed-evidence':lc['completed_bindings'][0]['status']='forged'
 else:lo['new_whole_binding_closures']=1
 try:m.exact_partition(oldlife,lc,oldview,sv,lo,projected,residual)
 except(ValueError,AssertionError,KeyError)as e:hostiles.append(dict(case=name,rejected=True,reason=str(e)))
 else:raise AssertionError('Accepted hostile:'+name)
succpath='planning/after-theory420/scope-v1.json';succ=read(succpath)
assert succ['successor_campaign']==421 and succ['successor_opened']is False and succ['goal_complete']is False and succ['enclosing_goal_still_active']is True
assert succ['requested_campaign_count']==opening['requested_campaign_count']==5 and succ['authorized_campaigns']==opening['authorized_campaigns']
assert succ['root_theory420_successor_test_portfolio']==roles['successor_portfolio'];portfolio=pinned(roles['successor_portfolio'])
assert len(portfolio['tests'])==89
assert {q['commitment_id']for q in succ['questions']}=={p[0]for p in oldview['all_historical_pairs']}
for path in [H+'official-closure-check-v1.json',H+'official-successor-check-v1.json',H+'continuity-conservation-v1.json']:
 d=read(path);assert d['status']=='PASS'and d['automatic_promotions']==0
cl=read(H+'official-closure-check-v1.json');sc=read(H+'official-successor-check-v1.json')
assert len(cl['pending'])==len(set(cl['pending']))==cl['attempted']==63 and sc['pending']==63 and sc['all_pending_in_scope']
public=read(m.PUBLIC);m.checked_pin_tree(public);assert public['status']=='PASS'and public['independent_of_primary']is True
regpath='atlas-deltas/theory420/checked-source-services-v1.json';reg=read(regpath)['services'];oldreg=read('atlas-deltas/theory419/checked-source-services-v1.json')['services']
assert len(reg)==293 and reg[:289]==oldreg and len({s['id']for s in reg})==293
assert public['checked_services_discovered']==293 and public['current_receiver_qualification_count']==369 and public['exact_selected_API_queries']==89
assert(public['current_entrypoint_rule_union'],public['current_entrypoint_interface_union'])==(436,443)
assert public['new_native_rules']==public['new_native_interfaces']==0
assert public['current_configuration']==pin('theory420-search-current-v1.json')and public['current_manual']==pin('theory420-search-manual-v1.md')
assert(R/'search-current.json').read_bytes()==(R/'theory420-search-current-v1.json').read_bytes()and(R/'search-manual.md').read_bytes()==(R/'theory420-search-manual-v1.md').read_bytes()
assert {'positive','changed','partial','hostile'}=={x['case_class']for x in public['native_invocations']}
assert all(x['passed']for x in public['native_invocations'])
capture=m.load_capture();adoption=m.load_adoption(read,pin)
runtime=m.runtime_publication_view(read,pin,adoption,capture);native=m.native_publication_view(read,pin,adoption,capture)
assert runtime['view_is_execution_receipt']is False and native['view_is_execution_receipt']is False
projection=m.runtime_with_native_counts(runtime,native,public,capture,adoption)
assert(projection['current_entrypoint_rule_union'],projection['current_entrypoint_interface_union'])==(436,443)
pub=read('theory420-scoped-math-publication-v1.json');pc=m.public_review_counts(public,{s['id']for s in reg[289:]},pub)
sys.path.insert(0,str(R/'apoly'));from checked_source_service_qualified import load
loaded,*_=load(str(R/'search-current.json'));assert loaded==reg
workgroups=pinned(roles['record_assembly'])['work_groups'];prior=read('theory419-work-evidence-manifest-v1.json')['works'];first=max(int(Path(w['path']).stem.split('-')[1])for w in prior)+1
assert[g['number']for g in workgroups]==list(range(first,first+len(workgroups)))
assert{w['path']for w in read('theory420-work-evidence-manifest-v1.json')['works']}=={'work-'+str(g['number'])+'.md'for g in workgroups}
evidence=[helper,H+'input-versions-v1.json',H+'continuity-conservation-v1.json',H+'count-semantics-qualification-v1.json',H+'local-binding-completion-v1.json',H+'official-closure-check-v1.json',H+'official-successor-check-v1.json',succpath,m.PUBLIC,regpath,'theory420-search-current-v1.json','theory420-search-manual-v1.md',reviewpath,D+'review-continuity-independent/final-continuity-review-v1.json',D+'review-continuity-independent/source-effort-audit-v1.json',D+'review-continuity/independent-full-validation-v2.json']
out=dict(schema='Theory420IndependentClosureSchemaReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,exact_partition=partition,context_occurrence_counts=counts,partition_hostiles=hostiles,checked_services=293,new_checked_services=4,current_qualified_records=369,native_rule_union=436,native_interface_union=443,new_native_rules=0,new_native_interfaces=0,successor_tests=89,successor_campaign=421,successor_opened=False,enclosing_goal_still_active=True,works=len(workgroups),first_work=first,last_work=first+len(workgroups)-1,source_effort_fraction_estimated=read(D+'review-continuity-independent/source-effort-audit-v1.json')['final_protected_fraction_estimate'],actual_public_native_invocations=len(public['native_invocations']),actual_public_exact_queries=public['exact_selected_API_queries'],public_review_counts=pc,derived_native_views_remain_nonexecution=True,substantive_research_effort=0,protected_paper_to_execution_effort=0,administrative_serialization_only=True,executed_by_this_reviewer=['Installed exact partition on actual inputs and three hostile schema mutations','Installed exact historical-plus-discussion occurrence derivation and qualified coverage count check','Installed raw-role/native-count bridge preserving nonexecution view labels','Installed public review schema and actual qualified registry loader','Exact unopened successor, preserved binding sets, aliases and contiguous work numbering'],read_and_pin_checked_not_replayed=['Independent mathematical and source-effort reviews','Official closure/successor/conservation checker receipts'],nonclaims=['No mathematical proof promotion, new native admission, whole-binding closure or enclosing goal completion.','No call to finish_campaign.validate or any global publication write.'],evidence=[pin(p)for p in evidence],implementation=pin(str(Path(__file__).relative_to(R))))
f=O/'closure-schema-review-v1.json';raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();assert not f.exists()or f.read_bytes()==raw;f.write_bytes(raw)
print(json.dumps(dict(status=out['status'],report=pin(str(f.relative_to(R))),partition=partition,public_counts=pc),indent=2))
