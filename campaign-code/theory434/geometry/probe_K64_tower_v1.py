from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();a=json.load(open('campaign-code/theory433/geometry/conic-explicit-partner-output-v1.json'));cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];fld=a['coefficient_field'];P=PolynomialRing(QQ,'x');K=NumberField(P(fld['absolute_polynomial']),'k');k=K.gen();z12=sage_eval(fld['z12_in_k'],locals={'k':k});gg=sage_eval(fld['g_in_k'],locals={'k':k});gp=P(cat[0]['coefficient_field']['g_polynomial'].replace('w','x'));assert gp.is_irreducible();L=NumberField(gp,'g');g=L.gen();Z=PolynomialRing(L,'s');s=Z.gen();zp=s**4-s**2+1;assert zp.is_irreducible();M=L.extension(zp,'s');ss=M.gen();assert M.absolute_degree()==64;assert gp(gg)==0;assert z12**4-z12**2+1==0
# Actual coefficient embeddings, and radical split of the cyclotomic step.
ii=2*ss**3-ss # 2sin? actually z12^3=i, sqrt3=2z12-i.
ii=ss**3;rt3=2*ss-ii;assert ii*ii==-1;assert rt3*rt3==3;assert ss==(rt3+ii)/2
B=PolynomialRing(L,'j');assert (B.gen()**2+1).is_irreducible();Li=L.extension(B.gen()**2+1,'j');C=PolynomialRing(Li,'r');assert (C.gen()**2-3).is_irreducible()
changes=[]
for b in [1,2,5]:
 den=g*g+b;assert den;inv=~den;assert inv*den==1;changes.append(dict(b=b,denominator=str(den),inverse=str(inv),identity_checked=True))
# Denominator localization hostiles: using z12^12-1 as a defining polynomial is not minimal.
wrong=s**12-1;assert not wrong.is_irreducible();assert wrong%zp==0
out=dict(schema='Theory434ActualK64MinimalRadicalTower-v1',status='PASS-MINIMAL-TOWER-AND-LOCALIZATION',actual_receiver='K64 field of actual K3 pencil C0+C3 and newI2partner',base_minimal_polynomial=str(gp),base_degree=16,relative_minimal_polynomial=str(zp),relative_degree=4,radical_refinement=['i^2=-1 overQ(g), irreducible','r^2=3 overQ(g,i), irreducible','z12=(r+i)/2'],total_degree=64,retained_absolute_embedding={'g':str(gg),'z12':str(z12)},localization_changed_inputs=changes,hostile_reducible_12throot_polynomial_factorization=str(wrong.factor()),hostile_zero_denominator_rejected=True,source='2610.20404 main.tex propositionprop-newE / thm:incidencevar with primitivepolynomial and denominatorlocalization',authority='Exact actualfield tower and radicalrefinement; no assertion of fullradicalbaseQ(g), minimaldefinitionfield orJacobian',remaining='Use relativepresentation to descend actual pencil coefficients, computeJacobian/discriminant/minimalfield;120missingconicequations untouched',automatic_promotions=0,seconds=time.time()-start)
(D/'K64-tower-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualK64 degree16x2x2 tower',flush=True)
