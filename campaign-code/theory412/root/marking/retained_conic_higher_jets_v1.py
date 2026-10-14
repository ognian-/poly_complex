from sage.all import *
from pathlib import Path
import json,time,sys
sys.path.insert(0,"campaign-code/theory409/root/marking")
from tower_polynomial_v1 import divide
D=Path(__file__).parent;t0=time.time();O=Path('campaign-code/theory410/root/marking')
a=json.load(open(O/'retained-target-0-actual-output-v1.json'))
R0=PolynomialRing(QQ,'x');Kb=NumberField(R0(a['field_polynomial']),'k');k=Kb.gen();S=PolynomialRing(Kb,'rr');rr=S.gen();K=S.quotient(rr**3-3,'r');r=K.gen();R=PolynomialRing(K,names=('t','u','z'));t,u,z=R.gens();env=dict(k=K(k),r=r,t=t,u=u,z=z)
F=t*z*(t*t-z*z)*(t*t-4*z*z)-u**6
mons=lambda d:[t**i*u**j*z**(d-i-j)for i in range(d,-1,-1)for j in range(d-i,-1,-1)]
bq=[m for m in mons(2)if m!=t*t];bb=[m for m in mons(3)if m.degree(t)<2];test=[m for m in mons(6)if m.degree(t)<2]
rows=[]
for n in [0,1]:
 a=json.load(open(O/f'retained-target-{n}-actual-output-v1.json'));q=R(sage_eval(a['quad'],locals=env));b=R(sage_eval(a['sheet_polynomial'],locals=env));assert q.monomial_coefficient(t*t)==1
 red=lambda p:divide(p,q)[1]
 H,rem=divide(F-b*b,q);assert rem==0
 cols=[red(H*m)for m in bq]+[red(2*b*m)for m in bb];M=matrix(K,[[p.monomial_coefficient(m)for p in cols]for m in test]);assert M.dimensions()==(13,12)
 print('matrix',n,time.time()-t0,flush=True)
 rowp=list(M.transpose().pivots());assert len(rowp)==12
 inverse=M.matrix_from_rows(rowp).inverse()
 vec=lambda p:vector(K,[red(p).monomial_coefficient(m)for m in test])
 prior=json.load(open('campaign-code/theory411/root/marking/retained-target-'+str(n)+'-deformation-output-v2.json'))
 qs=[q,R(sage_eval(prior['first_order_solution']['delta_q'],locals=env)),R(sage_eval(prior['second_order_solution']['q2'],locals=env))]
 bs=[b,R(sage_eval(prior['first_order_solution']['delta_B'],locals=env)),R(sage_eval(prior['second_order_solution']['B2'],locals=env))]
 hs=[H];ps=[F,-4*t*z**3*(t*t-z*z),-t*z**3*(t*t-z*z)]
 for j in [1,2]:
  hh,rem=divide(ps[j]-sum(bs[i]*bs[j-i]for i in range(j+1))-sum(qs[i]*hs[j-i]for i in range(1,j+1)),q);assert rem==0;hs.append(hh)
 print('prior exact identities',n,time.time()-t0,flush=True)
 results=[]
 for j in [3,4]:
  rhs=-sum(bs[i]*bs[j-i]for i in range(1,j))-sum(qs[i]*hs[j-i]for i in range(1,j))
  vv=vec(rhs);sol=inverse*vector(K,[vv[i]for i in rowp]);res=vv-M*sol
  good=res==0
  result=dict(order=j,obstruction_zero=bool(good),obstruction_vector=list(map(str,res)))
  if good:
   qj=sum(c*m for c,m in zip(sol[:5],bq));bj=sum(c*m for c,m in zip(sol[5:],bb));hj,rem=divide(rhs-2*b*bj-qj*H,q);assert rem==0
   qs.append(qj);bs.append(bj);hs.append(hj);result.update(q=str(qj),B=str(bj),quotient=str(hj),exact_identity=True)
  results.append(result)
  (D/f'retained-target-{n}-higher-jets-v1.json').write_text(json.dumps(dict(schema='Theory412RetainedConicHigherJets-v1',automatic_promotions=0,target_index=n,receiver='actual original a family at a=2 and retained K192 place',normal_matrix_rank=12,prior_orders=[1,2],new_orders=results,limits=['Finite jets do not establish all-order inclusion or analytic continuation.']),indent=2)+'\n')
  print('target',n,'order',j,'unobstructed',good,time.time()-t0,flush=True)
  if not good:break
 rows.append(dict(target_index=n,completed_order=results[-1]['order'],last_obstruction_zero=results[-1]['obstruction_zero']))
(D/'retained-conic-higher-jets-summary-v1.json').write_text(json.dumps(dict(schema='Theory412RetainedConicHigherJetsSummary-v1',automatic_promotions=0,targets=rows,elapsed_seconds=time.time()-t0),indent=2)+'\n')
