from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,time
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
services=dict(history='history_law_v1.py',halfgamma='halfgamma_v1.py',angular='angular_corner_v1.py',dirac='finite_dirac_v1.py',cir='cir_excursion_v1.py',thorin='thorin_general_v1.py',contact='contact_joint_v1.py',stein='stein_compose_v1.py')
def work(f):
 prefix=f.name.split('-')[0];start=time.monotonic();p=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),str(P/services[prefix]),'--input',str(f)],capture_output=True,text=True,cwd=ROOT,timeout=300);o=f.with_name(f.name.replace('-input-','-output-'));o.write_text(p.stdout);return dict(input=str(f.relative_to(ROOT)),returncode=p.returncode,stderr=p.stderr,seconds=time.monotonic()-start)
fs=[f for f in P.glob('*-input-v1.json') if f.name.split('-')[0] in services]
with ThreadPoolExecutor(max_workers=4) as ex:r=list(ex.map(work,fs))
(P/'implementation-checks-v1.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
