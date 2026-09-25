# Theory269 — independent Hodge construction review

Advisory receiver-local review of `theory269-hodge.md`, SHA-256
`aa4af23f094924a05471ddcd9465c79a06e61739a5d2c60cdd68492e2c18c48e`.
The blind pass was frozen first. No authoritative atlas/grammar edit or
promotion is made by this review; `automatic_promotions = 0`.

## Verdict and exact scope

No fatal defect found in the endpoint completion, global projective gluing,
or integral surface-support quotient, under the stated characteristic-zero,
fixed-base, and neighborhood guards. The conclusion is smoothness of the
modified total space X', not smoothness of the birational map pi. No named
joined boundary is computed, and none of the Hodge hard gates is discharged.

## Independent endpoint and divisor reconstruction

On the first endpoint c-chart, substitution and division by s^8 gives
`a^2+beta^8+1-t*beta^4-zeta^8-omega^8+rho^8`. Its difference from the proposed
completed-square equation is exactly `1-t^2/4-s^8*rho^8`, the base relation.
The other block has `beta^4+t/2` instead and central directions
`beta^4=-1`; all four directions remain simple. A standalone rational
sparse-polynomial calculation independently checked both completions and
the z, R, and A substitutions (five exact identities). It did not use the
main checker; an initial attempt to import SymPy in the default interpreter
was unavailable, so the independent check used only the standard library.

On the first z/w charts, central critical equations force
`a=omega=0` and `beta^4=gamma^4`; the equation then contradicts its constant
`-1`, after setting rho to zero whenever required by the chosen stratum.
The R and A charts use constant `+1`. On the A-cover every nonidentity
mu4 element fixes only the coordinate origin, excluded by that constant.
Thus the finite quotient is étale on the cover hypersurface. The divisors
q=0 and rho=0 are invariant separately, so quotienting does not identify
the two central branches.

The first modification separates the four incoming tangent directions at
every endpoint, leaving sixteen disjoint complete strict lines. The later
line-center blowup must retain `R_original=s*rho`, not replace the base by
rho. At s=0 its rho-chart equation is `uv-a^8-b^8+1=0`; its z-chart equation
is `uv-1-a^8+b^8=0`, or `uv-1-a^8=0` on the additional central stratum.
Their gradient tests establish the old/new intersections. On repaired
quotient charts s is unchanged, and `R_original=s*q*c`; Theory268's
height-one character and regular fan therefore add a transverse old factor
without creating multiplicity. Simple zeros of `1+s^8` still use the
parameter derivative, not an invalid unit normalization.

## Global gluing and projectivity, not just a finite chart census

The endpoint normalized weighted blowup is the normalized ordinary blowup
of `(A)+(b,c,z,w,R)^4`. Its finite closed support permits extension by the
unit ideal. The line-center ideal similarly vanishes exactly on the
separated closed lines. Global homogeneous A and B give ordered U and V;
on overlaps their scales are fourth powers, and the low-weight generators
are multiplied by units. Each degree-four monomial generator is therefore
multiplied by a unit. This preserves the actual ideal, not only its radical.

In a U-cover the fourth root of a transition unit is available étale-locally;
different choices differ by mu4. The invariant monomial ideals of the
toric subdivision are unchanged, so the repair descends. The closed U/V
sections are labelled globally and never exchanged. Consequently the
exceptional ray labels and the coefficients of
`D=-3E1-4E2-3E3` agree on overlaps. The convex height has negative exceptional
coefficients; its opposite would reverse ampleness. The resulting Cartier
divisor extends by zero away from the closed repair support. A single
line bundle is relatively ample locally on the target, including the
identity complement, and hence globally. This supplies the missing global
projectivity datum required by the pinned source. The first and second
coherent blowups and the repair preserve the punctured fixed R-family.

## Actual Chow support and authority boundaries

For S of dimension one and the common open U, general-scheme localization
identifies `CH_2(Y)` with `CH_2(U)`. Upstairs the restriction kernel is
the image from E. Proper pushforward vanishes on every surface in E by
dimension drop. This reconstructs the claimed right-exact integral sequence.
It works for reducible Y' and makes no left-injectivity claim; the precise
source is [Stacks 02RX](https://stacks.math.columbia.edu/tag/02RX), with
[dimension-dropping pushforward](https://stacks.math.columbia.edu/tag/02R3).

The quotient is actual Chow geometry, not a numerical rank surrogate, but
does not decide whether the joined boundary lies in its kernel. Computing
that boundary with multiplicities and testing its common-open class remain
separate obligations. Exact polynomial checks support the chart formulas;
they are not kernel-checked proofs of global geometry. This review is an
independent mathematical reconstruction, not promotion by agent agreement.
