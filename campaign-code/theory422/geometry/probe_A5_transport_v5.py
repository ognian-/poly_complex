from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent;A=Zmod(9);Sdata=json.load(open('campaign-code/theory420/integral-history/as3-integral-cyclotomic-v1.json'));Ps=matrix(A,Sdata['O_basis_mod9']);Ts=matrix(A,json.load(open('campaign-code/theory419/integral-history/as3-deck-v1.json'))['rows'][-1]['deck_mod9']);ta=json.load(open('campaign-code/theory421/geometry/target-O-action-output-v1.json'))['A5']['changed_precisions'][0];Tt=matrix(A,ta['sigma']);B=matrix(A,[[0,-1],[1,-1]]);Cs=block_diagonal_matrix([B]*3);Ct=block_diagonal_matrix([B]*2);assert Ts*Ps==Ps*Cs
bas=[]
for ids in combinations(range(4),2):
 cols=[]
 for j in ids:
  e=vector(A,[int(i==j)for i in range(4)]);cols += [e,Tt*e]
 P=matrix(A,cols).transpose()
 if P.det()%3:bas.append((ids,P))
assert bas;ids,Pt=bas[0];assert Tt*Pt==Pt*Ct
maps=[]
for M in [matrix(A,[[1,0,0],[0,1,0]]),matrix(A,[[1,1,0],[0,1,1]])]:
 MM=block_matrix(A,2,3,[M[i,j]*identity_matrix(A,2)for i in range(2)for j in range(3)]);X=Pt*MM*Ps.inverse();assert Tt*X==X*Ts;assert X.change_ring(GF(3)).rank()==4;maps.append(dict(O_coefficients=[list(map(int,r))for r in M],original_matrix_mod9=[list(map(int,r))for r in X],mod3_rank=4))
R=PolynomialRing(QQ,'x');x=R.gen();P=x**6+6*x**5+18*x**4+36*x**3+54*x*x+54*x+27;Q=x**4+9;Pr=prod(f for f,m in P.factor());assert (x**24-3**12)%Pr==0 and (x**24-3**12)%Q==0
assert (x**8-3**4)%P!=0
# Build an actual integralnormalbasis residue element with deterministic enumeration.
k=GF(3**24,'a');a=k.gen();c=None
for n in range(1,400):
 nv=ZZ((n*123456789101+n*n*2718281)%(3**24));v=sum((k(d)*a**i for i,d in enumerate(nv.digits(3))),k(0));M=matrix(GF(3),[list((v**(3**j))._vector_())for j in range(24)])
 if M.rank()==24:c=v;break
assert c is not None
# Polarization contradiction in Q3(zeta3): selfadjoint+unitary wouldforce sigma²1,
# whilePhi3 andsigma²1 havegcd1 overQ. Retain3-adic invertibility qualification.
g,aa,bb=(x*x+x+1).xgcd(x*x-1);assert g==1
out=dict(schema='Theory422ActualA5IntegralTransport-v5',status='PASS',receiver='ActualoriginalAS3 andA5 crystalline lattices overZ3, baseextendedtoW(F_(3^24)); originalAS3geometricdeck andsuppliedA5selfadjointcyclotomicaction',source_O_generators_original_indices=Sdata['selected_original_form_indices'],target_O_generators_original_indices=list(ids),target_O_basis_mod9=[list(map(int,r))for r in Pt],changed_O_maps=maps,exact_basis_reason='Sourcebasis isadmitted. Targetvectors e_i,sigma e_i haveunit determinantmod3,soNakayama givesactualZ3basis andfreeO rank2. OriginalO-blockcoefficients define actualintegral X ofrank4.',return_polynomials={'source':str(P),'target':str(Q),'common_return':'F_s^24=F_t^24=3^12 I; V_s^24=V_t^24=3^12 I','source_squarefree_polynomial':str(Pr),'source_semisimplicity_dependency':'Frobenius ofactualfinitefieldabelianvariety issemisimple: Rosati positive andFdaggerV=qF^-1 makeitnormal. Therefore minimalpolynomialdivides squarefreeP. Characteristicpolynomialaloneisinsufficient.','source_quotient':str((x**24-3**12)//Pr),'target_quotient':str((x**24-3**12)//Q),'degree8_source_scalar_rejected':True},normal_basis={'field_modulus':str(k.modulus()),'search_index':n,'element_integer':int(nv),'element':str(c),'F3_conjugate_rank':24,'lift':'Teichmuller liftc toW(F_(3^24)); conjugatesbasis byNakayama'},actual_integral_map={'formula':'Y=sum_i=0^23 3^(23-i) F_t^i X V_s^i sigma_W^i(c)','orientation':'Y:M_source tensorW→M_target tensorW; sigma_W iscoefficientFrobenius, distinctfromcyclotomicdeck','integrality':'EachF,V,X isintegralonactual lattices; nonnegativepowers3.','F_equivariance':'F_t sigma_W(Y)=YF_s. Terms i0..22 matchtermj=i+1 usingV_sF_s3; endpointFt24 X Vs23=3^12 X Vs23=3^23 X Fs.','V_equivariance':'F-compatible map between3-torsionfreecrystals alsointertwines semilinearV fromFV=VF3.','O_equivariance':'BothF,VcommuteactualOactionsandXisOlinear; coefficientscommutewithO.','nonzero':'Conjugatesofc independentoverQ3. Coefficienti0is3^23 X≠0, soY≠0.','rank':'Notdetermined; a rank4X doesnotbyitselfprove rank4Y.','scope':'Actualintegralcrystalline map afterspecifiedunramifieddegree24extension. NotanassertedalgebraicJacobiancorrespondence,polarizedmap,filteredlift,unit/saturatedmapororiginal95/PD/Nygaard/solidinterface.','coordinate_precision':'Exactformula usesactualgeometricF,V; originalmatrixXmod9isexhibited. NoallprecisionnumericAS3matrixentriesareclaimed.'},polarization={'result':'NoOequivariantpolarizedsimilitude embeddingorquotient withnonzeroscalar canuse thissuppliedA5action overanyextension.','proof':'TargetactionB=selfadjoint; sourceTunitary. ForOlinearY, takingadjoints givesT^-1Ydagger=YdaggerB. IfYdaggerY=cI orYYdagger=cI,c≠0, combine withBY=YT toforceT=T^-1 onsourceorB=B^-1 ontarget,contradictingPhi3 andsquare1coprime.','bound':'Suppliedselfadjointactiononly; otherpolarizedtargetactions orothercomparisonnotexcluded.','polynomial_Bezout':[str(aa),str(bb)]},hostiles=['Degree8 notthefullscalarreturn andcannotreplace24inthisformula.','LinearF24agreementaloneisnotsemilinearFcompatibility; normalbasisaveragingisessential.','Averagednonzero mapneednotbeprimitiveorsurjective.','ChangingcyclotomicbranchororiginalbasiswithouttransportinvalidatesmatrixX.'],remaining='Compute actualrank/saturation/kernelofY andalgebraic/polarized/filteredcomparison,original95physicalandPD/Nygaard/solidmaps; alternativepolarizedtargetaction remainsopen.',automatic_promotions=0)
(D/'A5-transport-output-v5.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS A5actualintegralnonzero24extensionmap;normalbasis',n,'targetgens',ids)
