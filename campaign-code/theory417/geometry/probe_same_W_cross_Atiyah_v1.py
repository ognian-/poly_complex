from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time()
# Actual local source finite ramification resolution R²->R⁴->R².
R=PolynomialRing(QQ,names=('q','U','B','H'));q,U,B,H=R.gens();Phi=matrix(R,[[U,-q*B],[-B,U]])
d1=block_matrix([[Phi,H*identity_matrix(R,2)]]);d2=block_matrix([[-H*identity_matrix(R,2)],[Phi]])
assert d1*d2==0
# End complex on E^-2 rank2,E^-1 rank4,E^0 rank2.
d=matrix(R,8);d[2:6,0:2]=d2;d[6:8,2:6]=d1;assert d*d==0
At={str(v):-d.apply_map(lambda p:p.derivative(v))for v in R.gens()}
for a in At.values():assert d*a+a*d==0
# Vary a genuine unit scaling of normalization parameter; Atiyah differences must be chain homotopies.
S=PolynomialRing(QQ,names=('q','U','B','H','a'));sq,sU,sB,sH,a=S.gens();K=S.fraction_field();ds=d.change_ring(K)
# Fixed coordinate basis change depending on base unit a; all entries represent actual source scaling chart.
G=diagonal_matrix(K,[a,a*a,a,a*a,1,a,1,a]);dg=G*ds*G.inverse();assert dg*dg==0
homotopies=[]
for v in S.gens():
 Aold=-ds.apply_map(lambda p:p.derivative(v));Anew=-dg.apply_map(lambda p:p.derivative(v));Q=G.apply_map(lambda p:p.derivative(v))*G.inverse()
 # -d'(GdG^-1) = G At G^-1 + dnew Q - Q dnew
 assert Anew-G*Aold*G.inverse()==dg*Q-Q*dg
 homotopies.append(dict(coordinate=str(v),connection_matrix=[list(map(str,row))for row in Q],nonzero=not Q.is_zero()))
# Cross term: source two-sheet ramification module, target other ramified module.
# Actual pair at same simple Eplus branch has opposite nonzero slope; after source normalization,
# target U/B = h(z), with h(0) nonzero. q=z², so source Phi on target is B [[h,-z²],[-1,h]].
T=PolynomialRing(QQ,names=('z','B','v','r','s'));z,b,v,r,s=T.gens();K=T.fraction_field();h=v+r*z;A=matrix(K,[[h,-z*z],[-1,h]]).transpose();det=A.det();assert det==v*v+2*v*r*z+(r*r-1)*z*z
# v is a unit and hence det is unit in completed local target at z=0.
Hcross=b*b*s;P=b*A
c0=block_matrix([[P],[Hcross*identity_matrix(K,2)]]);c1=block_matrix([[-Hcross*identity_matrix(K,2),P]]);assert c1*c0==0
# Rebase the middle and terminal terms into two copies of Koszul(B,0).
Gmid=block_matrix([[A.inverse(),zero_matrix(K,2) ],[-b*s*A.inverse(),identity_matrix(K,2)]])
Glast=A.inverse();new0=Gmid*c0;new1=Glast*c1*Gmid.inverse()
assert new0==block_matrix([[b*identity_matrix(K,2)],[zero_matrix(K,2)]])
assert new1==block_matrix([[zero_matrix(K,2),b*identity_matrix(K,2)]])
changed=[]
for vv,rr,ss in [(2,1,3),(-2,0,5),(4,2,-1)]:
 assert det(z=0,v=vv,r=rr,s=ss)==vv*vv
 changed.append(dict(v=vv,r=rr,s=ss,unit_determinant_at_ramification=vv*vv))
# Hostile same slope v=0 destroys invertibility, recovering source self correction instead.
assert det(z=0,v=0)==0
out=dict(schema='Theory417SameWCrossExtAtiyah-v1',status='PASS',automatic_promotions=0,receiver='Same F=i_*nu_*O_N on actual X=S×A, completed at the four finite simple ramification points; two source summands have slopes t and -t, with t≠0.',cross_resolution=dict(evaluated_Phi='B [[h,-1],[-z²,h]], h=v+r z (general h(z) allowed), v unit',H='B²s',determinant=str(det),base_change_middle=[list(map(str,row))for row in Gmid],base_change_terminal=[list(map(str,row))for row in Glast],Hom='0',Ext1='(k[[z]] )² = (N/(B))²',Ext2='(k[[z]] )² = (N/(B))²',higher='0',base_q='q=z², so each cross Ext is rank4 over k[[q]]; this is not four globally labeled sheets'),Atiyah=dict(resolution_degree_order=[-2,-2,-1,-1,-1,-1,0,0],differential=[list(map(str,row))for row in d],connection_cocycles={k:[list(map(str,row))for row in m]for k,m in At.items()},cocycle_checks=4,gauge_homotopies=homotopies,source='2102.05016v3 finite-complex connection Atiyah formula; actual local polynomial representative, not global semiregularity'),changed_valid=changed,hostiles=['At v=0 the matrix inverse is not regular: use self/slope-collision resolutions, not cross formula.','A local positive-degree End matrix has zero supertrace, but this does not force global Atiyah/semiregularity zero because Cech overlap components contribute.','Curved matrix-factorization source1101.5847 cannot replace ordinary RHom without curvature/periodization comparison.'],remaining=['Glue all actual chart changes, including old six nonfree stalks, t0/infinity, eight doublepoints and slope collisions.','Compute global Cech Hom and its d2, actual Atiyah class and reduced semiregularity on this same F.','No original Fold/physical/Floer adapter is supplied.'],seconds=time.time()-start)
(D/'same-W-cross-Atiyah-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS same W cross Ext and4Atiyah cocycles',time.time()-start)
