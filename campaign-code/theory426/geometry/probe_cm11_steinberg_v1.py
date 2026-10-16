from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;k=GF(3**10,'a');a=k.gen();q=3**5;P=PolynomialRing(k,names=('x','z'));x,z=P.gens();K=P.fraction_field();rows=[]
for aa in [a,a+1,a*a]:
 assert aa**q!=aa
 v=x-aa*z;w=x-aa**q*z;f=K(v)/w;g=K((aa-aa**q)*z)/w
 assert f+g==1 and f*K(x-aa**q*z)/(x-aa*z)==1
 # Exact tame symbols on the three distinct generic lines. Pullback retains the Steinberg identity.
 r_v=g.numerator().subs(x=aa*z)/g.denominator().subs(x=aa*z)
 r_w=(-g/f).numerator().subs(x=aa**q*z)/(-g/f).denominator().subs(x=aa**q*z)
 r_z=f.numerator().subs(z=0)/f.denominator().subs(z=0)
 assert r_v==r_w==r_z==1
 rows.append(dict(alpha=str(aa),f=str(f),one_minus_f=str(g),tame_symbols=[str(r_v),str(r_w),str(r_z)],constant_second_entry_hostile=str(aa),constant_second_entry_nontrivial_tame=aa!=1))
out=dict(schema='Theory426CM11SteinbergRepairAttempt-v1',status='BOUNDED-REPAIR-CANCELS-TO-ZERO',receiver='Actual CM11 product afterF_(3^10) extension, x=x(P),z=x(Q), norm-one f=(x−alpha*z)/(x−alpha^243*z)',rows=rows,proof='Replacing the second entry by1−f cancels every tame residue but gives the zero MilnorK2 class by the Steinberg relation. This equality survives the actual separable function-field pullback to C11xC11 and every field extension. The constant-second-entry hostile has nonidentity tame symbol alpha at the generic numerator divisor before pullback; no assertion about all mod2n Kummer classes after arbitrary constants extensions is made.',conclusion='A successful unramified CM11 regulator must use a non-Steinberg combination of divisors/functions. Automatic residue cancellation through the single pair(f,1−f) produces no detector or preimage ofD.',remaining='Construct an actual higher-cycle boundary4T or a nonzero unramified regulator with all valuations and original marked comparison;55 cochain homotopies remain separate.',automatic_promotions=0,root_adjudicated=False)
(D/'cm11-steinberg-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS3 actual extension candidates; residue repair is Steinberg-zero')
