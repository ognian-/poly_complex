from sage.all import *
from pathlib import Path
from random import Random
import json,hashlib
D=Path(__file__).parent
# Read source quantitative-filling hypotheses before this new construction.
source=Path('../poly-assist/sources/arxiv/2610.02987/source/chainext.tex');lines=source.read_text().splitlines();assert 'integral cohomological fillings' in '\n'.join(lines[955:1008])
def mul(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def alpha(g,h):return g[0]*h[2]+g[0]*(g[0]-1)/2*h[1]
def theta(g,h,k):return-alpha(g,h)*k[1]
def C(g,h,k,l,m):return-alpha(g,h)*alpha(k,l)*(m[1]*(m[1]-1)/2+(k[1]+l[1])*m[1])
def primitive(*g):
 b=g[2][1]+g[3][1];c=g[4][1]+g[5][1];d=g[6][1]
 return-alpha(g[0],g[1])*alpha(g[2],g[3])*alpha(g[4],g[5])*(d*(d-1)*(d-2)/6+(b+c)*d*(d-1)/2+(c*(c-1)/2+b*c)*d)
def obs(*g):return C(*g[:5])*theta(*g[5:])+theta(*g[:3])*C(*g[3:])
def delta(f,g):
 z=f(*g[1:])+(-1)**len(g)*f(*g[:-1])
 for i in range(len(g)-1):z+=(-1)**(i+1)*f(*(g[:i]+(mul(g[i],g[i+1]),)+g[i+2:]))
 return z
P=PolynomialRing(QQ,24,'xyz');vv=P.gens();gg=tuple(tuple(vv[3*i+j]for j in range(3))for i in range(8));lhs=delta(primitive,gg);rhs=obs(*gg);assert lhs==rhs
rng=Random(417);hit=None
for _ in range(1200):
 g=tuple(tuple(ZZ(rng.randrange(-9,10))for _ in range(3))for _ in range(8));v=primitive(*g[:7]);assert v in ZZ;assert delta(primitive,g)==obs(*g)
 if obs(*g):hit=hit or {'arguments':[[int(x)for x in z]for z in g],'obstruction':str(obs(*g)),'delta_D':str(delta(primitive,g)),'D_on_first_seven':str(v)}
# For |x|,|y|,|z| <= M: |alpha| <= M²+M²(M+1)/2.
# |b|,|c|<=2M,|d|<=M. Integer binomial bounds use rising products.
def bound(M):
 aa=M*M+M*M*(M+1)/2
 pp=M*(M+1)*(M+2)/6+4*M*M*(M+1)/2+(2*M*(2*M+1)/2+4*M*M)*M
 return aa**3*pp
for M in [1,2,5,9]:
 for _ in range(200):
  g=tuple(tuple(ZZ(rng.randrange(-M,M+1))for _ in range(3))for _ in range(7));assert abs(primitive(*g))<=bound(ZZ(M))
out={'schema':'Theory417HeisenbergExplicitIntegralHigherCoherence-v1','status':'PASS','automatic_promotions':0,'root_adjudicated':False,'receiver':'Actual integral Heisenberg bar cochains with multiplication (x,y,z)(a,b,c)=(x+a,y+b,z+c+xb).','formula':'D(g1,...,g7)=-alpha12 alpha34 alpha56 [binom(d,3)+(b+c)binom(d,2)+(binom(c,2)+bc)d], b=y3+y4,c=y5+y6,d=y7.','identity':'delta D=C cup theta+theta cup C','symbolic_polynomial_ring_variables':24,'symbolic_lhs_terms':len(lhs.monomials()),'symbolic_rhs_terms':len(rhs.monomials()),'universal_polynomial_identity':True,'integer_valued_reason':'alpha and all displayed binomial coefficients are integer-valued on every integer, including negative integers. No division in the resulting cochain values.','exact_changed_tuple_checks':1200,'bounded_norm_checks':800,'nonzero_hostile_zero_filler':hit,'finite_coordinate_bound':'If every group coordinate has absolute value<=M, |D| <= [M²+M²(M+1)/2]^3 [M(M+1)(M+2)/6+2M²(M+1)+(M(2M+1)+4M²)M]. This is a coordinate-box bound, not a global bounded bar-cochain norm.','source':{'path':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'lines':[956,1008]},'source_use':'The source requires an actual integral coboundary before rounding a rational primitive. This construction supplies that operand and an explicit finite-coordinate bound. It does not assert its global filling constant finite.','remaining':'Transport this D through an explicit cellular/bar comparison and prescribed F3/F3d, K/H2,84 marks and175 inverse links; compute the next higher coherence rather than setting it tozero.'}
(D/'heisenberg-coherence-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS universal24variable identity; integer D; controls',flush=True)
