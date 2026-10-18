from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
P=PolynomialRing(QQ,'q');q=P.gen();H=hilbert_class_polynomial(-60)
K=NumberField(q*q-5,'r',embedding=RealField(128)(5).sqrt());r=K.gen()
roots=H.roots(K,multiplicities=False);j=max(roots,key=lambda a:RealField(100)(a))
E=EllipticCurve_from_j(j)
print('H',H,'j',j,flush=True)
three=E.isogenies_prime_degree(3);print('three',len(three),flush=True)
found=[]
for f in three:
 for g in f.codomain().isogenies_prime_degree(5):
  if g.codomain().j_invariant()==j:found.append((f,g))
print('returning chains',len(found),flush=True);assert len(found)==1
f,g=found[0]
L=K.extension(PolynomialRing(K,'w').gen()**2+15,'v')
A=L.absolute_field('c');embed=A.structure()[1]
Ea=E.change_ring(embed);Ta=g.codomain().change_ring(embed)
isos=Ta.isomorphisms(Ea);print('isomorphisms',len(isos),flush=True)
assert len(isos)==2
iso=isos[0];u=iso.scaling_factor()*embed(L(f.scaling_factor()*g.scaling_factor()));print('scales',f.scaling_factor(),g.scaling_factor(),iso.scaling_factor(),'square',u*u,flush=True);assert u*u==-15
maps=f.rational_maps();maps2=g.rational_maps();print('got maps',flush=True)
R=PolynomialRing(A,names=('x','y'));x,y=R.gens();F=R.fraction_field()
def lift(fun):
 def pol(p):return R({m:embed(L(c))for m,c in p.dict().items()})
 return F(pol(fun.numerator()))/pol(fun.denominator())
fx,fy=map(lift,maps);gx,gy=map(lift,maps2)
gx=gx.subs({x:fx,y:fy});gy=gy.subs({x:fx,y:fy})
# A Weierstrass isomorphism (u,r,s,t) sends x to(x-r)/u²,
# y to(y-s(x-r)-t)/u³. Normalize via its actual rational maps.
ix,iy=map(F,iso.rational_maps());ax=ix.subs({x:gx,y:gy});ay=iy.subs({x:gx,y:gy})
I=R.ideal(y*y-x*x*x-A(Ea.a4())*x-A(Ea.a6()))
assert I.reduce((ay*ay-ax**3-Ea.a4()*ax-Ea.a6()).numerator())==0
out=dict(schema='Theory432ExplicitMinus60CMGraph-v1',status='PASS-EXACT-COORDINATES-PENDING-REVIEW',hilbert_polynomial=str(H),selected_j=str(j),selection='larger real root, period tau=i sqrt(15)',base_field=str(A.defining_polynomial()),base_embedding_of_sqrt5=str(embed(L(r))),sqrt_minus15=str(u),curve_ainvs=list(map(str,Ea.a_invariants())),chain_degrees=[3,5],first_kernel=str(f.kernel_polynomial()),second_kernel=str(g.kernel_polynomial()),first_map=list(map(str,maps)),second_map=list(map(str,maps2)),return_isomorphism=list(map(str,iso.tuple())),x_map=str(ax),y_map=str(ay),degree=15,differential_multiplier=str(u),multiplier_square=-15,endomorphism_square='[-15] by faithful differential representation in characteristic0',graph='Clear the two rational-map denominators, saturate by their product, then take projective closure in E×E; reduced graph of an everywhere defined elliptic endomorphism',original_primitive_CM15_cycle=False,character_index2_repaired=False,automatic_promotions=0)
(D/'cm15-graph-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',flush=True)
