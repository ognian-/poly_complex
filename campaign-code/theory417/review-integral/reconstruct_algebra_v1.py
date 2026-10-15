from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib,time
D=Path(__file__).parent
out={}
# Independent recursive compositions, group faces and polynomial cochains.
def ks(total,places,prefix=()):
 if places==0:
  if total==0:yield prefix
  return
 for k in range(total+1):
  p=prefix+(k,)
  if places==1 or sum(p)<=len(p):yield from ks(total-k,places-1,p)
def choose(z,k):return prod(z-i for i in range(k))/factorial(k)
def multiply(a,b):return(a[0]+b[0],a[1]+b[1],a[2]+b[2]+a[0]*b[1])
def co(n,gs):
 A=prod(a[0]*b[2]+choose(a[0],2)*b[1] for a,b in zip(gs[::2],gs[1::2]))
 Y=[gs[2*j][1]+gs[2*j+1][1] for j in range(1,n)]+[gs[-1][1]]
 return -A*sum(prod(choose(y,k) for y,k in zip(Y,K))for K in ks(n,n))
rows=[]
for n in (2,3,4):
 P=PolynomialRing(QQ,3*(2*n+2),'x');v=P.gens();g=[tuple(v[3*j:3*j+3])for j in range(2*n+2)]
 faces=[g[1:]]+[g[:j]+[multiply(g[j],g[j+1])]+g[j+2:] for j in range(len(g)-1)]+[g[:-1]]
 lhs=sum((-1)**i*co(n,f)for i,f in enumerate(faces));rhs=sum(co(j,g[:2*j+1])*co(n-j,g[2*j+1:])for j in range(1,n))
 assert lhs==rhs
 rows.append(dict(n=n,catalan_terms=len(list(ks(n,n))),variables=P.ngens(),lhs_monomials=len(lhs.monomials()),residual_zero=True))
 print('independent Heisenberg',n,flush=True)
out['heisenberg']=rows
B=matrix(ZZ,[[1,0,0,0,0,1],[0,1,0,0,-1,0],[0,0,1,1,0,0]])
K=matrix(ZZ,[[1,0,0,0,0,-1],[0,1,0,0,1,0],[0,0,1,-1,0,0]])
assert B*K.T==0 and K.row_module()==B.right_kernel()
P=PolynomialRing(QQ,'a,b,c');a,b,c=P.gens();z=vector(P,[a,b,c])*K
pf=z[0]*z[5]-z[1]*z[4]+z[2]*z[3];assert pf==-a*a-b*b-c*c
assert B.smith_form()[0].diagonal()==[1,1,1]
out['coupled']={'surjective_beta':True,'primitive_kernel_rank':3,'pfaffian':str(pf),'homological_B0':'Z^3','cohomological_dual':'(Q/Z)^3','source_hypotheses':'Constructed bilinear cocycle gives finitely generated torsion-free class two group, with torsion-free abelianization Z4 because beta is surjective.'}
# Independently solve the end equation by fixed-point iteration over QQ; no source producer code.
L=LaurentSeriesRing(QQ,'t',default_prec=100);t=L.gen();w=t**4+O(t**80)
for _ in range(50):w=(t**4+w**3-t**2*w**2).add_bigoh(80)
assert (w-w**3-t**4+t**2*w*w).valuation()>=80
y=t/w;v=1/w;om=-w/(1-3*w*w+2*t*t*w)
fs=[m*om for m in [1,y,v,y*y,y*v,y*y*v]]
def primitive(f):return sum(f[k]/(k+1)*t**(k+1)for k in range(f.valuation(),20)if k!=-1)
assert all(f[-1]==0 for f in fs)
Q=matrix(QQ,6,6,lambda i,j:(primitive(fs[i])*fs[j])[-1]);assert Q.det()==QQ(1)/100
assert Q==matrix(QQ,[[0,0,0,0,0,QQ(1)/5],[0,0,0,0,QQ(1)/2,0],[0,0,0,1,0,0],[0,0,-1,0,0,-QQ(1)/5],[0,-QQ(1)/2,0,0,0,0],[-QQ(1)/5,0,0,QQ(1)/5,0,0]])
parts=[[(k,str(f[k]))for k in range(f.valuation(),0)if f[k]]for f in fs]
assert parts==[[],[],[],[(-2,'-1')],[(-3,'-1')],[(-6,'-1')]]
M=LaurentSeriesRing(Zmod(9),'q',default_prec=100);q=M.gen()
def reduce(f):return sum(Zmod(9)(f[k])*q**k for k in range(f.valuation(),65)).add_bigoh(65)
y9=reduce(y);v9=reduce(v);f9=list(map(reduce,fs))
def triple(f):return sum(f[k]*q**(3*k)for k in range(f.valuation(),25)).add_bigoh(75)
delta=y9**3-triple(y9);assert all(int(delta[k])%3==0 for k in range(delta.valuation(),40))
rr=[]
for i,(aa,bb)in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(2,1)]):
 m=y9**(3*aa)*v9**(3*bb);h=-m*delta;d=-3*y9*y9*m*y9.derivative()-3*q*q*triple(f9[i])-h.derivative()
 assert all(d[k]==0 for k in range(-45,20))
 rr.append({'basis':i,'checked_coefficients':[-45,19],'identity':True,'transition_nonzero':bool(h)})
out['as3']={'principal_parts':parts,'cup':list(map(lambda row:list(map(str,row)),Q)),'cup_determinant':str(Q.det()),'mod9_independent_checks':rr,'global_reason':'Good reduction smooth quartic, rank-six free integral de Rham module, all polar primitive denominators are 3-adic units, cup determinant unit => full lattice. Formally local overlap identity follows by first-order Taylor modulo9; no F/V basis reduction asserted.'}
(D/'independent-algebra-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent algebra and AS3',flush=True)
