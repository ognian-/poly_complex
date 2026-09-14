#!/usr/bin/env sage
"""Direct rigorous (epsilon^3,t^2)-jet for the full polar superconnection."""
import json
import os

PREC=int(os.environ.get("T151_PREC","192"))
C=ComplexBallField(PREC)
I=C(0,1)
MON=((0,0),(1,0),(2,0),(0,1),(1,1),(2,1))
POS={a:i for i,a in enumerate(MON)}
GUARDS=[]

class Jet:
    def __init__(self,x=0,coeff=None):
        if isinstance(x,Jet): self.c=list(x.c)
        elif coeff is not None:self.c=[C(z) for z in coeff]
        else:self.c=[C(x)]+[C(0)]*5
    @staticmethod
    def eps():return Jet(coeff=[0,1,0,0,0,0])
    @staticmethod
    def tau():return Jet(coeff=[0,0,0,1,0,0])
    @staticmethod
    def monomial(k):
        z=[0]*6;z[k]=1;return Jet(coeff=z)
    def _j(self,x):return x if isinstance(x,Jet) else Jet(x)
    def __add__(self,x):
        x=self._j(x);return Jet(coeff=[a+b for a,b in zip(self.c,x.c)])
    __radd__=__add__
    def __neg__(self):return Jet(coeff=[-a for a in self.c])
    def __sub__(self,x):return self+(-self._j(x))
    def __rsub__(self,x):return self._j(x)-self
    def __mul__(self,x):
        x=self._j(x);z=[C(0)]*6
        for a,(i,j) in enumerate(MON):
          for b,(k,l) in enumerate(MON):
            if i+k<=2 and j+l<=1:z[POS[(i+k,j+l)]]+=self.c[a]*x.c[b]
        return Jet(coeff=z)
    __rmul__=__mul__
    def __pow__(self,n):
        if n<0:return (self.inv())**(-n)
        z=Jet(1);a=self
        while n:
          if n&1:z=z*a
          a=a*a;n//=2
        return z
    def inv(self):
        a=self.c[0];gap=abs(a).lower();GUARDS.append(("scalar inverse",str(gap)))
        if not gap>0:raise ZeroDivisionError(a)
        ai=C(1)/a;x=Jet(coeff=[0]+self.c[1:])*ai
        return (Jet(1)-x+x*x-x*x*x)*ai
    def __truediv__(self,x):return self*self._j(x).inv()
    def __rtruediv__(self,x):return self._j(x)*self.inv()
    def conjugate(self):return Jet(coeff=[z.conjugate() for z in self.c])
    def exp(self):
        a=self.c[0];n=Jet(coeff=[0]+self.c[1:])
        return a.exp()*(Jet(1)+n+n*n/C(2)+n*n*n/C(6))
    def log(self):
        a=self.c[0];gap=abs(a).lower();GUARDS.append(("log nonzero",str(gap)))
        if not gap>0:raise ValueError("log base contains zero")
        branch=abs(a+1).lower();GUARDS.append(("unitary principal-log minus-one",str(branch)))
        if not branch>0:raise ValueError("principal log branch guard failed")
        x=Jet(coeff=[0]+self.c[1:])*(C(1)/a)
        return Jet(a.log())+x-x*x/C(2)+x*x*x/C(3)
    def sqrt(self):
        a=self.c[0];gap=abs(a).lower();GUARDS.append(("sqrt nonzero",str(gap)))
        if not gap>0:raise ValueError("sqrt base contains zero")
        x=Jet(coeff=[0]+self.c[1:])*(C(1)/a)
        return a.sqrt()*(Jet(1)+x/C(2)-x*x/C(8)+x*x*x/C(16))
    def coef(self,i,j):return self.c[POS[(i,j)]]

def zmat(n,m=None):return [[Jet(0) for _ in range(m or n)] for _ in range(n)]
def eye(n):
    a=zmat(n)
    for i in range(n):a[i][i]=Jet(1)
    return a
def madd(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def mneg(a):return [[-x for x in r] for r in a]
def msub(a,b):return madd(a,mneg(b))
def mscale(s,a):return [[s*x for x in r] for r in a]
def mmul(a,b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))),Jet(0)) for j in range(len(b[0]))] for i in range(len(a))]
def adj(a):return [[a[j][i].conjugate() for j in range(len(a))] for i in range(len(a[0]))]
def trace(a):return sum((a[i][i] for i in range(len(a))),Jet(0))
def put(block,rows,cols,n=6):
    out=zmat(n)
    for i,r in enumerate(rows):
      for j,c in enumerate(cols):out[r][c]=block[i][j]
    return out
def take(a,inds):return [[a[i][j] for j in inds] for i in inds]
def diag2(a,b):return [[Jet(a),Jet(0)],[Jet(0),Jet(b)]]

def regular(x):
    out=matrix(C,6,6,0)
    for j in range(6):
        y=x*Jet.monomial(j)
        for i in range(6):out[i,j]=y.c[i]
    return out

EXP_SIZES=[]
def matrix_exp_jet(a):
    n=len(a);big=matrix(C,6*n,6*n,0)
    for i in range(n):
      for j in range(n):
        r=regular(a[i][j])
        for u in range(6):
          for v in range(6):big[6*i+u,6*j+v]=r[u,v]
    ebig=big.exp();EXP_SIZES.append({"size":int(6*n)})
    out=zmat(n)
    for i in range(n):
      for j in range(n):out[i][j]=Jet(coeff=[ebig[6*i+k,6*j] for k in range(6)])
    return out

BASIS=("e0","e1","a","as","f0","f1")
PAR={"e0":0,"e1":0,"a":1,"as":1,"f0":0,"f1":0}
INDEX={b:i for i,b in enumerate(BASIS)}
PROD={
 ("e0","e0"):(1,"e0"),("e1","e1"):(1,"e1"),("e0","f0"):(1,"f0"),("f0","e0"):(1,"f0"),
 ("e1","f1"):(1,"f1"),("f1","e1"):(1,"f1"),("e1","a"):(1,"a"),("a","e0"):(1,"a"),
 ("e0","as"):(1,"as"),("as","e1"):(1,"as"),("a","as"):(I,"f1"),("as","a"):(-I,"f0")}

def algebra_exp(coeff):
    n=6;L=zmat(len(BASIS)*n)
    for p,A in coeff.items():
      for q in BASIS:
        c,r=PROD.get((p,q),(0,None))
        if r is None:continue
        c*=(-1 if PAR[p]*PAR[q]%2 else 1)
        for i in range(n):
          for j in range(n):L[INDEX[r]*n+i][INDEX[q]*n+j]+=c*A[i][j]
    E=matrix_exp_jet(L);out={b:zmat(n) for b in BASIS}
    for b in BASIS:
      for i in range(n):
        for j in range(n):out[b][i][j]=E[INDEX[b]*n+i][INDEX["e0"]*n+j]+E[INDEX[b]*n+i][INDEX["e1"]*n+j]
    return out

def inv2(a):
    d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
    return [[a[1][1]/d,-a[0][1]/d],[-a[1][0]/d,a[0][0]/d]]
def eig2(a):
    tr=trace(a);det=a[0][0]*a[1][1]-a[0][1]*a[1][0];disc=(tr*tr-4*det).sqrt()
    return ((tr+disc)/2,(tr-disc)/2)
def f2(a,fun):
    l1,l2=eig2(a);gap=abs((l1-l2).c[0]).lower();GUARDS.append(("eigen separation",str(gap)))
    if not gap>0:raise ValueError("eigenvalue separation failed")
    slope=(fun(l1)-fun(l2))/(l1-l2)
    return madd(mscale(fun(l2),eye(2)),mscale(slope,msub(a,mscale(l2,eye(2)))))
def sqrt2(a):return f2(a,lambda z:z.sqrt())
def log2(a):return f2(a,lambda z:z.log())
def polar(a):return mmul(a,inv2(sqrt2(mmul(adj(a),a))))
def argpolar(a):return mscale(-I,log2(polar(a)))
def mass(blocks):return sum((trace(sqrt2(mmul(adj(a),a))) for a in blocks),Jet(0))

def omega(D,R):
    U=[0,1];V=[2,3];W=[4,5]
    DG=put(D,V,U);RG=put(R,W,U);Dd=adj(DG);Rd=adj(RG)
    coeff={b:zmat(6) for b in BASIS}
    coeff["e0"]=mneg(madd(mmul(DG,Dd),mmul(Dd,DG)))
    coeff["a"]=mneg(mmul(RG,Dd));coeff["as"]=mscale(-I,mmul(DG,Rd))
    coeff["f0"]=madd(madd(mmul(Rd,RG),put(diag2(C(-1)+C(2)/5*I,C(-1)+C(2)/5*I),U,U)),put(diag2(C(-1)+C(2)/5*I,C(-1)+C(2)/5*I),V,V))
    coeff["f1"]=madd(mneg(mmul(RG,Rd)),put(diag2(C(1)+C(7)/10*I,C(1)+C(7)/10*I),W,W))
    ex=algebra_exp(coeff)
    return [take(ex["f0"],U),mneg(take(ex["f0"],V)),take(ex["f1"],W)]

def jet_contains_zero(x):return all(z.real().lower()<=0<=z.real().upper() and z.imag().lower()<=0<=z.imag().upper() for z in x.c)
def matrix_contains_zero(a):return all(jet_contains_zero(x) for row in a for x in row)

eps=Jet.eps();tau=Jet.tau()
D=[[Jet(1),eps],[eps,Jet(2)]];R=diag2(1,3)
base=omega(D,R);polars=[polar(a) for a in base]
unitarity=[matrix_contains_zero(msub(mmul(adj(u),u),eye(2))) for u in polars]
K=[mneg(mscale(-I,log2(u))) for u in polars]
Ddot=mscale(C(1)/2,msub(mmul(K[1],D),mmul(D,K[0])))
Rdot=mscale(C(1)/2,msub(mmul(K[2],R),mmul(R,K[0])))
Dpath=madd(D,mscale(tau,Ddot));Rpath=madd(R,mscale(tau,Rdot))
observable=mass(omega(Dpath,Rpath))
mixed=2*observable.coef(2,1)

def record(z):
    return {"ball":str(z),"real":str(z.real()),"imag":str(z.imag()),
            "real_lower":str(z.real().lower()),"real_upper":str(z.real().upper()),
            "imag_contains_zero":bool(z.imag().lower()<=0<=z.imag().upper())}

positive_guards=all(RBF(x[1])>0 for x in GUARDS)
guard_minima={kind:str(min(RBF(v) for k,v in GUARDS if k==kind)) for kind in sorted(set(k for k,_ in GUARDS))}
response0=observable.coef(0,1)
first_coupling=observable.coef(1,1)
regular_multiplicative=regular((Jet(1)+eps)*(Jet(1)+tau))==regular(Jet(1)+eps)*regular(Jet(1)+tau)
payload={
 "precision_bits":PREC,"jet_quotient":"C[epsilon,t]/(epsilon^3,t^2)","basis":[list(x) for x in MON],
 "matrix_exponentials":EXP_SIZES,"guard_count":len(GUARDS),"all_recorded_gaps_positive":positive_guards,
 "minimum_guard_lower":str(min(RBF(x[1]) for x in GUARDS)),"guard_minima":guard_minima,
 "polar_unitarity_coefficients_contain_zero":unitarity,
 "regular_representation_multiplicative":bool(regular_multiplicative),
 "response_at_zero":record(response0),"first_coupling_derivative":record(first_coupling),
 "mixed_coefficient":record(observable.coef(2,1)),
 "mixed_derivative":record(mixed),"derivative_order":[2,1],"factorial_factor":2,
 "finite_difference_reference":"Theory150 stencils approach approximately -46.36",
 "finite_difference_truncation_used":False,"true_mixed_derivative_certified":bool(mixed.real().upper()<0 and mixed.imag().lower()<=0<=mixed.imag().upper()),
}
checks={
 "basis6":len(MON)==6,"two_full_exponentials":len(EXP_SIZES)==2 and all(x["size"]==216 for x in EXP_SIZES),
 "guards":positive_guards and len(GUARDS)>20,"regular_multiplicative":regular_multiplicative,
 "polar_unitary":all(unitarity),"coupling_parity":first_coupling.real().lower()<=0<=first_coupling.real().upper() and first_coupling.imag().lower()<=0<=first_coupling.imag().upper(),"real_negative":mixed.real().upper()<0,
 "imag_zero":mixed.imag().lower()<=0<=mixed.imag().upper(),"no_finite_difference":not payload["finite_difference_truncation_used"],
 "certified":payload["true_mixed_derivative_certified"],
}
print(json.dumps({"payload":payload,"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())},sort_keys=True,default=int))
assert all(checks.values())
