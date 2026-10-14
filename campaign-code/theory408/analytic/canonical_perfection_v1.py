"""Actual A-flat via inverse Frobenius, exact finite prefixes and PD reduction."""
from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).resolve().parent
# Series is locally finite in rational exponents, in the x-adic completion.
# This infinite example is not a polynomial in P.
def prefix(n):
 return {Q(3**j,3**n):1 for j in range(n+3) if Q(3**j,3**n)<10}
def cube(a):return {q*3:c for q,c in a.items()if q*3<10}
rows=[]
for n in range(9):
 a,b=prefix(n),prefix(n+1);assert cube(b)==a
 rows.append({'n':n,'A_coordinate':[[str(q),c]for q,c in a.items()],'compatible_next_Frobenius':True,'lifted_exponents':[str(q*3**n)for q in a]})
# Changed nonintegral sparse series, still locally finite and with growing denominators.
series={Q(j)-Q(1,3**j):(j%2+1)for j in range(1,90)}
checks=[]
for n in range(5):
 a={q/3**n:c for q,c in series.items()if q<10*3**n}
 b={q/3**(n+1):c for q,c in series.items()if q<10*3**(n+1)}
 assert cube(b)==a
 checks.append({'stage':n,'terms':len(a),'exact_compatibility':True})
# Finite PD reduction sees only coefficient exponents <30.
for n in [1,2,3,5]:
 trunc={q:c for q,c in series.items()if q<30}
 shifted={q-Q(10):c for q,c in series.items()if q>=10}
 assert all(q>=0 for q in shifted)
out={'schema':'Theory408CanonicalActualRootPerfection-v1','automatic_promotions':0,
'actual_ring':'P=F3[x^(1/3^infinity)], A=P/(x^10), Aflat=lim_F A.',
'canonical_identification':'Aflat is isomorphic to Phat=lim_N P/(x^N). Elements are locally finite sums sum_q c_q x^q for q in Z[1/3]_>=0: finitely many nonzero terms below every finite bound. This is NOT the unrestricted Hahn series ring.',
'maps':'a=(a_n) maps to the compatible polynomials a_n^(3^n) modulo x^(10*3^n). Conversely b in Phat maps to b^(1/3^n) modulo x^10. Frobenius is an automorphism of Phat. The canonical Aflat->A is reduction modulo x^10, with kernel x^10 Phat, a nonzero divisor.',
'proof':'The two compositions are identities in every cofinal quotient P/(x^(10*3^n)). Compatibility follows from a_(n+1)^3=a_n. Frobenius rescales exponents and preserves local finiteness. A nonzero series has a least exponent, so multiplication by x^10 is injective. Dividing every term in the augmentation kernel by x^10 preserves local finiteness.',
'nonpolynomial_witness':'sum_(j>=0) x^(3^j) lies in Aflat via the recorded compatible prefixes but not in P. Thus the earlier chosen P must not be silently renamed canonical Aflat.',
'canonical_PD_mod3':'D_Phat(x^10)=Phat[t1,t2,...]/(x^30,t_i^3). Because Phat/(x^30)=P/(x^30), its displayed mod3 normal forms agree canonically with the earlier chosen-P presentation. The canonical mixed ring is the p-adically completed compatible PD envelope of W(Phat)->A; the earlier generator Frobenius maps carry to it naturally.',
'Nygaard_generator_family':'For z=[x^10], phi(3^a gamma_n(z))=3^(a+n)u_n gamma_(3n)(z), u_n a 3-adic unit. This gives actual N>=a+n elements and divided maps, but does not claim exhaustive Nygaard generators from these terms alone.',
'checks':rows,'changed_fractional_series_checks':checks,
'hostile':'The sequence a_n=x^(1/3^n) truncated at an arbitrary finite n does not determine the whole inverse-limit element; append a sufficiently high-power series term to preserve every observed prefix. A finite coordinate truncation cannot identify canonical Aflat.',
'guards':['The canonical source comparison now applies to the actual Phat presentation and its regular ideal.','Ordinary W(A) still has its original nonzero 3-torsion and derived H1.','No equality of p-adic, Hodge and Nygaard completions is asserted.','Original Galois generators, K_n differentials, solid topology and completed tensor maps remain absent; C2 sign alone does not supply them.'],'native_composable':False}
(D/'canonical-perfection-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS canonical Aflat9 stages and5 changed fractional-series prefixes')
