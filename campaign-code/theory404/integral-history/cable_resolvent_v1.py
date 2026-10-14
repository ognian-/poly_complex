from sage.all import *
from pathlib import Path
import mpmath as mp,json
D=Path(__file__).parent;mp.mp.dps=45
M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);B=M[:,:81];N=B[:,:80].augment(M[:,81:]);H=diagonal_matrix(QQ,[(1+QQ(j%3)/5)**-2 for j in range(324)]);W=H.inverse();z=json.load(open(D/'work2-next-branch-v1.json'));P=PolynomialRing(QQ,'t');mid=sum(map(QQ,z['global_interval']))/2;x=vector(QQ,[P(q)(mid)for q in z['full324']]);marks=N.T*x;f=W*N*(N.T*W*N).inverse()*marks;detail=x-f;assert N.T*detail==0 and f*H*detail==0
j0=17;amp=QQ(2)/3;ell=H[j0,j0];extra=amp**2*ell/2
m=lambda q:mp.mpf(str(q.numerator()))/mp.mpf(str(q.denominator()))
ends=[]
for j in range(324):ends.append((list(B.row(j)).index(-1),list(B.row(j)).index(1)))
checks=[]
for ll in [QQ(1),QQ(3)/2]:
 lam=m(ll);r=mp.sqrt(lam);Q=mp.matrix(81);rhs=mp.matrix([m(v)for v in B.T*x]);L=m(ell);k=2*mp.pi/L;c=-m(amp)*k/(lam+k*k);hp0=r*(1-mp.cosh(r*L))/mp.sinh(r*L);pp0=-c*hp0 # p=c(cos−h), derivative0=−c hprime0
 # outward p flux left=−pp0,right=−pp0, subtract fromvertexrhs.
 a,b=ends[j0];rhs[a]+=pp0;rhs[b]+=pp0
 for j,(a,b)in enumerate(ends):
  le=m(H[j,j]);diag=r/mp.tanh(r*le);off=-r/mp.sinh(r*le);Q[a,a]+=diag;Q[b,b]+=diag;Q[a,b]+=off;Q[b,a]+=off
 A=Q+lam*mp.eye(81);u=mp.lu_solve(A,rhs);res=max(abs(v)for v in A*u-rhs);assert res<mp.mpf('1e-35')
 checks.append({'lambda':str(ll),'vertex_residual_max':str(res),'vertex_values':[str(v)for v in u],'retained_interior_mode_edge':j0,'amplitude':str(amp),'zero_mean_extra_L2_energy':str(extra)})
out={'schema':'Theory404ActualWinnerInteriorCableResolvent-v1','actual_parameter':str(mid),'full324_current':list(map(str,x)),'all84_marks':list(map(str,marks)),'new_mode':'(2/3) sin(2pi s/ell17) onactualedge17, zeroonotheredges','extra_energy_exact':str(extra),'actual_same_metric_hidden_energy':str(detail*H*detail),'mode_mean_zero_all85marks_preserved':True,'exact_resolvent_derivation':'Let dstar f haveedge source−fprime andvertexsourcefluxf. Solve(λ+dstar d)u=dstar f withtheactualhyperbolicDtN andzero-endpointparticularp=−ak/(λ+k²)(cosks−(sinh(r(ell−s))+sinh(rs))/sinh(r ell)). Then(λ+ddstar)^−1 f=(f−du)/λ. Retainoutwardpfluxinvertexrhs.','computed_checks':checks,'authority':'Exactoperatorformula and rationalenergy;45decimaldigits numericalvertexsolves are computational checks, not intervalcertificates.','remaining':'Originalphysicalsource/domain/clock identification, fullgradedcable complex, and actualgeometricmarking remain; finitegradedL81extension uses a different domain.','automatic_promotions':0}
(D/'cable-resolvent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASSactualwinner+zero-meanmode',extra,'twodifferentlambdaresolvents')
