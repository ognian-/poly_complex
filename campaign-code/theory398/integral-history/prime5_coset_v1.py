from sage.all import *
from itertools import product
from pathlib import Path
import json
D=Path(__file__).parent;K=GF(5**8,'a');E=EllipticCurve(K,[0,0,0,-1,0]);roots=E.division_polynomial(3).roots(K,multiplicities=False);points=[E(0)]
for x in roots:
 for y in(x**3-x).sqrt(all=True):points.append(E(x,y))
P=next(p for p in points if p!=E(0));ii=K(-1).sqrt();Q=E(-P[0],ii*P[1]);assert Q not in[j*P for j in range(3)];T=E(0,0);labels=list(product(range(3),repeat=2));unshift=[i*P+j*Q for i,j in labels];shift=[T+p for p in unshift];assert len(set(map(str,shift)))==9 and all(3*p==T for p in shift)
frob=lambda p:E(0)if p.is_zero()else E(p[0]**5,p[1]**5);fp=[shift.index(frob(p))for p in shift];oldorig=list(product(range(3),repeat=4));markpermutation=[oldorig.index(labels[fp[3*v[0]+v[1]]]+labels[fp[3*v[2]+v[3]]])for v in oldorig]
# Literalquotient anddualaugmentationlattices, withperfectpairingoverZincludingell3.
C=matrix.zero(ZZ,81,80)
for i in range(80):C[i,i]=1;C[80,i]=-1
Qrep=matrix.zero(ZZ,81,80)
for i in range(80):Qrep[i,i]=1
assert C.transpose()*Qrep==1
projection=matrix(ZZ,80,81,lambda i,j:int(i==j)-int(j==80));natural=projection*C;assert natural.det()==81
perm=matrix(ZZ,81,81,{(j,i):1 for i,j in enumerate(markpermutation)});co=C.solve_right(perm*C);ho=projection*perm*Qrep;assert co.transpose()*ho==1 # orthogonalinversevariancepairing
(D/'prime5-translated-coset-marking-v1.json').write_text(json.dumps(dict(schema='Theory398Prime5TranslatedOriginalCoset-v1',curve='y²=x³−x',field='F_(5^8)',torsion_basis=[str(P),str(Q)],CM_i=str(ii),CM_basis_relation='Q=iP with i(x,y)=(-x,i*y)',Weil_pairing=str(P.weil_pairing(Q,3)),translation=str(T),all9_translated_sections=list(map(str,shift)),actual_original_grid_labels=oldorig,Frobenius_on81=markpermutation,cohomology_residue='ker(sum:Zell(-2)^81->Zell(-2))',homology_linking='Zell^81/diagonal',perfect_dual_pairing_determinant=1,natural_identification_index=81,mixed_characteristic_model='E:y²=x³−x overZ5 hassmoothpropergoodreduction. OverW(F_(5^8)), finiteetaleE[3] uniquelyliftsallnine labelledsections,andT=(0,0)liftsrationally. Delete(T,T)+E[3]^2 fromE². The81sectionsaredisjoint,since3and2areunits. Chooseacomplexembeddingofanalgebraizationwiththedeclaredlevel3basis; theoriginalcosetofhalf-gridcentersis(T,T)+A[3],becauseitsnormalized3multipleis(T,T).',comparison_scope='Forallellnot5,smoothproperbasechangeonthecompactE²andfiniteetalebasechangeonthe81sectionsgiveacomparisonofthelocalizationsequenceswiththeactualdeclaredsectionlabels. The80linkingmarksandfourtorus3classestransportwiththeirdualpairoverZell; thisdoesnotchooseacanonicalGaloisinvariantidentificationbetweenhomologyquotientandcohomologykernel.',guards=['TheCMcompatiblelevelstructure, itsdisplayedWeilpairingandcomplexmarkingarechosenretaineddata, notcanonical; anoriginalorientationcomparisonmustpreservethepairingorrecorditsexplicitreindexing','Thedisplayednaturalaugmentation-to-quotientmaphasindex81andisnotinvertibleatell3; useitsperfectdualpairinginstead','Nocharacteristic3Tate64identificationorCM15rationalH1producer','Linkingspheresaretopological/etalehomologymarks, notalgebraiccodimensioncycles'],automatic_promotions=0),indent=2)+'\n');print('actualtranslatedcoset81;perfectdualpairing;index81guard',flush=True)
