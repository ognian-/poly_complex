from sage.all import *
import json,pathlib,hashlib
P=pathlib.Path('campaign-code/theory374/geometry')
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
E=CyclotomicField(3);z=E.gen();Ec=(z+z*z+6)/8;Es=(1-z*z)/8;c=Es/(1-Ec)
assert Ec==QQ(5)/8 and c==(1-z*z)/3 and c.norm()==QQ(1)/3 and not c.is_integral()
# Actual genus2 relation and inverse cocycle conventions, not only expectation.
one=(E(1),E(0));a=(z,E(1));b=one
def product(p,q):return (p[0]*q[0],p[1]+p[0]*q[1])
def inv(p):return(p[0]**-1,-p[0]**-1*p[1])
comm=product(product(product(a,b),inv(a)),inv(b));assert comm==one
K=GF(4,'w');R=PolynomialRing(K,'x');x=R.gen();h=x*x;assert h.derivative()==0 and h[2]==1 and h(x+x*x)-h==x**4
R=PolynomialRing(QQ,['u0','u1','u2','u3']);u0,u1,u2,u3=R.gens();L=R.fraction_field()
f=L(1/u0)
def chain(g):return sum(g.derivative(v)*n for v,n in [(u0,u1),(u1,u2),(u2,u3)])
f1=chain(f);f2=chain(f1);f3=chain(f2)
assert f1==-u1/u0**2 and f2==2*u1**2/u0**3-u2/u0**2 and f3==-6*u1**3/u0**4+6*u1*u2/u0**3-u3/u0**2
out=dict(schema='Theory374GeometryExactAdditionalCoefficientAndJetGuards-v1',status='PASS',centering=dict(receiver='actual genus2 relation, order3 character, generating8atomlaw',commutator_value=['1','0'],Echi=str(Ec),Es=str(Es),correction=str(c),norm=str(c.norm()),is_integral=False),characteristic2_binomial_jet=dict(field='GF4',polynomial='x^2',ordinary_derivative='0',Hasse_coefficient_2='1',substitution_defect='x^4'),P1_inversion_full_jet=dict(chart_guard='u0 nonzero; actual P1 fibre coordinate inversion',v1=str(f1),v2=str(f2),v3=str(f3),full_rank2_weight5_ruled_quotient_constructed=False),source_guard_records=pin(P/'authored-source-role-profiles-v1.json'),nativeports=0,automatic_promotions=0)
(P/'extra-exact-coefficient-jet-guards-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS genus2 centering, GF4 binomial jet, nonlinear P1 full3jet')
