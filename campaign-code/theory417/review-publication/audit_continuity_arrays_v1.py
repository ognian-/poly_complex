#!/usr/bin/env python3
"""Independent actual advisory arrays, source/discovery consumers and exact prefix audit."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,gzip,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def get(ref):assert pin(ref['path'])==ref;return read(ref['path'])
a_path=D+'review-continuity/advisory-packet-v3.json';a=read(a_path);cap=read(D+'publication-engineering/opening-capture-advisory-v1.json');scope=get(cap['execution_scope']);op=get(scope['operative_binding_view']);oldlife=get(scope['local_debt_lifecycle']);ad=get(a['binding_completion_admission']);closed={(r['commitment_id'],r['facet_id'])for r in ad['completed_bindings']};opening=set(map(tuple,op['operative_pairs']));remaining=opening-closed
life=get(a['local_debt_lifecycle']);assert life['completed_bindings']==oldlife['completed_bindings']+ad['completed_bindings'];assert len(life['parent_lifecycle'])==63
coverage=get(a['complete_binding_supplement']);rows=coverage['rows'];pairs=[(r['commitment_id'],r['facet_id'])for r in rows];assert len(pairs)==len(set(pairs))and set(pairs)==opening
assert {r['facet_id']for r in rows}=={f for c,f in opening}
for r in rows:
 assert r['full_parent_closed']is False and r['independent_execution_credit']==0
 assert r['prospective_attempt_accepted']is False and r['root_substantive_attempt_adjudication_required']is True and r['actual_primary_receiver_pass']
 assert r['facet_closed']is ((r['commitment_id'],r['facet_id'])in closed)
 assert r['all_context_indices']and len(r['all_context_indices'])==len(set(r['all_context_indices']))
res=get(a['residual_decisions']);touched=set()
for v in res['residual_targets'].values():
 assert v['full_parent_closed']is False and not v.get('new_pending_records')
 for k in('existing_bindings','cross_line_guard_bindings'):touched|={(r['commitment_id'],r['facet_id'])for r in v.get(k,[])}
assert touched<=remaining
sources=get(a['source_followups']);oldsources=get(cap['source_obligations'])
assert sources['source_actions']==oldsources['source_actions']
assert sources['additional_source_followups'][:len(oldsources['additional_source_followups'])]==oldsources['additional_source_followups']
def source_consumers(r):
 fields=[r[k]for k in('candidate_successor_test_ordinals','consumer_test_ordinals')if k in r]
 assert fields and all(x==fields[0]for x in fields) and fields[0]
 assert len(fields[0])==len(set(fields[0]))
 return fields[0]
declared_sources={(kind,r['source_action_ordinal']if kind=='literal'else r['id'],n)for kind,key in[('literal','source_actions'),('supplemental','additional_source_followups')]for r in sources[key]for n in source_consumers(r)}
oldportfolio=get(cap['inputs']['portfolio']);oldsourceprobes=get(oldportfolio['source_consumer_probes'])
oldsourcepairs={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in oldsourceprobes['rows']}
updates=get(a['current_source_updates'])
updatepairs={(r['source_kind'],r['source_id'],n)for r in updates['rows']for n in r['consumer_test_ordinals']}
expected_sources=oldsourcepairs|updatepairs
assert declared_sources<=expected_sources
sprobes=get(a['source_consumer_probes']);actual_sources=[(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in sprobes['rows']]
assert len(actual_sources)==len(set(actual_sources))and set(actual_sources)==expected_sources
portfolio=get(a['successor_test_portfolio']);tests=portfolio['tests'];assert len(tests)==len({t['id']for t in tests})==89
assert {t['ordinal']for t in tests}==set(range(1,90)) and portfolio['successor_opened']is False
source_handoff=[(r['source_kind'],r['source_id'],t['ordinal'])for t in tests for r in t['source_specific_consumer_followups']]
assert len(source_handoff)==len(set(source_handoff))and set(source_handoff)==expected_sources
oldhand=get(oldportfolio['new_discovery_handoff']);newhand=get(a['new_discovery_handoff']);oldqs=oldhand['questions'];newqs=newhand['questions'];oldids=[q['id']for q in oldqs];newids=[q['id']for q in newqs]
assert len(newids)==len(set(newids))and newids[:len(oldids)]==oldids
oldpairs={(q['id'],n)for q in oldqs for n in q['tests']};newpairs={(q['id'],n)for q in newqs for n in q['tests']}
assert oldpairs<=newpairs
for q in newqs:
 assert q['mandatory_successor_consumers']is True and q['whole_parent_closed']is False
 assert set(map(int,q['declared_primary_next_questions_by_consumer']))==set(q['tests'])
inherited=get(a['inherited_discovery_complete_consumers']);inheritedpairs=[(r['discovery_id'],r['consumer_test_ordinal'])for r in inherited['rows']]
assert len(inheritedpairs)==len(set(inheritedpairs))and set(inheritedpairs)==oldpairs
handoff=[(r['discovery_id'],t['ordinal'])for t in tests for r in t['inherited_discovery_consumer_followups']]
assert len(handoff)==len(set(handoff))and set(handoff)==oldpairs
selected=get(a['root_selected']);selectedids={r['id']for r in selected['records']};mapping=portfolio['complete_consumption_mapping'];assert len(mapping)==len(selectedids)and{r['record_id']for r in mapping}==selectedids
assert {r for t in tests for r in t['consumes_record_ids']}==selectedids
r=dict(schema='Theory417IndependentContinuityArrayReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,continuity_advisory=pin(a_path),actual_root_admission=a['binding_completion_admission'],actual_root_selected=a['root_selected'],actual_completed_prefix_exact=True,actual_completed_append_exact=True,actual_advisory_opening_investigations=len(rows),actual_advisory_pending_partition=dict(bindings=len(remaining),facets=len({f for c,f in remaining}),completed=len(life['completed_bindings']),broad_parents=len(life['parent_lifecycle'])),source_counts=dict(literal=len(sources['source_actions']),inherited_supplemental=len(oldsources['additional_source_followups']),supplemental=len(sources['additional_source_followups']),total=len(sources['source_actions'])+len(sources['additional_source_followups']),consumer_pairs=len(expected_sources)),discovery_counts=dict(inherited=len(oldids),current=len(newids),new=len(newids)-len(oldids),inherited_consumer_pairs=len(oldpairs),current_consumer_pairs=len(newpairs)),all89_primary_consumer_handoffs_complete=True,all_pending_rows_have_actual_primary_receiver_pass=True,all_completed_inputs_preserved=True,source_prefix_exact=True,all_current_source_consumers_present=True,all_inherited_discovery_consumers_present=True,actual_serialized_root_successor_checked=False,root_advisory_promotion_inferred=False,scope='Actual final continuity advisory arrays and actual root admission; serializers/official checks still own root successor publication. Reference coverage is not independent mathematical proof.',audit_program=pin(O+'audit_continuity_arrays_v1.py'),substantive_research_effort=0,protected_paper_to_execution_effort=0)
(R/O/'continuity-array-review-v1.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n');print(json.dumps({k:r[k]for k in('status','actual_advisory_pending_partition','source_counts','discovery_counts')}))
