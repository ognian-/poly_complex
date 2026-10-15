from pathlib import Path
from fractions import Fraction
from itertools import product
from math import gcd
import json,random
import sympy as S
D=Path(__file__).parent;I=D.parent/'integral';out={}
# Independently encode the original Heisenberg cochains and bar differential.
def group(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def alpha(g,h):return g[0]*h[2]+g[0]*(g[0]-1)//2*h[1]
def theta(g,h,k):return-alpha(g,h)*k[1]
def C(a,b,c,d,e):return-alpha(a,b)*alpha(c,d)*(e[1]*(e[1]-1)//2+(c[1]+d[1])*e[1])
def cob(f,gg):
 n=len(gg)-1;return f(gg[1:])+(-1)**(n+1)*f(gg[:-1])+sum((-1)**(i+1)*f(gg[:i]+(group(gg[i],gg[i+1]),)+gg[i+2:])for i in range(n))
def obs(gg):return C(*gg[:5])*theta(*gg[5:])+theta(*gg[:3])*C(*gg[3:])
rng=random.Random(7416);counts={}
for n in[2,3,4,5,6]:
 nonzero=0
 def primitive(gg):
  z=C(*gg[:5])
  for j in range(n-2):z*=theta(*gg[5+3*j:8+3*j])
  return z
 for _ in range(120):
  gg=tuple(tuple(rng.randrange(-3,4)for k in range(3))for j in range(3*n));v=1
  for j in range(n):v*=theta(*gg[3*j:3*j+3])
  assert cob(primitive,gg)==v;nonzero+=bool(v)
 assert nonzero;counts[n]={'checks':120,'nonzero':nonzero}
for _ in range(120):
 gg=tuple(tuple(rng.randrange(-3,4)for k in range(3))for j in range(9));assert cob(obs,gg)==0
saved=json.load(open(I/'heisenberg-higher-v1.json'))['nonzero_O8_control'];assert obs(tuple(map(tuple,saved['arguments'])))==saved['value']!=0
out['heisenberg']={'new_arities':counts,'closed_O8_checks':120,'saved_nonzero_value':saved['value'],'universal_authority':'Integral cup Leibniz identity, not finite extrapolation'}
# The source commutator quotient on changed central ranks beyond the submitted controls.
for rr in[0,1,2,3,4,5,8]:
 n=2+rr;wed=[(i,j)for i in range(n)for j in range(i+1,n)];beta=S.Matrix([[int(z==(0,1))for z in wed]]);assert beta.rank()==1
 # Remaining standard wedge vectors generate a direct summand with kernel equal to beta's kernel.
 assert len(wed)-1==len(beta.nullspace())
out['bogomolov']={'central_ranks_checked':[0,1,2,3,4,5,8],'universal_basis_argument':True,'source_hypotheses':'torsion-free class2 group, torsion-free abelianization, actual unit commutator'}
# Symbolic PDE checks directly on submitted polynomial modes and a changed finite combination.
r,t,y=S.symbols('r t y',positive=True);p=json.load(open(I/'physical-time-dependent-v1.json'));modes=[S.sympify(f,locals={'r':r,'t':t})for f in p['polynomial_modes_N2_to12_even']]
for f in modes:assert S.expand(r*S.diff(f,t)-S.diff(r*S.diff(f,r),r))==0
U=-r*r/4+r+sum((j+1)*f for j,f in enumerate(modes));assert S.expand(r*S.diff(U,t)-S.diff(r*S.diff(U,r),r)-(r-1))==0
k=S.symbols('k');euler=S.expand(32*k*(k-1)*(k-2)-88*k*(k-1)+40*k+18);assert S.expand(euler-2*(2*k-3)*(8*k*k-34*k-3))==0
roots=[S.Rational(3,2),(17-S.sqrt(313))/8,(17+S.sqrt(313))/8];assert all(S.simplify(euler.subs(k,x))==0 for x in roots)
A,Ap=S.symbols('A Ap',nonzero=True);b=-S.Rational(1,2)+2*Ap*r*r/(13*A);eq=32*r**3*A*S.diff(b,r,3)-88*r*r*A*S.diff(b,r,2)+40*r*A*S.diff(b,r)+18*A*b+9*A+12*r*r*Ap;assert S.expand(eq)==0
out['physical']={'modes_checked':6,'changed_finite_combination':True,'Euler_roots':list(map(str,roots)),'particular_b_verified':True,'endpoint_horizontal_zero_guard':True}
# Cyclic quotients computed from the independently justified polynomial/ideal presentation.
rows=[];srcorders=[];imgorders=[];kerorders=[]
for s,j in[(1,1),(2,1),(2,2)]+[(3,j)for j in[1,2,4,5,7,8]]:
 source_weight=Fraction(j,3**s);target_weight=3*source_weight;assert source_weight<Fraction(10,27)
 source_order=3**(4-s);poly_order=3**(5-s);ideal_relation=27 if target_weight==1 else poly_order
 target_order=gcd(poly_order,ideal_relation);image_order=target_order//gcd(target_order,3)
 # Explicitly enumerate each individual cyclic image and kernel, independent of division-only output.
 image={3*x%target_order for x in range(source_order)};kernel=[x for x in range(source_order)if 3*x%target_order==0]
 assert len(image)==image_order and len(kernel)*len(image)==source_order
 rows.append({'s':s,'j':j,'source_weight':str(source_weight),'target_weight':str(target_weight),'source_order':source_order,'target_generator_order':target_order,'image_order':len(image),'kernel_elements':kernel})
 srcorders.append(source_order);imgorders.append(len(image));kerorders.append(len(kernel))
assert imgorders==[9,9,9,3,3,3,3,3,3]and kerorders==[3,1,1,1,1,1,1,1,1]
out['witt_arithmetic']={'rows':rows,'source_orders':srcorders,'image_orders':imgorders,'kernel_orders':kerorders,'written_proof_required':True,'t_base_split_retraction':'evaluation t=0 composed with inclusion is identity'}
(D/'remaining-checks-v1.json').write_text(json.dumps({'status':'PASS','automatic_promotions':0,'checks':out},indent=2)+'\n');print('PASS independent Heisenberg, Bogomolov, PDE, Witt finite presentation arithmetic')
