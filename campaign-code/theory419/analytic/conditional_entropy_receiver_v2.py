"""Separate fixed-uniform and actual fixed-algebra entropy at the current point."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory419/analytic/normalized_npt_gradient_v1.py').read_text();ns={'__file__':str(D/'conditional_entropy_receiver_v1.py')};exec(src[:src.index('code=src[src.index')],ns)
state,advance,directions,evaluate,q,lam,R,AA,matrix,spectral=[ns[k]for k in ['state','advance','directions','evaluate','q','lam','R','AA','matrix','spectral']]
for step in json.load(open(D/'normalized-npt-gradient-output-v1.json'))['steps']:state=advance(state,directions(step['rational_direction']),QQ(step['step']))
S=[A+B for A,B in zip(state[0],state[1])];sigma=[[pr*matrix.diagonal(AA,A.diagonal())for A in S]for pr in [q,1-q]]
E,P=evaluate(state);floor,_=evaluate(sigma);conditional=E-floor
assert floor.lower()>0 and conditional.lower()>0
rows=[]
for w in [QQ(7)/8,QQ(3)/4,QQ(1)/2]:
 z=w**10;damp=AA(w**17);arr=[]
 for r in range(2):
  pr=q if r==0 else 1-q;row=[]
  for A,T in zip(state[r],S):
   B=z*A+pr*(1-z)*T;row.append(matrix.diagonal(AA,B.diagonal())+damp*(B-matrix.diagonal(AA,B.diagonal())))
  arr.append(row)
 e,p=evaluate(arr);assert e.lower()>floor.lower()and p.lower()>0
 cond=e-floor
 rows.append(dict(exp_minus_time=str(z),fixed_reference_entropy=str(e),conditional_entropy=str(cond),production=str(p),fixed_reference_quotient=str(p/e),conditional_quotient=str(p/cond)))
# Actual marginal variation is the obstruction to replacing E by D_E.
nonuniform=[]
for k,T in enumerate(S):
 for j,v in enumerate(T.diagonal()):
  if v!=QQ(1)/27:nonuniform.append(dict(block=k,index=j,difference=str(R(v-QQ(1)/27))))
assert nonuniform
out=dict(schema='Theory419ActualConditionalEntropyReceiver-v1',status='PASS',actual_receiver='The exact final419 NPT state in M27 directsum M27; original pinching plus two-corner reset',fixed_algebra='States p_r diag(S), S=A0+A1. The diagonal marginal is invariant and is generally not I27/27.',actual_fixed_reference_entropy=str(E),actual_fixed_algebra_entropy=str(conditional),stationary_entropy_floor=str(floor),fixed_reference_quotient=str(P/E),conditional_quotient=str(P/conditional),nonuniform_marginal_coordinates=nonuniform,semigroup_checks=rows,chain_rule='D(rho||p tensor I/27)=D(rho||E_*rho)+D(E_*rho||p tensor I/27), with the latter strictly positive on this actual state.',consequence='The fixed-uniform quotient P/E remains a correctly computed objective, but it is not the source conditional-entropy quotient P/D_E. Along the actual semigroup P tends0 while E tends the positive stationary floor, so the unrestricted fixed-uniform infimum is0. This does not compute the conditional MLSI infimum or a constrained NPT optimum.',source='2609.15902v1 lines580-617 conditional expectation chain rule and production; exact actual semigroup implemented',automatic_promotions=0,native_composable=False)
(D/'conditional-entropy-receiver-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual positive stationary floor',floor,'conditional quotient',P/conditional,flush=True)
