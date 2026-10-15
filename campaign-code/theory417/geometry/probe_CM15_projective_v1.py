from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent;K=CyclotomicField(5);z=K.gen();R=PolynomialRing(K,names=('S','T','U'));S,T,U=R.gens()
lines=[S]+[U-z**i*T+z**(2*i)*S for i in range(5)];branch=prod(lines)
assert branch(S=1)==U**5-T**5+5*T**3*U-5*T*U**2+1
coeff=matrix(K,[[l.monomial_coefficient(v)for v in (S,T,U)]for l in lines]);nodes=[]
for i,j in combinations(range(6),2):
 p=coeff.row(i).cross_product(coeff.row(j));p=p/next(t for t in p if t)
 assert sum(l(*p)==0 for l in lines)==2
 nodes.append(dict(branch_pair=[i,j],point=list(map(str,p))))
assert len(nodes)==15
Q=PolynomialRing(K,names=('s','t'));s,t=Q.gens();param=[s*s,2*s*t,t*t];bp=branch(*param);assert bp==s*s*(t**5-s**5)**2
# Discriminant conic avoids all15 branch crossings, touches each line once with mult2.
for n in nodes:
 p=list(map(K,n['point']));assert p[1]**2-4*p[0]*p[2]!=0
contacts=[]
for i,l in enumerate(lines):
 f=l(*param)
 assert f==s*s if i==0 else f==(t-z**(i-1)*s)**2
 contacts.append(dict(branch_line=i,pullback=str(f)))
# CM action [S,T,U,Z]->[S,zT,z²U,Z], sextic invariant.
assert branch(S,z*T,z*z*U)==branch
out=dict(schema='Theory417CM15ProjectiveKummer-v1',status='PASS',automatic_promotions=0,receiver='Actual Km(J5), J5=J(y²=x⁵−1), with retained zeta5 action',projective_model='Z²=S product_(i=0..4)(U−zeta5^i T+zeta5^(2i)S) inP(1,1,1,3)',branch_lines=list(map(str,lines)),ordinary_double_points=nodes,node_count=15,split_conic='T²−4SU=0',split_conic_parameterization=dict(base=list(map(str,param)),Zplus='s(t⁵−s⁵)',Zminus='−s(t⁵−s⁵)'),tangencies=contacts,sixteen_disjoint_minus_two_curves='The15 node exceptional curves plus the negative-sheet lift of the split discriminant conic. Negative sheet corresponds P+hyperelliptic(P), the exceptional Abel-Jacobi fiber over0. It avoids all15 nodes.',identification_proof='Sym²(C5) modulo simultaneous hyperelliptic involution maps by elementary symmetricx andy1y2 to this doubleplane. Generic degree4 fromC5² matches the group. Proper normal doublecover and its15A1 resolutions yield the same K3functionfield; the extra negative-sheet rational curve completes the16 Kummer exceptional curves.',field='Q(zeta5), no rational descent of individual labels asserted',twoform_character='zeta5³ on dT wedge dU/Z',remaining=['Actual codimension2 correspondence toX15 inducing the retained four signed H2targets.','All eight(2,1,1)targets and fulloriginal134/Work2 comparison remain.','A16-curve labeling is not an integral Betti marking or an identification with compilerK3.'],source_guard='2609.33491 is a Keller-map normalization paper, not a Kummer construction theorem; no source-execution credit is assigned to this internally derived double-plane model.')
(D/'CM15-projective-Kummer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS CM15projective15nodes+16thcurve')
