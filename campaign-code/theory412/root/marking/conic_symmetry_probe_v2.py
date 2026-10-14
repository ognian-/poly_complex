from sage.all import *
from pathlib import Path
import json,sys,time
sys.path.insert(0,'campaign-code/theory409/root/marking')
from tower_polynomial_v1 import divide
D=Path(__file__).parent;t0=time.time();O=Path('campaign-code/theory410/root/marking')
a=json.load(open(O/'retained-target-0-actual-output-v1.json'))
Q=PolynomialRing(QQ,'x');Kb=NumberField(Q(a['field_polynomial']),'k');k=Kb.gen();S=PolynomialRing(Kb,'rr');rr=S.gen();K=S.quotient(rr**3-3,'r');r=K.gen()
old=json.load(open('campaign-code/theory409/root/marking/second-conic-inverse-output-v6.json'))
env0=dict(k=K(k),r=r);z12=sage_eval(old['base_generator_in_absolute'],locals=env0);rt2=z12+1/z12;ii=z12**3
R=PolynomialRing(K,names=('t','u','z'));t,u,z=R.gens();env=dict(k=K(k),r=r,t=t,u=u,z=z)
F=t*z*(t*t-z*z)*(t*t-4*z*z)-u**6
rows=[]
for n in [0,1]:
 a=json.load(open(O/f'retained-target-{n}-actual-output-v1.json'));q=R(sage_eval(a['quad'],locals=env));b=R(sage_eval(a['sheet_polynomial'],locals=env))
 for parity in [0,1]:
  for j in range(6):
   lam=rt2*z12**(parity+2*j);subst=dict(t=(-1)**parity*2*z,u=lam*u,z=t)
   # Simultaneous substitution via homomorphism.
   h=R.hom([(-1)**parity*2*z,lam*u,t],R);qp=h(q);scale=qp.monomial_coefficient(t*t)
   if qp==scale*q:
    for sign in [1,-1]:
     vscale=sign*2*rt2*ii**parity
     if divide(h(b)-vscale*b,q)[1]==0:
      rows.append(dict(target=n,base_involution_parity=parity,u_root_exponent=j,V_sign=sign,q_scale=str(scale),V_scale=str(vscale),q_stable=True,sheet_stable=True,surface_identity=bool(h(F)==(-1)**parity*8*F),holomorphic_twoform_multiplier=str((-1)**(parity+1)*lam/(sign*rt2*ii**parity))))
 print('target',n,'stabilizers',len([a for a in rows if a['target']==n]),time.time()-t0,flush=True)
out=dict(schema='Theory412RetainedConicSymmetryProbe-v2',automatic_promotions=0,status='CHECKED',maps=rows,receiver='Original P_a=tz(t²-z²)(t²-a²z²) at a=2; actual retained K192 conics',limits=['A fixed-fiber stabilizer is not yet a relative equivariant deformation proof.'],elapsed_seconds=time.time()-t0)
(D/'conic-symmetry-probe-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print('RESULT',rows,flush=True)
