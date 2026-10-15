"""Review actual installed419 publication/closure inputs; never run closure writes."""
import copy, gzip, hashlib, importlib.util, json, sys
from pathlib import Path

R=Path(__file__).resolve().parents[3]
D='campaign-code/theory419/'
H=D+'root/'
O=Path(__file__).resolve().parent
cache={}
pin_cache={}
def read(path):
    if path not in cache:
        p=R/path;b=p.read_bytes()
        cache[path]=json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
    return cache[path]
def pin(path):
    if path not in pin_cache:
        b=(R/path).read_bytes();pin_cache[path]=dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    return pin_cache[path]
def pinned(ref):
    assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref['path']
    return read(ref['path'])
def check_pin_tree(value):
    if isinstance(value,dict):
        if {'path','bytes','sha256'}<=set(value):
            assert pin(value['path'])=={k:value[k] for k in ('path','bytes','sha256')},value['path']
        for v in value.values():check_pin_tree(v)
    elif isinstance(value,list):
        for v in value:check_pin_tree(v)

helper=D+'publication-engineering/finish_campaign_v7.py'
spec=importlib.util.spec_from_file_location('independent_closure_helper',R/helper)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
roles=m.validate_input_versions(R)['inputs']
opening=read(H+'execution-scope-v1.json')
old_view=pinned(opening['operative_binding_view'])
old_lifecycle=pinned(opening['local_debt_lifecycle'])
lifecycle=pinned(roles['local_debt_lifecycle'])
residual=pinned(roles['residual_decisions'])
conservation=read(H+'continuity-conservation-v1.json')
view=pinned(conservation['operative_view'])
local=read(H+'local-binding-completion-v1.json')
review_path=D+'review-continuity-independent/local-binding-review-v1.json'
review=read(review_path)
projected,projection=m.review_count_view(review,pin(review_path),opening['operative_binding_view'],roles['selected_records'],read,pin)
partition=m.exact_partition(old_lifecycle,lifecycle,old_view,view,local,projected,residual)
assert partition==dict(parents=63,facets=557,bindings=2272,completed_inputs=158,new_whole_binding_closures=0)
assert lifecycle['completed_bindings']==old_lifecycle['completed_bindings']
assert view['operative_pairs']==old_view['operative_pairs']
assert view['completed_local_pairs']==old_view['completed_local_pairs']
inventory=read(H+'opening/inventory-v1.json')['complete_inputs']
contexts=pinned(inventory['complete_context_inventory'])
coverage=read(H+'complete-receiver-coverage-v1.json.gz')
counts=m.derive_counts(contexts,coverage,old_view,None,lifecycle)
expected=dict(historical_contexts=5353,opening_investigated_bindings=2272,opening_investigated_contexts=5067,
    inherited_completed_bindings=158,inherited_completed_contexts=286,new_completed_bindings=0,new_completed_contexts=0,
    successor_pending_bindings=2272,successor_pending_facets=557,successor_active_contexts=5067,
    successor_completed_bindings=158,successor_completed_contexts=286)
assert all(counts[k]==v for k,v in expected.items())
qualification=read(H+'count-semantics-qualification-v1.json')
qualified=pinned(qualification['qualified_coverage'])
check_pin_tree(qualification)
assert qualification['coverage']==pin(H+'complete-receiver-coverage-v1.json.gz')
assert qualification['historical_context_inventory']==opening['complete_inputs']['historical_contexts']
reconstructed_contexts=m.context_inventory(opening)
assert [(r['commitment_id'],r['facet_id']) for r in reconstructed_contexts['contexts']]==[(r['commitment_id'],r['facet_id']) for r in contexts['contexts']]
qualified_counts=m.qualified_coverage_counts(qualification,coverage,qualified,reconstructed_contexts,old_view,lifecycle,None)
assert qualified_counts==counts

hostiles=[]
for name in ('dropped-pending-binding','rewritten-completed-evidence','unsupported-new-whole-closure'):
    sv=copy.deepcopy(view);lc=copy.deepcopy(lifecycle);lo=copy.deepcopy(local)
    if name=='dropped-pending-binding':sv['operative_pairs'].pop()
    elif name=='rewritten-completed-evidence':lc['completed_bindings'][0]['status']='rewritten-by-hostile'
    else:lo['new_whole_binding_closures']=1
    try:m.exact_partition(old_lifecycle,lc,old_view,sv,lo,projected,residual)
    except (ValueError,AssertionError,KeyError) as e:hostiles.append(dict(case=name,rejected=True,reason=str(e)))
    else:raise AssertionError('Hostile partition accepted: '+name)

successor_path='planning/after-theory419/scope-v1.json'
successor=read(successor_path)
assert successor['successor_campaign']==420 and successor['successor_opened'] is False
assert successor['goal_complete'] is False and successor['enclosing_goal_still_active'] is True
assert successor['requested_campaign_count']==opening['requested_campaign_count']==5
assert successor['authorized_campaigns']==opening['authorized_campaigns']
assert successor['root_theory419_successor_test_portfolio']==roles['successor_portfolio']
portfolio=pinned(roles['successor_portfolio'])
assert len(portfolio['tests'])==89
assert portfolio['completed_literal_inputs']==pinned(inventory['successor_test_portfolio'])['completed_literal_inputs']
assert portfolio['mandatory_discussion_question_ids']==read(D+'review-continuity/successor-test-portfolio-v1.json')['mandatory_discussion_question_ids']
assert {q['commitment_id'] for q in successor['questions']}=={p[0] for p in old_view['all_historical_pairs']}

out=dict(schema='Theory419IndependentCountAndSuccessorSchema-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,exact_partition=partition,context_occurrence_counts=counts,partition_hostiles=hostiles,successor_campaign=420,successor_opened=False,enclosing_goal_still_active=True,successor_tests=89,scope='Actual installed partition/context helpers and exact unopened successor metadata. Public invocation and official closure checks remain separate.',evidence=[pin(p)for p in [helper,H+'input-versions-v1.json',H+'continuity-conservation-v1.json',H+'count-semantics-qualification-v1.json',H+'complete-receiver-coverage-v2.json.gz',H+'local-binding-completion-v1.json',successor_path,review_path]])
assert not(O/'count-successor-schema-review-v1.json').exists()
(O/'count-successor-schema-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k!='evidence'},indent=2))
