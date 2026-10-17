"""Independent changed mathematical reconstruction; no producer code is executed."""
from sage.all import *
from pathlib import Path
from itertools import product
from collections import Counter
import json,hashlib,time
D=Path(__file__).resolve().parent
checks=[]
def check(name,ok,hostile=False,detail=None):
 assert ok,name
 checks.append(dict(name=name,passed=True,hostile=hostile,detail=detail))

# Flex maps: reconstruct on four reviewer-selected smooth fibers, including d=0.
flex=[]
T=PolynomialRing(QQbar,'x');x=T.gen()
for h,g in [(3,7),(2,-8),(-1,3),(0,-2)]:
 c3=QQ(9)*g/4;f=c3*x**3-9*h*x*x-6*x;k=1/c3
 bs=(3*x**4+16*QQ(h)/g*x**3-16*QQ(1)/g*x*x-QQ(64)/(9*g*g)).roots(multiplicities=False)
 rows=[];zero=0
 for b in bs:
  d=(3*b+4*QQ(h)/g).sqrt();e=(b**3).sqrt() if not d else (3*b*b+QQ(8)/(3*g))/(2*d)
  A=x+b;B=d*x+e
  # Direct quotient differentiation, with xi'=f'/(6xi^5).
  num=3*f-A*f.derivative();q=c3*(-d*x+2*d*b-3*e)/6
  check('flex-cubic-%s-%s-%s'%(h,g,len(rows)),A**3-B**2==k*f)
  check('flex-differential-%s-%s-%s'%(h,g,len(rows)),num==6*B*q)
  check('flex-poles-%s-%s-%s'%(h,g,len(rows)),A.gcd(f).degree()==0 and f.gcd(f.derivative()).degree()==0)
  check('flex-wrong-constant-%s-%s-%s'%(h,g,len(rows)),A**3-(B+1)**2!=k*f,True)
  rows.append([q[0],q[1]]);zero+=int(d==0)
 check('flex-span-%s-%s'%(h,g),len(bs)==4 and matrix(QQbar,rows).rank()==2)
 flex.append(dict(h=h,g=g,constant_B_count=zero,rank=2,pole_divisor_degree_X=6,map_degree=3))
check('exceptional-chart-retained',flex[1]['constant_B_count']==1)
holomorphic=[(j,k)for k in range(1,6)for j in range(4)if 5-k>=0 and k-2*j-3>=0]
check('primitive-holomorphic-dimension',holomorphic==[(0,3),(0,4),(0,5),(1,5)],detail=holomorphic)
check('singular-cubic-control',(x**3+2*x*x+x).gcd((x**3+2*x*x+x).derivative()).degree()>0,True)

# Quartic/C49: tangent criterion for 3-torsion, not the producer division-polynomial API.
R=PolynomialRing(QQ,names=('t','z','v','h','p','s'),order='lex');t,z,v,h,p,s=R.gens();F=R.fraction_field()
q=v**4+6*v*v-16*t*z*v-3
I=R.ideal(t*z*z-t-1,t*p**3-2*t-1,t*s**3-1,q,v*h*h-t-1)
X=t*v;ysq=F(3*t*t*(v*v+1)**2*h*h)/(4*z*z);rhs=X**3+3*t*t*X-4*t**4*z
check('c49-point-equation',I.reduce((ysq-rhs).numerator())==0)
tangent=(3*X*X+3*t*t)**2-12*X*rhs
check('c49-inflection',tangent==-3*t**4*q)
check('c49-wrong-y-scale',I.reduce((4*ysq-rhs).numerator())!=0,True)
u=F(2)+4*p*p/(s*s)
check('c49-resolvent-root',I.reduce(((u-2)**3-64*(2*t+1)**2).numerator())==0)
check('c49-resolvent-recover',I.reduce((F(s)-(u-2)/(4*t*p*p)).numerator())==0)
# Historical quartic and top quadratic require a nontrivial phase.
b=F(s**6)/(z*z);old_y=-F(s**3*v)/z
old_poly=old_y**4+6*b*old_y**2+16*b*old_y-3*b*b
check('c49-theory421-quartic-map',I.reduce(old_poly.numerator())==0)
check('c49-theory421-phase',I.reduce((F(z)/old_y+h*h).numerator())==0)
check('c49-theory421-unphased-hostile',I.reduce((F(z)/old_y-h*h).numerator())!=0,True)
check('c49-discriminant-square-identity',I.reduce(1+4*t*t*z*z-(2*t+1)**2)==0)
# Explicit finite matrices, no abstract Sylow API.
k=GF(3);M=[matrix(k,2,2,a)for a in product(range(3),repeat=4)if matrix(k,2,2,a).det()==1]
Eye=identity_matrix(k,2);quat=[m for m in M if m==Eye or m==-Eye or m.trace()==0]
check('c49-sl2-size',len(M)==24)
check('c49-q8-orders',len(quat)==8 and sum(m==Eye for m in quat)==1 and sum(m==-Eye for m in quat)==1 and all(m*m==-Eye for m in quat if m!=Eye and m!=-Eye))
check('c49-q8-normal',all(g*m*g.inverse() in quat for g in M for m in quat))
check('c49-q8-nonabelian',any(a*b!=b*a for a in quat for b in quat),True)
check('c49-rh',2*49-2==8*(2*7-2))
# phi on the actual coordinates, retaining the changed base.
K=QuadraticField(-1,'ii');ii=K.gen();S=PolynomialRing(K,names=('v','h','z','t','X','Y'));vv,hh,zz,tt,xx,yy=S.gens();SF=S.fraction_field()
coordY=SF(tt*(vv*vv+1)*hh/zz)
check('phi-coordinate-y',coordY(-vv,ii*hh,-zz,tt,xx,yy)==-ii*coordY)
eq=yy*yy-xx**3-3*tt*tt*xx+4*tt**4*zz
check('phi-family',eq(vv,hh,-zz,tt,-xx,-ii*yy)==-eq)
check('phi-fixed-base-hostile',eq(vv,hh,zz,tt,-xx,-ii*yy)!=-eq,True)

# CM types independently from eigenvalues of actual geometric deck actions.
K=CyclotomicField(15);zeta=K.gen();z3=zeta**5;z5=zeta**3
sqrt15=(1+2*z3)*(1+2*(z5+z5**4))
check('cm-sqrt15',sqrt15**2==-15)
selected=[];bad=[]
for a,sign,b,c in product([1,2],[1,-1],range(1,5),range(1,5)):
 A=z3**a;J=sign*sqrt15;B=z5**b;C=z5**(2*c)
 U=(1+2*A)*(1+2*(B+B**4))
 ev=(1-J*U/15)/2*sum((B/C)**j for j in range(5))/5
 check('cm-eigen-idempotent-%d-%d-%d-%d'%(a,sign,b,c),ev in [0,1])
 htype=int(a==1)+int(sign==1)+int(b in [1,2])+int(c in [1,2])
 if ev:
  label=(10*a+6*b)%15
  selected.append(dict(g=label,donor_eigen_indices=[a,sign,b,c],Hodge_type=[htype,4-htype]))
 Cbad=z5**c
 evbad=(1-J*U/15)/2*sum((B/Cbad)**j for j in range(5))/5
 if evbad:bad.append(htype)
check('cm-actual-eight-types',len(selected)==8 and Counter(r['Hodge_type'][0]for r in selected)=={1:4,3:4})
check('cm-type-labels',all(r['Hodge_type'][0]==(3 if r['g']in[1,2,4,7]else 1)for r in selected))
check('cm-wrong-action-hostile',Counter(bad)!={1:4,3:4} and Counter(bad)[2]==2,True,dict(Counter(bad)))
raw=json.loads((D.parent/'root/cm15-tensor-projector-output-v1.json').read_text())
P=matrix(QQ,64,64)
for a,b,vv in raw['projector_sparse']:P[a,b]=QQ(vv)
check('cm-literal-projector',P*P==P and P.rank()==8 and P.trace()==8 and lcm(v.denominator()for v in P.list())==150)
# Character-lattice index reconstructed from translates, with integer Smith forms.
G=[(a,b)for a in range(2)for b in range(4)]
mu=lambda a,b:int((pow(11,a,15)*pow(7,b,15))%15 in [1,2,4,7])
donors=[lambda a,b:int(a==0),lambda a,b:int((a+b)%2==0),lambda a,b:int(b in[0,1]),lambda a,b:int(b in[1,2])]
cols=[vector(ZZ,[1]*8)]
for f in donors:
 for u,vv in G:cols.append(vector(ZZ,[f((a+u)%2,(b+vv)%4)for a,b in G]))
L=matrix(ZZ,cols).row_module();target=vector(ZZ,[mu(a,b)for a,b in G]);plus=L+ZZ**8 .submodule([]) if False else None
check('cm-character-rank5',L.rank()==5)
check('cm-index2-hostile',target not in L and 2*target in L,True)
Lplus=matrix(ZZ,list(L.basis())+[target]).row_module();check('cm-index2',Lplus.index_in(L) if False else L.index_in(Lplus)==2)

out=dict(schema='Theory431IndependentRootCore-v1',independent=True,status='PASS',flex_changed_fibers=flex,cm_eigenvalue_rows=selected,cm_untwisted_hostile_Hodge_counts=dict(Counter(bad)),c49_history_map={'y_old':'-s^3*v/z','r_old':'z','h_old':'i*h_current'},checks=checks,check_count=len(checks),hostile_count=sum(c['hostile']for c in checks),automatic_promotions=0)
(D/'independent-core-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'checks',out['hostile_count'],'hostiles',flush=True)
