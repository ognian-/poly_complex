from pathlib import Path
import json,gzip,hashlib
O=Path(__file__).resolve().parent;P=O.parent/'integral-history'
def load(p):return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
b=load(O/'binding-reviews-v1.json.gz')['bindings'];src=load(P/'exact-binding-applications-v1.json.gz')['bindings'];assert len(b)==len(src)==750
for x,y in zip(b,src):
 xx=dict(x);r=xx.pop('independent_review');assert xx==y and r['literal_binding']=={k:y[k]for k in ['commitment_id','facet_id']};assert r['necessary_receiver_equation_and_actual_obstruction'] and not x['broad_parent_closed']
a=load(O/'source-reviews-v1.json')['actions'];orig=load(P/'exact22-source-applications-v1.json')['actions'];assert len(a)==len(orig)==22
for x,y in zip(a,orig):
 xx=dict(x);rr=xx.pop('independent_review');assert xx==y and rr['parent_scope_preserved']==y['commitment_id'] and not rr['full_action_closed']
review=load(O/'review-v1.json');assert len(review['records'])==25 and len({r['record_id']for r in review['records']})==25
for r in review['records']:
 assert r['reviewed_statement'] and r['qualification'] and r['reviewed_current_guards'] and r['retained_residual'] and r['parents'] and not r['full_parent_closed']
 for p in r['proof_and_evidence']:
  assert pin(Path(p['path']))==p
recon=load(O/'reconstruction-v2.json');assert len(recon['checks'])==7 and next(x for x in recon['checks']if x['name']=='AS-genus3-counts')['genus']==3
wp=load(O/'weight12-polynomials-v1.json');assert wp['all_permitted_inputs']==2596 and wp['nonzero_boundary_columns']==513 and wp['all_degree2_face_columns']==957
assert len(load(O/'service-controls-v1.json')['checks'])==24 and len(load(O/'cm11-service-controls-v1.json')['checks'])==7
assert len(load(O/'source-anchor-verification-v1.json')['actions'])==22 and len(load(O/'sevenary-boundary-v1.json')['checks'])==7
lean=(O/'lean-review-v1.log').read_text();assert 'error:'not in lean and lean.count('depends on axioms')==3 and 'sorryAx'not in lean
files=[p for p in sorted(O.rglob('*'))if p.is_file() and p.name!='seal-v1.json' and '__pycache__'not in p.parts]
assert all(p.stat().st_size<100_000_000 for p in files)
receipt=dict(schema='Theory387IndependentIntegralReviewValidation-v1',status='PASS',candidate_records=25,binding_reviews=750,source_reviews=22,service_controls=31,full_weight12_inputs=2596,automatic_promotions=0)
(O/'validation-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');files=[p for p in sorted(O.rglob('*'))if p.is_file() and p.name!='seal-v1.json' and '__pycache__'not in p.parts]
seal=dict(schema='Theory387IndependentIntegralReviewSeal-v1',authority='fresh independent advisory review; root alone integrates',role='skeptical receiver-local reviewer',files=[pin(p)for p in files],primary_mutations=0,atlas_mutations=0,automatic_promotions=0,known_rejected_intermediate_receipts=['reconstruction-v1.json genus display only: usev2','weight12-polynomials-v1.log andv2.log: coordinate-basis mismatch discovered; use final JSON andv3log','auxiliary-v1.log: reviewer zero-padded Smith comparison corrected in auxiliary-v2/v3'],validation=pin(O/'validation-v1.json'))
(O/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n');print('PASS',len(files),'files',sum(p.stat().st_size for p in files),'bytes')
