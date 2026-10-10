"""Exact sparse Laurent-polynomial probe of the new normalized theta overlap."""
import json, hashlib, pathlib, datetime
from fractions import Fraction as Q

NAMES='r r1 r2 r3 l w v1 v2 a1 a2 b1 b2 d X Y g2 c'.split()
N=len(NAMES)
class P:
    def __init__(self,d=0):
        self.t={tuple(k):Q(v) for k,v in d.items() if v} if isinstance(d,dict) else ({(0,)*N:Q(d)} if d else {})
    def __add__(self,o):
        o=asP(o);d=dict(self.t)
        for k,v in o.t.items():d[k]=d.get(k,Q(0))+v
        return P(d)
    __radd__=__add__
    def __neg__(self):return P({k:-v for k,v in self.t.items()})
    def __sub__(self,o):return self+-asP(o)
    def __rsub__(self,o):return asP(o)+-self
    def __mul__(self,o):
        o=asP(o);d={}
        for a,u in self.t.items():
            for b,v in o.t.items():
                k=tuple(x+y for x,y in zip(a,b));d[k]=d.get(k,Q(0))+u*v
        return P(d)
    __rmul__=__mul__
    def __pow__(self,n):
        if n<0:
            assert len(self.t)==1
            k,v=next(iter(self.t.items()));return P({tuple(n*x for x in k):v**n})
        p=P(1)
        for _ in range(n):p=p*self
        return p
    def __eq__(self,o):return self.t==asP(o).t
    def diff(self,rules):
        z=P()
        for k,v in self.t.items():
            for i,n in enumerate(k):
                if n and NAMES[i] in rules:
                    e=list(k);e[i]-=1;z+=P({tuple(e):v*n})*rules[NAMES[i]]
        return z
    def subst(self,values):
        z=P()
        for k,v in self.t.items():
            p=P(v)
            for i,n in enumerate(k):
                if n:p=p*values.get(NAMES[i],vars[NAMES[i]])**n
            z+=p
        return z
def asP(x):return x if isinstance(x,P) else P(x)
vars={n:P({tuple(int(j==i) for j in range(N)):1})for i,n in enumerate(NAMES)}
r,r1,r2,r3,l,w,v1,v2,a1,a2,b1,b2,d,X,Y,g2,c=[vars[n]for n in NAMES]
def f(j):
    w,v1,v2,a1,a2,b1,b2=j
    return (v1*v1*b2-v1*v2*b1-3*v1*a1*a2+3*v2*a1*a1,
            v1*v2*b2-v2*v2*b1-3*v1*a2*a2+3*v2*a1*a2)
def gauge(j,q,q1,q2,q3):
    w,v1,v2,a1,a2,b1,b2=j
    return(q*w,v1,q*v2+q1*w*v1,a1,
           q*a2+2*q1*v1*v2+q1*w*a1+q2*w*v1*v1,b1,
           q*b2+3*q1*(v1*a2+a1*v2)+q1*w*b1
           +3*q2*(v1*v1*v2+w*v1*a1)+q3*w*v1*v1*v1)
def lower(j,q,q1,q2,q3):
    w,v1,v2,a1,a2,b1,b2=j;W=v1*a2-v2*a1
    return(3*q1*v1*v1*W+3*q2*v1**4*v2+q3*w*v1**5,
           (-9*q*q1*v1*v2-6*q*q2*v1*v1*w+3*q1*q1*v1*v1*w)*W
           +(3*q*q2-12*q1*q1)*v1**3*v2*v2
           +(q*q3-9*q1*q2)*v1**4*v2*w
           +(q1*q3-3*q2*q2)*v1**5*w*w)
j=(w,v1,v2,a1,a2,b1,b2);F1,F2=f(j);L1,L2=lower(j,r,r1,r2,r3)
G1,G2=f(gauge(j,r,r1,r2,r3))
assert G1==r*F1+L1
assert G2==r*r1*w*F1+r*r*F2+L2
assert L1!=P(0) and L2!=P(0)
# Inverse derivatives, all denominators restricted to the declared nonzero overlap.
s=r**-1;s1=-r1*r**-2
s2=2*r1*r1*r**-3-r2*r**-2
s3=-6*r1**3*r**-4+6*r1*r2*r**-3-r3*r**-2
Dr={'r':r1,'r1':r2,'r2':r3}
assert s.diff(Dr)==s1 and s1.diff(Dr)==s2 and s2.diff(Dr)==s3
assert gauge(gauge(j,r,r1,r2,r3),s,s1,s2,s3)==j
assert gauge(gauge(j,s,s1,s2,s3),r,r1,r2,r3)==j
# Actual forward source coordinate z=lambda*zeta; do not apply PLUS twice.
scaled=(w,l*v1,v2,l*a1,a2,l*b1,b2)
H1,H2=f(gauge(scaled,s,s1,s2,s3));M1,M2=lower(scaled,s,s1,s2,s3)
assert H1==l*l*s*F1+M1
assert H2==l*l*s*s1*w*F1+l*s*s*F2+M2
W=v1*a2-v2*a1
assert M1==3*l**3*s1*v1*v1*W+3*l**4*s2*v1**4*v2+l**5*s3*w*v1**5
# Actual Weierstrass derivative substitution, including the complete inverse.
A=6*X*X-Q(1,2)*g2;B=12*X*Y
theta={'r':d*c**-1,'r1':Y*c**-1,'r2':A*c**-1,'r3':B*c**-1}
Dt={'d':Y,'X':Y,'Y':A}
rr=theta['r'];ss=c*d**-1
ss1=-c*Y*d**-2
ss2=c*(2*Y*Y-d*A)*d**-3
ss3=c*(-6*Y**3+6*d*Y*A-d*d*B)*d**-4
assert rr.diff(Dt)==theta['r1']
assert theta['r1'].diff(Dt)==theta['r2']
assert theta['r2'].diff(Dt)==theta['r3']
assert ss.diff(Dt)==ss1 and ss1.diff(Dt)==ss2 and ss2.diff(Dt)==ss3
assert s.subst(theta)==ss and s1.subst(theta)==ss1
assert s2.subst(theta)==ss2 and s3.subst(theta)==ss3
assert L1.subst(theta)==(3*Y*v1*v1*W+3*A*v1**4*v2+B*w*v1**5)*c**-1
assert L2.subst(theta)==((-9*d*Y*v1*v2+(-6*d*A+3*Y*Y)*v1*v1*w)*W
    +(3*d*A-12*Y*Y)*v1**3*v2*v2+(d*B-9*Y*A)*v1**4*v2*w
    +(Y*B-3*A*A)*v1**5*w*w)*c**-2
def pin(p):
    b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
out=dict(schema='Theory369ActualThetaFullJetAdapter-v1',status='PASS',
 timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 proof=pin('campaign-code/theory369/geometry/theta-actual-full-jet-adapter-v1.md'),
 code=pin(__file__),
 dependencies=[pin('campaign-code/theory369/geometry/nielsen-square-spin-and-integral-fibre-proof-v2.md'),
  pin('campaign-code/theory369/integral-history/generic-full-jet-kernel-receipt-v1.json'),
  pin('campaign-code/theory369/integral-history/advisory-proof-v1.md')],
 checks=dict(full_generic_F1=True,full_generic_F2=True,full_two_sided_inverse_jets=True,
  complete_forward_PLUS_base_variance=True,top_det_J_times_J=True,
  actual_Weierstrass_forward_derivatives=True,actual_Weierstrass_inverse_derivatives=True,
  complete_Weierstrass_lower_terms=True,discard_lower_terms_rejected=True),
 supplied_receiver='Actual normalized theta-square map of smooth complex ruled surfaces',
 domain=['elliptic discriminant nonzero','lambda=1+tau nonzero','z outside {p,b}',
         'retained z0 outside {p,b}','c=wp(z0-b)-e nonzero'],
 native_EML_adapter_supplied=False,original_native_ports_created=0,
 canonical_theta_section_identified=False,preferred_spin_root_identified=False,
 authority='exact computational polynomial kernel plus separate written receiver-local mathematics',
 automatic_promotions=0)
target=pathlib.Path(__file__).parent/'theta-actual-full-jet-receipt-v1.json'
target.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
