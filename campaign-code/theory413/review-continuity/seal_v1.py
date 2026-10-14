"""Freeze advisory only after independent preservation and separate literal review."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory413/'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def canon(x):return(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode()
a=json.loads((O/'advisory-packet-v1.json').read_bytes());v=json.loads((O/'independent-validation-v1.json').read_bytes());assert a['status']=='PASS-ADVISORY'and v['status']=='PASS'and v['pinned_inputs_stable']
assert a['new_whole_binding_closures']==v['whole_binding_closures'];assert json.loads((R/a['successor_test_portfolio']['path']).read_bytes())['successor_opened']is False
inputs=[D+'opening-continuity/inventory-v1.json',D+'opening-continuity/seal-v1.json',D+'analytic/advisory-packet-v1.json',D+'analytic/seal-v1.json',D+'integral-history/advisory-packet-v1.json',D+'integral-history/seal-v1.json',D+'geometry/advisory-packet-v1.json',D+'geometry/seal-v1.json',D+'root/marking/advisory-packet-v1.json',D+'root/marking/seal-v1.json',D+'root/marking/wording-qualification-v1.json',D+'root/recovered-input-consumer-associations-v1.json']
for key in ['root_selected','root_mathematical_adjudication','root_runtime_packet','operative_runtime_role_map','current_producer_precedence','current_historical_qualifications','current_context_role_map','concrete_root_successor_probe_notes','independent_whole_binding_review','blind_question_identity_qualification']:
 assert pin(a[key]['path'])==a[key];inputs.append(a[key]['path'])
if a.get('binding_completion_admission'):
 assert pin(a['binding_completion_admission']['path'])==a['binding_completion_admission'];inputs.append(a['binding_completion_admission']['path'])
for r in a['operative_reviews']+a['current_primary_qualifications']:assert pin(r['path'])==r;inputs.append(r['path'])
files=[p for p in sorted(O.iterdir())if p.is_file()and p.name!='seal-v1.json'];assert all(p.stat().st_size<100_000_000 for p in files)
out=dict(schema='Theory413ContinuityAdvisorySeal-v1',status='PASS-SEALED-ADVISORY',advisory=pin(O/'advisory-packet-v1.json'),independent_validation=pin(O/'independent-validation-v1.json'),inputs=[pin(p)for p in dict.fromkeys(inputs)],artifacts=[pin(p)for p in files],artifact_count=len(files),max_artifact_bytes=max(p.stat().st_size for p in files),root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,whole_binding_closures=a['new_whole_binding_closures'],independent_binding_experiment_claims=0,successor_campaign=414,successor_opened=False)
p=O/'seal-v1.json';b=canon(out);assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps(dict(seal=pin(p),artifact_count=len(files),max_artifact_bytes=out['max_artifact_bytes']),indent=2))
