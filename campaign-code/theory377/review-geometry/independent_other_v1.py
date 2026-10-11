from sage.all import *
from pathlib import Path
from itertools import product
import json
O=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory377/review-geometry')
# CM19: differential dimensions and tau eigenspaces, directly from local orders.
Phi={1,2,4,5,7,8,9,13,16}
def dims(bs): return [sum((-k*b)%19 for b in bs)//19-1 for k in range(1,19)]
quadruples=[]
for u,v,w in product(range(1,19),repeat=3):
    z=(-u-v-w)%19
    if z: quadruples.append((u,v,w,z))
admissible=[bs for bs in quadruples if all(0<=d-int(k in Phi)<=1 for k,d in enumerate(dims(bs),1))]
plus=[];minus=[]
for j in range(1,19):
    for m in range((7*j)//19-(5*j)//19):
        (plus if ((5*j)//19+m+1-j)%2==0 else minus).append((-j)%19)
plus=sorted(plus);minus=sorted(minus)
assert len(plus)==len(minus)==9
assert not any({a*k%19 for k in tp}==Phi for tp in [plus,minus] for a in range(1,19))
K=CyclotomicField(19);z=K.gen()
A=matrix(K,[[0,-z**31],[1,z**15+z**16]])
B=matrix(K,[[0,-z**13],[1,1+z**13]])
line_tests=[]
for lam in [z**15,z**16]:
    line=(A-lam*identity_matrix(K,2)).right_kernel().basis()[0]
    line_tests.append(matrix(K,[line,B*line]).rank()==2)
assert all(line_tests)
def projective_order(M):
    for i in range(1,20):
        P=M**i
        if P[0,1]==P[1,0]==0 and P[0,0]==P[1,1]:return i
assert projective_order(A)==projective_order(B)==19
# CM15: reconstruct actual arithmetic and symbolic commutator identity.
E=CyclotomicField(15); q=E.gen();detH=4*(3-2*(q+q**-1))
assert E.discriminant()==1265625 and detH.norm()==1638400
R=PolynomialRing(QQ,['a','abar','b','c']);a,ab,b,c=R.gens(); RF=R.fraction_field()
u=lambda x,xb,y:matrix(RF,[[1,-xb,y],[0,1,x],[0,0,1]])
t=diagonal_matrix(RF,[c,1,1/c]); U=u(a,ab,b)
comm=t*U*t.inverse()*U.inverse()
assert comm==u((c-1)*a,(c-1)*ab,(c*c-1)*b+(c-1)*ab*a)
# Norm/trace condition maps by (c^2-1); plus (c-1)^2 norm coefficient cancels.
assert expand((c*c-1)*(-ab*a)+2*(c-1)*ab*a+(c-1)**2*ab*a)==0
M=2**23*3**10*5**15*31**10
out={'schema':'Theory377IndependentOtherGeometryChecks-v1','CM19':{'ordered_quadruples':len(quadruples),'admissible_ordered':len(admissible),'admissible_unordered':len({tuple(sorted(b)) for b in admissible}),'actual_fourbranch_dimensions':dims((1,1,5,12)),'quotient_type':plus,'Prym_type':minus,'target_automorphism_matches':0,'both_A_eigenlines_rejected':line_tests,'projective_orders':[projective_order(A),projective_order(B)],'reflection_rank':int((A.inverse()*B-identity_matrix(K,2)).rank())},'CM15':{'field_discriminant':str(E.discriminant()),'norm_det_H':str(detH.norm()),'commutator_identity':True,'hermitian_condition_preserved':True,'sufficient_level':str(M),'good_prime_perfectness':'receiver proof reviewed separately; finite pilot not its authority'},'automatic_promotions':0}
(O/'independent-other-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
