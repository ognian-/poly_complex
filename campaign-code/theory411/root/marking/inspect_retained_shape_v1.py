from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
old=Path('campaign-code/theory410/root/marking')
a=json.load(open(old/'retained-target-0-actual-output-v1.json'))
R0=PolynomialRing(QQ,'x');Kb=NumberField(R0(a['field_polynomial']),'k');k=Kb.gen();S=PolynomialRing(Kb,'rr');rr=S.gen();K=S.quotient(rr**3-3,'r');r=K.gen();R=PolynomialRing(K,names=('t','u','z'));t,u,z=R.gens();env=dict(k=K(k),r=r,t=t,u=u,z=z)
out=[]
for n in [0,1]:
 a=json.load(open(old/f'retained-target-{n}-actual-output-v1.json'));q=R(sage_eval(a['quad'],locals=env));b=R(sage_eval(a['sheet_polynomial'],locals=env))
 print(n,'qmonomials',q.monomials(),'Bmonomials',b.monomials(),flush=True)
 out.append(dict(target=n,q_monomials=list(map(str,q.monomials())),B_monomials=list(map(str,b.monomials()))))
(D/'retained-shape-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
