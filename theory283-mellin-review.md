# Theory283 two-parameter Mellin receiver — independent review

Reviewer: AC-lane author, not the Mellin author. Advisory verdict: accept
the local two-variable continuation, removable right-right diagonal,
direction-dependent orders and anti-diagonal principal part. This does not
validate a global native separating contour or a general Fox-H theorem.
`automatic_promotions=0`.

The review design was frozen before new execution, SHA256
`c76150ac788997cef3fd9bba913c19834b57e6ca8d0e3661a125e659180a5335`.
The first run passed, receipt SHA256
`4fff483b4bd7857af7177079196b7fe230536bae91249574919b6456709fb48f`.
No author algorithm is imported. Symbolic algebra and fresh quadratures
are companions to the analytic argument below, not its proof.

## Genuine fixed-contour continuation and signs

On `Re s=1/2`, parameters in the stated quarter-radius bidisk keep all
gamma arguments off their poles. Four gamma factors give vertical decay
`exp(-2pi|Im s|)` times a power; the exponential kernel adds
`exp((Im L)(Im s))`. A compact substrip `|Im L|<2pi` therefore leaves
strict exponential decay. Cauchy estimates on a slightly larger compact
parameter set control every finite derivative and justify joint
holomorphy of K. This uses the scoped gamma asymptotic, not an assertion
that arbitrary contour deformation always converges.
[DLMF 5.11.9](https://dlmf.nist.gov/5.11.E9).

When the original upward line moves right, its integral minus the new
integral is the negative sum of crossed residues. Each residue of
`Gamma(a-s)` at s=a carries a minus sign. These two signs give the PLUS
residue corrections in the manuscript. Deform first with a!=b, then take
the removable diagonal limit. Expanding in b-a gives exactly
`-F'(a)-2gamma F(a)`; the right-right coincidence itself is not an
opposed pinch.

For fixed b!=0 sufficiently small, the a-axis leading term is
`Gamma(b)/a^2`; the other residue term is holomorphic in a. Exchanging
parameters gives the other axis. The cancellation at a=b removes that
apparent polar divisor in the separated formula. These are local claims
in the specified bidisk. K's fixed line is a device for continuation, NOT
a native separator at the crossing and not one globally valid line for
all complex parameter values.

## Barnes slice and the exceptional direction

I checked the actual source hypotheses. Substitution `s=c+it` into the
Barnes beta formula gives parameters `c,c,a-c,b-c`; their real parts are
positive exactly under the stated initial separating-line conditions.
Its denominator is Gamma(a+b), giving the displayed L=0 slice.
[DLMF 5.13.3](https://dlmf.nist.gov/5.13.E3).
Meromorphic continuation of this identity does not continue the original
native separating contour through a pinch.

The gamma functional equation factors that slice into
`(a+b)/(a^2 b^2)` times a holomorphic nonzero unit. Thus its zero divisor is
real cancellation, and the exceptional anti-diagonal must not be erased
by a bare pole count. Substitution b=lambda*a gives the stated cubic
coefficient except at lambda=-1; lambda=1 follows by the removable
diagonal calculation. This is a restriction along fixed nonzero slopes,
not a claim of path-independent orders at the crossing.

An independent log-gamma derivation validates the complete anti-diagonal
principal part. One of the two residue terms is

`-1/(2t^3) * exp(2log Gamma(1+t)+log Gamma(1-2t)-tL)`.

The linear Euler-constant terms cancel; the logarithm starts
`-Lt+3zeta(2)t^2+O(t^3)`. Its negative Laurent part is therefore
`-1/(2t^3)+L/(2t^2)-(L^2/4+3zeta(2)/2)/t`.
The other term is its t->-t image. Odd powers cancel and the sum is
exactly `L/t^2`. The holomorphic K cannot change that principal part.
This reconstructs the result differently from the author's truncated
gamma-product computation.

## Independent diagnostics and limitations

The frozen script checks three exact symbolic identities. Three new
continuation quadratures include two complex L values and the confluent
a=b case; each verifies the residue signs and explicitly rejects their
reversal. A separate new Barnes slice checks normalization. Two continued
anti-diagonal evaluations check bounded regular remainders after subtracting
`L/t^2`, and a separate L=0 anti-diagonal evaluation checks the zero slice.
They use 36-digit arithmetic and a frozen `1e-26` comparison threshold.
None proves the analytic estimates or a global topological statement.

No mathematical correction is required. The authority distinction is
essential: native contour existence, meromorphic continuation, local
principal part and a vanishing restricted scalar are different outputs.
The last does not provide a native filler. All dependencies are frozen
by digest; no old analytic experiment was replayed as a trust ritual.
