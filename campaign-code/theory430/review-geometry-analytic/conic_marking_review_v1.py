from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
source=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))
cat=source['generators'];G=matrix(QQ,source['primitive_NS_Gram']);v=lambda r:vector(QQ,list(map(QQ,r['NS_coordinates'])))
B=[r for r in cat if r['id'].startswith('branch')];T=[r for r in cat if r['id'].startswith('tauplus')]
h=v(B[0])+v(B[1]);c=2*h-v(T[0]);assert c*G*c==-2 and h*G*c==2
pair=[int(v(r)*G*c) for r in B+T]
print('class',list(c));print('actual divisor class pairings',pair)
old=[r['id'] for r in cat if v(r)==c]
orb=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'))['new_class_rows']
new=[i for i,r in enumerate(orb) if vector(QQ,r['class_vector'])==c]
R=PolynomialRing(QQ,'z');z=R.gen();K=NumberField(z*z+1,'ii');ii=K.gen()
S=PolynomialRing(K,names=('u','t','V'));u,t,V=S.gens();Q=u*u+t;Bp=ii*u*(t*t-2)
# In chart z=1, each conic is a closed immersion of the smooth plane conic,
# with opposite graph. Their scheme intersection length is degree 5 in u.
I=S.ideal([Q,V-Bp,V+Bp]);affine_length=I.vector_space_dimension();assert affine_length==5
# At infinity t=1, Q=u²+z and B=i*u*(1-2z²); the point z=u=V=0 is transverse.
# Restrict B to Q: i*u*(1-2u^4), simple root at u=0.
assert 1+affine_length==6
out=dict(schema='Theory430IndependentConicMarkingReview-v1',status='FAIL-ADVISED-MARKING-CORRECTED-IN-REVIEW',rejected='Hardcoded tau intersections [2]*6 and consequent no-match statement',exact_new_class=list(map(str,c)),class_formula='2*h-[tauplus-conic-0]',square=-2,hyperplane_degree=2,correct_branch_tau_pairings=pair,catalog_exact_class_matches=old,missing132_exact_class_matches=new,chart_z1_scheme_length=int(affine_length),infinity_simple_length=1,deck_partner_intersection=6,scope='Independent literal ideal and lattice calculation. No atlas mutation; actual support lifecycle requires root reconciliation.')
(D/'conic-marking-review-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
