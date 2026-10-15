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
for path in [H+'official-closure-check-v1.json',H+'official-successor-check-v1.json',H+'continuity-conservation-v1.json']:
    doc=read(path);assert doc['status']=='PASS' and doc['automatic_promotions']==0
closure=read(H+'official-closure-check-v1.json');successor_check=read(H+'official-successor-check-v1.json')
assert len(closure['pending'])==len(set(closure['pending']))==closure['attempted']==63
assert successor_check['pending']==63 and successor_check['all_pending_in_scope']

public=read(m.PUBLIC);assert public['status']=='PASS' and public['automatic_promotions']==0
assert public['independent_of_primary'] is True
check_pin_tree(public)
registry_path='atlas-deltas/theory419/checked-source-services-v1.json'
registry=read(registry_path)['services']
old_registry=read('atlas-deltas/theory418/checked-source-services-v1.json')['services']
assert len(registry)==289 and registry[:283]==old_registry
assert len({s['id'] for s in registry})==289
assert public['checked_services_discovered']==289
assert (public['current_entrypoint_rule_union'],public['current_entrypoint_interface_union'])==(436,443)
assert public['new_native_rules']==public['new_native_interfaces']==0
assert public['current_configuration']==pin('theory419-search-current-v1.json')
assert public['current_manual']==pin('theory419-search-manual-v1.md')
assert (R/'search-current.json').read_bytes()==(R/'theory419-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory419-search-manual-v1.md').read_bytes()
native_calls=public['native_invocations']
assert {'positive','changed','partial','hostile'}<={x['case_class'] for x in native_calls}
assert all(x['passed'] for x in native_calls)
capture=m.load_capture();adoption=m.load_adoption(read,pin)
runtime=pinned(adoption['roles']['runtime']);native=pinned(adoption['roles']['native'])
native_view=m.runtime_with_native_counts(runtime,native,public,capture,adoption)
assert native_view['current_entrypoint_rule_union']==436 and native_view['current_entrypoint_interface_union']==443
pub=read('theory419-scoped-math-publication-v1.json')
public_counts=m.public_review_counts(public,{s['id'] for s in registry[283:]},pub)
sys.path.insert(0,str(R/'apoly'))
from checked_source_service_qualified import load as load_checked
loaded,*_=load_checked(str(R/'search-current.json'))
assert loaded==registry
assert public['selected_record_count']==89 and public['all_selected_current_records_and_guards_equal']
work_groups=pinned(roles['record_assembly'])['work_groups']
prior_works=read('theory418-work-evidence-manifest-v1.json')['works']
first_work=max(int(Path(w['path']).stem.split('-')[1]) for w in prior_works)+1
assert [g['number'] for g in work_groups]==list(range(first_work,first_work+len(work_groups)))
assert {w['path'] for w in read('theory419-work-evidence-manifest-v1.json')['works']}=={'work-'+str(g['number'])+'.md' for g in work_groups}

evidence_paths=[helper,D+'publication-engineering/review_count_view_v2.py',D+'publication-engineering/whole_binding_closure_v1.py',
    D+'publication-engineering/derive_context_counts_v1.py',H+'input-versions-v1.json',H+'continuity-conservation-v1.json',
    H+'count-semantics-qualification-v1.json',H+'complete-receiver-coverage-v2.json.gz',
    H+'local-binding-completion-v1.json',H+'official-closure-check-v1.json',H+'official-successor-check-v1.json',
    successor_path,m.PUBLIC,registry_path,'theory419-search-current-v1.json','theory419-search-manual-v1.md',
    D+'review-continuity-independent/local-binding-review-v1.json',D+'review-continuity-independent/assembled-continuity-review-v1.json',
    D+'review-continuity-independent/count-bridge-review-v1.json',D+'review-continuity-independent/source-effort-audit-v2.json',D+'review-continuity-independent/new-frontier-conservation-v1.json',D+'review-continuity-independent/source-identity-audit-v1.json',D+'review-continuity-independent/selected-qualification-review-v1.json']
out=dict(schema='Theory419IndependentClosureSchemaReview-v1',status='PASS-ADVISORY',automatic_promotions=0,
    independent_of_primary=True,exact_partition=partition,context_occurrence_counts=counts,partition_hostiles=hostiles,
    checked_services=289,new_checked_services=6,native_rule_union=436,native_interface_union=443,new_native_rules=0,new_native_interfaces=0,
    successor_tests=89,works=len(work_groups),first_work=first_work,last_work=first_work+len(work_groups)-1,successor_campaign=420,successor_opened=False,enclosing_goal_still_active=True,
    source_effort_fraction_estimated=read(D+'review-continuity-independent/source-effort-audit-v2.json')['final_protected_fraction_estimate'],
    actual_public_native_invocations=len(native_calls),public_review_counts=public_counts,
    executed_by_this_reviewer=['Installed exact_partition positive and three hostile partitions','Installed derive_counts on actual full context and root coverage arrays; qualified_coverage_counts with exact reconstructed historical-plus-discussion context inventory',
        'Installed review_count_view with exact frozen no-closure review','Installed runtime_with_native_counts, including narrow absent-false Mellin metadata and unchanged PrincipalProduct417 projection',
        'Installed public_review_counts and actual qualified current service loader','Exact successor, completed prefix, current aliases and work-group comparisons'],
    read_and_pin_checked_not_replayed=['Official commitment closure and successor checker receipts','Independent final public checked/native/manual execution receipts and their exact output pins',
        'Independent current mathematical adjudication and source-effort audits'],
    nonclaims=['No mathematical proof promotion from schema validation.','No whole binding or broad parent is discharged.','No invocation of finish_campaign.validate or root publication writes by this reviewer.',
        'The enclosing five-campaign goal remains active; this review covers419 only.'],
    evidence=[pin(p) for p in evidence_paths])
(O/'closure-schema-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='evidence'},indent=2))
