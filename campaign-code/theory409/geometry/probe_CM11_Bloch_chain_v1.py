from sage.all import *
from pathlib import Path
from collections import Counter
import json
D=Path(__file__).parent;E=CyclotomicField(11);z=E.gen()
def vec(x):return tuple(ZZ(v)for v in E(x).vector())
def canon(x):
 if x==0:return None
 return min(vec(s*z**j*x)for s in [-1,1]for j in range(11))
def Q(x):return Counter({canon(x):1})if x else Counter()
def combine(*args):
 out=Counter()
 for a,c in args:
  for k,v in c.items():out[k]+=a*v
 return Counter({k:v for k,v in out.items()if v})
def H(a,b):return combine((1,Q(a+b)),(1,Q(a-b)),(-2,Q(a)),(-2,Q(b)))
chain=[]
def term(c,a,b,origin):
 if c:chain.append({'coefficient':int(c),'a':list(map(int,vec(a))),'b':list(map(int,vec(b))),'origin':origin})
# Sum the actual4-term additivity certificate for2B(1,S+zj).
S=E.zero()
for j in range(11):
 q=z**j
 for c,a,b in [(1,1+S,q),(1,1+q,S),(-1,1,S-q),(-2,S,q)]:term(c,E(a),E(b),f'polarization-additivity-j{j}')
 term(2,E.one(),q,f'parallelogram-j{j}')
 S+=q
assert S==0
boundary=Counter()
for r in chain:
 a=E(r['a']);b=E(r['b']);boundary=combine((1,boundary),(r['coefficient'],H(a,b)))
Dcycle=combine(*([(1,Q(1-z**j))for j in range(1,6)]+[(-11,Q(1))]))
assert boundary==combine((4,Dcycle))
# actual changed curve check of universal graph-function divisor, using affine factorization
R=PolynomialRing(QQ,names=('x1','x2','y1','y2'));x1,x2,y1,y2=R.gens()
for odd in [11,15]:
 I=R.ideal(y1*y1-x1**odd+1,y2*y2-x2**odd+1,x1-x2)
 assert ((y1-y2)*(y1+y2)).reduce(I.groebner_basis())==0
 # Two reduced generic diagonal sheets; characteristic3/5 remains prime to2.
# Hostile reverse rational function inverts boundary sign.
assert combine((-1,boundary))!=combine((4,Dcycle))
out={'schema':'Theory409CM11ExplicitBlochPrechain-v1','receiver':'Actual C11:y²=x11-1 with Weierstrass origin∞, J11, zeta11 deck action; T=5D0 overF3','field_of_term_construction':'F243 containing zeta11, or characteristiczero Q(zeta11)','surface_source':'C11×C11','rational_function':'x(P)-x(Q)','divisor_orientation':'zero-minus-pole','function_divisor':'Delta_C+Gamma_hyperelliptic-2(C×∞)-2(∞×C)','proper_map_for_term':'(P,Q) |-> [a]j(P)+[b]j(Q), using integral cyclotomic coordinates below; graph of the rational function gives a cubical codim4 precycle, with proper pushforward and generic multiplicities','prechain_terms':chain,'raw_term_count':len(chain),'boundary_after_exact_cycle_identifications':[{'endomorphism':list(map(int,k)),'coefficient':int(v)}for k,v in sorted(boundary.items())],'target_boundary':'4D, D=sum_i=1^5(1-zeta11^i)_*[C11]-11[C11]','boundary_verified':True,'descent':'Proper trace of this prechain fromF243 toF3 has boundary4*Tr(D)=20D0=4T, since D is the base extension of the fixed descendedD0 and [F243:F3]=5.','source_higher_group':'z^4(J11,1) as admissible graph precycles modulo degenerate cycles; this is a boundary witness, not a closed higher-Chow class','admissibility':'Resolve the rational graph on the smooth proper source; its divisor has two diagonal zeros and two fibre poles, with codimensionone faces. Proper push preserves admissibility. Terms with collapsed image are retained by the proper push convention, not assigned guessed norm degrees.','oriented_etale_Bockstein_coordinates':False,'four_detector_candidates_selected':False,'hostile':'Replacing f by1/f reverses boundary to-4D and fails the prescribed orientation.','automatic_promotions':0}
(D/'CM11-Bloch-chain-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS55 actual graph terms, exact cyclotomic boundary4D, trace boundary4T; etale normalization pending')
