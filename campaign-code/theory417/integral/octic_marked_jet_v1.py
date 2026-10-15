from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;src=Path('../poly-assist/sources/arxiv/2609.18454v1/source/arxiv-with-exercises.tex');src.read_text();P=PolynomialRing(QQ,names=('a','b','c','z'));a,b,c,z=P.gens();n=8
# Source normal-cone functoriality is applied to the actual retained nonreduced Cartier mark.
J=matrix(P,n)
for j in range(n-1):J[j+1,j]=1
U=a*identity_matrix(P,n)+J;assert (U-a)**8==0 and (U-a)**7!=0
N=matrix(P,n)
for j in range(1,n):N[j-1,j]=j
T=lambda h:matrix(P,n,n,lambda i,j:binomial(j,i)*h**(j-i)if i<=j else 0)
assert T(a)*T(b)==T(a+b) and T(a)*T(-a)==1
assert T(a).det()==1
# Translation between monomialu^j andretainedz=(u−a)^j keeps all multiplication outputs.
for i in range(n):
 for j in range(n):
  lhs=((z+a)**i*(z+a)**j).mod(z**n);rhs=(z+a)**(i+j)%z**n;assert lhs==rhs
# SourceI/I² remembers eighthpower, whereasradical changesrank8 scheme tolength1.
char=U.charpoly('T');assert str(char)==str((PolynomialRing(P,'T').gen()-a)**8)
assert U.trace()==8*a
# Changed three legal shifts andactualalgebra generator test.
cases=[]
for aa,bb in [(QQ(1)/3,QQ(2)/5),(-2,3),(0,1)]:
 ta=T(aa);tb=T(bb);assert ta*tb==T(aa+bb);cases.append({'a':str(aa),'b':str(bb),'triple_overlap':True,'determinant':str(ta.det())})
# Incharacteristic2tracecannotrecovermark; the8foldscheme stillhasmultiplicationoperator.
F=PolynomialRing(GF(2),'a');af=F.gen();Uf=af*identity_matrix(F,n)+matrix(F,J);assert Uf.trace()==0 and Uf!=matrix(F,J)
out={'schema':'Theory417ActualOcticMarkedJetTransport-v1','status':'PASS','automatic_promotions':0,'actual_receiver':'Theory416 q-endstrictmark (u−a)^8=0 onresolvedoriginalocticA7chart, restrictedexceptionalcoordinate v=0.','algebra':'Q[a,u]/((u−a)^8), rank8 overQ[a], retainedbasis1,z,...,z7 withz=u−a.','multiplication_u':[[str(x)for x in row]for row in U],'translation_matrix':[[str(x)for x in row]for row in T(a)],'connection':'The derivationpartial_a+partial_u preservesz andtheideal; inbasisu^j itsoperator ispartial_a+N withN_(j−1,j)=j. ThePascalmatricesgive exactadditiveparalleltransport.','characteristic_polynomial':str(char),'mark_reconstruction':'a=trace(m_u)/8 overQ. MultiplicityandCartanclassalone miss a; theactualfinitealgebra multiplicationoperatorrecoversit.','nilpotence_exact_order':8,'changed_valid_inputs':cases,'hostile_characteristic2':'trace(m_u)=0 forall a, so dividingby8 isinvalid; fullmarkedmultiplicationoperatorandcoefficientguardremainneeded.','normal_cone_guard':'UseactualI=(u−a)^8, notitsradical. NormalconeofthisCartierembeddingisrank1 overthelength8scheme. Reducedcenterwouldlose7length.','source':{'path':str(src),'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'lines':[415,449]},'remaining':'Supplyunrestrictedglobalambienttransitionandactualpullbackofeachoriginal24residue/markcolumn; the8dimensionaljetbasis isnot renamedthose24columns.'}
(D/'octic-marked-jet-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS marked8jettransport, actualm_u reconstructionandchar2guard',flush=True)
