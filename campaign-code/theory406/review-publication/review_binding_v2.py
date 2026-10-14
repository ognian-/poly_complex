"""Selective independent review of the two append-only discovery corrections."""
from review_publication_v1 import ROOT,D,H,OUT,SEL,read,pin,check,refs,resolve,freeze
from copy import deepcopy
import json

oldpath=D+'review-continuity/advisory-packet-v1.json'
newpath=D+'review-continuity/advisory-packet-v2.json'
old=read(oldpath);new=read(newpath)
assert new['previous_revision']==pin(oldpath)
for p in refs(new):check(p)
changed={'schema','previous_revision','validation','new_discovery_handoff','successor_test_portfolio','successor_preservation','root_directed_discovery_summary_qualification','qualification_precedence'}
assert {k:v for k,v in new.items()if k not in changed}=={k:v for k,v in old.items()if k not in changed}
qref=new['root_directed_discovery_summary_qualification'];Q=read(qref);assert len(Q['records'])==2
assert Q['historical_author_records_unchanged']and Q['discovery_ids_and_consumers_unchanged']and Q['automatic_promotions']==0
assert Q['root_selected']==pin(SEL)and Q['previous_advisory']==pin(oldpath)
records={r['ordinal']:r for r in read(SEL)['records']}
expected={'t406-integral-flat-root-Witt-annihilation':(48,42),'t406-integral-DPP-integral-state-obstruction':(72,75)}
specs={s['id']:s for s in Q['records']};assert set(specs)==set(expected)
for s in specs.values():
    assert (s['primary'],s['secondary'])==expected[s['id']]
    assert resolve(s['root_selected_primary_record'])==records[s['primary']]
    assert resolve(s['root_selected_secondary_record'])==records[s['secondary']]
    assert s['selected_primary_statement']==records[s['primary']]['statement']
    assert s['selected_primary_guards']==records[s['primary']]['guards']
    author=resolve(s['full_original_author_discovery']);assert author['id']==s['id']and author['consumers']==s['preserved_consumer_test_ordinals']
    check(s['evidence'])
assert 'ordinary W4'in specs['t406-integral-flat-root-Witt-annihilation']['actual_current_result']
assert 'Nygaard'in specs['t406-integral-flat-root-Witt-annihilation']['primary_question']
assert 'bistochastic'in specs['t406-integral-DPP-integral-state-obstruction']['actual_current_result']
assert 'conditional transition'in specs['t406-integral-DPP-integral-state-obstruction']['remaining_operand']
A=read(old['new_discovery_handoff']);B=read(new['new_discovery_handoff'])
assert B['previous_revision']==old['new_discovery_handoff']and len(A['questions'])==len(B['questions'])==455
assert [(r['id'],r['tests'])for r in A['questions']]==[(r['id'],r['tests'])for r in B['questions']]
assert sum(len(r['tests'])for r in B['questions'])==2341
top={'schema','previous_revision','root_directed_summary_qualification','qualification_scope','questions'}
assert {k:v for k,v in A.items()if k not in top}=={k:v for k,v in B.items()if k not in top}
for a,b in zip(A['questions'],B['questions']):
    if a['id']not in specs:assert a==b;continue
    s=specs[a['id']]
    fields={'previous_unqualified_discovery','historical_unqualified_primary_next_questions_by_consumer','root_directed_summary_qualification','current_root_qualified_result','current_root_qualified_remaining_operand','next_exact_test','current_primary_producer_test_ordinal','secondary_consumer_test_ordinals','evidence','guards','declared_primary_next_questions_by_consumer'}
    assert {k:v for k,v in a.items()if k not in fields}=={k:v for k,v in b.items()if k not in fields}
    assert resolve(b['previous_unqualified_discovery'])==a
    assert b['historical_unqualified_primary_next_questions_by_consumer']==a['declared_primary_next_questions_by_consumer']
    assert b['evidence'][:len(a['evidence'])]==a['evidence']and b['guards'][:len(a['guards'])]==a['guards']
    assert b['full_new_question_and_guards']==a['full_new_question_and_guards']
    assert b['next_exact_test']==s['primary_question']and b['current_primary_producer_test_ordinal']==s['primary']and b['secondary_consumer_test_ordinals']==[s['secondary']]
    for n in a['tests']:
        before=a['declared_primary_next_questions_by_consumer'][str(n)];after=b['declared_primary_next_questions_by_consumer'][str(n)]
        assert after['historical_unqualified_literal_new_question']==before['literal_new_question']
        assert after['literal_new_question']==after['root_qualified_primary_question']==s['primary_question']
        assert after['consumer_specific_question']==(s['secondary_question']if n==s['secondary']else s['primary_question'])
        extra={'historical_unqualified_literal_new_question','literal_new_question','root_qualified_primary_question','consumer_specific_question','consumer_role','primary_result_record','root_directed_summary_qualification'}
        assert {k:v for k,v in before.items()if k not in extra}=={k:v for k,v in after.items()if k not in extra}
def rebind(v):
    if v==old['new_discovery_handoff']:return deepcopy(new['new_discovery_handoff'])
    if isinstance(v,dict):return{k:rebind(x)for k,x in v.items()}
    if isinstance(v,list):return[rebind(x)for x in v]
    return v
T=rebind(read(old['successor_test_portfolio']));U=read(new['successor_test_portfolio'])
assert len(T['tests'])==len(U['tests'])==89 and U['previous_revision']==old['successor_test_portfolio']
for t in T['tests']:
    for row in t['additional_discovery_questions']:
        if row['id']not in specs:continue
        s=specs[row['id']];row['previous_unqualified_next_exact_test']=row['next_exact_test'];row['next_exact_test']=s['primary_question'];row['current_primary_question']=s['primary_question'];row['consumer_specific_question']=s['secondary_question']if t['ordinal']==s['secondary']else s['primary_question'];row['root_directed_summary_qualification']=qref
T.update(schema=U['schema'],previous_revision=old['successor_test_portfolio'],root_directed_summary_qualification=qref)
assert T==U
v1=read(OUT+'local-binding-review-v1.json');assert v1['status']=='PASS-ADVISORY'and v1['continuity_advisory']==pin(oldpath)
assert old['complete_binding_supplement']==new['complete_binding_supplement']and old['local_debt_lifecycle']==new['local_debt_lifecycle']
out=deepcopy(v1);out.update(schema='Theory406IndependentExactBindingReview-v2',continuity_advisory=pin(newpath),successor_portfolio=new['successor_test_portfolio'],previous_review=pin(OUT+'local-binding-review-v1.json'),previous_review_qualification='The v1 receipt exactly checked all2302 bindings and128 completed inputs but preceded the correction of two NEW discovery summaries. Adopt this v2 receipt with the corrected discovery and successor views; original v1 evidence remains immutable.',root_directed_summary_qualification=qref,qualified_discovery_summaries=2,all453_other_discoveries_unchanged=True,all455_ids_and2341_pairs_unchanged=True,all89_successor_tests_differ_only_by_exact_qualified_discovery_views=True,all_literal_bindings_and_completed_inputs_unchanged=True,review_scope='The v1 exact partition/predicate/producer review is retained. A selective v2 dependency review verifies both primary questions against selected48 ordinary-W4 and selected72 DPP, preserves crystalline42/recorder75 secondary consumers and full author history, and compares every other discovery and every successor field exactly. No numerical replay or extra mathematical authority.')
freeze('local-binding-review-v2.json',out)
print(json.dumps(dict(status='PASS-ADVISORY',qualification=qref,continuity=pin(newpath),local_binding_review=pin(OUT+'local-binding-review-v2.json'))))
