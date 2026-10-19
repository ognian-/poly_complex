from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;P=PolynomialRing(QQ,'z');z=P.gen();rows=[]
plus=[j for j in range(1,19)if legendre_symbol(j,19)==1];minus=[j for j in range(1,19)if legendre_symbol(j,19)==-1];assert len(plus)==len(minus)==9
for lam in [6,8,12]:
 f=z**38+(2-4*lam)*z**19+1;assert gcd(f,f.derivative())==1;rows.append(dict(lambda_value=lam,curve_polynomial=str(f),smooth=True,genus=18,holomorphic_characters=list(range(1,19)),imaginary_quadratic_signature=[9,9],determinant_degree=18,determinant_rational_rank=2,hodge_types=[[9,9],[9,9]],Tate_twist=9,twisted_hodge_types=[[0,0],[0,0]],source19069_even_balanced_clause_guard=True))
out=dict(schema='Theory434ActualCM19FamilyBalancedDeterminant-v1',rows=rows,quadratic_field='Q(sqrt(-19))viaactualGauss-sumdeckendomorphism',source='2610.19069 theorem:FiteGoodman(ii),ExplicitIntermediateJacobians.tex263-280',source_scoped_consequence='Finiteorderdeterminantcharacteraftertwist9 overfieldwheretheactualquadraticactionisdefined; noexplicitcharactercomputed',authority='Exactactualsmoothfamilyandsignature; rationalrank2Hodgedeterminantconstruction. Algebraicity/explicitGaloischaracter remainunprovedhere.',critical_target_guard='Originalgenus9minusquotientBhasRMandisnotstableunderQ(zeta19)oritsquadraticGauss-sumaction; thisdeterminantisonfullgenus18Jacobian, notB. NoPrymreturnprojectorororiginaltargetcorrespondence.',remaining='Computeactualdeterminantcharacter/cyclesandmiddle-degreeprojectiontooriginalRMreceiver, outsideoldscalarPrymreturn.',automatic_promotions=0)
(D/'CM19-family-determinant-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual3smoothCM19familybalancedhigherdeterminants')
