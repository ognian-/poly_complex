# Theory 249 FilteredSPC: bounded mathematics and formal kernel

Status: **advisory packet for main-agent adjudication**, 2026-09-23. No atlas,
grammar, manifest, benchmark, or source promotion is made here. The finite
module result below is proved mathematically; its algebraic finite core is
kernel-checked in `env-lean/EnvLean/FilteredSPC249.lean`. Client calculations
are receiver-local exact examples, not formalized general Hensel or HPL
theorems. `automatic_promotions = 0`.

## Baseline and exact scope

The campaign plan pins baseline commit `d14b34c0554c6759b9b65bfc15932b0b74a807f9`,
atlas digest `9957e36f852ec1e1413b2b7500557f602d18d16f537f29d79c5917483a201811`,
grammar digest `d32f8cbf107591a41ce6e1ff9ac1579216e1733586df9ac7ea3c8bffc3920d77`,
and benchmark-v26 digest `98058a1689535c6bd946a18d0119b66413e340b4d65e549781c4a6b824240e10`.
This bounded pass saw repository HEAD `b8584fc37a9dd23ccbedc0bcd3690ac9b7956c15`
after the blind-sentinel phase; it did not change the pinned semantic baseline.
The handoff digest is independently confirmed as
`65dff89d7643ffba53b3434e343d438305e4e55e0e5fc5be0ac1dbc2666bbabb`.
Its pinned Navier–Stokes manuscript remains methodological inspiration only;
no conditional PDE estimate is used below.

The scope is **integer-indexed filtered abelian groups/modules with a finite
typed degree-zero dependency graph**. A real-indexed variant works with a
uniform positive real gain and the corresponding ceiling bound. Neither
arbitrary filtered categories nor native geometric filler claims follow.

## Finite-target compiler theorem

Let `X = ∏_{v∈V} X_v`, where `V` is finite, carry a decreasing subgroup
filtration `F^r X` for `r∈ℕ`, with `F^0 X=X`. Let `B⊆X` be the specified
admissible domain. Consider

`x = b + D₀x + R(x)`.                                               (1)

The **horizontal certificate** consists of a finite topological order on the
pure same-grade inter-vertex dependency graph and a solved local diagonal
equation at each vertex. Its resulting map `S₀(y)` is required to be the
unique admissible solution of `z=y+D₀z` and to satisfy

`y−y'∈F^r  ⇒  S₀(y)−S₀(y')∈F^r`.                                 (2)

In the additive off-diagonal case, `D₀` is filtration-preserving and its
strictly triangular incidence gives `D₀^m=0` for `m≤|V|` (or a certified
topological block count). Then

`S₀=1+D₀+⋯+D₀^(m−1)`, and `(1−D₀)S₀=S₀(1−D₀)=1`.                 (3)

The diagonal blocks are **not** discarded in obtaining (3): they must be
solved first, or the nilpotence certificate is false. For a nonlinear
acyclic horizontal evaluation, the local solvers and (2) are separate
obligations; (3) is not asserted.

The **return certificate** is a single uniform integer `δ≥1`, with

`x,y∈B`, `x−y∈F^r  ⇒  R(x)−R(y)∈F^(r+δ)`.                       (4)

Set `T(x)=S₀(b+R(x))`; require `T(B)⊆B`. Equations (2) and (4) imply
`T(x)−T(y)∈F^(r+δ)` for admissible `x,y` differing in `F^r`. Choose
`x₀∈B` and a certified starting grade `r₀` such that
`T(x₀)−x₀∈F^r₀`. Define `x_{n+1}=T(x_n)`.

**Conclusion.** For every `n`, `x_{n+1}−x_n∈F^(r₀+nδ)`. At target `A`, any
`N` satisfying `r₀+Nδ≥A` (in particular
`N=max(0,⌈(A−r₀)/δ⌉)`) has

`x_N−T(x_N)∈F^A` and `x_M−x_N∈F^A` for all `M≥N`. If `D₀`
also preserves differences at grade `A` (as it does in the stated additive
off-diagonal case), then
`x_N−b−D₀x_N−R(x_N)∈F^A`.                                 (5)

Thus `[x_N]∈X/F^A X` is a stable, residual-certified finite answer. If
`D₀` is linear, the final residual follows from
`x−b−D₀x−R(x)=(1−D₀)(x−T(x))`; if the horizontal solve is nonlinear,
the analogous residual-transfer modulus must be separately certified.
This qualification is important: a nonlinear horizontal inverse that merely
preserves *input* differences does not automatically control the original
equation residual in an arbitrary codomain metric.

**Proof.** Apply the gain to successive admissible iterates and induct on
`n`. Descending filtration puts every increment after `N` in `F^A`; finite
telescoping gives the stable class. The next increment is the negative of
the fixed-point residual. The linear original-equation residual follows by
the displayed identity and preservation of `F^A` by `D₀`. The uniqueness and
filtration preservation of the finite horizontal solver follow from
`D₀^m=0` and the geometric sum; no infinite series or completeness is used.

**Effectivity guard.** A theorem about classes is not yet an algorithm.
For an actual compiler at target `A`, one must exhibit computable presentations
of the admissible quotients `B_A⊆X/F^A X`, quotient projections and equality,
and terminating implementations of `b,D₀,R,S₀` on them. Gain makes `R`
well-defined on admissible quotient classes; (2) does so for `S₀`. The
compiler must retain the topological-order/local-solver receipt, each return
gain, `r₀`, the target and depth, and the residual check. It cannot infer
these data from a heuristic graph label.

**Separate completion corollary.** Suppose additionally that the filtration
defines a complete, separated linear topology on `X`, `B` is closed, and
every pair of points in `B` has a common starting difference bound
`x−y∈F^c` (for example `B` lies in a coset of `F^c`). Then the iterates are
Cauchy and converge to a unique `x∞∈B` with `T(x∞)=x∞`. Continuity follows
from (2),(4); uniqueness follows by repeatedly improving a difference from
`F^c` to `F^(c+nδ)` and separatedness. For the displayed normalization
`F⁰=X`, one may simply take `c=0`; the explicit bound matters for shifted
or unbounded index conventions. Without completeness this asserts
only compatible quotient classes, not an element of `X`; without
separatedness only uniqueness modulo `∩_r F^r`; without the common starting
bound it proves uniqueness only within a bounded-difference component.
Analytic convergence, effectivity of an infinite object, and native geometric
realization remain unclaimed.

## Exact hostile controls

1. **Acyclic inter-vertex graph, unsolved diagonal.** One vertex with
   `X=ℤ`, `D₀=id`, `b=1`, `R=0` has no inter-vertex arrow, but the local
   equation `x=1+x` is impossible. A DAG label is not a solver. If the
   diagonal self-edge is included, the graph is visibly cyclic instead.
2. **Near-unit nonlinear squaring.** In `ℚ[[t]]`, `B=1+tℚ[[t]]`,
   `F^r=t^rℚ[[t]]`, `R(z)=z²`, take `x=1+t`, `y=1`. Then
   `x−y=t∈F¹`, while `R(x)−R(y)=2t+t²∈F¹\F²`. Multiplicative
   filtration by itself supplies no one-grade difference gain.
3. **Zero-gain return.** On `B=tℚ[[t]]`, `T(x)=x+t` preserves `B` and
   differences exactly, but starting at zero gives `x_N=Nt` and
   `x_N−T(x_N)=−t∉F²` for every finite `N`.
4. **Positive but nonuniform returns.** Regard
   `X=∏_{n≥1}ℚ[[t]]` as a *single* module vertex and set
   `F^r={ (z_n): v_t(z_n)/n≥r for every n }` for real `r≥0`.
   The return `(Tz)_n=t z_n` gains `1/n>0` in coordinate `n`, but no
   uniform `δ>0`. For `x₀=(1,1,…)`, the `N`th increment has valuation
   `N/n` in coordinate `n`, so it never belongs to `F¹` at finite `N`.
   This is a counterexample to replacing uniform gain by pointwise positive
   gain even with a singleton typed vertex set.
5. **Multiple-root Hensel hostile.** `x²=t` has no root in `ℚ[[t]]`:
   a square has even `t`-adic valuation, whereas `t` has valuation one.
   The derivative at the putative constant root zero is not invertible.

## Two unlike positive clients

**Derivative-frozen Hensel lift (receiver-local exact).** Work in
`R=ℚ[[t]]` and solve `x²=1+t` in the branch `x∈1+tR`. Write `x=1+u`
with `u∈B=tR`; the degree-zero derivative is the unit `2`, so the local
solver gives

`u=T(u)=(t−u²)/2`.

For `u,v∈tR`,
`T(u)−T(v)=−(u+v)(u−v)/2∈F^(r+1)` whenever `u−v∈F^r`.
Starting at `u₀=0` has `r₀=1`, `δ=1`. The first three iterations are

`u₁=t/2`, `u₂=t/2−t²/8`,
`u₃=t/2−t²/8+t³/16−t⁴/128`.

Hence at `A=4`, `(1+u₃)²−(1+t)∈t⁴R` and the branch is uniquely determined
modulo `t⁴`. Completeness/separatedness of `ℚ[[t]]` separately gives the
unique formal root in `1+tR`. This is a Hensel-style fixed-derivative
iteration, **not** a claim of quadratic Newton rate or of the general
Hensel theorem.

**Two-term chain homological perturbation (receiver-local exact).** Over
`R=ℚ[[t]]`, let `C₁=R e⊕R a`, `C₀=R f⊕R b` and `d(a)=b`, `d(e)=0`.
The retract `H₁=R e`, `H₀=R f` has inclusion `i`, projection `p`, and
`h(b)=a`, `h(f)=0`, satisfying `dh+hd=id−ip`, `hi=ph=h²=0`.
Perturb by `Δ(e)=t b`, `Δ(a)=t b+t f`, with `Δ|C₀=0`. Thus
`D=d+Δ` satisfies `D²=0` (the complex has no degree two or minus one),
and `hΔ` raises `t`-adic grade one. The corrected inclusion solves

`z=e−hΔ z`, giving `z=e−t/(1+t) a`.

Direct substitution gives `D z=−t²/(1+t) f`; this is the transferred
reduced differential on the displayed generator. At target `A=4`, the finite
compiler gives `z₃=e−t a+t²a−t³a`,
`D z₃≡(−t²+t³)f (mod t⁴)`, and the contractible `b` component is
`−t⁴b`, hence zero in that quotient. All contraction and square-zero
identities are checked in this explicit two-term receiver. This calculation
does **not** promote a general HPL theorem, nor does the Lean kernel prove
chain-map transfer for arbitrary contractions.

## Resonance and Maurer–Cartan negatives

For the vector field `ẋ=x`, `ẏ=2y+c x²` over characteristic zero, the
homological eigenvalue of `x²∂_y` is `2·1−2=0`. Under
`Y=y+a x²`, one gets `Ẏ=2Y+c x²`; the coefficient `c` is unchanged.
The degree-two resonant monomial is retained normal-form residual, not a
term the horizontal solver may divide by zero to remove. There is no claim
about analytic convergence of a general Poincaré–Dulac transformation.

Likewise, in the completed dg Lie algebra generated in degree one by `a`
and degree two by central `b`, with `d=0`, `[a,a]=2b`, the first-order
Maurer–Cartan term `t a` has curvature `t²b`. A correction starting at
order `t²` cannot cancel its degree-two coefficient because `d=0` and
`[t a,t²(…)]` starts at order `t³`. Thus `b∈H²` is an exact obstruction
at grade two. A residual-bearing compiler records it; it cannot output an
exact MC filler. This is an explicit formal obstruction example, not a
general filtered deformation theorem.

## Graph/path kernel and ETP proof-fibre diagnostic

The Lean file also checks a **separate finite weighted-path lemma**. For
`n` ranked vertices, suppose every weight-zero edge strictly ascends a rank
in `Fin n`, while every other edge has positive integer weight. For a typed
path `p`,

`length(p)+rank(source) ≤ n·weight(p)+rank(target)`.

Consequently `weight(p)<A` implies `length(p)<nA`. The proof sums the
per-edge potential inequality. With a finite edge alphabet or effectively
bounded branching, this yields finite target enumeration. The path is kept
as an inductive object, so the theorem identifies no parallel routes.
This combinatorial lemma is not, by itself, a filtered-module fixed-point
theorem: edge weights must be certified against receiver-local difference
filtration, nonlinear hyperedges need their own gain, and target quotient
operations must be effective.

The Matrix–Schubert ETP record has an exact **leading-term well-founded
reduction order**, but this pass found no certified uniform *additive*
filtration on proof dependencies. Raw hop count is not one. The proper
FilteredSPC verdict is therefore **no natural additive-grade instance
certified**, not a false positive compression. A read-only aggregate check
of `evidence/matrix-Schubert-ETP-critical-coherence-v1.json` recovers
`222` fibres, `327` states, `139` edges, `256` complete paths,
`26` multiroute fibres, `34` peaks, and `46` parallel-path comparisons.
Those paths and their whiskered higher cells stay under the existing exact
ETP certificate. Its `1342` omitted-generator hostile is recorded as a
nonzero remainder; this packet did not independently replay its polynomial
reduction. The two-path tame-relation cell likewise retains both ordered
expansions and their distinct peak degrees `2,4`; no common endpoint
licenses their merger. The packed proof-forest SCCs still require external
seed support; a seedless zero-gain cycle is not promoted by contraction.

## Formalization and remaining debt

`./lean-env.sh build EnvLean.FilteredSPC249` succeeds. The module proves:
finite nilpotent horizontal solution and uniqueness; filtration preservation
and return-gain composition; quantitative increments, target residual,
stable tail, and a simple executable depth `A−r₀`; transfer of the solved
residual to the original linear equation; and the finite weighted-path
bound. No `sorry` or extra axiom is introduced. Lean does **not** verify
the completeness corollary, quotient computability for a particular client,
the Hensel/HPL calculations, or a FilteredSPC structure on ETP proof fibres.

Strongest successor frontier: mechanize one quotient-effective adapter
(preferably the displayed Hensel or chain example), then test a genuinely
receiver-local grade/gain certificate on a proof fibre without forgetting
the ordered expansions or higher cells. If only a well-founded reduction
order exists, retain the bounded no-FSPC verdict and use the lossless
weighted-path/DAG view instead.
