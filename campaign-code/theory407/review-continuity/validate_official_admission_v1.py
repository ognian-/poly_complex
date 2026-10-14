"""Run current publication's exact local-admission helpers without publication."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,gzip
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
modpath=R/'campaign-code/theory407/publication-engineering/whole_binding_closure_v1.py'
spec=importlib.util.spec_from_file_location('official_current_completion',modpath);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def pin(p):
 p=str(Path(p).relative_to(R))if Path(p).is_absolute()else str(p);b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def check(r):
 q=pin(r['path']);assert q['bytes']==r['bytes']and q['sha256']==r['sha256']
P=read(str(O.relative_to(R)/'advisory-packet-v1.json'));S=read('campaign-code/theory407/root/execution-scope-v1.json')
decision=dict(new_whole_binding_closures=3,new_exact_local_discharges=3,binding_completion_admission=P['binding_completion_admission'])
a=m.validate_admission(decision,P['root_selected'],S['operative_binding_view'],read,check)
old=read(S['local_debt_lifecycle']['path']);now=read(P['local_debt_lifecycle']['path']);m.validate_lifecycle(old['completed_bindings'],now['completed_bindings'],a)
view=read(S['operative_binding_view']['path']);remaining=m.validate_residuals(read(P['residual_decisions']['path']),{tuple(k)for k in view['operative_pairs']},m.pairs(a['completed_bindings'],'Current admitted'))
assert len(remaining)==2299
out=dict(schema='Theory407OfficialAdmissionHelpersValidation-v1',status='PASS-ADVISORY',official_module=pin(modpath),continuity_packet=pin(str(O.relative_to(R)/'advisory-packet-v1.json')),root_admission=P['binding_completion_admission'],helpers_executed=['validate_admission','validate_lifecycle','validate_residuals'],new_exact_binding_closures=3,pending_bindings=2299,completed_inputs=131,automatic_promotions=0,qualification='These official local-admission helpers ran against exact current pins. The official full ledger closure and successor scope checker require root publication and have not been claimed by this advisory.')
p=O/'official-admission-validation-v1.json';b=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps(out,indent=2))
