from pathlib import Path
import json,sys,hashlib
from sage.all import *
R0=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent
sys.path.insert(0,str(R0/'campaign-code/theory436/octic'));import orbit_core_v1 as core
K,L,R,x,F,z,c,rt2,D,PS=core.setup();omega=z+z**3;kappa=(1-2*omega)/3
witness=json.loads((R0/'campaign-code/theory438/moving/central-integral-witness-output-v1.json').read_text())
data=json.loads((R0/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())['Aoki'];phases=data['phases']
chars,coeffs=core.terms('Z_c')
def reduce(p):return R({e:q for e,q in p.dict().items() if max(e)<7})
def poly(w,swap=True):
 d={}
 for a,q in zip(chars,coeffs):
  e=[j-1 for j in a]
  if swap:e[1],e[3]=e[3],e[1]
  d[tuple(e)]=-q*z**(sum(aa*ww for aa,ww in zip(a,w))%8)
 return R(d)
P=[poly(w)for w in phases];Us=x[0]**4*x[1]**4;Ut=x[3]**4*x[4]**4
obs=[]
for p in P:
 a,b=reduce(Us*p),reduce(Ut*p);mons=sorted(set(a.dict())|set(b.dict()));M=matrix(L,[[a.dict().get(e,0),b.dict().get(e,0)]for e in mons])
 obs.append(dict(tangent_rank=int(M.rank()),tangent_kernel=[[str(q)for q in v]for v in M.right_kernel().basis()],moving_obstruction_nonzero=bool(a+kappa*b),first_nonzero=[list(e),str(q)] if (items:=list((a+kappa*b).dict().items())) and (e:=items[0][0]) is not None and (q:=items[0][1]) is not None else None))
comb=[]
for row in witness['moving_plane_sparse_terms']:
 p=sum(ZZ(t['integer_coefficient'])*P[t['orbit_index']]for t in row)
 a,b=reduce(Us*p),reduce(Ut*p)
 comb.append(dict(terms=len(row),sum_tangent_zero=not bool(a+kappa*b),changed_slope_zero=not bool(a+2*b),component_obstructed=sum(obs[t['orbit_index']]['moving_obstruction_nonzero']for t in row),sum_s_nonzero=bool(a),sum_t_nonzero=bool(b),wrong_permutation_tangent_zero=not bool(reduce((Us+kappa*Ut)*sum(ZZ(t['integer_coefficient'])*poly(t['phase'],False)for t in row)))))
assert all(q['moving_obstruction_nonzero']for q in obs)
assert all(q['sum_tangent_zero'] and not q['changed_slope_zero']for q in comb)
out=dict(schema='Theory439CentralCycleTangent-v2',status='PASS',slope=str(kappa),family='F0+s*x0^4*x1^4+t*x3^4*x4^4',Jacobian_ideal='(x0^7,...,x5^7)',actual_residual_orbit_size=len(P),individual_obstructions=obs,integral_combination_results=comb,zero_tangent_control=True,scope='First-order Hodge obstruction on actual full residue polynomials; no flat component deformation along retained nonzero branch tangent. Combined classes pass only a necessary first-order test.',automatic_promotions=0)
(H/'tangent-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k]for k in ['status','actual_residual_orbit_size','integral_combination_results']}))
