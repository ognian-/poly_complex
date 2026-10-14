from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=GF(3);R=PolynomialRing(K,names=('y','v'));y,v=R.gens();f=v**3-v-y**4+y**2;I=R.ideal(f);z=y**3-y;rows=[]
for c in K:
 w=v+y*y+c*y;j=-1-c
 assert I.reduce((v+y+j)**3-(v+y+j)-(y+1)**4+(y+1)**2)==0
 assert I.reduce(w(y+1,v+y+j)-w)==0 and I.reduce(z(y+1,v+y+j)-z)==0
 assert I.reduce(w**3-w-z*z-c*z)==0
 # Complete square Z=z-c: Z²=w³-w+c².
 assert I.reduce((z-c)**2-w**3+w-c*c)==0
 n=1+sum(1 for W in K for Z in K if Z*Z==W**3-W+c*c)
 T=matrix(K,[[1,1,j],[0,1,1],[0,0,1]]);assert T**3==1;norm=1+T+T*T
 # dy pullback: dw/(z-c)=-dy by the actual curve relation dv=-(y³+y)dy.
 dw=-(y**3+y)+2*y+c;assert dw==-(z-c)
 rows.append({'c':int(c),'quotient_w':str(w),'quotient_z':str(z),'deck':['y+1',str(v+y+j)],'elliptic_model':'Z²=W³-W+%s'%c**2,'F3_points':int(n),'trace':int(4-n),'Frobenius_polynomial':'T²+(%s)T+3'%(n-4),'Hodge_deck_matrix':[list(map(int,r))for r in T.rows()],'Hodge_norm':[list(map(int,r))for r in norm.rows()],'pullback_invariant_differential':'q_c*(dW/Z)=-dy'})
assert [r['F3_points']for r in rows]==[4,7,7]
out={'schema':'Theory413AS3ActualEllipticQuotients-v1','status':'PASS','automatic_promotions':0,'curve':'v³-v=y⁴-y² overF3','rows':rows,'degree_proof':'z=y³-y gives degree at most3 over quotient field; the displayed faithful order3 deck fixes z,w, so degree exactly3. Smooth projective completion has one point at infinity; Z²=W³-W+c² is smooth since d/dW(W³-W)=-1.','coordinate_qualification':'The prior named tau0=(y+1,v+y) is c=2, a trace−3 quotient. The rank2 trace0 q0 is c=0 with deck(y+1,v+y−1). The J3 Hodge norm is unchanged, but the marked quotient is different.','six_package_exclusion_survives':'The corrected trace0 deck is still polarized integral order3 with norm3e0, so the Theory412 abstract six-package contradiction remains valid. No model is reinstated.','hostile':'Assigning c=2 quotient to T²+3 fails the exact pointcount7 versus4 and wrong invariant w=v+y² changes by1.','remaining':'Actual integral rank6 crystalline F,V and polarization, marked q0 pull/push and Hodge lifts; characteristiczero and family comparison.'}
(D/'as3-actual-quotients-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualAS3 quotients',[(r['c'],r['trace'])for r in rows])
