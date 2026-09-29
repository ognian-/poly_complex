# Theory321 RDIC — independent geometry-lane review

Reviewer: the fresh geometry sentinel, reassigned after its own conditioned
construction. This is an independent mathematical check of the RDIC packet,
not an independent first origin of its construction. Root alone adjudicates.
`automatic_promotions = 0`.

## Pins and scope

Baseline: `fcf101acfacfe528f40b330af5794ca3fd3308a5`.
Inspected the complete written proof, implementation, and tests:

| Input | SHA-256 at review |
|---|---|
| `theory321-rdic.md` | `6b685ca0fe5a68f1cdfb63d0058c855b99e330bb0603c32d3f216dc33c1526b8` |
| `apoly/theory321_rdic.py` | `49534c62dfa6b2127c3f27302aeee7308d6190bb0feea8e7f2a921b834b10a5e` |
| `tests/test_theory321_rdic.py` | `0975cb55a6b998db6f90d2df0dbc52911b0c4432c88e71aefb5202b900b061ec` |
| `theory321-rdic.json` (receipt pin only) | `f90d03547f8cc74df368c64311126c15c7835428acc6c8429c9078d7cbcddc2f` |

The test command `python -m unittest discover -s tests -p test_theory321_rdic.py -v`
was rerun under the explicit review request: all20 tests passed. The audit
below concerns actual operator domains and written all-mode arguments; the
finite tests are not treated as certificates of those analytic assertions.
No source mirror or external theorem was imported by this reviewer.

## Adjudication recommendation

Accept the necessary-and-sufficient actual-relation criterion, the singular
formal-adjoint domains, and the reducing harmonic Dirac spectrum as written
receiver-local mathematics after root review. I found no mathematical blocker
in those stated scopes. Keep every nonclaim: no arbitrary-weight extension
classification, no full singular spectrum, and no standing-benchmark discharge.

One wording clarification was requested from the author: compactly supported
smooth sections are a graph core for the minimal cut closure, not generally
for a nonzero-trace extension. The section2 phrase “invariant core before graph
closure” should explicitly refer to that minimal extension. Density of the
listed trace-defined domains and containment of the minimal closure are valid
without asserting the stronger graph-core statement.

## 1. Actual trace images and necessity really use attainable traces

For the right singular channel, `L_w u=f` gives `(wu)'=wf`. Boundedness of
the displayed increasing weights makes both `wu` and its derivative L2,
so `wu` has an H1 trace. If this trace is nonzero, continuity bounds `|wu|`
below near zero, forcing `1/w` to be L2. Conversely a cutoff of `r/w`
lies in the maximal graph domain exactly when that integrability holds and
attains the prescribed residue. This verifies the strict threshold
`a<1/2` for powers and the absence of residues for the flat weights.

If the residue is zero, the stated Volterra formula gives

    |u(x)| <= integral_0^x |f(t)|dt
            <= sqrt(x) ||f||_L2(0,x),

because `w(t)/w(x)<=1` for `t<=x`. This is sufficient for the later Green
pairing argument and does not confuse the residue with an ordinary trace
on the subcritical channels.

The boundary arrow is `Jr`, since the actual differential is `wJ` and
`r=(wu)(0)`. Adding the weight amplitude to this arrow would count it twice.
The regular channels and cutoff constructions supply every available
interface trace independently of the outer endpoint data. Therefore every
vector of the actual finite relation can genuinely be tested by a maximal
section. This is exactly the ingredient absent from an ambient-matrix-only
necessity claim.

The graph norm equivalence in the proof follows from solving the one-form
component of D for `nabla a`; the vertical arrows are bounded. Closedness
of maximal derivatives follows in local distributions, and the finite trace
relation is graph-closed. For the square-zero assertion, the only next-domain
condition concerns the zero-form `d a`; the one-form component is arbitrary
L2. Thus `B R subset R_next` is both sufficient and, by surjectivity, necessary
for precisely these domains. The rational-column service correctly separates
its finite input language from the complex-linear mathematical theorem.

## 2. The singular adjoint uses the right dual coordinate

For `M_w v=g`, direct integration of `(v/w)'=-g/w` gives

    v(x)=w(x)[v(1)/w(1)+integral_x^1 g(t)/w(t)dt].

Monotonicity bounds the second term by `integral_x^1 |g(t)|dt`, uniformly
near zero; the endpoint term is also bounded. In the subcritical regime,
`g/w` is L1 by Cauchy–Schwarz. Consequently `s=lim v/w` exists, and the
regular graph trace at1 plus that L1 bound proves graph continuity. The
products in the boundary pairing converge to `r* s`, with the declared
Hilbert conjugation convention. A cutoff of `w s` proves dual-trace
attainability. The coordinate is `v/w`, not `v` or `wv`.

In the other regimes, the primal residue-zero estimate forces `u(x)->0`
and the displayed dual formula bounds `v(x)`. Hence their Green pairing
vanishes with no extra dual endpoint condition. Requiring `s=0` there, or
requiring its existence, would incorrectly shrink the actual adjoint domain.

The sign between the two interface pairings is fixed by the common
increasing-x orientation: left upper endpoint minus right lower endpoint.
Outer primal traces are free, so their dual values must vanish. Compactly
supported tests force the formal adjoint expression; arbitrary attainable
interface and outer traces force exactly the signed annihilator relation.
Conversely that relation eliminates every boundary term. These checks
justify an actual Hilbert adjoint, not just integration-by-parts notation.

## 3. Harmonic reduction is a domain statement, not a quotient spectrum

The supplied orthogonal projections kill the vertical arrows in both
directions and commute with the connections; the singular connection term
vanishes on `P0`. The service additionally checks that the corresponding
boundary projection preserves each relation. A selfadjoint projection
preserving a finite relation also preserves its orthogonal complement;
the signed Green pairing commutes with that projection. Thus primal and
adjoint domains both split, giving a genuine reducing subcomplex. The
hostile where a left complementary vector feeds a right harmonic component
is correctly accepted as a complex but rejected as a spectral receiver.

On a harmonic line, the actual derivative domain is `u+=rho u-`. Directly,
the interface Green term vanishes for all such u exactly when
`v-=rho v+`; the adjoint has zero outer values. The inverse-rho expression
in that same displayed orientation is wrong unless rho is one. A nonunit
positive rho need not be an isometry to define this closed operator and
its selfadjoint block Dirac in the fixed metric.

## 4. Complete spectrum and multiplicities

The block operator with domains `Dom A direct-sum Dom A*` is selfadjoint
by separate-coordinate testing and `A**=A`. Its graph domain has the
piecewise H1 norm. The bounded-interval compact inclusion into L2 then
gives compact resolvent, so the explicit eigenvalue calculation is complete.
The zero-form square has outer Neumann conditions and interface conditions
`u+=rho u-`, `u-'=rho u+'`, exactly as obtained by composing domains.

Reconstruction of the ODE determinant yields

    (B-rho A)cos k=0,       (A+rho B)sin k=0.

For positive rho its nonzero coefficient factor is `rho+1/rho`. Thus
`k=j*pi/2`, with the stated even/odd amplitudes, and one scalar eigendirection
per positive k. The only zero-form kernel is `(1,rho)`; the adjoint kernel
is zero because its two constant pieces obey outer Dirichlet conditions.
Each positive squared mode produces exactly one positive and one negative
Dirac mode.

The alternate reflected-interval argument in the packet checks the same
mechanism geometrically: at the common right endpoint the vector U lies
in `span(1,rho)` and U' is perpendicular to that line; at the other endpoint
both derivatives vanish. An orthogonal rotation therefore gives NN plus ND
unit-interval Laplacians. This is a unitary comparison, not a changed metric.
Equal interval lengths are crucial. The unequal-length secular equation
shown in the proof retains rho and is the appropriate scope hostile.

Tensoring one harmonic line with `F=pM_n(C)` multiplies complex dimensions
by `rank(p)*n`, not by the normalized projection trace `rank(p)/n`.
There are two orthogonal harmonic vertical lines. Hence the claimed `2m`
Dirac multiplicities and `4m` positive squared multiplicities, as well as
the attained gaps `pi/2` and `pi^2/4`, follow with the stated conventions.

## Residual authority boundary

The exact code verifies finite relation hypotheses and finite selected
mode formulas; it does not solve singular ODE domains numerically. The
analytic proof supplies the all-mode authority in the narrow reducing
receiver. The complement may retain weight-dependent singular behavior,
and the finite trace-relation classification does not classify every closed
extension of an arbitrary singular differential operator. Those boundaries
are preserved in this recommendation.
