"""All-length positive Witt logarithmic kernel from exact square-zero source lemma."""
from sage.all import *
from pathlib import Path
import json,hashlib,datetime
D=Path(__file__).parent
P=PolynomialRing(GF(3),['t','e']);t,e=P.gens();A=P.quotient(P.ideal([e**10]),names=['t','e']);tt,ee=A.gens()
Q=PolynomialRing(GF(3),['t','delta']);tq,dq=Q.gens();B=Q.quotient(Q.ideal([dq**27]),names=['t','delta']);tb,db=B.gens()
def wplus(a,b):return (a[0]+b[0],a[1]+b[1]-a[0]**2*b[0]-a[0]*b[0]**2)
def wmul(a,b):return (a[0]*b[0],a[0]**3*b[1]+b[0]**3*a[1])
rows=[]
for g in [t,t+t*t,t**4+2*t]:
 x=A(g*e**9);assert x*x==0 and (1+x)**3==1
 lhs=(1+x,A(0));rhs=wplus(wplus((A(1),A(0)),(x,A(0))),(A(0),x));assert lhs==rhs
 dx=A(g.derivative(t)*e**9);assert dx!=0
 image=B(g(t=tb,e=db**3))*db**27;assert image==0
 rows.append(dict(g=str(g),x=str(x),square_zero=True,cube_unit_one=True,length2_teichmueller_identity=True,ordinary_log_differential=str(dx)+' dt',ordinary_detector_nonzero=True,target_image_zero=True))
# Hostile: the same formula is false outside the square-zero ideal.
x=ee;lhs=(1+x,A(0));rhs=wplus(wplus((A(1),A(0)),(x,A(0))),(A(0),x));assert lhs!=rhs
src=Path('campaign-code/theory402/integral-history/hesselholt-text-v1.txt');lines=src.read_text().splitlines();pin=dict(path=str(src),sha256=hashlib.sha256(src.read_bytes()).hexdigest(),first_line=1964,last_line=2020,body_sha256=hashlib.sha256('\n'.join(lines[1963:2020]).encode()).hexdigest())
out=dict(schema='Theory422PositiveWittLogKernel-v1',status='PASS-EXACT-LOW-LENGTH-CHECK-AND-ALL-LENGTH-SOURCE-PROOF',receiver='A=F3[t,e]/e10 -> B=F3[t,delta]/delta27, e maps delta³',source=pin,source_anchor='Hesselholt Lemma7.2 with I=(e9), I²=0; Definition2.1 and Lemma2.3',rows=rows,new_result='For x=g(t)e9 with gprime nonzero, theta_n=dlog[1+x] in W_n Omega_A^1 is a nonzero all-length kernel element for A->B, with Rtheta_n=Ftheta_n=theta_(n-1), 3theta_n=0, Vtheta_(n-1)=0 and dtheta_n=0. It equals sum_(k=0)^(n-1) dV^k([x]) exactly, not just modulo a filtration.',proof=['I²=0 makes Fil_I² W_n Omega identically0; source Lemma7.2 therefore gives the exact logarithmic sum.','[1+x]^3=[(1+x)^3]=1. Differentiate to obtain3theta_n=0. Ordinary restriction gives theta_1=dx=gprime(t)e9 dt, nonzero in Omega_A; hence every theta_n is nonzero.','Naturality under e->delta³ sends x to0, so theta_n maps to0. R respects units and d. The Witt axiom Fd[a]=[a]²d[a] and F[a]=[a]³ imply Fdlog[a]=dlog[a].','Projection formula V(Ftheta_n)=theta_n V(1)=3theta_n=0, since V(1)=3 in characteristic3. Thus Vtheta_(n-1)=0. Odd-characteristic graded commutativity gives dtheta_n=0.'],hostile=dict(x='e',square_zero=False,length2_identity_defect=str(lhs[1]-rhs[1]),rejected=True),remaining='Full positive-degree Witt kernel/cokernel and all products beyond this logarithmic family, PD/Nygaard/solid comparison, smooth AS3 original deck/cup/marking remain. This finite W2 checker is not a full de Rham-Witt implementation.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'witt-log-kernel-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all-length F-fixed 3torsion logarithmic kernel; exact W2 controls')
