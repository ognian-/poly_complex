# Theory291 — relative-shift analytic contour receiver

## Theorem and proof

Let b>0, p,q,M be positive integers and let ell=u+i theta be a supplied logarithm with
delta=(p+q)pi/2-|theta|>0. For G(s)=Gamma(s)^p Gamma(b-s)^q exp(-s ell), take
c=b/2 and d=b+M-1/2. The upward normalized integrals converge absolutely and
H_d-H_c is the sum of the residues at b+n, 0<=n<M. These have order q, not one.
This varies the separation of the two pole families; it is not a common translation
of the Theory290 packet. Coefficients Q in the service type refer to supplied
parameters, not to the transcendental values of Gamma or the contour integrals.

Writing h=s-b-n, the regular part of Gamma(-n-h) is
(-1)^(n+1)/(n! h) Gamma(1-h) product(1+h/k)^(-1).
The logarithm of the regular product has coefficients

    a1=p psi(b+n)+q gamma-q H_n-ell,
    aj=p psi^(j-1)(b+n)/j! +q zeta(j)/j+q(-1)^j H_n^(j)/j, j>=2.

Thus the residue is (-1)^((n+1)q) Gamma(b+n)^p/(n!)^q times
exp(-(b+n)ell)[h^(q-1)]exp(sum aj h^j). This proves the multiplicity/jet rule
for every q; the executor deliberately supports only 1<=p,q,M<=3.

Here is explicit analytic control, not a formal residue-only cast. For sigma in
[a0,a1] with a0>0 choose Y=N+1/2>=a1. Euler's beta integral yields
|Gamma(sigma+it)| <= Gamma(sigma)/Gamma(Y)|Gamma(Y+it)|; at sigma=Y use equality.
Log convexity bounds Gamma(sigma) by Gamma(a0)+Gamma(a1).
Half-integer recurrence and |Gamma(1/2+it)|²=pi/cosh(pi t) then bound this by
K sqrt(2pi)(N+1+|t|)^N exp(-pi|t|/2), K=(Gamma(a0)+Gamma(a1))/Gamma(Y).
On the whole rectangle use [c,d] for the first factor and [1/2,M+b/2] for
Gamma(b-s+M). Recurrence divides the latter by M factors, each of modulus at
least |t|, so discarding that denominator for |t|>=1 is safe. With the constants
C,A,D in the receipt, |G(x+it)| <= C exp(-xu)(A+|t|)^D exp(-delta|t|).
Integrating this polynomial/exponential majorant proves the stated two-tail
bound; rectangle width d-c gives the two-cap bound. Both vanish as T→infinity.
Counterclockwise orientation is right upward minus left upward. The residue
theorem now proves the transfer identity.

## Evidence and guards

The independent direct Taylor product checks 36 residues, including relative
shifts 1/2 and 3/2. The b=1 slice agrees with Theory290. Six malformed/branch/sector
controls reject. The exact service retains supplied logarithm, pole multiplicity,
positive shift and strict sector. No individual integral value, unequal-slope
formula, global Fox-H completeness or automatic atlas binding is claimed.

Primary analytic identities checked 2026-09-27 against NIST DLMF release1.2.8:
[Gamma series](https://dlmf.nist.gov/5.7.E3),
[Euler beta integral](https://dlmf.nist.gov/5.12.E1),
[half-integer modulus](https://dlmf.nist.gov/5.4.E4).
The relative-shift theorem and explicit uniform bound above are the local
argument; source authority is confined to these classical analytic identities.
