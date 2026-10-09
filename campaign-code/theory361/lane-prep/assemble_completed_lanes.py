"""Combine successful actual phases with explicit provenance, never replay them."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
OLD='campaign-code/theory361/lane-prep/runs/active-v1/'
NEW='campaign-code/theory361/lane-prep/runs/facets-v2/'
OUT='campaign-code/theory361/lane-prep/runs/active-complete-v2/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(n,x):
 p=R/(OUT+n);p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists(),str(p)
 p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
failure=read(OLD+'failure.json');assert failure['exit_code']==1
assert failure['successful_profiles']==11 and failure['successful_original_questions']==63
assert read(NEW+'completion.json')['status']=='PASS'
names=['profiles-receipt.json','canonical-literal-trajectories.json','conditioned-halo.json',
 'native-inventory.json','original-questions-receipt.json','equal-budget-policy-receipt.json']
refs=[]
for n in names:
 x=read(OLD+n);x['assembled_receipt_origin']=pin(OLD+n)
 x['assembled_without_execution_replay']=True;write(n,x);refs.append(pin(OUT+n))
for n in ['postchange-facet-probes.json','current-metadata-receipt.json']:
 x=read(NEW+n);x['assembled_receipt_origin']=pin(NEW+n)
 x['assembled_without_execution_replay']=True;write(n,x);refs.append(pin(OUT+n))
assert len(read(OUT+'original-questions-receipt.json')['queries'])==63
assert len(read(OUT+'profiles-receipt.json')['profiles'])==11
assert read(OUT+'postchange-facet-probes.json')['facet_count']==33
write('completion.json',dict(schema='Theory361RootAssembledActualLaneCompletion-v2',
 status='PASS',lane='all',receipts=refs,automatic_promotions=0,
 authority='Actual phase assembly only; receiver-local mathematical admissions remain separate',
 original_run_failure=pin(OLD+'failure.json'),successful_new_facet_metadata_run=pin(NEW+'completion.json'),
 successful_original_phases=pin(OLD+'execution-inputs.json'),
 successful_profiles=11,successful_original_questions=63,revised_facets=33,revised_parent_attachments=146,
 independent_software_review=pin('campaign-code/theory361/review/runtime-skeptic/active-v1/actual-runtime-review-final.json'),
 no_successful_constructor_or_original_query_replays=True,
 original_failed_facet_mapping_not_counted_as_complete=True,
 original_first_eleven_facet_queries_preserved_but_new_topic_requests_are_actual_new_investigations=True,
 current_backend_and_mathematical_data_unchanged=True,
 first_origin_or_independent_sample_inflation=False))
print('PASS actualphaseassembly11profiles63originals33facets146attachments; no successful constructor replay')
