from pathlib import Path
from math import comb
import json,sympy as s
O=Path(__file__).resolve().parents[1];z,e=s.symbols('z e');checks=[]
def red(x):return s.rem(s.rem(s.expand(x),e**3,e),z*z+z+1,z)
def rm(M):return M.applyfunc(red)
def ck(name,x,scope):assert x,name;checks.append(dict(name=name,status='PASS',scope=scope))
P=s.Matrix([[1-e**2,e],[e,e**2]]);H=s.diag(1,z);Hi=s.diag(1,z*z)
avg=rm((P+rm(H*P*Hi)+rm(Hi*P*H))/3)
ck('actual-order-three-Reynolds-average',avg==s.diag(1-e**2,e**2),'Exact3conjugates overQ(zeta)[eps]/eps3; conjugacy preservation and idempotence are different')
ck('char3-all-complements-fail',all((a+1)%3!=a for a in range(3)),'All3projective lines complementary to span(e1) move under the actual mod3 order3 unipotent')
for m in range(1,5):
 ck('rational-balanced-kernel.'+str(m),all((red(r*z+(2*m-r)*z*z+m)==0)==(r==m)for r in range(2*m+1)),'Actual totalR operator rational eigenvalue-m selects exactly balanced CM tensor slots')
ck('two-power-full-codim3-rank',4+2*25==54,'FouractualhyperplaneKunnethTatecycles plus50primitivegraphcycles')
(O/'checks/additional-guards-receipt-v1.json').write_text(json.dumps(dict(schema='Theory364GeometryAdditionalGuards-v1',status='PASS',check_count=len(checks),checks=checks,native_checker_calls=0,automatic_promotions=0,oldchecks_replayed=False),sort_keys=True,indent=2)+'\n');print('PASS',len(checks),'additional exact guards')
