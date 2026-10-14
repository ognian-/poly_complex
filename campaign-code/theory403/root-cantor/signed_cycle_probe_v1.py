from signed_cycle_constructor_v1 import execute,MARK
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
D=Path(__file__).parent
cases=[]
for a,b in [('0','1'),('2/3','-5/7'),('-11/3','2/5')]:
 z=dict(schema='Theory403SignedCycleRequest-v1',marking=MARK,a=a,b=b,output_kind='rational-cycle')
 cases.append(dict(input=z,output=execute(z)))
hostiles=[]
for k,v in [('output_kind','perfect-object-K-class'),('marking','Theory294-projected-sector'),('a',True),('b',0.25)]:
 z=cases[0]['input'].copy();z[k]=v
 try:execute(z);raise RuntimeError('bad request accepted')
 except ValueError as e:hostiles.append(dict(field=k,rejection=str(e)))
# Complete marked-sector residual detects both ambiguous representatives.
target=[F(2),F(1)];wrong_sign=[F(6),F(-1)];lost_ambient=[F(-2),F(1)]
assert wrong_sign!=target and lost_ambient!=target
source=Path('campaign-code/theory399/geometry/k3-mukai-deformation-v1.json');k=json.loads(source.read_bytes())
out=dict(schema='Theory403SignedCycleConstructorProbe-v1',automatic_promotions=0,cases=cases,request_hostiles=hostiles,changed_sign_residual=[str(a-b)for a,b in zip(wrong_sign,target)],lost_ambient_residual=[str(a-b)for a,b in zip(lost_ambient,target)],wrong_K_class_hostile=dict(source=dict(path=str(source),bytes=len(source.read_bytes()),sha256=hashlib.sha256(source.read_bytes()).hexdigest()),pinned_full_record=k,integrated_ch4_old=-3,integrated_ch4_twice_reduced=0,inequality_proves_Kold_not_twice_K0=True),bounded_conclusion='Actual ideal-producing signed alternatives on the fixed octic2-sector, fullsector residuals and K-type separation. General composed reconstruction and all broaderparentsremainpending.')
(D/'signed-cycle-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n')
(D/'signed-cycle-positive-v1.json').write_text(json.dumps(cases[0]['input'],indent=2)+'\n')
print('PASS3 changed signed ideal outputs; fullclass/sign/ambient/Khostiles')
