"""Exact whole-family obstruction from original Thorin asymptotic coefficients."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
D=Path(__file__).parent
# F(t)=exp(sum (-1)^n a_n t^n), a_n=5(2n-1)!(4/3)^n.
# b_n positive coefficients of exp(sum a_n t^n): n b_n=sum k a_k b_(n-k).
N=32;a=[Q(0)]+[5*factorial(2*n-1)*Q(4,3)**n for n in range(1,N+1)];b=[Q(1)]
poch=Q(1);rows=[]
for n in range(1,N+1):
 b.append(sum(k*a[k]*b[n-k]for k in range(1,n+1))/n);poch*=Q(2*n+3,2);d=b[n]/poch
 assert b[n]>=a[n]
 lower=a[n]/poch
 ratio=Q(4,3)*(2*n+1)*(2*n)/Q(2*n+5,2)
 rows.append({'n':n,'laplace_coefficient_abs':str(b[n]),'density_formal_coefficient_abs':str(d),'factorial_lower_bound':str(lower),'next_lower_bound_ratio':str(ratio),'alternating_sign':(-1)**n})
# Finite beta-prime scaled density x^(3/2) sum w_j z_j^(5/2)(1+z_j x)^-3.
# Each Taylor coefficient is (-1)^n binom(n+2,2) sum w_j z_j^(5/2+n),
# so ratio after polynomial normalization is bounded by max z_j.
from math import comb
for zs in [[Q(1,2),Q(3),Q(60)],[Q(1,7),Q(1,3)]]:
 # tilt amplitudes absorb irrational z^(5/2); choose positive rational tilts.
 c=[Q(comb(n+2,2))*sum(z**n for z in zs)for n in range(10)]
 assert all(c[n+1]/c[n]<=max(zs)*Q(n+3,n+1)for n in range(9))
out={'schema':'Theory401WholeThorinFiniteFamilyObstruction-v1','tests':[13,14,41,49],'rows':rows,'original_laplace':'L(c)=exp(-5 c0) c^(-5/2) exp[-5 Re(exp(i sqrt(3c/4)) E1(i sqrt(3c/4)))].','asymptotic':'Re(exp(iz)E1(iz)) has all-order alternating expansion sum_(n>=1) (-1)^(n-1)(2n-1)!(4/(3c))^n. It follows directly from integral_0^infinity exp(-t) t/(t²+3c/4) dt with exact finite geometric remainder.','whole_family_result':'Every finite mixture of BetaPrime(5/2,1/2) scales with finite strictly positive scales fails equality with the original time-five law, regardless of number of nodes or fitted residues. Its normalized density factor is analytic at zero; Watson expansion gives density coefficients bounded geometrically up to a polynomial. Original normalized Laplace coefficients force magnitude at least5(2n-1)!(4/3)^n/(5/2)_n, whose consecutive lower-bound ratio diverges. Asymptotic uniqueness gives contradiction. Signed finite sums have the same analytic obstruction; positivity is not needed for this bounded finite family.','qualification':'No existence or convergent Taylor series for the original density is assumed. Assuming a finite analytic density representation is enough to force Watson coefficients and contradict their growth. Infinite scale mixtures, varying exponents and other Fox-H families remain unexcluded.','new_target':'Construct an infinite/continuous positive scale representation with accumulation toward the origin or another nonanalytic-at-zero family; validate original Laplace identity and both tails.','hostile_controls':['Finite-node residue fit cannot discharge all-order identity.','Zero or infinite scale is excluded from the finite analytic-family theorem and must be treated as another receiver.','Formal density coefficients are not a convergent original density expansion.'],'automatic_promotions':0,'native_ports':0}
(D/'whole-law-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('exact coefficients',N,'last lower ratio',rows[-1]['next_lower_bound_ratio'])
