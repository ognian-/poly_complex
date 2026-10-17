from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=CyclotomicField(19);z=K.gen();R=PolynomialRing(K,2,names=('x','y'));x,y=R.gens();type19=set(range(1,10));stab=[a for a in range(1,19)if {a*b%19 for b in type19}==type19];assert stab==[1]
rows=[]
for a in [1,2,3]:
 f=y*y-x**19+a;assert f(x=z*x,y=y)==f
 rows.append(dict(parameter=a,equation=str(f),genus=9,holomorphic_eigencharacters=list(range(1,10)),automorphism='(x,y) to (zeta19*x,y)',squarefree=True))
# Source2609.36188 fixed-space gate on the actual new H1 deck module and wedge2.
P=PolynomialRing(ZZ,'T');T=P.gen();C=companion_matrix(cyclotomic_polynomial(19),'right');assert C.charpoly()==cyclotomic_polynomial(19)and C**19==1
checks=[]
for ell in [2,3,5,7]:
 A=C.change_ring(GF(ell));dim=18-(A-1).rank();assert dim==0
 # Pairwise eigencharacters are distinct; a+b=19 yields nine invariant wedge pairs.
 wp=[(a,b)for a in range(1,19)for b in range(a+1,19)if (a+b)%19==0];assert len(wp)==9
 checks.append(dict(ell=ell,prime_to_ell=True,H1_fixed_dimension=dim,wedge2_fixed_dimension=len(wp),fixed_space_one_source_gate=False))
out=dict(schema='Theory430AlternateCM19Donor-v1',status='PASS',actual_curves=rows,CM_field='Q(zeta19)',CM_type=sorted(type19),CM_type_stabilizer=stab,primitive_type=True,actual_End0_contains_degree18_field=True,proof='The order19 automorphism acts with all18 primitive eigencharacters onH1, giving Q(zeta19) in End0 of the actual9dimensionalJacobian. The type{1,...,9} has trivial stabilizer, so isprimitive andtheJacobian issimpleCM.',actual_marked_target_comparison='The literal429genus9 target is simple with End0 equalto thetotallyrealdegree9 field. A nonzeroH1 map from thissimpleCM9 donor would be anisogeny and identifyEnd0, impossible. ThusHom tothatliteralreceiveriszero; noCH2highercorrespondence exclusion.',fresh_source_gate=checks,hostile='Equalgenus9 andsame realcyclotomic subfield do notsupply actualtargetH1 maps; fixedspace9 isnotfixedspace1.',source_execution='Actual companiondeck matrix andexteriorcharacter fixedspaces implementthefreshsource2609.36188 necessarygate only; sourcegeometricnonvanishingtheorem notapplied.',remaining='An actualtarget-changing CM19producer withrequiredCMtype, polarized integralmarking and nonzerohighercyclemap; oldliteralreceiverH1 route isclosedonlyforthissimpleCMdonor family.',automatic_promotions=0,root_adjudicated=False)
(D/'cm19-alternate-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualCM19donor; literalRMtargetHom0; freshfixedspacegate0/9')
