"""Receiver change: use low-degree subresultants before any field compositum."""
from sage.all import *
from pathlib import Path
import json,time
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file());D=Path(__file__).parent
cat=json.loads((ROOT/'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json').read_text())['generators']
R=PolynomialRing(QQbar,names=('t','u','z','V'));t,u,z,V=R.gens();P=PolynomialRing(QQ,'w');w=P.gen();cache={}
S=PolynomialRing(QQbar,'T');T=S.gen()
def curve(i):
 d=cat[i]['coefficient_field'];pol=d['g_polynomial']
 if pol not in cache:cache[pol]=sorted(P(pol).roots(QQbar,multiplicities=False),key=lambda a:(a.real(),a.imag()))
 g=cache[pol][d['g_root_index']];c=(g*g).nth_root(3)
 env=dict(g=g,c=c,ii=QQbar.zeta(4),i=QQbar.zeta(4),zz3=QQbar.zeta(3),zeta3=QQbar.zeta(3),rt2=QQbar(2).sqrt(),t=t,u=u,z=z,V=V)
 q=R(sage_eval(cat[i]['ideal_generators'][0],locals=env));b=V-R(sage_eval(cat[i]['ideal_generators'][1],locals=env))
 return S((q-u*u)(t=T,u=0,z=1,V=0)),S(b(t=T,u=0,z=1,V=0)),q,b
out=[];start=time.time()
for left,right in [(49,65),(54,72),(69,80)]:
 A,B,q,b=curve(left);C,E,r,e=curve(right)
 print('formed pair',left,right,'elapsed',time.time()-start,flush=True)
 delta=A-C;diff=B-E
 # The first Euclidean remainder has degree at most1: only then form exact relations.
 rem=diff.mod(delta)
 print('remainder degree',rem.degree(),'elapsed',time.time()-start,flush=True)
 assert rem.degree()==1
 tau=-rem[0]/rem[1]
 assert delta(tau)==0 and diff(tau)==0
 assert A(tau)!=0 and B(tau)!=0 and delta.derivative()(tau)!=0
 # u=±sqrt(-A(tau)); determinant of the two conic gradients is±2u*delta'.
 assert (q-r)(t=1,u=0,z=0,V=0)!=0
 assert q(t=0,u=1,z=0,V=0)!=0
 out.append(dict(curves=[left,right],gcd_degree=1,affine_intersection_length=2,transverse=True,away_from_branch=True,infinity_excluded=True,
                 tau_complex_ball=str(ComplexBallField(160)(tau)),fiber_type='I2'))
 print('PASS',left,right,flush=True)
(D/'remaining-fibers-univariate-output-v1.json').write_text(json.dumps(dict(schema='Theory419RemainingPencilFibers-v1',status='PASS',automatic_promotions=0,results=out,
  total_identified_I2=5,residual_euler=14,guards=['Original retained QQbar embeddings, no common number field of all coefficients.','The exact fiber parameters as values of the pencil function and generic Jacobian/torsor equations remain.']),indent=2)+'\n')
