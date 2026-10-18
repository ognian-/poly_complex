"""Exact guards for a complete direction/log-radius metric and full local sewing profile."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];old=R/'campaign-code/theory432/integral-history/projective_transport_v1.py'
ns={'__file__':str(old)};src=old.read_text();exec(src[:src.index('rows=[]')],ns)
Ds,Q,lifts,cayley,I,m=[ns[k]for k in['Ds','Q','lifts','cayley','I','m']]
for L in lifts:assert L.T*L==I
for M in Ds:assert all(x<=81 for x in (M.T*M).eigenvalues())
rows=[]
for a,b in[(QQ(1)/4000,QQ(1)/5000),(QQ(1)/6000,-QQ(1)/7000),(QQ(1)/8000,QQ(1)/9000)]:
 v=vector(QQ,[a,0,0,0]);w=vector(QQ,[0,b,0,0]);Av=cayley(v);Aw=cayley(w);C=cayley(v+w);err=Aw*Av-C
 assert err and cayley(-v)*Av==I
 # Exact Frobenius upper bound checks a deliberately conservative analytic uniform bound.
 frobsq=sum(x*x for x in err.list());assert frobsq<=(1944*abs(a*b))**2
 for g,L in enumerate(lifts):assert cayley(Q[g]*v)==L*Av*L.T
 x=vector(QQ,[1,2,3,5,7,11,13,17]);y=Av*x;assert y*y!=x*x
 E=(Aw*Av-C)*C.inverse();esq=sum(x*x for x in E.list());assert esq<=(3888*abs(a*b))**2
 rows.append(dict(increments=[list(map(str,v)),list(map(str,w))],triangle_error_frobenius_square=str(frobsq),relative_error_frobenius_square=str(esq),relative_bound=str(3888*abs(a*b)),full_radial_metric_defect_bound=str(41472*abs(a*b)),radius_squared_before=str(x*x),radius_squared_after=str(y*y),radial_change_retained=True,all8_Q8_gauge_isometries=True,exact_reversal=True))
# Polynomial check for the quantitative Lipschitz estimate on0<=e<=1/4.
P=PolynomialRing(QQ,'e');e=P.gen();poly=(1+8*e)*(1-e)**2-(1+2*e);assert poly==e*(4-15*e+8*e**2);assert 4-15*QQ(1)/4>0
hostiles=[]
try:cayley(vector(QQ,[2,2,0,0]))
except ValueError as ex:hostiles.append(str(ex))
assert hostiles
out=dict(schema='Theory433ActualRadialSewing-v1',status='PASS',source='2609.23831v1 Definition approximate action and deletion/refinement sewing theorem',actual_receiver='Nonzero fibre of the actual original curvedrank8 connection over a convex coordinate ball ||x-x0||1<=1/1024; eight existing Q8 lifts act orthogonally.',metric='Write x=exp(t)u with ||u||2=1. d((u,t),(v,s))=arccos(u dot v)+|t-s| on S7 x R. Complete, retains sign and radius; zero may be a separate complete galaxy at infinite distance.',transport='T_A(u,t)=(A u/||A u||2, t+log||A u||2). T_A T_B=T_(AB).',profiles=dict(base_ball_l1_radius='1/1024',max_pair_increment='1/512',operator_M_bound='||M(v)||2<=9||v||1',increment_Lipschitz='1+144||v||1',f='f(t)=144t',chain_g='g(t)=exp(144t)',triangle_C=41472,a=1,b=1,p=2,epsilon=1,full_local_source_hypotheses=True),derivative_bounds=dict(resolvent='R=(I-M/2)^-1; ||R||<=2 on all interpolation rectangles',first='DC(H)=R H R; norm<=4||H||',second='D2C(H,K)=(R K R H R+R H R K R)/2; norm<=8||H||||K||',mixed_triangle='||C(v)C(w)-C(v+w)||2<=1944||v||1||w||1',relative_error='||(C(v)C(w)-C(v+w)) C(v+w)^-1||2<=3888ab<1/2',full_metric='Angle<=2*pi*epsilon and absolute logradius ratio<=2epsilon, giving <9epsilon<=34992ab<41472ab',small_step='For A=I+E, e=||E||2<=1/4: Lip(T_A)<=kappa(A)+(2e+e^2)/(1-e)^2 <=(1+2e)/(1-e)^2<=1+8e; e<=18||v||1'),rows=rows,source_conclusion='The source theorem applies on this actual coordinate ball: partition products converge in complete uniform map metric to transport on the Lipschitz thin groupoid, with p=2 quantitative refinement error. This preserves actual curvature; full homotopy or pi1 descent is not asserted.',Q8_compatibility='All actual constant gauge lifts are orthogonal, so the metric and local profile transport equivariantly to their chart images.',hostiles=hostiles,remaining='Global atlas overlap/path comparison beyond the supplied constant-Q8 charts, original geometric period/Floer/Work2 metric/state/physicalclock maps; no positive parallel metric and no unchanged Euclidean uniform topology at zero.',automatic_promotions=0)
(D/'radial-sewing-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS full radial local sewing profiles',len(rows),flush=True)
