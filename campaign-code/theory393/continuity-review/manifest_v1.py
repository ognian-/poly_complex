from common_v1 import *
assert read(OUT/'validation-v1.json')['status']=='PASS-ADVISORY'
assert read(OUT/'current-receiver-validation-v1.json')['status']=='PASS-ADVISORY'
files=[pin(p)for p in sorted(OUT.rglob('*'))if p.is_file() and '__pycache__'not in p.parts and p.name not in {'manifest-v1.json','summary-v1.json','seal-v1.json'}]
save('manifest-v1.json',dict(schema='Theory393ContinuityEvidenceManifest-v1',status='PASS-ADVISORY',selected=pin('campaign-code/theory393/root/selected-records-input-v1.json'),runtime_seal=pin('campaign-code/theory393/review-runtime/seal-v1.json'),files=files,scope='Complete fresh prospective producer, source and guard review; outputs remain advisory until root adoption.',historical_evidence_rewritten=False,new_whole_binding_closures=0,independent_binding_experiment_claims=0,automatic_promotions=0))
