from pathlib import Path
import importlib.util,json,hashlib
D=Path('campaign-code/theory398/review-analytic');p=Path('campaign-code/theory398/root/five_scale_service_v2.py');s=importlib.util.spec_from_file_location('review_corrected_service',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def pin(p):
 b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
old=json.loads((D/'service-semantic-hostile-v1.json').read_text());rows=[]
for r in old['receipts']:
 z=m.execute(r['request']);assert z['schema']=='Theory398FiveScaleWitness-v2';assert z['matched'][-2:]==['requested rational regular p1','requested rational regular p2'];assert z['regular_value_semantics']['request_identified_as_original_law_fibre'] is False;assert z['regular_value_semantics']['original_law_fibre_exists_in_family'] is True
 for k in ['parameter_cell','parameter_values','inverse_scale_boxes','tilted_weight_boxes','physical_strip','seventh_residue_disjoint','proof']:assert z[k]==r['output'][k]
 rows.append({'request':r['request'],'corrected_output':z,'mathematical_box_and_proof_unchanged':True})
for field in ['p1','p2']:
 req=dict(old['receipts'][0]['request']);req[field]='0'
 try:m.execute(req)
 except ValueError:pass
 else:raise AssertionError('out of rectangle accepted')
out={'schema':'Theory398FiveScaleSemanticCorrectionReview-v1','reviewed_service':pin(p),'original_bug':pin(D/'service-semantic-hostile-v1.json'),'rows':rows,'status':'semantic correction accepted; runtime/parser remains separately reviewed','mathematical_proof_status':'Unchanged family theorem and reconstructed64cells112edges.','out_of_rectangle_rejections':2,'automatic_promotions':0};(D/'service-correction-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
prior=json.loads((D/'advisory-packet-v1.json').read_text())
# Operative v2 uses portable repository-relative pins and preserves the v1 seal.
for r in prior['files'].values():
 if r['path'].startswith(str(Path.cwd())+'/'):r['path']=str(Path(r['path']).relative_to(Path.cwd()))
prior['schema']='Theory398AnalyticSkepticalReview-v2';prior['overall']='accept scoped mathematics with explicit uniform-tail topology and Phi_W state; additive servicev2 semantic correction independently accepted';prior['prior_frozen_review']=pin(D/'advisory-packet-v1.json');prior['prior_seal']=pin(D/'seal-v1.json');prior['service_correction']=pin(D/'service-correction-review-v1.json');prior['files']['service-correction-review-v1.json']=pin(D/'service-correction-review-v1.json')
(D/'advisory-packet-v2.json').write_text(json.dumps(prior,indent=2)+'\n')
seal={'schema':'Theory398AnalyticReviewSeal-v2','authority':'Frozen advisory review with independently accepted root service semantic correction. V1 evidence and seal unchanged.','files':[pin(p) for p in sorted(D.iterdir()) if p.is_file() and p.name!='seal-v2.json'],'automatic_promotions':0};(D/'seal-v2.json').write_text(json.dumps(seal,indent=2)+'\n')
# Verify both append-only seals and all direct pins, without changing any evidence.
for sn in ['seal-v1.json','seal-v2.json']:
 for r in json.loads((D/sn).read_text())['files']:
  got=pin(Path(r['path']));assert got['bytes']==r['bytes'] and got['sha256']==r['sha256'],r['path']
print(json.dumps({'advisory':pin(D/'advisory-packet-v2.json'),'seal':pin(D/'seal-v2.json'),'corrected_cases':2,'hostiles':2}))
