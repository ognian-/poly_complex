from pathlib import Path
import json,hashlib,gzip
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
qual=[pin('campaign-code/theory370/root/CM15-carrier-qualification-v1.md'),pin('campaign-code/theory370/root/CM15-carrier-exact-receipt-v1.json'),pin('campaign-code/theory370/review/geometry/carrier-qualification-manifest-v1.json'),pin('campaign-code/theory370/review/publication/carrier-qualification-integrity-v1.json')]
source=read('theory370-source-context-manifest-v1.json');source.update(schema='Theory370PinnedSourceContext-v2',previous=pin('theory370-source-context-manifest-v1.json'),append_only_carrier_qualification=qual,qualification_origin='Concrete root serializer error; actual primary full-Jacobian producer/math unchanged. This is a needed changed-guard source/receiver audit, not new wholesale literature intake.')
freeze('theory370-source-context-manifest-v2.json',source)
work=41911;title='CM15 full-Jacobian mixed-factor carrier qualification';result='The exceptional integral tau vector belongs to full genus-seven Jac(C15), with mixed factor ranks8,2,4 and tau multidegree(2,1,1). Primitive means its gcd-one integral vector. Projection to the dimension-four factor alone is zero; the full1001-coordinate marking and actual same-surface cycle problem remain.'
e=freeze('evidence/Theory370-work-41911-v1.json',dict(schema='Theory370MathematicalCarrierQualification-v1',work=work,result=result,evidence=qual,previous=pin('theory370-work-evidence-manifest-v1.json'),publication=pin('theory370-scoped-math-publication-v2.json'),automatic_promotions=0,full_parent_closed=False,native_ports=0))
p=R/'work-41911.md';text=f'# Work {work}: {title}\n\n{result}\n\nThe earlier serialized factor wording is preserved as historical evidence. Current typed search uses the qualified full carrier. Rational Kunneth decomposition supplies no integral product marking, CH² cycle or standing-target correspondence. Evidence: [{e["path"]}]({e["path"]}).\n';p.write_text(text)
freeze('theory370-work-evidence-manifest-v2.json',dict(schema='AppendOnlyWorkEvidenceManifest-v1',parent=pin('theory370-work-evidence-manifest-v1.json'),works=[pin('work-41911.md')],publication=pin('theory370-scoped-math-publication-v2.json'),automatic_promotions=0))
records=read('atlas-deltas/theory370/reviewed-records-v2.json')['records'];p='campaign-code/theory370/trajectory/canonical-references-v2.json.gz';dataset=dict(schema='CanonicalTrajectoryReferences-v1',parent=pin('campaign-code/theory370/trajectory/manifest-v1.json'),current_records=pin('atlas-deltas/theory370/reviewed-records-v2.json'),rows=[dict(record_id=r['id'],authority=r['authority_class'],evidence=r['evidence'],evaluation_only=True,independent_training_episode=False,native_transition=False) for r in records],carrier_qualification_family='Same CM15 math family as original target, not independent training sample.',automatic_promotions=0);raw=gzip.compress(json.dumps(dataset,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode(),mtime=0);(R/p).write_bytes(raw)
card=read('campaign-code/theory370/trajectory/model-card-v1.json');card.update(schema='AtlasTrajectorySynthesisEvaluation-v2',parent=pin('campaign-code/theory370/trajectory/model-card-v1.json'),reference_only_rows=63,qualified_current_carrier=qual,carrier_correction_does_not_create_independent_family=True)
model=freeze('campaign-code/theory370/trajectory/model-card-v2.json',card)
freeze('campaign-code/theory370/trajectory/manifest-v2.json',dict(schema='Theory370TrajectoryEvaluationManifest-v2',parent=pin('campaign-code/theory370/trajectory/manifest-v1.json'),dataset=pin(p),model_card=model,independent_review=pin('campaign-code/theory370/review/integral-ats/advisory-manifest-v1.json'),ESS=0,prototype_ESS=1,readiness_gate=False,automatic_promotions=0,status='PASS-QUALIFIED-REFERENCE-AND-FIXED-COST-PROTOTYPE; NO-TRAINING'))
print({'current_records':63,'new_work':41911,'admissible_training_ESS':0})
