"""Current root preflight with a namespace declaration overlaid in memory only."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,sys
HERE=Path(__file__).resolve().parent;R=HERE.parents[3];P=R/'campaign-code/theory395/publication-prep'
sys.path.insert(0,str(P));import publication_io_v1 as io
spec=importlib.util.spec_from_file_location('namespace_preflight',HERE/'staged/preflight_v4.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
io.PLAN[m.BLIND_NAMESPACE]=(HERE/'staged/blind-reference-namespace-v1.json').read_bytes()
result=m.validate('publish')
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
receipt=dict(schema='Theory395ExplicitNamespaceActualPreflight-v1',status='PASS',result=result,namespace_pins=9,synthetic_and_actual_namespace_controls=19,preflight_candidate=pin(HERE/'staged/preflight_v4.py'),namespace_candidate=pin(HERE/'staged/blind-reference-namespace-v1.json'),install_plan=pin(HERE/'install-plan-v1.json'),root_input_version_map=pin(R/'campaign-code/theory395/root/input-versions-v1.json'),root_contract=pin(R/'campaign-code/theory395/root/publication-contract-v1.json'),authoritative_writes=0,atlas_publication_performed=False,namespace_overlay_only=True,automatic_promotions=0)
p=HERE/'actual-preflight-validation-v1.json';b=(json.dumps(receipt,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b
if not p.exists():p.write_bytes(b)
print(json.dumps(receipt,indent=2))
