"""Changed-policy pin projection only; no mathematical replay or real admission."""
from pathlib import Path
import contextlib,io,json,runpy
D=Path(__file__).resolve().parent;N=D.parent
with contextlib.redirect_stdout(io.StringIO()):f=runpy.run_path(str(N/'test_actual_native_receipt_projection_v1.py'))
read,pin,virtual=f['read'],f['pin'],f['virtual'];R=f['R']
p='campaign-code/theory415/publication-engineering/native-extension/followup/policy-installation-proposal-v1.json';proposal=read(p)
for row in proposal['copy_exact_bytes']:virtual[row['target']]=(R/row['source']['path']).read_bytes()
a=f['a'];a['dependencies']=proposal['dependencies'];a['public_router_review']=pin(p);a['evidence']=[a['mathematical_review'],a['runtime_review'],a['public_router_review']]
virtual[f['admission']]=(json.dumps(a,sort_keys=True)+'\n').encode();adoption=dict(native_composition_admission=pin(f['admission']))
from publication_evidence_v2 import validate_component_probe_receipts
check=validate_component_probe_receipts(f['native'],read,pin,adoption)
assert check['checker_calls']==17
print(json.dumps(dict(schema='Theory415RepairedPolicyAdmissionProjection-v1',status='PASS-ADVISORY',policy_repair_proposal=pin(p),private_native_projection=check,sealed_private_native_evidence_unchanged=True,root_admission_fixture_not_persisted=True,public_execution_inferred=False,automatic_promotions=0),indent=2))
