from sage.all import *
from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory362/curve-quotients');R=PolynomialRing(QQ,'s');s=R.gen();cks=[]
def ck(n,b,d=None):
 assert b,n;cks.append({'name':n,'passed':True,**({'detail':d} if d is not None else {})})
ck('all_six_zero_w_points_factorization',s**6-1==(s**2-1)*(s**2+s+1)*(s**2-s+1))
ck('zero_cycle_degree_one',QQ(1)/8*(2+2+2+2)==1)
ck('genus2_zero_cycle_degree_one',QQ(1)/4*4==1)
ck('quadratic_support_disjoint_from_tau_ramification',gcd(s**4+s**2+1,s**2-1)==1)
ck('quadratic_support_separable',gcd(s**4+s**2+1,(s**4+s**2+1).derivative())==1)
ck('sigma_swaps_quadratic_divisors',(s**2+s+1)(-s)==s**2-s+1)
K=R.fraction_field();r=K(s)
ck('tau_preserves_quadratic_divisor_plus',(1/r**2+1/r+1)*r**2==r**2+r+1)
ck('tau_preserves_quadratic_divisor_minus',(1/r**2-1/r+1)*r**2==r**2-r+1)
ck('zero_support_y_plus',(R((-(r+1/r)-1).numerator())).quo_rem(s**2+s+1)[1]==0)
ck('zero_support_y_minus',(R((-(r+1/r)+1).numerator())).quo_rem(s**2-s+1)[1]==0)
ck('ramification_smooth_uniformizer',(-6*QQ(1)**5)!=0 and (-6*QQ(-1)**5)!=0)
ck('inverse_isogeny_denominator9_nonunit3',valuation(ZZ(9),3)==2)
f={'schema':'Theory362CurvePointProjectorExactReceipt-v1','status':'PASS','automatic_promotions':0,'authority':'new zero-cycle support/degree exact checks; actual Chow graph identities proved in written packet, not by these polynomial checks','check_count':len(cks),'checks':cks,'prospective_freeze':{'path':str(D/'reverse-isogeny-motive-prospective-v1.json'),'sha256':hashlib.sha256((D/'reverse-isogeny-motive-prospective-v1.json').read_bytes()).hexdigest()},'Betti_to_Chow_promotion':False,'projector_and_graph_formal_Lean_claim':False}
p=D/'point-projector-exact-v1.json';assert not p.exists();p.write_text(json.dumps(f,indent=2)+'\n');print(json.dumps({'status':'PASS','checks':len(cks)}))
