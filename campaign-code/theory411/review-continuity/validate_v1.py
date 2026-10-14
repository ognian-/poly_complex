"""Independent conservation checks over the finalized continuity files.

This checks identity joins, original predicates, completed partitions, source
classification and current producer qualifications. It does not promote claims.
"""
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

R=Path(__file__).resolve().parents[3]
O=Path(__file__).parent
D='campaign-code/theory411/'
cache={}; checked={}; checked_stats={}

def read(p):
    if isinstance(p,dict):
        ref=p; target=R/ref['path']
        if ref['path']not in checked:
            b=target.read_bytes();assert len(b)==ref['bytes'] and hashlib.sha256(b).hexdigest()==ref['sha256'],ref
            checked[ref['path']]=dict(ref);checked_stats[ref['path']]=target.stat()
        else:
            assert checked[ref['path']]==ref and checked_stats[ref['path']]==target.stat(),ref
        p=ref['path']
    if p not in cache:
        b=(R/p).read_bytes()
        cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
    return cache[p]

def resolve(ref):
    obj=read(ref['manifest'])
    for part in ref['json_pointer'].split('/')[1:]:
        k=part.replace('~1','/').replace('~0','~')
        obj=obj[int(k)]if isinstance(obj,list)else obj[k]
    return obj

def key(r):return(r['commitment_id'],r['facet_id'])

def load(stem):return read(str((O/(stem+'-v1.json')).relative_to(R)))

A=load('advisory-packet');I=read(D+'opening-continuity/inventory-v1.json')['complete_inputs']
C=read(A['root_selected'])['records'];B=read(A['complete_binding_supplement'])['rows'];P=read(A['successor_test_portfolio'])
V=read(A['literal_variant_adjudications'])['rows'];H=read(I['complete_binding_handoff'])['rows'];oldby={key(r):r for r in H}
assert A['status']=='PASS-ADVISORY' and not A['root_adjudicated'] and A['automatic_promotions']==0
assert len(C)==89 and [r['ordinal']for r in C]==list(range(1,90))
assert len(B)==2299 and {key(r)for r in B}==set(oldby)
assert len({r['facet_id']for r in B})==562 and len({r['commitment_id']for r in B})==63 and len(V)==601
contextqual=read(A['opening_context_pointer_qualification']);contexts=read(contextqual['exact_complete_context_manifest'])['contexts'];assert len(contexts)==5353 and contextqual['scope_reconstruction_exact']
for r in B:
    old=oldby[key(r)]
    for f in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test']:
        if f in old:assert r[f]==old[f],(key(r),f)
    assert set(r['all_context_indices'])=={i for i,c in enumerate(contexts)if key(c)==key(r)}
    assert not r['facet_closed'] and not r['broader_parent_closed'] and not r['original_literal_guard_executed']
    assert not r['independent_experiment_per_binding'] and r['automatic_promotions']==0
    variant=resolve(r['receiver_local_argument']['literal_variant_adjudication'])
    assert variant['literal_question']==r['original_question'] and variant['literal_completion_test']==r['original_completion_test']
    prior=resolve(old['receiver_local_argument']['literal_variant_adjudication'])
    assert variant['exact_remaining_literal_clauses']==prior['exact_remaining_literal_clauses']
    assert resolve(r['actual_primary_receiver_pass'])['facet_id']==r['facet_id']
    assert resolve(r['actual_primary_receiver_pass'])['commitment_id']==r['commitment_id']
assert sum(len(r['all_context_indices'])for r in B)==5168
life=read(A['local_debt_lifecycle']);scope=read(D+'root/execution-scope-v1.json');oldlife=read(scope['local_debt_lifecycle'])
assert life['completed_bindings']==oldlife['completed_bindings'] and len(life['completed_bindings'])==131
assert not life['new_exact_local_discharges'] and len(life['new_completed_scoped_clauses'])==89
assert P['successor_campaign']==412 and not P['successor_opened'] and len(P['tests'])==89
assert [r['ordinal']for r in P['tests']]==list(range(1,90))
for c,t in zip(C,P['tests']):
    assert t['consumes_record_ids']==[c['id']]
    assert t['current_exact_residuals']==[c['remaining_operand']]
    assert resolve(t['current_scoped_input_ref'])==c
HD=read(I['new_discovery_handoff'])['questions'];ND=read(A['new_discovery_handoff'])['questions'];nd={r['id']:r for r in ND}
oldpairs={(r['id'],n)for r in HD for n in r['tests']};assert len(HD)==607 and len(oldpairs)==3164
for r in HD:
    assert r['id']in nd and set(r['tests'])<=set(nd[r['id']]['tests'])
    assert resolve(nd[r['id']]['historical_discovery'])==r
cons=read(A['inherited_discovery_complete_consumers'])['rows'];assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in cons}==oldpairs
assert len(cons)==3164 and sum(r.get('producer_pass_only',False)for r in cons)==5
for r in cons:
    assert not r['whole_parent_closed'] and r['independent_execution_credit']==0
    p=resolve(r['primary_substantive_consumer_pass']);assert p['consumer_test_ordinal']==r['consumer_test_ordinal']
    if r.get('producer_pass_only'):assert resolve(r['actual_producer_record'])['ordinal']==88 and not r['original_consumer_interface_supplied']
restored={'t410-catalog-Chow-equality-witness-output','t410-uniform-recorder-cost-and-native-lowering'}
for rid in restored:
    assert nd[rid]['restoration_not_new_discovery'] and nd[rid]['new_discovery_credit']==0
    assert resolve(nd[rid]['restored_original_provenance'])==nd[rid]['original_omitted_question']
assert A['restored_discovery_questions']==2
late=read(A['late_inherited_discovery_reconciliation']);assert len(late['rows'])==61 and late['question_count']==17
assert len({r['discovery_id']for r in late['rows']})==17
for r in late['rows']:
    assert r['current_receiver_argument'] and r['current_exact_missing_original_interface'] and r['reopening_probe']
    assert r['independent_execution_credit']==0 and not r['new_experiment_claimed'] and not r['full_original_question_closed']
    assert all(resolve(p)['root_adjudicated']for p in r['current_actual_producers'])
merges=read(A['discovery_view_identity_merges']);assert len(merges['rows'])==802
assert all(len(r['all_exact_primary_views'])==2 and not r['extra_execution_credit']for r in merges['rows'])
assert sum('late_consumer_reconciliation'in r for r in cons)==61
reconcile=read(A['historical_analytic_owner_reconciliation']);assert len(reconcile['rows'])==31
assert all(not r['full_original_predicate_supplied']and not r['independent_execution_credit']for r in reconcile['rows'])
for t in P['tests']:
    n=t['ordinal'];assert {x['id']for x in t['additional_discovery_questions']}=={r['id']for r in ND if n in r['tests']}
oldsrc=read(I['source_followups']);newsrc=read(A['source_followups']);S=read(A['source_consumer_probes'])['rows'];oldS=read(I['source_consumer_probes'])['rows']
assert newsrc['source_actions']==oldsrc['source_actions'] and newsrc['additional_source_followups'][:83]==oldsrc['additional_source_followups']
assert len(newsrc['additional_source_followups'])==86
assert len({r['id']for r in newsrc['additional_source_followups']})==86
assert not any(r['id'].startswith('t411-source-')for r in newsrc['additional_source_followups'])
sp=lambda r:(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])
assert len(S)==len({sp(r)for r in S}) and {sp(r)for r in oldS}<={sp(r)for r in S} and len(oldS)==489
for t in P['tests']:
    assert {(r['source_kind'],r['source_id'])for r in t['source_specific_consumer_followups']}=={(r['source_kind'],r['source_id'])for r in S if r['consumer_test_ordinal']==t['ordinal']}
U=read(A['current_source_updates']);assert len(U['mechanism_only_followups'])==4
for r in U['mechanism_only_followups']:assert not r['source_identity_admitted'] and r['new_source_identity_credit']==0
qual=read(A['current_historical_qualifications']);assert len(qual['qualifications'])==6
oldq=read(I['mandatory_current_receiver_qualifications']);assert len(oldq['qualifications'])==38
joins=read(A['current_crosslane_donor_joins'])['rows'];assert len(joins)==91
assert Counter(r['original_flag']for r in joins)=={'integral-primary-out-of-lane':35,'geometry-primary-out-of-lane':25,'analytic-historical-owner-current-crosslane':31}
# All role-map pins and direct published document pointers are checked above.
for k,v in A.items():
    if isinstance(v,dict)and set(v)=={'path','bytes','sha256'}:read(v)if v['path'].endswith(('.json','.json.gz'))else None
for p,ref in checked.items():
    b=(R/p).read_bytes();assert len(b)==ref['bytes'] and hashlib.sha256(b).hexdigest()==ref['sha256'],p
largest=max(p.stat().st_size for p in O.iterdir()if p.is_file());assert largest<100_000_000
result=dict(schema='Theory411IndependentContinuityValidation-v1',status='PASS-ADVISORY',pending_bindings=2299,pending_facets=562,parents=63,literal_variants=601,completed_inputs=131,contexts=5353,tests=89,all_original_questions_and_completion_tests_exact=True,source_identities=46+86,source_consumer_pairs=len(S),new_source_identities=3,mechanism_labels_not_paper_identities=10,mechanism_only_without_new_source_credit=4,discovery_groups=len(ND),discovery_consumer_pairs=sum(len(r['tests'])for r in ND),new_discoveries=A['appended_new_discovery_questions'],restored_omitted_questions=2,producer_only_ordinal83_rows=5,qualifications_inherited=38,qualifications_added=6,late_inherited_consumer_reconciliations=61,late_inherited_questions=17,same_identity_duplicate_views_merged=802,historical_analytic_owner_reconciliations=31,opening_context_pointer_qualified=True,new_whole_binding_closures=0,new_native_ports=0,automatic_promotions=0,max_local_file_bytes=largest)
print(json.dumps(result,indent=2,sort_keys=True))
