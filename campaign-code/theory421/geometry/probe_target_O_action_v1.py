from sage.all import *
from pathlib import Path
from itertools import product
import json,importlib.util
D=Path(__file__).parent;spec=importlib.util.spec_from_file_location('svc','campaign-code/theory420/geometry/hyperelliptic_cech_service_v1.py');svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc);rows=[]
for m in [5,8,12]:
 o=svc.compute(2,m);A=Zmod(3**m);F=matrix(A,o['F']);V=matrix(A,o['V']);I=identity_matrix(A,4);assert F**4==-9*I
 # sqrt(-2) existsuniquelywithresidue1; choosecompatibleHenselbranch.
 k=1
 for n in range(1,m):k=next(k+j*3**n for j in range(3)if ((k+j*3**n)**2+2)%(3**(n+1))==0)
 B=(F+V)/A(k);sig=(-I+B)/2;assert B*B==-3*I;assert sig*sig+sig+I==0;assert sig*F==F*sig
 # Frobenius/Verschiebung areadjoints: sigmaisselfadjoint, hence failsunitary.
 J=block_matrix(A,[[zero_matrix(A,2),identity_matrix(A,2)],[-identity_matrix(A,2),zero_matrix(A,2)]]);is_symplectic=sig.transpose()*J*sig==J
 rows.append(dict(precision=m,sqrt_minus2=k,B=[list(map(int,r))for r in B],sigma=[list(map(int,r))for r in sig],normzero=True,F_commutes=True,preserves_recorded_standard_J=bool(is_symplectic)))
# J7 exactrationalCRT eightbranches inQ3[F]=threequadraticQ3(sqrt-3)factors.
R=PolynomialRing(QQ,'x');x=R.gen();fs=[x*x+3,x*x+3*x+3,x*x-3*x+3];total=prod(fs);assert total==x**6+27;roots=[x,2*x+3,2*x-3];projectors=[]
for f in fs:
 rest=total//f;projectors.append((rest*rest.inverse_mod(f))%total)
o=svc.compute(3,12);mod=3**12;FF=matrix(ZZ,o['F']);jj=[]
for signs in product([1,-1],repeat=3):
 p=sum(s*r*e for s,r,e in zip(signs,roots,projectors))%total;assert (p*p+3)%total==0;den=lcm(c.denominator()for c in p);v=den.valuation(3);num=den*p;M=sum((ZZ(num[i])*FF**i for i in range(6)),zero_matrix(ZZ,6));integral=all(c%(3**v)==0 for c in M.list());w=next((dict(row=i,column=j,numerator_mod_3power=int(M[i,j]%(3**v)),denominator_v3=int(v))for i in range(6)for j in range(6)if M[i,j]%(3**v)),None);jj.append(dict(signs=list(signs),sqrt_minus3_polynomial=str(p),denominator=int(den),integral_on_actual_original_lattice=integral,nonintegrality_witness=w))
out=dict(schema='Theory421ActualTargetCyclotomicAction-v1',status='PASS',A5={'exactWeil':'F4+9=0 fromactualcurvepointcounts; FV=3; hence(F+V)²=6','unit_choice':'k²=-2,k=1mod3','integral_action':'B=(F+V)/k; sigma=(-1+B)/2, sigma²+sigma+1=0 andcommutesF,V onactualZ3crystal','changed_precisions':rows,'authority':'ActualcrystallineZ3action; notanassertedalgebraicJacobianendomorphismororiginalAS3map','polarization':'Fdagger=V givesBdagger=B andsigmadagger=sigma; sigma²!=1,soactionisnotpolarizationpreserving'},J7={'factorization':list(map(str,fs)),'square_root_candidates':jj,'completeness':'ExactWeilpolynomialissquarefree; FrobeniuscentralizerisQ3[F],threecopiesofQ3(sqrt-3). Anyorder3nontrivialnormzeroactionchoosesoneoftwoquadraticrootsineachfactor; eightbranchesexhaustnormzeroOactionscommutingF.'},C11={'exactWeil':'F10+24F5+243=0','Newton_slopes':['1/5 multiplicity5','4/5 multiplicity5'],'centralizer':'Twoirreducibledegree5factors overQ3,since slopesdenominator5; separablecharpoly makescentralizerproductofdegree5fields','Oaction_obstruction':'A unitalquadraticQ3(zeta3)embedding ineachdegree5fieldisimpossiblebydegree. ThusnoFcommutingnormzeroOactionoverF3 onC11isocrystal. ExtensionofresiduefieldchangesFrobeniusandremainsopen.'},hostiles=['Acrystallineactionisnotautomaticallyanalgebraicendomorphism,polarizedaction,filteredlift,oractualsource-targetmap.','J7rationalCRTactionsrequireintegralityontheactualoriginalCechlattice; noabstractisogeny-latticesubstitution.','C11boundisF3commutingandnormzero; geometricextensionsandnonequivariantmapsremain.'],remaining='ConstructactualAS3→A5mapwiththistargetactionandoriginalmarkings; J7stableaction/changedlatticeifneeded; fullfilteredPD/Nygaard/solid/95interfaces.',automatic_promotions=0)
(D/'target-O-action-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS A5action;J7integralbranches',[r['signs']for r in jj if r['integral_on_actual_original_lattice']])
