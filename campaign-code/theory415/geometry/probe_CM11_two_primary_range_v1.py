from sage.all import *
import json,pathlib
R=PolynomialRing(Integers(4),'w');w=R.gen();A=R.quotient(w*w-w+3,'u');u=A.gen();a=6*u-15;b=-9-6*u
assert a+b==0 and a*b==3 and a*a==1 and b*b==1
rows=[]
for k in range(4):
 v=a**k*b**(3-k)
 assert v in [a,b]
 # v-1 is twice a unit; reductions omega and omega+1 are nonzero in F4.
 rows.append({'a_exponent':k,'b_exponent':3-k,'multiplicity':int(binomial(5,k)*binomial(5,3-k)),'normalized_eigenvalue_mod4':str(v),'v2_eigenvalue_minus1':1})
assert sum(x['multiplicity']for x in rows)==120
out={'schema':'Theory415CM11TwoPrimaryDetectorRange-v1','status':'PASS','receiver':'Original J11 over F243, geometric H3_et(J11,Q2/Z2(2)) with specified CM action','quadratic_integer':'omega=(1+sqrt(-11))/2, omega²-omega+3=0; unramified at2','F243_H1_eigenvalues':['a=-12+3sqrt(-11)=6omega-15','b=-12-3sqrt(-11)=-9-6omega'],'a_multiplicity':5,'b_multiplicity':5,'Tate_twist_mod4':'243^-2=1 mod4','exterior3_types':rows,'exact_geometric_F243_fixed_2primary_group':'(Z/2)^120','reason':'After an unramified splitting of the actual order11 CM action, every normalized wedge3 eigenvalue minus1 has exact2-adic valuation1. Hence F243-1 is twice an integral automorphism, and its Q2/Z2 kernel is precisely the full2-torsion.','detector_guard':'An F243-defined cycle has geometric Bloch image killed2; an order4 Bockstein prechain or lift is not automatically an order4 geometric invariant. This does not evaluate the actual55-component cycle or any named detector coordinate.','nonclaims':['No arithmetic Hochschild-Serre H1 term is identified with the geometric invariant target.','No claim that all invariant classes are algebraic or arise from the55 prechain.','No contradiction is inferred for a historically named4-torsion lift whose geometric image is only2-torsion.'],'automatic_promotions':0}
pathlib.Path('campaign-code/theory415/geometry/CM11-two-primary-range-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual geometric2primary invariant exponent2, rank120')
