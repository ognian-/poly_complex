# Theory 254 — source-pinned wiring packets at their receivers

This is a bounded manual adjudication of selected Batch 007/008 cards over the
frozen Theory253 baseline. The cards select questions; they do not supply
record-to-port bindings. The exact local checkers are
[`theory254_spectral_adjudication.py`](apoly/theory254_spectral_adjudication.py)
and [`theory254_scope_checks.py`](apoly/theory254_scope_checks.py).
`automatic_promotions=0`.

## A finite spectral-gap/Mellin separator

Let `μ=βδ₀+Σᵢwᵢδ_{λᵢ}` be a finite positive trace measure with
`wᵢ>0`, `λᵢ>0`, and `a=min λᵢ>0`. Remove the zero atom and put
`H₊(t)=Σᵢwᵢe^(−λᵢt)`. For `Re(s)>0`, direct integration gives

`∫₀∞ t^(s−1)H₊(t)dt = Γ(s)ζ₊(s)`, where
`ζ₊(s)=Σᵢwᵢλᵢ^(−s)`.

The finite sum `ζ₊` is entire. At every nonnegative integer `n`, the
Mellin continuation has a *simple* pole at `s=−n` with residue
`(−1)^n/n! Σᵢwᵢλᵢ^n`; positivity makes this residue nonzero. Yet the
positive spectral distribution is exactly zero for `0<λ<a`. Thus these
Gamma poles encode short-time heat moments, **not a nontrivial near-zero
spectral tail**. A positive `β` must be projected away: its constant heat
term has no raw Mellin convergence strip at both `t=0` and `t=∞`.

The addressed [Theory253 finite example](theory253-mellin-probe.md) has
`β=5`, gap `a=2`, and residues `3,−7,17/2`; its two occurrences at
`λ=2` still produce simple Gamma poles, not `Γ(s)^2`. The independent
[Theory218 packets](theory218-spectral.json) A and B each have zero mass
`1/6` and positive mass `5/6`, but first positive moments `7/3` and
`5/3`. Their first negative-integer Mellin residues are `−7/3` and
`−5/3`. Both are gapped; neither has the continuous near-zero law of
the [Theory200 circle-cover receiver](theory200-closure-circle.json),
`N(λ)~√λ/π`. Equality of an `L²`-Betti/zero-mass coordinate therefore
does not transport Novikov–Shubin behavior or a determinant.

There is a useful exact necessary condition for an actual bridge. If a
unital trace-preserving `*`-homomorphism intertwines **bounded** positive operators
`φ(Δ_A)=Δ_B`, then `τ_B(Δ_B^n)=τ_A(Δ_A^n)` for every `n≥0`, simply by
functorial multiplication and trace preservation. The A/B first moments
already rule out such an identification between those *control packets*.
This does not rule out an unknown comparison of a native tube operator;
its moments have not been constructed here, and an unbounded tube Laplacian
would require a separately checked affiliated-operator/functional-calculus
comparison. Authority is elementary exact
finite mathematics, not a general Fox-H, contour-transfer, spectral-density,
or `L²`-torsion theorem.

## RDIC trace to planar/tube `L²`: a genuine cospan, not a map

Batch 007 `B007-SD-002` retrieved the already-conditional
`T217-CANDIDATE-04`. Its cited [Theory217 discovery file](theory217-discovery.json)
at lines 68–75 merely lists lineages; the conditional cospan itself is at
lines 37–46, and the receiver is specified in
[the Fuss packet](theory217-fuss.json) and
[spectral cospan](theory217-spectral.json). The existing diffuse
two-colour Hilbert-complex control realizes `β₁=√5/5` and a full *control*
spectrum. It is **not** the Bisch–Jones standard-invariant tube complex.
Native comparison requires the symmetric-enveloping algebra, planar/bar
or tube differential, equality of its canonical trace with the control
trace, and comparison of the positive spectral distribution. These are
four concrete receiver obligations, not consequences of one scalar match.

The moment condition above gives a cheap falsifier once a native tube
operator is supplied. Until then the route is a guarded cospan with no
verified functor; the trace dimension and ordinary chain degree remain
separate as required by psRDIC. Erasing stabilizer/isotropy or replacing
the tube by its principal-graph shadow fails the native-receiver guard.

## Hodge packet: historical residual, existing split returns, open nonsplit map

Batch 007 `B007-SD-007/009` points to Theory244's 49-dimensional local
exceptional edge-pair packet. Read alone, it suggests a missing smooth
Chow lift; that is *stale as a general statement about the split receiver*.
[Theory245](theory245-global-join.md) already constructs actual integral
codimension-two join cycles on selected smooth split octics and proves the
exact root-difference intersection law. Its cross-pair witness has square
`98`, squared projection onto the old 49-dimensional packet `14`, and
positive orthogonal residual `84`, independently rechecked here. It thus
escapes the old packet as an actual smooth split-fibre Chow class. A
different, broader [Theory233 construction](theory233-boundary-bulk.json)
provides 343 explicit primitive plane-cycle classes as a flat algebraic
sub-local-system over an **ordered smooth separated-variable** octic family.
These are distinct special-family routes; neither is a theorem for a
general nonsplit octic.

The live receiver question is a labelled relative algebraic cycle or an
actual cycle-class/nearby comparison across a specified nonsplit
deformation, with rational/integral, deck, thimble, double-locus,
Gauss–Manin, and filtered-period guards retained. The existing
[Theory249 transverse period](theory249-hodge-agent.md) obstructs one
named relift; it does not eliminate all possible cycles. A source on Fermat
linear cycles, [Aljovin–Movasati–Villaflor arXiv:1711.02628v2](../poly-assist/sources/arxiv/1711.02628v2/source/main.tex),
does not give ambient lattice saturation for `(n,d)=(4,8)`: its displayed
sufficient alternatives include prime `d`, `d=4`, or
`gcd(d,(n+1)!)=1`, none of which holds for `d=8,n=4`. This is a
source-scope guard, not a negative Hodge theorem.

The search lesson is concrete: a packet's exact source identity is not
enough to infer its *current* mathematical frontier. A successor and
parallel-route scope check can turn a purported missing construction
into a positive calibration without deleting the old residual. This case
justifies a proposal-only, scope-aware neighborhood question, not an
automatic rewrite or promotion.

## Condensed/filtered-period near-match: two different receivers

Batch 007 `B007-SD-010–013` juxtaposes a condensed finite-free comparison
residual, a Hodge filtered-period residual, a finite jet coordinate, and
grammar record `P3629`. It supplies **no common receiver**. The
[Theory233 solid object](theory233-native-receivers.json) proves that the
specific two-term perfect complex `K(π)=[A⁺→A⁺]` is dualizable, so its
tensor preserves limits in the native stable receiver. The special fibre
has zero differential and two adjacent copies of `A⁺/π`; collapsing it
to one degree is a false underived shadow. This does not furnish a natural
comparison on the benchmark's finite-free generating class, completed
base-change square, or perfectoid tower descent. The later
[Theory238 solid-syntomic packet](theory238-solid-syntomic.json) is another
native selected-object square, still not that benchmark-wide map.

`P3629` is exactly `Theory137Work4710 → Theory137Work4711`, not
`FiniteFreeCondensedComparison → FilteredPeriodComparison`. Its cited
[Theory137 evidence](evidence/Theory137-filtered-motivic-period-theorem-v1.json)
even records `actions_intertwined=false` for the stated branch comparison.
This rejects that **candidate binding**, not every possible future adapter.
A legitimate bridge would first need a common arithmetic family/model,
coefficient category, topology/completion, chain degree, filtration and
monodromy, with two native arrows and a commuting comparison square.
[Saito arXiv:2306.13038v2](../poly-assist/sources/arxiv/2306.13038v2/source/main.tex)
explicitly warns that local logarithmic-D-module cohomology-sheaf matches
need not themselves give the global nearby module; this is a relevant
source-scoped globalization guard, not a ready-made octic adapter.

As a separate *integral* hostile,
[Theory233's geometric DB client](theory233-geometric-db.json) has zero
Betti product but a nonzero Abel–Jacobi two-torsion class. That shows an
extension-aware observer can retain information lost by the integral
Betti product. It is **not** a rational Hodge-period counterexample: the
torsion may vanish after tensoring with `Q`.

## Receipt control and outcome

Batch 008's `B008-SD-001` selects `P10885`, whose declared output sort is
the exact [Theory162 mapping spectral-sequence evidence receipt](evidence/Theory162-mapping-spectral-sequence-v1.json),
not a global theorem or a benchmark output. It is semantically executable
*as a receipt constructor*, with the explicit residual `receipt is not
global theorem`. This verifies that even a valid grammar contact must be
read at its receiver and authority level. Batch 008 is an independent
held-out retrieval exercise for different families, not a second
mathematical confirmation of Batch 007's four questions.

The result is one reusable exact spectral separator, a useful Hodge
supersession correction, and precise conditional/refused bindings for RDIC,
condensed, filtered period and receipt cases. None discharges a standing
benchmark obligation. The next native mathematical moves are a tube
operator with trace-preserving comparison, a continuous-tail/contour
receiver with analytic hypotheses, a nonsplit same-family Chow/period map,
or a common completed solid/filtered-period receiver. The wiring layer has
successfully supplied **manual work leads** here; it has not earned
production execution authority.
