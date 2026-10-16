from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;P=PolynomialRing(GF(3),names=('t','e'));t,e=P.gens();A=P.quotient(e**10,names=('t','e'));t,e=A.gens();roots=[]
for h in [t,1+t,t*t+t+1,t**4+2*t]:
 for v in [1,2]:
  g=h**(3**v);u=1+e**(9//(3**v))*h
  assert u**(3**v)==1+e**9*g
  roots.append(dict(h=str(h),power=v,root=str(u),unit=str(1+e**9*g),exact=True,log_identity=f'theta_n(h^(3^{v}))=3^{v} dlog[root]_n',zero_for_witt_lengths=list(range(1,v+1))))
assert e**9!=0 and (e**3)**3==e**9
Q=PolynomialRing(GF(3),names=('t','d'));tt,dd=Q.gens();B=Q.quotient(dd**27,names=('t','d'));tt,dd=B.gens()
def gamma(x,n):return B(1)if n==0 else x if n==1 else x*x/2 if n==2 else B(0)
x=dd**9*(1+tt);y=dd**9*(tt*tt+tt+1);checks=0
for n in range(1,9):
 assert gamma(x+y,n)==sum(gamma(x,i)*gamma(y,n-i)for i in range(n+1));checks+=1
 for m in range(1,9):
  assert gamma(x,n)*gamma(x,m)==binomial(n+m,n)*gamma(x,n+m);checks+=1
  coeff=factorial(n*m)//(factorial(n)*factorial(m)**n);assert gamma(gamma(x,m),n)==coeff*gamma(x,n*m);checks+=1
out=dict(schema='Theory424WittRootDepthPD-v1',status='PASS-EXACT-ROOT-DEPTH-AND-PD-GATE',actual_A='F3[t,e]/e10',actual_B='F3[t,d]/d27, e mapsd³',roots=roots,length_two_zero_subspace='Everyg inF3[t^9] has theta_2(g)=0, since1+e9h9=(1+eh)^9 andW2Omega is9-torsion. Moregenerallytheta_n(h^(3^v))=3^v dlog[1+e^(9/3^v)h],v=1,2.',PD_obstruction='Theideal(e³) inactualAhasnop dividedpowers: x=e³ hasx³=e9!=0 but3!gamma3(x)=0incharacteristic3. Anycharacteristic3PDtargetmapwithimage(e³)inthePDidealkillse9 andthereforekillsalltheta_n(g).',target_PD='Theimageideal(d9) inactualBhasI³=0, hencegamma1=x,gamma2=x²/2,gamma_n=0forn>=3 givesadividedpowerstructure; allaxiomsfollowfromI³=0 and2invertible.',finite_PD_checks=checks,hostile='Azerolengthonedetectorforg=t³doesnotimplytheta2(t³)=0; rootidentityonlylocatestheclassin3multiples. NoPDstructureontheoriginal(e³)maybesilentlyassumed.',remaining='ExacthigherWittkernelontheundetectedF3[t³]coefficients, fullpositiveWittkernel/cokernel,derivedorprismaticNygaardandPDcomparison,solid/tensorlimitandoriginalsmoothAS3maps remain.',source_mechanisms=['HesselholtWittTeichmullermultiplicativityandlogarithmicdifferentials','Stacks07GKDefinition23.2.1andLemma23.2.2'],automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'witt-pd-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Wittroots',len(roots),'PDchecks',checks)
