# Theory275 — exact solid-source boundary and an orthogonal equation control

Post-blind exact-source/orthogonal advisory packet at baseline
`ed4c5755048c9e8cfd70469de0dff74c7136ebdb`.
`automatic_promotions = 0`. The blind packet was frozen before this read.
The source mirror was read-only: no download, rewrite, or corpus management.

## 1. Actual mirrored source and scope of reading

The source is Christopher Brav and Grigorii Konovalov,
*Beilinson-Parshin adeles via solid algebraic geometry*,
`2403.08472v3`, not a paper by Efimov. The mirrored `main.tex` identifies
the title and authors at lines 4–5 and dates its title page July 2025.

Read the complete 163-line file
`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex`,
SHA256 `ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`,
and the complete short `main.tex`,
SHA256 `d41cebd72c2e431e87a74fb558234c95f3ac1d24af1f9f2f63686d7d99a02a50`.
This was a necessary prerequisite read for new mathematics, not a broad
historical replay or a claim to have read the entire multi-file paper.

## 2. Precisely retained source statements

At `general_solid.tex:15–26` the coefficient base is a **static commutative
ring of finite type over Z**. The derived solid module category has all
limits and colimits and a colimit-preserving tensor; the fully faithful
symmetric monoidal discrete embedding need not preserve infinite products.
In this campaign that base is B=Z[t,(1+t)^(-1)]. It is not the formal
power-series ring A=Z[[t]]. No source theorem is silently re-applied with
the latter as a new finite-type base.

Lines 27–36 give compact generators P_J equal to native solid products of
B, and the product-tensor and internal-Hom formulas. With output index J
and input index I, the latter is product_J sum_I B. Its finite-input-row
shape explains the row orientation used by the new operator construction.
It does not classify every map between the later completed/localized
objects, or every endomorphism of their invisible quotients.

Lines 38–54 (`lem-solid-synth-cmp-obj`) give the fully faithful symmetric
monoidal dual construction from the opposite category of finite-length
complexes of ordinary projectives, allowing arbitrary rank, into compact
solid objects, with generating image. Opposite variance is essential;
this is not an arbitrary algebra-operation-preserving realization functor.

Lines 117–126 (`lem-tensor-vs-prods`) require a compact tensor coefficient
and a family uniformly cohomologically bounded above. The bound is not
dropped when attributing this lemma to the source. Lines 130–139
(`lem-ab6-for-complexes`) give derived AB6 with independently indexed
filtered colimits; the proof uses complete t-structures and exact products
and filtered colimits. Neither this nor the bounded tensor lemma says a
single diagonal filtered colimit commutes with arbitrary products.

The all-object fixed-B product exchange used here remains the local
Theory271 deduction, including its uniform finite-depth argument. The
source's statement is not retrospectively strengthened by that deduction.

## 3. Source versus local new arguments

The native E completion, its reductions and idempotence come from local
Theory266. Compactness of G=R tensor P **in N**, its ordinary section
module M=(A^N)[1/t], and End_N(R)=C[0] come from Theory273, using the
source foundations and actual localization adjunction. The kernel of the
reflector Q is Loc_N(R); the target K of Q is ker Gamma_C. These are two
different subcategories and must not be interchanged.

The compact-source Q-null/finite-R-cell-factorization criterion is the
local Theory274 proof. Its negative rank test uses the actual section
map and a perfect intermediary. Gamma_C is exact and preserves colimits
because R is compact **in N**, but it is not conservative on N. The
derived endomorphism algebra, not merely H^0, supplies the coherent scalar
action. The analogous identity End_{E-local}(E)=Gamma(E)=A[0] supplies
the A-valued finite-row maps before t-localization.

The finite-column ideal, recurrence splittings, complete-unit inverses,
and 1−2L obstruction are Theory275 local constructions and arguments.
They are not theorems quoted from Brav–Konovalov. In particular the
ordinary ring Z_2[[t]] in the obstruction calculation is not automatically
the global section ring of a newly constructed native completion. The
review in `theory275-solid-review.md` checks the actual native maps and
the compactness step needed to pass from ordinary rank to Q-nonvanishing.

## 4. Fresh orthogonal surprise: equations need not survive reflection

The blind ETP question asked whether a proposed adapter reflects the
operations and countermodel semantics of a bounded historical equation
problem. The newly supplied native shift example gives a concrete negative
control for a tempting quotient adapter, without asserting any actual ETP
dataset match.

On G let L delete the first coordinate and U insert a zero first
coordinate. Direct coordinate computation gives

\[
LU=1,\qquad UL=1-e_0\pi_0\ne1.
\]

The defect e_0 pi_0 is nonzero: its section map fixes the first standard
coordinate vector. It factors through R, so Q kills it. Consequently the
induced operators on H satisfy both (QL)(QU)=1 and (QU)(QL)=1. Thus this
quotient action creates an equation that fails for the supplied native
operators. It preserves composition but does **not reflect equations**.
This is a local reconstruction from the shift maps, not a claim in the
mirrored paper.

Moreover, in a finite monoid, ab=1 implies ba=1. Indeed left multiplication
by a has right inverse left multiplication by b, hence is a bijection of
the finite set. From a(ba)=a=a1, injectivity gives ba=1. Thus no finite
monoid can reproduce this particular one-sided-inverse hostile. A finite
search that finds no such countermodel is not evidence of an unrestricted
implication. This proves a bounded-model warning directly; it does not
replay or reinterpret a historical ETP result.

The language here is an associative unital expanded signature with named
operators. No automatic translation to the ETP's selected signature is
provided. A specific historical record, operation-preserving adapter,
frozen old bounds, and changed typed dependency are still required before
the blind reopening can activate. The source's contravariant synthetic
duality supplies no such adapter either. The ETP reopening therefore stays
inactive, now with a concrete equation-reflection falsifier.

## 5. Bounded 2026 corpus challenge: finite trace is a real guard

To run the current-corpus lane rather than only revisit a prerequisite,
screened a bounded set of actual September 2026 mirrored metadata records
for operator/trace relevance and selected Jiaqi Wang,
*A uniform commutator bound in finite von Neumann algebras*,
`2609.16932v1`. The mirror metadata records submission on 2026-09-15.
Read `source/main.tex:48–225`, including the exact main theorem,
method synopsis, and trace conventions; the full proof was not reconstructed.
Pins:

- `../poly-assist/sources/arxiv/2609.16932v1/source/main.tex`:
  `b86db9cdd9f7785f2230120dec7b459b1b47b4a5cf76ffd0fe1174d1920a3a31`.
- `../poly-assist/sources/arxiv/2609.16932v1/source.tar`:
  `73d13995b3f8f530afbaeafb925cbb82348df7b539dfd58bf779ffec58c30cd9`.
- `../poly-assist/sources/arxiv/2609.16932v1/metadata.md`:
  `b6ebc3bcb2a2d67f0776ccbfe3d37e75ad695c138df031d1faec48b4a717d22b`.

At lines 101–110 (`thm:main`) the source states: for a finite von Neumann
algebra with normalized center-valued trace and an element of zero
center-valued trace, there are two elements whose additive commutator is
that element, with a universal bound on the product of their operator
norms relative to its norm. It requires neither separability nor
sigma-finiteness. This is a **source-scoped statement**, not a newly
independently proved uniform estimate. Lines 147–168 describe a high/low
normalized-L2 split, controlled corners, paving with norm convergence, and
measurable central assembly. Lines 171–223 preserve normalized corner
traces, operator norms and measurable decomposition.

The current solid operator receiver has no supplied involution, bounded
operator norm, normalized faithful trace, or finite-von-Neumann realization.
Thus this theorem gives no new native adapter. There is nevertheless a
precise local negative control. The native defect e=e_0 pi_0 equals
[L,U]. Under any proposed multiplicative additive realization into a
finite von Neumann algebra, cyclicity forces the center-valued trace of
the image of e to be zero. If that realization also takes e to a nonzero
positive projection, faithfulness of the normalized center-valued trace
gives a contradiction. The source's zero-trace prerequisite therefore
cannot be waived for a purported positive finite-rank defect.

This conditional trace obstruction is a short local deduction, distinct
from the paper's uniform commutator theorem. It neither says the solid
category has a positive trace nor manufactures one. Integration status:
useful hostile guard for any later finite-tracial realization; no new
operator localization rule, Mellin continuation, ETP adapter, or standing
benchmark discharge. No broad corpus search or download followed.

## 6. Authority and unchanged obligations

This packet verifies the exact local source identity, passages and guards;
it supplies no new external theorem for a standing benchmark. No Hodge
cycle producer, Kähler native arrow, lattice/building globalization,
perfectoid tower/site comparison, effective descent, or ComparisonNerve
is obtained. All 15 standing hard obligations remain open. The solid
operator review and the orthogonal control are advisory local mathematics;
only main-agent receiver-local adjudication can admit their typed deltas.
