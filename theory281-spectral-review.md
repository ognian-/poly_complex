# Theory281 spectral independent review

Recommendation: accept the written receiver-local mathematics, with
[the quotient/Mellin clarification](theory281-spectral-clarification.md)
included. Computational checks pass. No automatic promotion, kernel-checked
analytic proof, general determinant approximation, or semisimple rigidity
claim follows.

## Independent reconstruction

Writing a dihedral element as `(k,e)=r^k s^e`, I used
`(k,e)(l,f)=(k+(-1)^e l,e+f mod 2)` and its explicit inverse. Independent
sparse group-ring multiplication, not the author's matrix function, verifies
`b_a* b_a=2q^a(1-s)=4q^a e_-`. Here `q=2-r-r^-1` commutes with `s`, and
`e_-=(1-s)/2` is a projection of trace `1/2`. For every Laurent polynomial
`f(r)`, the coefficient-of-identity trace of `f(r)e_-` is half its constant
coefficient. Functional calculus therefore gives the stated half-zero,
half-pushforward law. The angular replacement of `sin(theta/2)^2` by
`sin(theta)^2` preserves the uniform-circle distribution; it is not a
pointwise identification of the Fourier variables.

For positive moments the trace is `4^p binom(2ap,ap)/2`; at `p=0` it is one.
Modulo `r^n=1`, terms with exponent divisible by `n` give exactly the stated
aliasing sum. A right regular matrix was independently assembled from the
sparse Laplacian, with cases `(n,a)=(3,3),(4,1),(6,2),(11,4)`. All ranks,
characteristic-polynomial pseudodeterminants, and moments `p=0,...,4` agree.
Twenty-five infinite-ring moments (`a=1,...,5`, `p=0,...,4`) agree too.
The checked finite groups are genuinely noncommutative (`rs != sr`), so this
does not accidentally test only their rotation subgroup.

The finite spectrum consists of the `n` projection zeros and the `n`
rotation frequencies, the latter having one additional zero. Thus rank
`n-1`, zero mass `(n+1)/(2n)`, and
`pdet=4^(n-1)n^(2a)` follow. In particular the logarithmic limit is not
deduced from weak spectral convergence. In the infinite law, `log q` is
integrable near its zero and has circle average zero, giving reduced
Laplacian log determinant `log 2`. The ordinary determinant retains the
positive zero atom and vanishes; the reduced `|b_a|` determinant is `sqrt 2`.

## Heat and Mellin audit

There are two angular zeros in the chosen `sin(theta)` parameterization.
Their four one-sided contributions, the uniform `1/(2pi)` measure and the
positive-half factor `1/2` give precisely
`Gamma(1/(2a))/(2 pi a C_a^(1/(2a)))`, not twice that coefficient.
The distribution excess has coefficient `C_a^(-1/(2a))/pi`.

Beta integration gives the reduced zeta function as written on
`Re z<1/(2a)`. Absolute Fubini for the heat transform additionally requires
`Re z>0`: near time zero the reduced heat trace tends to `1/2`; at infinity
it decays with exponent `1/(2a)`. The kernel must therefore be removed first.
At `z0=1/(2a)`, the numerator Gamma has residue `-1/a`; consequently

`Res_(z0) [Gamma(z) zeta_a(z)]
 = -Gamma(z0) C_a^(-z0)/(2 pi a)`.

This is minus the heat coefficient. The zeta function **without** `Gamma(z)`
does not have that same residue. Upward-line inversion shifted right gives
minus crossed residues, with the same orientation convention as the separate
Mellin proof. The clarification now makes the transform identification
explicit. The standard beta and Gamma-asymptotic inputs were checked at
[DLMF 5.12](https://dlmf.nist.gov/5.12) and
[DLMF 5.11](https://dlmf.nist.gov/5.11); these do not by themselves prove the
receiver's group trace statement, which was reconstructed above.

Setting `s=1` in a genuine group quotient also forces `r^2=1`, rather than
yielding a quotient onto the infinite cyclic group. It still kills `b_a`,
as claimed. The clarified finite-component analogy must not identify this
nonabelian receiver with an abelian nonsaturated-lattice receiver.

## Evidence and limits

[Independent receipt](theory281-spectral-review.json) pins the inspected
proof and author code plus the independent helper. The clarification arrived
after that receipt had been written, so its accepted digest is retained in
the append-only [clarification review](theory281-spectral-review-clarification.json),
without rewriting old evidence. No authored spectral test suite was rerun.
The helper used audited `apoly-audit4` via `glibc-local-run`, bytecode disabled.

The arbitrary-positive-integer analytic statements rest on the written proof;
bounded integer checks are computational corroboration, not a theorem about
all group-ring operators. The family is virtually cyclic and nonabelian;
its two-term module Betti numbers are not group Betti numbers. Same kernel
dimension and reduced determinant demonstrably leave heat exponents and
Mellin poles undetermined. Root owns admission and all atlas changes.
