#!/usr/bin/env python3
import json,hashlib
from collections import Counter
from pathlib import Path
OUT=Path('campaign-code/theory375/review-chain')
def read(p): return json.loads(Path(p).read_text())
def pin(p):
 b=Path(p).read_bytes(); return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
p=read('theory375-scoped-math-publication-v1.json');records=read(p['records']['path'])['records'];byid={r['id']:r for r in records};assert len(byid)==75
scoped={r['id']:r for r in records if r['record_kind']=='scoped-result'};pending={r['id']:r for r in records if r['record_kind']=='pending-question'}
assert len(scoped)==32 and len(pending)==43
reused=[r for r in pending.values() if r.get('original_advisory_record',{}).get('local_input') in scoped];assert len(reused)==14
for r in records:
 assert r['automatic_promotions']==0 and r['native_ports']==0 and r['semantic_executable'] is False and r['full_parent_closed'] is False
 assert r['original_completion_tests_pending'] is True
 assert isinstance(r['guards'],list) and r['guards'] and all(isinstance(g,str) and g for g in r['guards'])
h=read('campaign-code/theory375/root/residual-handoff-v1.json');assert len(h['rows'])==32
for r in h['rows']:
 s=scoped[r['scoped_record']];q=pending[r['pending_record']]
 assert r['literal_remaining_operand']==s['remaining_operand']==q['statement']
 assert set(s['parents'])==set(q['parents']) and r['full_parent_closed'] is False
old=read('campaign-code/theory374/root/local-debt-lifecycle-v1.json')['completed_bindings'];new=read('campaign-code/theory375/root/local-debt-lifecycle-v1.json')['completed_bindings'];assert len(old)==10 and len(new)==36 and new[:10]==old
expected={'t374-frontier-minimum-invariant-integral-choice-entropy':5,'t374-prospective-finite-native-face-Markov-period-rigidity':4,'t374-prospective-native-semilinear-powers-full-Laurent-extension':6,'t374-frontier-free-radial-resolvent-sharper-Gamma-reset':6,'t374-prospective-seam-compatible-period-retaining-orbit-state':5}
assert dict(Counter(r['facet_id'] for r in new[10:]))==expected
for r in new[10:]:
 assert r['broader_parent_closed'] is False and set(r['new_scoped_producers'])<=set(scoped)
coverage=read('campaign-code/theory375/root/complete-receiver-coverage-v1.json');proposal=read(coverage['engineering_proposal']['path']);assert pin(coverage['engineering_proposal']['path'])==coverage['engineering_proposal'];assert len(coverage['rows'])==2144
for r in coverage['rows']:
 ref=r['full_engineering_binding_ref'];idx=int(ref['json_pointer'].split('/')[-1]);v=proposal['rows'][idx];b=canon(v)
 assert len(b)==ref['canonical_bytes'] and hashlib.sha256(b).hexdigest()==ref['canonical_sha256']
 assert v['commitment_id']==r['commitment_id'] and v['facet_id']==r['facet_id']
 assert r['broader_original_completion_test_satisfied'] is False and r['original_parent_closed'] is False
report={'schema':'Theory375IndependentPublishedIntegrationCheckpoint-v1','status':'PASS-PUBLISHED-MATH; SUCCESSOR-AND-CLOSURE-PENDING','advisory_only':True,'root_adjudicated':False,'mathematical_repromotion':False,'new_records':75,'new_scoped':32,'new_pending':43,'literal_residual_handoffs':32,'reuse_of_existing_pending_question_companions':14,'lifecycle_prefix_retained':10,'new_exact_binding_local_completions':26,'local_completed_facet_counts':expected,'all_original_parents_still_open':True,'actual_pinned_compact_coverage_rows_verified':2144,'record_ids_unique':True,'new_native_ports':0,'automatic_promotions':0,'goal_completion_authorized':False,'inputs':[pin(f) for f in ['theory375-scoped-math-publication-v1.json',p['records']['path'],'campaign-code/theory375/root/local-debt-lifecycle-v1.json','campaign-code/theory375/root/residual-handoff-v1.json','campaign-code/theory375/root/complete-receiver-coverage-v1.json','campaign-code/theory375/root/mathematical-adjudication-v1.md']]}
(OUT/'published-integration-checkpoint-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':report['status'],'new_scoped':32,'new_pending':43,'new_local_bindings':26,'coverage_rows':2144}))
