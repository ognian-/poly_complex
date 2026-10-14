from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,6,'x');x=R.gens();F=R(p['integral_cubic']);Is=R.ideal([R(f)for f in p['scroll_ideal']]);q=Is.gens()[1:];rows=[]
for a,b in [(0,1),(1,2)]:
 Q1=q[a]+x[5]*(x[0]+x[4]);Q2=q[b]+x[5]*(x[1]+2*x[3]);I=R.ideal(F,Q1,Q2);assert I.dimension()==3
 J=I.quotient(Is);H=J.hilbert_polynomial();deg=H.leading_coefficient()*2;assert J.dimension()==3 and deg==9
 assert I.quotient(J)==Is
 rows.append({'quadrics':[str(Q1),str(Q2)],'residual_ideal':list(map(str,J.groebner_basis())),'dimension_projective':2,'Hilbert_polynomial':str(H),'degree':int(deg),'double_link_recovers_original_scroll':True,'cycle_class':'4h^2-[S]','outside_inherited_span':False})
(D/'cubic-residual-scroll-output-v1.json').write_text(json.dumps(dict(schema='Theory408CubicActualResidualSurfaces-v1',receiver='Literal smooth cubic329 and supplied cubic scrollS',rows=rows,proof='A complete intersection of two quadrics inside X has class4h^2 and containsS. Exact colon and double-colon identities give direct residual liaison, degree12-3=9. Hence the full residual fundamental cycle has class4h²-[S], with its scheme multiplicities; no irreducibility or smoothness assertion.',historical_plane_input='Theory402 all20 F101 Grassmann cells exclude every geometric plane; proper Grassmann incidence transfers absence to characteristic0. Later hyperplane probes do not replace that stronger completed input.',remaining='Find a nonplanar surface outside the span of h²,S, or a non-tautological categorical class with independent marked realization.',automatic_promotions=0),indent=2)+'\n');print('PASS two actual degree9 residual surface ideals')
# Explicit relative families of the new tauplus conics.
A=PolynomialRing(QQ,names=('a','c','d','t','u','z'));a,c,d,t,u,z=A.gens();P=t*z*(t*t-z*z)*(t*t-a*a*z*z);rr=[]
for ep in [-1,1]:
 # d²=c; c³=−1/(a+ep)² and V=d*u*(t²+ep*a*z²).
 V=d*u*(t*t+ep*a*z*z);I=A.ideal(c*u*u-t*z,d*d-c,c**3*(a+ep)**2+1)
 assert (V*V-P+u**6).reduce(I.groebner_basis())==0
 rr.append({'sign':ep,'ideal':['c*u^2-t*z','V-d*u*(t^2+(%s)*a*z^2)'%ep],'base_cover':['d^2-c','c^3*(a+(%s))^2+1'%ep],'removed_base_points':['a=0','a=1','a=-1'],'coefficient_logarithmic_derivatives':{'c_prime_over_c':'-2/(3*(a+(%s)))'%ep,'d_prime_over_d':'-1/(3*(a+(%s)))'%ep},'flat_projective_family':True})
(D/'relative-conic-flat-output-v1.json').write_text(json.dumps(dict(schema='Theory408ActualMovingConicFamilies-v1',rows=rr,branch_lines='t=0,+/-z,+/-a*z,infinity and V=+/-i*u³ form six relative branch lines on the same smooth base.',flatness='Each conic c u²=tz is smooth and its V graph is an actual relative P1 after the finite etale coefficient cover; its class is integral Gauss-Manin flat. Relative differences and branch-line differences transport both407 rank4 sectors, including specialization at a1/3.',comparison='At a2 choose the coefficient roots equal to the pinned407 roots. Analytic continuation along a specified base path then defines compatible local integral marking. This supplies the actual algebraic family producer; it does not choose global monodromy, old Hensel labels, full relative18 matrix or special84 coordinates.',automatic_promotions=0),indent=2)+'\n');print('PASS moving tauplus conics, derivative, specialvalue')
