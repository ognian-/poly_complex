from sage.all import *
from pathlib import Path
import json,time,sys
sys.path.insert(0,"campaign-code/theory409/root/marking")
from tower_polynomial_v1 import divide
D=Path(__file__).parent;t0=time.time();O=Path('campaign-code/theory410/root/marking')
a=json.load(open(O/'retained-target-0-actual-output-v2.json'))
R0=PolynomialRing(QQ,'x');Kb=NumberField(R0(a['field_polynomial']),'k');k=Kb.gen();S=PolynomialRing(Kb,'rr');rr=S.gen();K=S.quotient(rr**3-3,'r');r=K.gen();R=PolynomialRing(K,names=('t','u','z'));t,u,z=R.gens();env=dict(k=K(k),r=r,t=t,u=u,z=z)
F=t*z*(t*t-z*z)*(t*t-4*z*z)-u**6
mons=lambda d:[t**i*u**j*z**(d-i-j)for i in range(d,-1,-1)for j in range(d-i,-1,-1)]
bq=[m for m in mons(2)if m!=t*t];bb=[m for m in mons(3)if m.degree(t)<2];test=[m for m in mons(6)if m.degree(t)<2]
rows=[];obstructions=[]
for n in [0,1]:
 a=json.load(open(O/f'retained-target-{n}-actual-output-v2.json'));q=R(sage_eval(a['quad'],locals=env));b=R(sage_eval(a['sheet_polynomial'],locals=env));assert q.monomial_coefficient(t*t)==1
 red=lambda p:divide(p,q)[1]
 H,rem=divide(F-b*b,q);assert rem==0
 cols=[red(H*m)for m in bq]+[red(2*b*m)for m in bb];M=matrix(K,[[p.monomial_coefficient(m)for p in cols]for m in test]);assert M.dimensions()==(13,12)
 print('matrix',n,time.time()-t0,flush=True)
 # Exact field row operations on the actual ideals, not period approximations.
 left=M.left_kernel().basis_matrix();rank=M.rank();print('rank',n,rank,time.time()-t0,flush=True)
 assert rank==12 and left.nrows()==1
 ell=left[0];vec=lambda p:vector(K,[red(p).monomial_coefficient(m)for m in test])
 binary=[t**j*z**(6-j)for j in range(7)];obs=vector(K,[ell*vec(p)for p in binary]);obstructions.append(obs)
 dp=-4*t*z**3*(t*t-z*z);rhs=vec(dp);ob=ell*rhs
 result=dict(target_index=n,normal_matrix_rank=int(rank),normal_cokernel_dimension=1,binary_sextic_obstruction_coefficients=list(map(str,obs)),a_direction_unobstructed=bool(ob==0),a_direction_obstruction=str(ob),domain='Fixed exact retained K192 place; q t^2 coefficient fixed1, cubic sheet reduced modulo q; no period approximation',first_order_solution=None,second_order_solution=None)
 if ob==0:
  sol=M.solve_right(rhs);dq=sum(c*m for c,m in zip(sol[:5],bq));db=sum(c*m for c,m in zip(sol[5:],bb));h1,rem=divide(dp-2*b*db-dq*H,q);assert rem==0
  p2=-t*z**3*(t*t-z*z);rhs2=vec(p2-db*db-dq*h1);ob2=ell*rhs2
  result.update(first_order_solution=dict(delta_q=str(dq),delta_B=str(db),exact_identity=True),second_order_obstruction=str(ob2),second_order_unobstructed=bool(ob2==0))
  if ob2==0:
   sol2=M.solve_right(rhs2);q2=sum(c*m for c,m in zip(sol2[:5],bq));b2=sum(c*m for c,m in zip(sol2[5:],bb));assert red(p2-db*db-dq*h1-2*b*b2-q2*H)==0
   result['second_order_solution']=dict(q2=str(q2),B2=str(b2),exact_identity=True)
 rows.append(result);(D/f'retained-target-{n}-deformation-output-v2.json').write_text(json.dumps(result,indent=2)+'\n');print('target',n,'a1',ob==0,time.time()-t0,flush=True)
N=matrix(K,obstructions);out=dict(schema='Theory411RetainedConicDeformation-v1',status='PASS',automatic_promotions=0,targets=rows,joint_binary_obstruction_rank=int(N.rank()),joint_binary_tangent_dimension=int(7-N.rank()),limits=['First/second order lifting on declared family does not prove all-order algebraization or compute monodromy.','Local normal dimension is not the same-W Ext calculation.','The original relative18/special84/integral134 marking remains a separate comparison.'],elapsed_seconds=time.time()-t0)
(D/'retained-conic-deformation-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS jointbinaryrank',N.rank(),time.time()-t0,flush=True)
