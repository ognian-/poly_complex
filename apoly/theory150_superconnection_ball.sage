#!/usr/bin/env sage
"""Read-free Arb-ball evaluation of the full polar superconnection stencil."""
import json

C=ComplexBallField(160)
I=C(0,1)
BASIS=("e0","e1","a","as","f0","f1")
PAR={"e0":0,"e1":0,"a":1,"as":1,"f0":0,"f1":0}
INDEX={b:i for i,b in enumerate(BASIS)}
PROD={
 ("e0","e0"):(1,"e0"),("e1","e1"):(1,"e1"),("e0","f0"):(1,"f0"),("f0","e0"):(1,"f0"),
 ("e1","f1"):(1,"f1"),("f1","e1"):(1,"f1"),("e1","a"):(1,"a"),("a","e0"):(1,"a"),
 ("e0","as"):(1,"as"),("as","e1"):(1,"as"),("a","as"):(I,"f1"),("as","a"):(-I,"f0")}

def zmat(n=6):return matrix(C,n,n,0)
def put(block,rows,cols,n=6):
    out=zmat(n)
    for i,r in enumerate(rows):
        for j,c in enumerate(cols):out[r,c]=block[i,j]
    return out
def take(a,inds):return matrix(C,[[a[i,j] for j in inds] for i in inds])
def diag2(a,b):return matrix(C,[[a,0],[0,b]])
def adj(a):return a.conjugate_transpose()

def algebra_exp(coeff):
    n=6; L=matrix(C,len(BASIS)*n,len(BASIS)*n,0)
    for p,A in coeff.items():
        for q in BASIS:
            c,r=PROD.get((p,q),(0,None))
            if r is None:continue
            c*=(-1 if PAR[p]*PAR[q]%2 else 1)
            for i in range(n):
                for j in range(n):L[INDEX[r]*n+i,INDEX[q]*n+j]+=c*A[i,j]
    E=L.exp();out={b:zmat() for b in BASIS}
    for j in range(n):
        unit=vector(C,[0]*(len(BASIS)*n));unit[INDEX["e0"]*n+j]=1;unit[INDEX["e1"]*n+j]=1
        y=E*unit
        for b in BASIS:
            for i in range(n):out[b][i,j]=y[INDEX[b]*n+i]
    return out

def inv2(a):
    d=a[0,0]*a[1,1]-a[0,1]*a[1,0]
    return matrix(C,[[a[1,1]/d,-a[0,1]/d],[-a[1,0]/d,a[0,0]/d]])

def eig2(a):
    tr=a.trace();det=a.det();disc=(tr*tr-4*det).sqrt()
    return ((tr+disc)/2,(tr-disc)/2)

def f2(a,fun):
    l1,l2=eig2(a)
    slope=(fun(l1)-fun(l2))/(l1-l2)
    return fun(l2)*identity_matrix(C,2)+slope*(a-l2*identity_matrix(C,2))

def sqrt2(a):return f2(a,lambda z:z.sqrt())
def log2(a):return f2(a,lambda z:z.log())
def exp2(a,t):return f2(a,lambda z:(t*z).exp())
def polar(a):return a*inv2(sqrt2(adj(a)*a))
def argpolar(a):return -I*log2(polar(a))
def mass(blocks):return sum((sqrt2(adj(a)*a)).trace() for a in blocks)

def omega(D,R):
    U=[0,1];V=[2,3];W=[4,5]
    DG=put(D,V,U);RG=put(R,W,U);Dd=adj(DG);Rd=adj(RG)
    coeff={b:zmat() for b in BASIS}
    coeff["e0"]=-(DG*Dd+Dd*DG)
    coeff["a"]=-(RG*Dd);coeff["as"]=-I*(DG*Rd)
    coeff["f0"]=Rd*RG+put(diag2(C(-1)+C(2)/5*I,C(-1)+C(2)/5*I),U,U)+put(diag2(C(-1)+C(2)/5*I,C(-1)+C(2)/5*I),V,V)
    coeff["f1"]=-(RG*Rd)+put(diag2(C(1)+C(7)/10*I,C(1)+C(7)/10*I),W,W)
    ex=algebra_exp(coeff)
    return [take(ex["f0"],U),-take(ex["f0"],V),take(ex["f1"],W)]

def response(eps,dt):
    D=matrix(C,[[1,eps],[eps,2]]);R=diag2(1,3);blocks=omega(D,R)
    K=[-argpolar(a) for a in blocks]
    vals=[]
    for t in (-dt,dt):
        S=[exp2(k,C(t)/2) for k in K];Si=[inv2(s) for s in S]
        Dt=S[1]*D*Si[0];Rt=S[2]*R*Si[0]
        vals.append(mass(omega(Dt,Rt)))
    return (vals[1]-vals[0])/(2*dt)

def record(x):
    y=x.real()
    return {"ball":str(y),"lower":str(y.lower()),"upper":str(y.upper()),
            "imaginary_ball":str(x.imag()),
            "imaginary_contains_zero":bool(x.imag().lower()<=0<=x.imag().upper())}

hballs=[];steps=[]
for de,dt in ((C(1)/25,C(1)/5000),(C(1)/50,C(1)/10000),(C(1)/100,C(1)/20000)):
    dm=response(-de,dt);d0=response(C(0),dt);dp=response(de,dt)
    h=(dp-2*d0+dm)/(de*de)
    hballs.append(h)
    steps.append({"de":str(de),"dt":str(dt),"minus":record(dm),"zero":record(d0),
                  "plus":record(dp),"centered_second":record(h),
                  "finite_difference_negative":bool(h.real().upper()<0)})
richardson=(4*hballs[-1]-hballs[-2])/3
probe=omega(matrix(C,[[1,C(1)/10],[C(1)/10,2]]),diag2(1,3))
singular_lower=[];branch_lower=[]
for block in probe:
    singular_lower.append(min(float(abs(x).sqrt().lower()) for x in eig2(adj(block)*block)))
    branch_lower.append(min(float(abs(x+1).lower()) for x in eig2(polar(block))))
checks={"three_steps":len(steps)==3,
        "all_ball_stencils_negative":all(x["finite_difference_negative"] for x in steps),
        "imaginary_enclosures_contain_zero":all(x[k]["imaginary_contains_zero"] for x in steps for k in ("minus","zero","plus","centered_second")),
        "singular_gap_positive":min(singular_lower)>0,
        "principal_branch_gap_positive":min(branch_lower)>0}
print(json.dumps({"precision_bits":int(160),"steps":steps,"checks":checks,
                  "singular_value_lower_bounds":singular_lower,
                  "minus_one_distance_lower_bounds":branch_lower,
                  "last_Richardson":record(richardson),
                  "derivative_remainder_enclosed":False,
                  "true_Hessian_sign_certified":False},sort_keys=True))
assert all(checks.values())
