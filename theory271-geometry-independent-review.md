# Theory271 — independent Hodge and Mellin review

Advisory review; `automatic_promotions = 0`. Reviewed final Hodge digest
`cefb39ed4f93acaa5f78d461255ce3379d7b584bfc90abcf4510c1681f3c6478`
and final Mellin digest
`92d3b18c4559f6bbbd69d68493de5f79709866f5d0fcc07b900e73ae66d87cd8`.
No blocking mathematical error found at these pins. One normalization
ambiguity in the initial Mellin draft was reported and is resolved in the
final reviewed version.

Independence disclosure: this reviewer authored the blind/source packets
and four pre-ranker receiver questions, and previously challenged the main
agent's supplied deck argument. This is independent reconstruction and
skeptical review, not a second blind discovery or an independent mathematical
family. The inherited model and singularity results were necessary inputs,
not exhaustively re-proved here. No source-mirror writes or downloads occurred.

## Hodge: same cycle, all weighted charts, closed support

The reciprocal equations on the actual chosen cover are
`X'=1/(R^2 X)` and `Y'=iY/(R^4 X^4)`. The deck action `R->iR` changes
only the first sign, exactly as the actual first-plane involution on the
whole pulled-back graph does. It preserves the original family, weighted
centers and finite-flat multiplicities. Thus this is the same unsigned
joined cycle, not a selected irreducible lift or a changed correspondence.
Constants multiplying the base function have zero divisor, so the unit
graph boundary is compatible with this comparison.

On every line-interior chart the coefficient `c^2 x0 x3 eta` in
`z^2 w^2=c^2 R^2 x0 x3 eta` is a unit. In a weight-one chart or a
uniformizing cover of a weight-four chart, the regular necessary equation
of the strict closure is

    e^2 zhat^2 what^2 = c^2 rhat^2 x0 x3 eta.

Cancelling `e^2` is performed on the dense nonexceptional graph first;
the resulting regular equality then holds on its closure. It is not a
claim that one equation generates the full saturated graph ideal. On
`e=0` it forces `rhat=0` as a support condition. The `R` chart has
`rhat=1` and no such exceptional support. On the `U,V` covers the deck
action fixes the chosen fourth root, the remaining homogeneous coordinates
and the line coordinate, and multiplies only `rhat` by `i`; it commutes
with the quotient action. Thus the action fixes the relevant support
pointwise after descent. The argument does not remove the roots of
`1+eta^8` or any special slope roots.

Closing and normalizing the actual graph carries divisor valuations through
the deck isomorphism. Pointwise fixed support consequently fixes each
integral boundary surface with its coefficient. Together with deck/odd
translation compatibility, this proves literal odd cancellation on the
intermediate model, even though that model is singular and its entire
exceptional divisor is not pointwise fixed.

The final repair agrees with this intermediate model off its two quotient
sections on each line. The definition of `Z` includes their complete
preimages followed by closure, and all endpoint preimages. Thus `Z` is
closed and no endpoint incidence escapes. The complement is precisely
within the open where the comparison is an isomorphism and the boundary
vanishes. The required Chow support exactness is valid for a reduced closed
complement; it does not require that `Z` itself be smooth or an SNC union.
[Stacks, Lemma 42.19.3](https://stacks.math.columbia.edu/tag/02RX).

Therefore the same inherited nonzero `beta'` is in the image from `CH_2(Z)_Q`.
No individual local class is declared globally nonzero. Keeping the toric
repair locus is essential; endpoint-only support is not proved. There is
no circular use of an exceptional representative, a local component count,
or the discarded explicit leading-equation candidate. The claimed support
refinement passes with these limitations.

## Mellin: explicit complex-parameter tails

Let `a=alpha+i beta`, `L=ell+i theta`, and
`f_c(y)=Gamma(c+iy)^3 Gamma(a-c-iy) exp(-(c+iy)L)`. Sectorial Stirling,
including its shifted complex-argument form, and the digamma expansion
are available with the needed sectors away from the negative real axis.
[DLMF 5.11.3](https://dlmf.nist.gov/5.11.E3),
[DLMF 5.11.8](https://dlmf.nist.gov/5.11.E8),
[DLMF 5.11.2](https://dlmf.nist.gov/5.11.E2).

Direct substitution, retaining the complex parameter rather than replacing
it by its real part, gives the following receiver-local formula for
`t->+infinity`, `epsilon=+1` or `-1`:

    f_c(epsilon t)
      = C_epsilon t^(2c+a-2) exp(-(2pi-epsilon theta)t)
        exp(epsilon i [2t log t-(2+ell)t]) (1+O(1/t)),
    C_epsilon = (2pi)^2 exp(-cL)
                exp(epsilon i pi(4c-a-1)/2) != 0.

The error is uniform for compact parameter sets in the stated domain;
the gamma arguments eventually stay in a fixed closed proper sector.
The negative-tail coefficient is not generally the complex conjugate of
the positive-tail coefficient. Its modulus is still nonzero, and the
power `t^(i beta)` contributes only `beta log t` to phase. In particular
the real power is exactly `2c+alpha-2` on both tails. This verifies the
draft's magnitude estimate for genuinely complex `a`.

If `|theta|<2pi`, both tails decay exponentially, uniformly on compact
subsets. The same bound holds along horizontal segments because
`c` ranges over the compact interval `[-1/2,1/2]`. Fixed-order `a`
derivatives add logarithmic factors and `L` derivatives polynomial
factors, still dominated there. No boundary-sector differentiation in
arbitrary powers of `L` is inferred.

## Mellin: the boundary Cauchy-window test really proves divergence

At `theta=epsilon 2pi`, the tail with sign `epsilon` has modulus
asymptotic to a positive constant times `t^p`, where
`p=2c+alpha-2`. For `c=-1/2`, `p=alpha-3` lies in `(-2,-1)`, so
this tail is absolutely integrable; the other tail still decays
exponentially. Compactness keeps the exponent bounded away from `-1`,
including any fixed number of logarithmic factors for `a` derivatives.

For `c=1/2`, `p=alpha-1>0`. The explicit leading phase is

    Phi_epsilon(t) = arg C_epsilon + beta log t
                    + epsilon [2t log t-(2+ell)t].

On `I_T=[T,T+eta/log T]` with sufficiently small fixed `eta>0`, its
variation is less than, for example, `pi/6` for all large `T`. The
relative remainder `O(1/T)` changes the direction by arbitrarily little.
After rotating by the initial leading phase, the real part of the exact
integrand is at least `k T^p` on `I_T`, for a fixed `k>0`. Hence

    abs(integral_(I_T) f_c(epsilon t) dt)
       >= k eta T^p/log T -> infinity.

The orientation factor in `ds=epsilon i dt` is a constant and does not
change this conclusion. This violates the Cauchy condition for the
ordinary one-sided improper integral. The opposite tail converges, so
it also cannot rescue a symmetric two-sided limit. This argument uses
the explicit leading phase and a relative error bound; it does not
differentiate an uncontrolled asymptotic remainder.

Beyond the sector, the bad tail has the additional factor `exp(delta t)`
with `delta>0`. Across the same windows its amplitude remains comparable
to its initial value, and the lower bound becomes
`k eta exp(delta T) T^p/log T`. Thus both contours fail ordinary
convergence there, irrespective of their polynomial powers. This says
nothing against a separately defined analytic continuation or regularization.

## Residue, sign, and the resolved issue

Near zero, expand `Gamma(1+s)^3 Gamma(a-s) exp(-sL)` after removing
the triple pole. Its logarithmic first derivative at zero is
`-(L+3 gamma+psi(a))`; its second is `pi^2/2+psi1(a)`.
The gamma Taylor input is [DLMF 5.7.3](https://dlmf.nist.gov/5.7.E3).
This independently recovers the stated coefficient

    Gamma(a)/2 * ((L+3 gamma+psi(a))^2+psi1(a)+pi^2/2).

The upward right edge belongs to the positively oriented rectangle, so
the normalized right-minus-left integral has this sign. Exactly one pole,
the triple pole at zero, is crossed for `1<Re(a)<2` even when `a` is
nonreal. No separating-contour assertion is made for the shifted left line.

The initial draft omitted an explicit normalization definition, though it
inherited one from Theory270. At digest
`59d6f0fa5836f618c886c2a394e9d53eaedcd29ec238600581b060bb0a683db0`
the phrase “right minus left” could therefore be read as raw integrals,
missing `2pi i`. The final reviewed draft explicitly defines
`H_c=(2pi i)^(-1)` times the integral and resolves this ambiguity. There
are no remaining required corrections in the reviewed scope.

Live official sources were inspected on 2026-09-25. DLMF reports version
1.2.8, release 2026-09-15; no immutable web-content digest is invented.
An optional numerical asymptotic diagnostic was attempted but could not
start because system Python lacks `mpmath`; it supplied no evidence and
no package was installed. The conclusions above are analytic derivations,
not numerical extrapolations or kernel-checked formal proofs.
