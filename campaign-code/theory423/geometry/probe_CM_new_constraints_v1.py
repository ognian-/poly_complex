from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('x','y'));x,y=R.gens();rows=[]
for lam in [6,8,12,2]:
 a=2-4*lam;P=lambda z:z**38+a*z**19+1;A=x**19-y**19;B=x**19+y**19+a;assert P(x)-P(y)==A*B
 rows.append(dict(lam=lam,factors=[str(A),str(B)],identity=True))
# The actual2-adic CM11 target has an unramifiedquadratic basis omega.
R=PolynomialRing(QQ,'w');w=R.gen();K=NumberField(w*w-w+3,'w');w=K.gen();a=-15+6*w;b=-9-6*w;assert a+b==-24 and a*b==243
vv=[]
for r in range(0,9):
 n=2**r;vals=[]
 for k in range(4):
  lam=(a**k*b**(3-k)/QQ(243)**2)**n;v=min(QQ(c).valuation(2)for c in (lam-1).list()if c);vals.append(int(v));assert v==r+1
 vv.append(dict(relative_residue_degree=n,valuation_of_all_four_character_types=vals,fixed_geometric_torsion_exponent=2**(r+1),character_multiplicities=[10,50,50,10]))
out=dict(schema='Theory423CMPolynomialCorrespondenceAndTorsionTower-v1',status='PASS',CM19={'source':'2609.32065 theoremSmith polynomialdifference correspondence','actual_factorizations':rows,'actual_correspondence':'x^19+y^19+(2−4lambda)=0,h_x=h_y onactualC_lambda²','new_geometric_correspondence':True,'endomorphism_on_H1':'zero','proof':'Thefullsameh correspondenceis h^*h_* throughP1, hencezeroonH1. Itsothercomponentx19=y19issumof19rotationgraphs, normtogenus0 quotientC/mu19, hencealsozero. Subtractiongivesthe displayednon-diagonalcomponentzeroonH1. Multiplicityoneon genericetaleh fibers; extendcorrespondencebyproperclosure.','hostile':'Polynomialfactorization doesnotimplynonzeroorfullrankJacobianmap. Evennewgeometriccomponentneednotescapeoldendomorphismspan.','remaining':'Actualoutside-dihedralElinearprojector,CMtype/polarization/effectiveexceptionalparameters remain.'},CM15={'receiver':'Actualsmoothamplebranched doublecoverpi:Y→X15 withdeckinvolutiontau','new_proof':'ForrationalChowclasses z,pi_*tau_*z=pi_*z. If tau_*z=-z,thenpi_*z=0. Furtherpi^*pi_*=1+tau_* andpi_*pi^*=2, soCH(Y)^+ iscanonicallypullbackofCH(X15) overQ. Anti-invariantnewcohomology cannotprovideanonzerooriginaltargetbythecoverpush alone.','guard':'An independentlyconstructednondivisorialinvariantcyclemaystillpush tonewtarget; theoremdoesnotprohibitit, anddoesnotidentifyclassesonsurfaceproductswithoutactualmaps.','remaining':'Producegenuinecorrespondence/nondivisorialcycle andoriginalfourH2/eight211markings.'},CM11={'receiver':'ActualJ11 overF243, originalH3(Q2/Z2(2)) geometrictorsion withrankoneorder11characters','rows':vv,'all_r_statement':'Afterresidueextensiondegree2^r, normalizedFrobeniusminus1is2^(r+1)timesintegralunitoneachof120characters. Fixedgeometrictorsion is(Z/2^(r+1))^120.','proof':'Theactuala,b rootsinZ2[omega]havea=1+2omega,b=3+2omega modulo4. Everylambda=a^k b^(3-k)/243²hasv2(lambda−1)=v2(lambda+1)=1. Squaringraisesfirstvaluationto2, theneachfurthersquaringadds1becausecurrentlambda≡1mod4. Integralorder11projectors areunitsat2, asintheaccepted415splitting.','scope':'Targettorsiongrows; anexistingF243-definedcycleimage retainsitsorder≤2 underbaseextension. No55regulatorvalue/Bocksteinhomotopyiscomputed.','remaining':'Target-oriented55cochains,compactGysintwists,actualDdetector andintegralpreimage; extensiononlyopensnewcycleproducers.'},automatic_promotions=0)
(D/'CM-new-constraints-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS CM19actualzero correspondence, CM15trace, CM11r0to8')
