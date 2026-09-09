# Theory 106 -- relative strategy handles and connection-valued effectivity

Status: scoped unified theory for Works 2343--2395. Date: 2026-09-09.

## 1. Relative strategy is a typed carrier

Theory 105 gave reduction strategies their own topology.  Theory 106 couples
that topology to an object obstruction without granting it semantic authority
in general.  For a pointwise-fixed boundary `B` in a finite simplicial
complex `K`, define

\[
 SM(K;B)=SM(K)[W_B],                                      \tag{106.1}
\]

where `W_B` consists of Hasse-pair vertices whose two endpoints avoid `B`.
Equivalently, trim the forbidden pairs from every absolute filtration output
and then take downward closure.  Rejecting an entire output is a different,
strict construction: on endpoint-fixed `P_2` it is void while (106.1) is
`S^0`.

The expanded finite carrier is

\[
 \mathfrak R=(K,B;X,Y,L_h;C^{p,q},d_r;
 \mathcal G_{\rm desc};A_n,R\!\varprojlim;
 A_{ij},c,F,K_c;\mathcal P).                            \tag{106.2}
\]

Here `X=SM(K;B)`, `Y` is a retained strategy core, `L_h` is a coefficient
local system, `C^{p,q}` is a separately declared object/strategy bicomplex,
`G_desc` a descent groupoid, `A_n` a coefficient tower, and `(A_ij,c,F,K_c)`
connection transition, cochain, fill curvature, and loop period.  These are
typed coordinates, not one scalar invariant.

The construction is contravariantly monotone in `B`, but strategy topology is
not subdivision invariant.  A regular-CW face poset may first pass through
its order complex; arbitrary incidence still requires attaching degree,
orientation, multiplicity, and provenance sidecars.

## 2. Finite descent separates coherence, isotropy, and effectivity

The explicit `BQ_8` triangle has 64 strict cocycle presentations in one gauge
orbit, with isotropy `Q_8`; the comparison from global objects to its descent
groupoid is fully faithful and essentially surjective.  Its quotient
`V_4/C_2` presentation carries a nontrivial compositor on six of sixteen
triangles and passes all 64 tetrahedral coherence checks.

This does not make every coherent prestack effective.  The colored control
has one global component and two descent components, so it fails essential
surjectivity.  Moreover the nontrivial compositor of a chosen quaternion
section can be removed by a strict vertex-potential lift on the contractible
nerve.  A section defect is therefore neither automatically an effectivity
obstruction nor disposable data.

Thus the finite effectivity coordinate is the equivalence type of a groupoid,
including its automorphisms, rather than only its orbit set or cocycle count.

## 3. A lower-maximal strategy facet becomes an obstruction handle

For `X=SM(P_4;{0})`, the full complex has one `H_1` class and the pure complex
is contractible.  The unique lowest maximal facet is an edge.  Omitting its
open cell leaves a core `Y` that collapses to one vertex in thirteen
elementary pairs, while

\[
 X/Y\cong S^1.                                           \tag{106.3}
\]

For rank-one transport `h` on that handle, the cellular local-coefficient
boundary is

\[
 \partial_h=h-1.                                        \tag{106.4}
\]

At sign transport, `h=-1`, this is `-2`: the integral kernel vanishes and the
cokernel is `Z/2`.  The earlier strategy/object bicomplex is therefore no
longer linked by a numerical coincidence.  Its vertical-first zigzag

\[
 d_ha=2c=d_vb,\qquad d_hb=2d
\]

has

\[
 d_2[a]=2[d],                                            \tag{106.5}
\]

and the same coefficient is forced by the topology and monodromy of the
lower-maximal strategy handle.  The object ports remain hypotheses: arbitrary
strategy homology does not transfer automatically.

## 4. Completion preserves the typed obstruction under ML hypotheses

For `A_n=Z/2^n`, all reduction maps are surjective, so the countable abelian
system is Mittag--Leffler.  The sourced two-term model

\[
 R\!\varprojlim A_n\simeq
 [\prod A_n\xrightarrow{1-\mathrm{shift}}\prod A_n]      \tag{106.6}
\]

has limit `Z_2`, vanishing `R^1 lim`, and no higher derived limits in this
countable `Ab` setting.  The bounded strategy totalization has four-element
kernels at every finite level whose bonding maps vanish, while its cokernel
parity classes stabilize.  Hence its completed groups are

\[
 H^1=0,\qquad H^2=(\mathbb Z/2)^2.                       \tag{106.7}
\]

The hostile tower `Z <-2- Z <-2- ...` is not ML and has an explicit target
outside `im(1-shift)`, showing the hypothesis is load-bearing.

The Eisenstein quotients of `Z_2[pi]/(pi^2-2)` reveal a further residual:
`1+1=pi^2`, whereas the unramified Witt carry occurs one rank earlier.  A
common multiplicative residue shadow cannot reconstruct ramified addition.
Condensed sheafification, solidification, completed tensors, and perfectoid
untilting remain guarded.

## 5. Connections unify period, curvature, depth, and response

Let

\[
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 Q=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\]

with tensor transport `rho(A)B=A^{-T}BA^{-1}`.  Then `J^4=1` and
`rho(J)Q=-Q`.  A four-edge scalar packet has transported period

\[
 K_c=e_3-e_2+e_1-e_0.                                  \tag{106.8}
\]

The packets `(1,1,0,0)` and `(1,-1,0,0)` share support, norm, primitive Smith
data, and mod-two shadow.  The former is gauge-exact; the latter has
`K_c=-2Q`.  Over `Z/2^n`, period classifies the `2^n` gauge orbits while each
object retains isotropy `Z/2^n`.  A nonzero `kQ` first appears at rank
`1+v_2(k)`, the same valuation read by `SNF(kQ)`.

The unfilled cycle has loop period, not face curvature.  After choosing a
diagonal, its two triangle curvatures satisfy the twisted Stokes law

\[
 K_c=F_{012}-F_{023}.                                   \tag{106.9}
\]

For nontrivial holonomy `H`, a raw period changes by `(1-H)t_0`; only its
class in `coker(1-H)` is invariant.  The same correction principle governs
nonlinear response: away from a critical point a transformed Hessian includes
the gradient-times-second-coordinate-derivative term.  In the exact test the
tensor term `18` plus correction `8` gives `26`.

## 6. Relative folds expose the topology of lost strategy choices

Let

\[
 R_n=SM(t*C_n;C_n)
\]

and delete the root strategy vertices to obtain `S_n`.  For every
`3 <= n <= 7`, explicit relabelings give

\[
 S_n\cong SM(C_n),\qquad
 \operatorname{lk}_{R_n}(r_a)\cong SM(P_{n-2}),          \tag{106.10}
\]

and no simplex contains two roots.  Consequently in this tested range

\[
 R_n/S_n\simeq\bigvee_{a=1}^{n}\Sigma SM(P_{n-2}).       \tag{106.11}
\]

This turns the fold residual into geometry: the cycle strategy is the
retained spine and suspended path strategies are what root deletion loses.
The all-`n` statement and the observed pure root-forgetting homology pattern
remain prospective.

The same connection packet has guarded receivers across the older lineages.
The EML first jet at `(0,1)` supplies weights `(1,-1)`; an
object-per-dimension `C^0 -> C^1 -> C^2` ladder has `d^2=0`; ETP interprets
zero curvature as a declared filler; and the residual matrix has Smith
factors `(2,2)` and polynomial factorization
`lambda^2-4=(lambda-2)(lambda+2)`.  Each receiver loses something different,
so their joint strength comes from composition, not identification.

## 7. Reflection now searches strategy topology without becoming authority

Eight hypotheses were frozen before allocation.  At budget three, a full
dimension-stratified policy sampled the lower-maximal handle, while pure and
score-only policies missed it.  Native checking supported only that route;
an independent score-free collapse reconstructed it and derived (106.4).
All seven failed or near-miss routes remain in the atlas.

This is evidence that full strategy topology improves visibility in one
finite experiment, not a general performance theorem.  It also gives a
self-catalytic grammar move:

\[
 \boxed{\text{lower-maximal route}\to
        \text{relative handle}\to
        \text{local-system residual}\to
        \text{new typed receiver}.}                    \tag{106.12}
\]

The persistent grammar now has 1,361 productions.  The atlas has 2,011 nodes,
3,184 edges, 3,152 higher cells, 43,820 proof routes, and 1,552 residual
signatures.  Thirty-two warning-free Lean theorems formalize the stable
algebraic spine.  Search remains a visibility mechanism; native proof remains
the authority boundary.

## 8. Global consequence and frontier

Theory 106 supplies the first exact answer to a question left open by the
unification: arranging operations in a complex can carry mathematically
operative information in the **space of admissible arrangements**, not only
in the evaluated object.  A relative strategy handle remembers an alternative
that purification deletes; monodromy turns that memory into an integral
obstruction; completion, factorization, and geometric response read different
parts of it.

The strongest next targets are:

1. prove or refute (106.10)--(106.11) for all `n`, with an `n=14` hostile
   control and a genuine root-forgetting collapse test;
2. replace the simplicial boundary model by a regular relative strong-core
   theorem, then an incidence-category carrier with attachment sidecars;
3. lift the handle law from rank-one signs to nonabelian and derived local
   systems;
4. construct one explicit condensed representable and compare its finite
   quotient sections before solid or perfectoid claims;
5. let the recursive grammar search for relative-handle decompositions in the
   full global atlas, retaining every alternate core and failed attachment;
6. test whether the same handle/connection mechanism supplies new local
   progress on the Kähler, Floer, path-integral, and Work2 higher-cell ports.

The governing rule remains: freeze evidence, not ontology.
