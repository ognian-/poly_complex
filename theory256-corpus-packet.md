# Theory 256 corpus-observatory packet (advisory)

This post-blind read starts from the frozen `theory256-blind-halo.md` at
`bdd38de43f95eeedcafdbf61b3ddf994f2c02c1c`. The two sources below were
already mirrored under `../poly-assist`; that mirror was read-only. These are
method proposals, not atlas maps, and `automatic_promotions=0`.

## 1. Uniform adic descendability as a guarded pro-condensed test

**Primary source.** Anschütz–Mann, *Descent for solid quasi-coherent sheaves
on perfectoid spaces*, arXiv `2403.01951v2`,
`../poly-assist/sources/arxiv/2403.01951v2/source/descent.tex`, SHA-256
`4a6bdcf690acabb718f0a240a0cd0eb702fbe551e2429b424340ecba83ad0639`;
archive SHA-256
`b99f1b86b5560c2184bb5f405fd55990f9f7aea3e6e35b0ab51ffc364879c5da`.
The exact definition and theorem are at TeX lines 1212–1245; the introductory
statement is at 697–703, and the perfectoid hyperdescent theorem is at
647–660.

**Source theorem and mechanism.** For an adic morphism of adic analytic rings
`A -> B`, *adic descendability* means that, for an ideal of definition `I`,
every `A/I^n -> B/I^n` is descendable with an index bounded **uniformly in
`n`**. The paper's theorem says that modules descend along the completed
analytic-ring map `hat(A) -> hat(B)`: `D(hat(A))` is equivalent to the
totalization of the Čech nerve of `hat(B)` over `hat(A)`. Completion of compact
generators is material to the proof; the authors explicitly warn that the
same reduction is not available for ordinary `D_solid(A)` in general. The
separate perfectoid result is hypercomplete `v`-descent for almost completed
solid sheaves, with its stated finite transcendence-degree hypothesis for the
affinoid comparison. No theorem here says that *arbitrary* termwise finite
inverse systems or ordinary graph cochains automatically satisfy this descent.

**Exact receiver mismatch.** Theory 143 proves a finite-free graph-cochain
comparison and a Mittag–Leffler `p^r` tower
(`theory143-condensed-finite-free-exactness.md`,
`theory143-padic-branch-base-change.md`). Its P4671 grammar production has
`FiniteFreeGraphComplex, CoefficientMap -> CondensedBaseChange` at
`atlas-deltas/theory143/grammar.jsonl:169`. Theory 179's
`T179-RESIDUAL-26` (`atlas-deltas/theory179/atlas/residual_signatures.jsonl:26`)
merely asks to reconnect a *locally finite unbounded Koszul comparison* to
condensed descent; it is an open residual, not a declared receiving port.
Neither paper nor existing record provides the exact functor from those graph
or Koszul complexes to `D(hat(A))`, an adically descendable map, compatible
completed tensor/truncation maps, or a `lim^1` comparison for the unbounded
totalization. The paper supplies a **uniform-descent guard and candidate
receiver category**, not that missing functor.

**Cheapest probe/falsifier.** First instantiate one specified adic ring and
uniformly descendable cover (e.g. a finite faithfully flat cover over a
`p`-complete base), and an actual finite graph cochain complex; compare its
mod-`p^n` finite-free base-change square with the paper's completed Čech
totalization, including the naturality square. Then replace the complex by a
declared degreewise finite-free, unbounded locally finite model and check
whether completion commutes with its chosen truncation tower; exhibit or rule
out a `lim^1`/product-versus-direct-sum defect. Failure of the latter blocks
the Theory 179 extension without harming the finite-free Theory 143 result.
The choice of ring, cover, coefficient site, and actual receiver functor must
be recorded before claiming a positive comparison.

**Authority/nonclaim.** Source-verified method; conditional receiver question.
This source was already mentioned in earlier corpus intake, so this is a
historical *reopening under a sharper receiver question*, not a newly found
theorem or a discharge of the condensed-perfectoid benchmark.

## 2. Exact Fermat-line residue periods as an orthogonal octic control

**Primary source.** Movasati–Villaflor Loyola, *Periods of linear algebraic
cycles*, arXiv `1705.00084v3`,
`../poly-assist/sources/arxiv/1705.00084v3/source/main.tex`, SHA-256
`216adda7f54bf1fbf4fe74b8bbf46d1c6329ec2243f9336b987261e1e22cd609`;
archive SHA-256
`0d66e156a5e71cdf3c5ced7333abdf4fb1a751325b2be9b0c9eed1bafbf7cb4b`.
The primary formula is Theorem `14out2016`, TeX lines 385–409, and its
variational-Hodge consequence is Theorem `27.03.17`, lines 420–455.

**Source theorem and scope.** For a Fermat hypersurface of even dimension
`n` and degree `d`, the theorem computes the normalized residue-form period
over an explicitly rooted linear `P^{n/2}`. It is zero unless each paired
exponent sum is `d-2`; otherwise it equals an orientation sign times an
explicit `2d`-th-root-of-unity monomial divided by
`d^(n/2+1) (n/2)!`. In the directly relevant **surface** case `n=2,d=8`,
the denominator is `64` and the paired exponent sums are `6`. The paper's
variational result includes `(n,d,m)=(2,8,-1)` for two disjoint lines,
on a Zariski-open subset of the two-line locus; the authors warn that this
open subset need not contain the Fermat point. It does **not** include the
octic-fourfold case `(4,8,m)`.

**Exact receiver mismatch.** Theory 243 identifies a cohomological
minus-one local sector with the Fermat octic surface after a Tate twist and
constructs a 49-dimensional line packet plus a 48-dimensional rational-Hodge
line complement (`theory243-orthogonal-candidate.md`). It also has a local-ray
period frame (`theory243-period-frame.md`). The paper gives a source-normalized
period row **on the surface's actual lines**; it does not construct the
branch/orientation-fixed rational map from local rays through a semistable
model to exceptional Chow cycles, nor settle its kernel, double-locus, or
2-primary defects. Matching cyclotomic period values or Grams cannot replace
that map. This source was already surfaced in Wave 33, so the proposed gain is
a bounded exact calibration, not source novelty.

**Cheapest probe/falsifier.** Choose one labelled pair of Fermat octic-surface
lines and a monomial residue form with paired exponents summing to six;
calculate the `1/64` cyclotomic period using the paper's orientation and root
convention. Compare the corresponding character support with the Theory 243
49-line packet. Repeat with one exponent pair failing the six-sum condition;
the source predicts period zero. Only after fixing the independent local-ray
orientation, half-step root labels, Tate twist, and a same-family nearby-cycle
map should one compare the result with the local `J_mn` frame. A mismatch in
that controlled row would falsify the proposed calibration; agreement still
would not produce a geometric cycle-class map.

**Authority/nonclaim.** Source-verified formula and historical/orthogonal
Fermat-surface control; conditional adapter hypothesis only. No global Hodge
claim, no octic-fourfold variational theorem, and no native local-to-global
period/Chow comparison follows.

## Bounded no-op and handoff

The mirrored sources inspected here provide no complete-factor producer for
the Lucas `TypedPacket` input and no direct map for the other standing
benchmark clients. Do not infer either from the appearance of the name
“Lucas” in the solid-descent paper (it names a cited author, not the
factorization builder). The smallest potentially productive manual follow-up
is the uniform-adic receiver instantiation in §1; §2 is an independent exact
period calibration. Both remain proposal-stage until receiver-local checks.
