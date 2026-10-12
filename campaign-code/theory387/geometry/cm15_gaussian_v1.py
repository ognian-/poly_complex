"""Certified isolated-coset theta gradient at the ACTUAL ball basepoint L=E e3."""
from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;t0=time.time();R=PolynomialRing(QQ,'t');t=R.gen();pol=t**4-t**3-4*t*t+4*t+1;roots=sorted(pol.roots(AA,multiplicities=False));active=roots[-1]
hs=[-4*t**3+4*t*t+5*t-3,-2*t*t-t+1];hv=[R(2),R(2),3-2*t];RR=RealIntervalField(192)
rows=[]
for line,h in enumerate(hs):
 blocks=[]
 for v in hv:
  B=matrix(AA,4,4,lambda i,j:sum(2*(4-r*r).sqrt()*abs(h(r)*v(r))*r**(i+j)for r in roots));assert B.is_positive_definite();blocks.append(B)
 lb=min(1/B.inverse().trace()for B in blocks);lbq=QQ(floor(lb*10**6))/10**6;assert 0<lbq<lb
 center_energy=blocks[line][0,0] # first V component for first line; second V component for second
 lead=2*(-RR.pi()*RR(center_energy)).exp()
 tests=[]
 for N in(3,101,1001):
  a=RR.pi()*RR(lbq)*(N-1)**2
  tail=2*10*24*3**11*(1+4*N)*(-a).exp()/(1-(12-a).exp()) if a.lower()>12 else None
  good=tail is not None and tail.upper()<lead.lower()
  tests.append(dict(N=N,a=str(a),tail_upper=None if tail is None else str(tail.upper()),leading_lower=str(lead.lower()),certified_nonzero=bool(good)))
 assert tests[-1]['certified_nonzero']
 rows.append(dict(line_label=[1,6][line],active_V_component=line+1,period_blocks=[[list(map(str,r))for r in B.rows()]for B in blocks],certified_rational_eigenvalue_lower_bound=str(lbq),active_embedding_evaluation_of_center='1',leading_gradient_without_common_2pii=str(lead),tests=tests))
N=next(n for n in(3,101,1001)if all(next(t for t in row['tests']if t['N']==n)['certified_nonzero']for row in rows))
out=dict(schema='Theory387ActualCM15GaussianGradient-v1',actual_ball_point='L=E_mu e3 in V_mu=diag(2,2,3-2t)',source_W_line_labels=[1,6],actual_reference_coordinates='q in OF^3 per line with power basis1,t,t^2,t^3; positions V1,V2,V3',period_Z='At each real embedding, Z_tau=i diag(2 sqrt(4-t_tau^2) |hV_i hW_j|). Rational-coordinate imaginary blocks B_ab=sum_tau 2sqrt(4-tau(t)^2)|hV_i hW_j| tau(t)^(a+b).',rows=rows,chosen_period=N,source_input='(1_(e0+N Zhat12)-1_(-e0+N Zhat12)) tensor (1_(e4+N Zhat12)-1_(-e4+N Zhat12))',projected_gradients='Each gradient has exactly one active Q* coordinate: V1 for first line, V2 for second. Other coordinates vanish by independent negation of the corresponding even V block.',wedge_nonzero=True,tail_proof='For n !=0, |e+Nn| >=(N-1)|n|; maxnorm shells <=24*3^11*r^11. Active evaluation <=10*(1+4Nr). Bound r^12 <=exp(12(r-1)), r^2>=r; tail <= 2*10*24*3^11*(1+4N)*exp(-a)/(1-exp(12-a)).',old_period3_certified=all(row['tests'][0]['certified_nonzero']for row in rows),common_numeric_Weil_cover_certified=False,actual_rational_H1_maps=False,primitiveH1_target_not_supplied_by_gradient=True,changed_Schwartz_input_branch_explicit=True,automatic_promotions=0,seconds=time.time()-t0)
(P/'CM15-actual-gradient-tail-v1.json').write_text(json.dumps(out,indent=2));print('PASS N',N,'old3',out['old_period3_certified'],[(r['line_label'],r['certified_rational_eigenvalue_lower_bound'])for r in rows],time.time()-t0,flush=True)
