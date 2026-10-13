"""Fresh literal-law integral enclosures and eliminated polynomial; no primary constructor."""
from sage.all import QQ, RealBallField, ComplexBallField, RealIntervalField, PolynomialRing
from pathlib import Path
from math import comb, factorial, prod
import json

D=Path(__file__).parent;B=RealBallField(240);C=ComplexBallField(240);R=RealIntervalField(220)
def enc(v):
    v=R(v);return [str(v.lower().exact_rational()),str(v.upper().exact_rational())]
def literal(c):
    # Same pinned integral identity, independent cut and precision, no primary import.
    c=QQ(c);K=200;alpha=QQ(3)*c/4;tol=B(2)**-210
    logint=C.integral(lambda z,analytic:(-z).exp()*(1+z*z/alpha).log(analytic=analytic)/2,0,K,abs_tol=tol,rel_tol=tol).real()
    logint=logint.add_error(B((K*K+2*K+2)/(2*alpha))*(-B(K)).exp())
    deriv=C.integral(lambda z,analytic:QQ(15)/8*(-z).exp()/(z*z+alpha),0,K,abs_tol=tol,rel_tol=tol).real()
    deriv=deriv.add_error(B(QQ(15)/8/alpha)*(-B(K)).exp())
    exponent=5*(B.euler_constant()+B(QQ(3)/4).log()/2+B(c).log()/2+logint)
    return R((-exponent).exp()),R(deriv)
cs=[QQ(1)/3,QQ(2)/3,QQ(4)/3];data=[literal(2*c) for c in cs]
P=PolynomialRing(R,'u');u=P.gen();den=[1+(c-1)*u for c in cs]
A=P(0);Bpoly=P(0)
for i,c in enumerate(cs):
    other=prod(den[j] for j in range(3) if j!=i);L,y=data[i]
    A+=L*other**2/c**2
    Bpoly-=L*(1/c-y)*other/c
N=Bpoly*A.derivative()-2*Bpoly.derivative()*A
def bern_signs(poly):
    degree=poly.degree();bs=[]
    for i in range(degree+1):
        z=sum(poly[j]*QQ(comb(i,j))/comb(degree,j) for j in range(i+1))
        assert not z.contains_zero();bs.append(1 if z.lower()>0 else -1)
    return bs
signs=bern_signs(N);assert signs==[1,1,1,1,1,-1]
assert all(x==-1 for x in bern_signs(Bpoly))
assert N(0).lower()>0 and N(1).upper()<0
lo=QQ(0);hi=QQ(1)
for _ in range(150):
    mid=(lo+hi)/2;value=N(mid)
    if value.lower()>0:lo=mid
    elif value.upper()<0:hi=mid
    else:break
root=R(lo,hi);denprod=prod(d(root) for d in den)
weight=-Bpoly(root)*denprod/((1-root)*A(root))
assert 0<weight.lower()<weight.upper()<1
value=sum(L*(weight*root/(1+(c-1)*root)+(1-weight)/c-y)**2 for c,(L,y) in zip(cs,data))
primary=json.loads(Path('campaign-code/theory395/analytic/boundary-minimizer-output-v1.json').read_text())
assert root.overlaps(R(*map(QQ,primary['u_interval'])))
assert weight.overlaps(R(*map(QQ,primary['weight_interval'])))
assert value.overlaps(R(*map(QQ,primary['objective_interval'])))
# Independently derive the first three mixture tail coefficients.
m=QQ(8)/9;variance=QQ(272)/189-m*m
c0=R(B.euler_constant()+B(QQ(3)/4).log()/2)
target=2*(5*c0).exp()/R.pi().sqrt()
def mix(z):
    zz=m+variance/(m-z);w=variance/(variance+(m-z)**2)
    return zz,w,w*z**(-QQ(5)/2)+(1-w)*zz**(-QQ(5)/2)-target
lo2=QQ(1)/3;hi2=QQ(7)/20
assert mix(R(lo2))[2].lower()>0 and mix(R(hi2))[2].upper()<0
for _ in range(140):
    mid=(lo2+hi2)/2;v=mix(R(mid))[2]
    if v.lower()>0:lo2=mid
    elif v.upper()<0:hi2=mid
    else:break
z=R(lo2,hi2);zz,w,_=mix(z);prob=w*z**(-QQ(5)/2)/target
assert prob.lower()>0 and prob.upper()<1
assert R(m).overlaps(w*z+(1-w)*zz)
assert R(m*m+variance).overlaps(w*z*z+(1-w)*zz*zz)
p1=(prob*z+(1-prob)*zz)/3
assert p1.lower()>QQ(10060)/100000
# Literal asymptotic coefficients from exp(-5 sum r_j y^j).
poly=PolynomialRing(QQ,'y');y=poly.gen()
rj=[(QQ((-1)**(j+1)*factorial(2*j))/(2*j))*(QQ(4)/3)**j for j in range(1,4)]
F=sum(rj[j-1]*y**j for j in range(1,4))
coeff=sum((-5*F)**k/factorial(k) for k in range(4))[3]
literal4=-coeff/(QQ(5)/2*QQ(7)/2*QQ(9)/2)
fourth=10*(w*z**3+(1-w)*zz**3)
assert literal4 not in fourth
out={'schema':'Theory395IndependentLawReview-v1','method':'Fresh Arb integral enclosures at cut200 and 240 bits; independently rebuilt elimination polynomial and exact exponential-series coefficient.','boundary':{'degree':int(N.degree()),'Bernstein_signs':signs,'negative_weight_polynomial':bern_signs(Bpoly),'root':enc(root),'weight':enc(weight),'objective':enc(value),'prior_input':'Theory394 complete compact-face localization is separately reviewed and pinned; this step adds the unique admissible boundary stationary point, not a new proof of that historical localization.','global_scope':'Unique minimizer of the ordered compactified two-atom parameter family. Its second support coordinate is infinity; it is not a probability measure with infinitely many finite support points.'},'mixture':{'z1':enc(z),'z2':enc(zz),'ordinary_weight':enc(prob),'p1':enc(p1),'fourth_ratio':enc(fourth),'literal_fourth_ratio':str(literal4),'guard':'Existence in the saved bracket; no uniqueness over all positive mixtures. Physical inverse-Mellin strip remains (-1/2,5/2).'},'all_checks_passed':True,'automatic_promotions':0}
(D/'law-independent-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('independent law PASS',root,weight,value)
