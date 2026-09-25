# Theory265 — independent receiver review and frozen request instances

Reviewer role: the Theory265 solid-lane author, now reviewing Hodge and
statistical-input work. This is independent mathematical reconstruction and
new-instance checking, **not blind discovery**. The reviewer read the Hodge,
input, and AC native implementations, and wrote the solid implementation.
The new search implementation `apoly/theory265_search.py` was not read.
No atlas, grammar, manifest, or commit is changed by this packet.
`automatic_promotions = 0`.

## Mathematical review

**Semistable surface: accepted in its named local receiver.** In the conifold
xy=uv, blowing up (x,u) has charts x=ua,v=ay and u=xb,y=bv. Each ambient
chart has three independent coordinates, and R becomes their product. The
four old component labels become two triangles using the diagonal joining
the chosen component to its opposite. The exceptional P1 is a curve, not
a new component of the central surface. Thus each of the 64 node-pair
squares contributes one edge and two triangles: 36 vertices, 96+64 edges,
128 triangles. The product graphs each have b1=8−6+1=3, so Künneth gives
(b0,b1,b2)=(1,6,9). This independently explains the native ranks (35,119).

The ordered global construction is compatible: before its local node pair
is resolved, the first incident component produces that small resolution;
afterwards each remaining component is Cartier in the regular total space,
so subsequent blowups there are identities. The order need not be invariant
under the inherited involutions. The manuscript explicitly avoids claiming
such equivariance or identifying dual-complex cohomology with fibre
cohomology. An additional order, `(5i+7) mod 36`, gave first diagonal [2,12]
and the same f-vector, ranks, and Betti numbers by exact boundary matrices.

**Monodromy/regulator detector: accepted with source-scoped foundations.**
At the addressed quotient nodes, the involution preserves the annular
orientation. Hence the vanishing-cycle image lies in the even eigenspace;
commutation with monodromy then forces N=0 on the odd eigenspace. On the
whole product H2, the odd-odd projector annihilates N by the tensor-sum
formula. The graph of the reciprocal isomorphism is nonzero on the
four-dimensional odd piece. Thus its projected class cannot be in Im N;
this is stronger than merely being nonzero in Ker N. Trace/pullback degree
64 carries the detector to the plane product without assuming trace
injectivity on all classes. The R-unit branch increment multiplies this
flat algebraic class; no finite jet is being used to infer an all-order
analytic statement.

The reviewer independently read Sasaki's mirrored source section lines
342–504, including the primitivity/admissibility statement, the
N:H_lim(Q(p))→H_lim(Q(p−1)) receiver, Proposition `cd for sing` and Corollary
`Cor for sing`. The required alternative p≥d holds for p=d=2,n=1. The
source's vanishing-residue limit formula is not used for this nonzero
boundary. Only this section was reread, not the whole source. Foundational
LMHS/regulator comparison remains source-scoped; this review is not an
independent proof of those foundations or an octic-join construction.

**Statistical coinput: accepted.** For a positive finite exponential family
restricted by θ=Lη, likelihood ratios within a statistic fibre are constant
on an open η-domain iff L^T(T_x−T_y)=0. Thus equality classes of projected
features give the coarsest deterministic sufficient statistic, even when L
is rank deficient. Positive reference masses are essential; rank deficiency
does not imply preservation of the ambient Fisher matrix. The code verifies
ordered support/carrier equality and all feature/tangent dimensions before
using zip; no truncation-induced false equality was found. It retains the
conditional law. Its theorem concerns all η, whereas the native covariance
calculation at η=0 supplies an exact equivalent test under positivity.

## Scope repair and follow-up producer

One authority ambiguity was reported to main: the generic `detector` checks
PN=0 and Pv≠0, which proves a nonzero **linear cokernel** class. It does not
check nilpotency, geometric monodromy, an invariant branch increment, Hodge
type, or admissible regulator origin. Main added this distinction explicitly
to the result authority. This was a scope clarification, not a false
mathematical identity or an unresolved blocker. The named geometric surface
receipt has its separate geometric argument.

After the 12-instance freeze, main added `produce_detector(matrix,vector)`.
This is a new feedback intervention, not a retroactive change to the frozen
supplied-detector question. Its RREF is performed on N^T; every free column
gives a kernel basis row, so the resulting row span is the full left
annihilator. The code checks agreement with the augmented-rank criterion.
For invertible N it supplies one zero row to meet the nonempty native
detector schema; that row spans the zero annihilator and is not being claimed
as a linearly independent basis. No algebraic or guard defect was found.

Five separate follow-up probes covered zero, invertible, rank-one inside-
image, rank-one outside-image, and the frozen incomplete-detector example.
For N=[[2,4],[3,6]], the produced row [-3/2,1] detects [2,4] by 1 and kills
[2,3]. For I265-06 the produced rows are [0,1,0],[0,0,1], detecting the
same vector by [0,7]. The original supplied row still returns [0] and must
remain inconclusive. Bare detector output intentionally keeps that generic
zero-result rule; stronger completeness follows only from the producer's
provenance and theorem.

## Frozen questions and independent outcomes

The frozen files are `theory265-independent-questions.json` and
`theory265-independent-questions-key.json`. They contain actual JSON
operands and hand-derived expectations, frozen before these instances were
executed. There are twelve request rows but **eleven mathematical families**:
I265-01/02 deliberately use the same data at different checker budgets.
Neither the budget companion nor generated receipts are independent
training examples. Native sort/name adapters may be supplied by main, but
the frozen operand values and expected mathematics must not be altered to
fit a search result.

- Four statistical requests: rank-deficient producer success, one-checker
  partial of the same two-node request, reversed-support rejection, and an
  absent parameter-chart input that must not be invented.
- Three supplied-detector requests: nonzero detection, zero/inconclusive
  detection despite an independently nonzero cokernel class, and a false
  left-annihilator guard.
- Two nondefault denominator families: p=3 with t-direction growth only,
  and p=5 with growth in both indices.
- One named semistable surface request at t=−2 with unit R^(−3).
- Two native stable-AC null-word requests: a literal valid free-group
  witness and the same factors paired with a false target word.

Ten direct native instance checks matched the frozen key. The one-checker
search-budget partial I265-02 and missing-name resolution I265-04 are
intentionally left to the main search runner: the reviewer did not execute
or inspect search. For the six-point statistic, the independently predicted
restricted Fisher matrix is [[47/16,47/8],[47/8,47/4]], while restricted loss
is zero and ambient loss rank is one. The negative-unit surface has boundary
push coefficient −192. The valid AC introduction has target
[[1,2],[2],[3,−1]] and exactly three atomic moves. All three hostile native
inputs were rejected for the expected mathematical guard.

No critical mathematical blocker was found in the reviewed scope. Remaining
obligations are the explicitly separate geometric/source foundations,
arbitrary nonstationary or solid-object identifications, and the octic join;
the generic detector and these bounded native requests do not discharge
them. Main remains responsible for authoritative integration.
