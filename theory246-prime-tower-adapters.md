# Theory 246 — a prime-polynomial tower as a typed complex, not a prime test

For \(P_k(x)=x(x+1)\cdots(x+k-1)\), the exact recurrence
\(P_{k+1}(x)=(x+k)P_k(x)\) and identity
\[
P_k(x)=\frac{\Gamma(x+k)}{\Gamma(x)}\quad(x>0)             \tag{1}
\]
give two complementary realizations.  The first is a virtual indexed
product schema (an object-per-dimension/ETP attachment ladder) and a
finite-stage EML/DAG compilation.  The second is a **gamma-ratio
macrocell** adjacent to the Fox-H factor-packet line.  Equation (1)
is *not* a Fox-H contour integral, and neither representation estimates
the digit exceptional sets needed for normality.  The coefficient sum is
\(k!\), so its height obeys the Theory 246 guard
\(H_k\le k!\le e^{O(k\log k)}\le e^{Ck^2}\).

The computational carrier is an addressed tuple
\[
\bigl(p,k,P_k(p),\operatorname{sgn}P_k(p),
       [|P_k(p)|]_b,\text{start/end digit offsets}\bigr).   \tag{2}
\]
The **boundary-retaining fold** maps (2) to a concatenated digit stream
while retaining each start/end address.  A second, intentionally lossy
projection erases the addresses and asks only global word frequencies.
The proof of [`theory246-prime-transfer.md`](theory246-prime-transfer.md)
quantifies that loss: a word of length \(r\) has at most \(r-1\)
cross-boundary starts per joined boundary, and these contribute zero
asymptotic digit density under the stated length hypotheses.  Thus a
normal unmarked stream can coexist with deterministic terminal-digit or
divisibility patterns at the marked boundaries.  This explains, in typed
terms, why the older Wave26/Theory189 bounded residue/suffix obstruction
does not refute a global normality proposal and why normality cannot be
used as a primality classifier.

This client also distinguishes three constructions that must not be merged:

| Object | What grows | Needed new analytic input |
| --- | --- | --- |
| \(P_k(p)\) | univariate degree \(k\) | uniform polynomial-digit exceptional mass over adaptive \(k\) |
| fixed polynomial of a fixed prime/gap block | start index only | fixed-size sieve and fixed-dimensional exceptional-input theorem |
| growing gap/Hankel block | degree **and arity** | uniform prime-tuple sieve, multivariate exceptional-input and determinant nonvanishing |

A fixed Hankel identity of the form
\(\det(pJ+T(g))=A_k(g)p+B_k(g)\) is a useful factorization port for
future variable-arity work.  It does not remove the new sieve and
exceptional-input obligations when \(k\) itself grows.

Hostile controls are concrete: \(P_k\) may have negative leading
coefficient or small positive roots, so absolute values and \([0]_b=0\)
are part of the type; an adversarial selector may always choose a bad
allowed degree, so fixed-\(k\) estimates cannot be merely averaged; an
uncontrolled index-dependent multiplier \(b^n\) appends zero runs and
destroys normality; and a finite prefix showing low discrepancy cannot
certify an asymptotic claim.  Eighteen finite addressed-boundary tests and
ten rising-factorial coefficient checks are frozen in
[`theory246-prime-transfer.json`](theory246-prime-transfer.json).

The new atlas ports are therefore `VirtualPrimePolynomialTower`,
`AddressedNumeralFold`, `AdaptiveSelector`,
`UniformExceptionalMassCertificate`, and `GammaRatioMacrocell`.
Only the first, second, third, and gamma-ratio algebra are constructed;
the certificate remains an explicit open input.  `automatic_promotions=0`.
