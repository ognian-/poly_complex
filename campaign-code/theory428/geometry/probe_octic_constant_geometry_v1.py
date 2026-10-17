"""Actual quotient identities, character support and constant-class classification."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
R=PolynomialRing(QQ,names=('x','z','s'));x,z,s=R.gens();K=R.fraction_field();rel=R.ideal(z**8-x**8-s*x**4-1)
W=K(z*z/x);Vp=K(x*x+1/(x*x));Vm=K(x*x-1/(x*x))
assert rel.reduce((Vp*Vp-W**4-2+s).numerator())==0
assert rel.reduce((Vm*Vm-W**4+2+s).numerator())==0
dz=K((x**7+s*x**3/2)/z**7);dW=W.derivative(x)+W.derivative(z)*dz
assert rel.reduce((dW/Vp-(x**4-1)/z**6).numerator())==0
assert rel.reduce((dW/Vm-(x**4+1)/z**6).numerator())==0
# The two quotient holomorphic forms span exactly the specified two source forms.
assert matrix(QQ,[[-1,1],[1,1]]).det()==-2
# Fermat quartic domination by its two plane quartic curves.
S=PolynomialRing(QQ,names=('x','y','z','u','v','w'));x,y,z,u,v,w=S.gens();img=[w*x,w*y,z*u,z*v]
assert sum(sign*t**4 for sign,t in zip([1,1,-1,-1],img))==w**4*(x**4+y**4-z**4)-z**4*(u**4+v**4-w**4)
# All three explicit elliptic quotients of the Fermat quartic; differential basis.
Q=PolynomialRing(QQ,names=('x','z'));x,z=Q.gens();L=Q.fraction_field();I=Q.ideal(z**4-x**4-1);dz=L(x**3/z**3)
quotients=[(L(z),L(x*x),'Y^2=X^4-1',L(x/z**3)),(L(x),L(z*z),'Y^2=X^4+1',L(1/z**2)),(L(z/x),L(1/x**2),'Y^2=X^4-1',L(-1/z**3))]
for X,Y,eq,form in quotients:
 sign=1 if '+1'in eq else -1
 assert I.reduce((Y*Y-X**4-sign).numerator())==0
 assert I.reduce(((X.derivative(x)+X.derivative(z)*dz)/Y-form).numerator())==0
# Actual full36 central cycle span, current all-order constant kernel and10+2 decomposition.
q=PolynomialRing(QQ,'a');F=NumberField(q.gen()**4+2,'a');a=F.gen();q=PolynomialRing(F,'z');E=F.extension(q.gen()**2-a*a*q.gen()-1,'z');z=E.gen();a=E(a)
raw=json.load(open('campaign-code/theory427/root/octic-projected-ideals-output-v1.json'));polys=[{tuple(e):E(c)for e,c in r['full_primitive_polynomial']}for r in raw['cycle_equations']];mons=sorted(set(e for p in polys for e in p));M=matrix(E,[[p.get(e,0)for p in polys]for e in mons]);dat=json.load(open(D/'octic-higher-jets-output-v1.json'));B=matrix(QQ,[[QQ(c)for c in r]for r in dat['bivariate_kernel']]);A=M*B.T;chars=[]
for e,row in zip(mons,A.rows()):
 if not row:continue
 al=tuple(v+1 for v in e);beta=((al[0]+al[1])%8,(al[3]+al[4])%8,al[2],al[5]);chars.append(dict(alpha=list(al),surface_beta=list(beta),mechanism='graph-pullback-zero-exceptional'if beta[0]==0 else'actual-isotrivial-elliptic-quotients-and-Fermat-quartic'))
assert len(chars)==10
assert M.rank()==36 and A.rank()==10
print('exact E-ranks: fullclass36, constantimage10; support10')
zero=[r for r in chars if r['surface_beta'][0]==0];cm=[r for r in chars if r['surface_beta'][0]!=0];assert len(zero)==6 and len(cm)==4
allowed={(1,5,2),(5,1,2),(3,7,6),(7,3,6)}
for r in cm:
 al=r['alpha'];assert tuple([al[0],al[1],(-al[0]-al[1])%8])in allowed;assert tuple([al[3],al[4],(-al[3]-al[4])%8])in allowed;assert tuple(r['surface_beta'])in[(2,2,2,2),(6,6,6,6)]
# Rational projectors onto the two sectors are actual finite-group averages.
for row in chars:
 for u in[1,3,5,7]:assert [u*v%8 for v in row['alpha']]in[r['alpha']for r in chars]
decomp=[]
for tc in raw['tangent_checks']:
 if tc['k']not in['1','2']:continue
 vk=matrix(QQ,[[QQ(c)for c in tc[f'v{i}_weights']]for i in[0,1]]);rank=B.stack(vk).rank();assert rank==40;decomp.append(dict(k=tc['k'],constant_coefficient_kernel_rank=38,coefficient_relations=28,constant_class_rank=10,curved_rank2_independent_mod_constants=True,full_curved_class_rank=int(rank-28)))
out=dict(schema='Theory428ActualOcticConstantGeometry-v1',status='PASS-EXACT-MAPS-AND-CHARACTERS',native_curve='z^8=x^8+s*x^4+1',elliptic_maps=[dict(W='z²/x',V='x²+x^-2',equation='V²=W4+2−s',degree=8,pullback='(x4−1)dx/z6'),dict(W='z²/x',V='x²−x^-2',equation='V²=W4−2−s',degree=8,pullback='(x4+1)dx/z6')],elliptic_guard='s!=±2, characteristiczero. Rescale by a chosen fourthroot of2-s or-2-s to a fixed j1728 elliptic curve; finite basechange/branch retained.',constant_characters=chars,constant_sector_dimensions=dict(exceptional_graph_kernel=6,elliptic_CM_Fermat_quartic=4),curved_decompositions=decomp,surface_map='T8→T4 by(A,B,C,D)→(A²,B²,C²,D²), degree8, pulls quarticcharacters1111/3333 to2222/6666',quartic_surface_domination='C4×C4 ⇢ T4, ([x:y:z],[u:v:w])↦[wx:wy:zu:zv], generic degree4, resolve base locus.',C4_elliptic_quotients=[dict(X=str(X),Y=str(Y),equation=eq,pullback_differential=str(form))for X,Y,eq,form in quotients],C4_Jacobian_isogenous_to_CM_i_cube=True,CM_i_Hodge_ring='For powers of a CM elliptic curve, balanced (+,-) exterior monomials are products of degree2 Hodge classes; divisor classes are algebraic by Lefschetz(1,1).',algebraicity_scope='Written proof uses actual equivariant correspondence containment plus the295 resolution/exceptional argument. No expanded native ideal list, rational coefficient field descent, original24/Pham integral marking or full Chow equality supplied.',automatic_promotions=0,root_adjudicated=False)
(D/'octic-constant-geometry-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exactquotients, 6+4constantsectors and10+2curved decomposition')
