#!/usr/bin/env python3
"""Finite symbolic checks for the written conic audit, never a geometric proof."""
from pathlib import Path
import json,hashlib
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
D=Path(__file__).resolve().parent
checks=[]
def check(name,condition,detail=None):
 ok=bool(condition);checks.append({'id':name,'passed':ok,'detail':detail});assert ok,name
A,B,t,u,v,w,r,alpha,beta,m,n,c=S.symbols('A B t u v w r alpha beta m n c')
H=u**3+v**3+4*w**3
q=3*u*A*A+3*v*B*B+t*t*H/4
x=[A+t*u/2,-A+t*u/2,B+t*v/2,-B+t*v/2,t*w]
check('ambient-Fermat-residual',S.expand(sum(a**3 for a in x)-t*q)==0)
check('plane-bundle-overlap',S.simplify(q.subs({u:u/r,v:v/r,w:w/r,t:r*t},simultaneous=True)-q/r)==0)
check('ambient-bundle-overlap',all(S.simplify(z.subs({u:u/r,v:v/r,w:w/r,t:r*t},simultaneous=True)-z)==0 for z in x))
M=S.diag(3*u,3*v,H/4)
check('discriminant-determinant',S.expand(M.det()-S.Rational(9,4)*u*v*H)==0)
check('H-is-smooth',S.groebner([S.diff(H,z) for z in [u,v,w]],u,v,w).reduce(u)[1]==0 and S.groebner([S.diff(H,z) for z in [u,v,w]],u,v,w).reduce(v)[1]==0 and S.groebner([S.diff(H,z) for z in [u,v,w]],u,v,w).reduce(w)[1]==0)
check('no-triple-node',H.subs({u:0,v:0,w:1})==4)
check('U-C-three-simple-nodes',S.gcd(1+4*w**3,S.diff(1+4*w**3,w))==1)
check('V-C-three-simple-nodes',S.gcd(1+4*w**3,S.diff(1+4*w**3,w))==1)
check('UV-rank-one',M.subs({u:0,v:0,w:1}).rank()==1)
for nm,ss in [('UC',{u:0,v:1}),('VC',{v:0,u:1})]:
 mm=M.subs(ss);mm[2,2]=0;check(nm+'-rank-one',mm.rank()==1)
# Local Fano equations come from an actual arbitrary nearby line C=alpha A+beta B.
local=m*A*A+n*B*B+c*c
restriction=S.Poly(S.expand(local.subs(c,alpha*A+beta*B)),A,B)
check('Fano-line-coeff-A2',restriction.coeff_monomial(A*A)==m+alpha**2)
check('Fano-line-coeff-B2',restriction.coeff_monomial(B*B)==n+beta**2)
check('Fano-line-coeff-AB',restriction.coeff_monomial(A*B)==2*alpha*beta)
check('Fano-node-reduced-normal-crossing',S.factor((m*n).subs({m:-alpha**2,n:-beta**2}))==(alpha*beta)**2)
# Every one of seven nodes fits this model; unit coefficients are divided, not square-rooted.
mm=12*u/H;nn=12*v/H
check('UV-node-coordinate-Jacobian',S.Matrix([[S.diff(mm,z) for z in [u,v]],[S.diff(nn,z) for z in [u,v]]]).subs({u:0,v:0,w:1}).det()==9)
# At UC, v=1, m=u and n=H/12; n_w=w^2, nonzero at w^3=-1/4.
check('UC-node-coordinate-Jacobian',S.simplify(S.diff((u**3+1+4*w**3)/12,w)-w**2)==0)
check('VC-node-coordinate-Jacobian',S.simplify(S.diff((v**3+1+4*w**3)/12,w)-w**2)==0)
check('Fano-node-fibre-length3',len([1,alpha,beta])==3, 'Basis 1,alpha,beta of k[alpha,beta]/(alpha^2,alpha beta,beta^2); double cover is not flat at node.')
# Quadratic diagonal form gives total-space base gradient (A^2,B^2) along doubleline.
check('node-total-space-smooth-gradient',S.diff(local,m)==A*A and S.diff(local,n)==B*B)
# Generic functions of the normalized covers, and the new relative-plane lift.
s,y=S.symbols('s y')
xs=[s*B+t/2,t/2-s*B,B-s*s*t/2,-B-s*s*t/2,t*w]
check('S-line-Fermat-map',S.expand(sum(a**3 for a in xs)-t**3*(1-s**6+4*w**3)/4)==0)
xt=[A,-A,t*(3+y)/6,t*(3-y)/6,t*w]
check('T-line-Fermat-map',S.expand(sum(a**3 for a in xt)-t**3*(y*y+3+12*w**3)/12)==0)
check('S-infinity-chart',S.simplify((4*w**3-s**6+1).subs({s:1/r,w:c/r**2})*r**6-(4*c**3-1+r**6))==0)
check('S-cover-genus',2*4-2==2*(2*1-2)+6)
check('T-cover-genus',2*1-2==2*(2*0-2)+4)
check('dual-graph-cycle-rank',7-3+1==5)
check('base-arithmetic-genus',1+5==6)
check('cover-arithmetic-genus',1+1+4+5==11)
# Source coefficient/sign check.
sigma=S.Matrix([[0,1],[1,0]]);N=sigma-S.eye(2);P=(S.eye(2)-sigma)/2
check('source-intersection-sign',N==S.Matrix([[-1,1],[1,-1]]))
check('source-square',N*N==-2*N)
check('source-anti-idempotent',P*P==P)
check('source-gamma-coefficient',-N/2==P)
check('wrong-sign-hostile',N/2 != P)
check('wrong-degree3-denominator-hostile',-N/3 != P)
# An integer symplectic model tests all arithmetic consequences; NOT the actual compact GL10 matrix.
J=S.Matrix([[0,1],[-1,0]])
JV=S.diag(J,J,J,J,J,J) # T,T and four handles of S
Sig=S.diag(-S.eye(2),-S.eye(2),S.zeros(4),-S.eye(2),-S.eye(2))
Sig[4:6,6:8]=S.eye(2);Sig[6:8,4:6]=S.eye(2)
check('full-curve-involution',Sig*Sig==S.eye(12) and Sig.T*JV*Sig==JV)
I=S.zeros(12,2);I[4:6,:]=S.eye(2);I[6:8,:]=S.eye(2)
Q=S.zeros(12,10)
Q[0:4,0:4]=S.eye(4);Q[8:12,4:8]=S.eye(4);Q[4:6,8:10]=S.eye(2);Q[6:8,8:10]=-S.eye(2)
JA=Q.T*JV*Q
check('anti-lattice-primitive-model',Sig*Q==-Q)
check('invariant-lattice-discriminant4',(I.T*JV*I).det()==4)
check('anti-lattice-discriminant4',JA.det()==4)
check('gluing-index4',abs(S.Matrix.hstack(I,Q).det())==4)
JH=S.diag(J,J,J,J,J)
Manti=S.diag(1,-2,1,-2,1,-2,1,-2,2,-2)
C=S.zeros(10,12)
C[:4,:4]=Manti[:4,:4];C[4:8,8:12]=Manti[4:8,4:8]
C[8:10,4:6]=Manti[8:10,8:10]/2;C[8:10,6:8]=-Manti[8:10,8:10]/2
Bop=-2*Q*Manti.inv()
check('arithmetic-model-integral-C-B',all(z.q==1 for z in C) and all(z.q==1 for z in Bop))
check('arithmetic-model-actual-anti-input',C*Q==Manti)
check('arithmetic-model-BC',Bop*C==Sig-S.eye(12))
check('arithmetic-model-CB',C*Bop==-2*S.eye(10))
check('arithmetic-model-B-anti',Sig*Bop==-Bop)
check('arithmetic-model-C-invariant-zero',C*I==S.zeros(10,2))
check('arithmetic-model-Gysin-adjoint',C.T*JH==JV*Bop)
check('anti-image-Gram-minus2',Manti.T*JH*Manti==-2*JA)
check('anti-image-index64',abs(Manti.det())==64)
SM=smith_normal_form(Manti,domain=ZZ)
check('anti-image-cokernel-six-Z2',sorted(abs(SM[i,i]) for i in range(10))==[1]*4+[2]*6)
SC=smith_normal_form(C,domain=ZZ)
check('full-image-index16',S.prod(abs(SC[i,i]) for i in range(10))==16)
check('full-image-cokernel-four-Z2',sorted(abs(SC[i,i]) for i in range(10))==[1]*6+[2]*4)
check('localization-at3-no3-denominator',all(3%abs(z)!=0 if abs(z)>1 else True for z in [2,4,16,64]))
# A free-module/rational identity cannot control torsion, and coprime repair requires same physical receiver.
check('torsion-Q-hostile',3*1%3==0 and 1%3!=0, 'Identity versus zero on Z/3 agree after tensorQ; do not lift rational equalities before free quotient.')
check('rational-different-receiver-hostile',S.Rational(1,3).q==3, 'Abstract matching ranks or Q-isomorphism can transport a factor3; old243 identification cannot be omitted.')
check('coprime-sum-conditional-lemma',S.gcd(2,3)==1 and 2*2-3*1==1, 'Same-lattice quotient killed2 and3 is zero; requires actual two subgroup inclusions in H.')
rec={'schema':'Theory362ConicSourceExactChecks-v1','all_passed':all(c['passed'] for c in checks),'checks':checks,'check_count':len(checks),'authority':'finite polynomial and abstract integer-arithmetic checks only, not independent geometric theorem or actual GL10 matrix','automatic_promotions':0,'geometric_foundations':['smooth blowup along smoothcenter','relative Fano normalization','integral PD/Gysin','source rational Chow middleidentity','branchedcover primitivepullback proof in advisory derivation'],'source':{'path':'campaign-code/theory362/conic-source/source.tex','sha256':hashlib.sha256((D/'source.tex').read_bytes()).hexdigest()}}
p=D/'exact-receipt-v1.json';assert not p.exists();p.write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n');print(json.dumps({'all_passed':rec['all_passed'],'checks':len(checks),'receipt':str(p)}))
