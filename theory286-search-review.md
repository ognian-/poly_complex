# Theory286 search — independent algebra, source and checker review

Reviewer: the Hodge/cycles agent, not the completed-algebra author.
Advisory independent reconstruction; `automatic_promotions=0`.
Design frozen before reviewer experiments. Verdict: ACCEPT within the
literal rational receiver and the stated finite/completed distinction.
No mathematical or input-guard correction was required.

## All-degree argument and genuine representations

Independently reconstructed the basis using binary strings ending in e1,
not the author's compositions recursion. Cutting after each e1 gives a
unique positive-weight word. At degree d>=1 there are 2^(d-1) choices,
and including the unit through degree N gives 2^N. The factor (-1)^k
for k signed blocks is necessary and is preserved by concatenation.
This proves the displayed signed completed-algebra identification.

At every output degree, concatenation has finitely many contributions;
the completed multiplication is therefore well-defined. Quotienting by
degrees>N is a two-sided quotient. Evaluation of L_a or R_a at 1 recovers
a, proving actual faithfulness. In column convention R_b R_a(v)=(va)b,
so R_ab=R_b R_a. The wrong-order witness at y1,y2 really has two distinct
weight-three words; a lower cutoff can hide it but cannot change its type.
Left and right actions commute by associativity. Projection intertwines
all these operators because it preserves products, not because the two
matrix dimensions happen to match.

A compatible inverse-limit system reconstructs a unique coefficient in
each degree, proving existence by completeness and uniqueness by
separation. For tensor products the ordered word-pair unit performs the
same detection. The stated rectangular completion has all word-pair
coefficients and finite multiplication at each bidegree. Its diagonal
tower is cofinal: choose max(d,e), not min(d,e). Thus the all-diagonal
separation theorem and the finite minimum-cutoff hostile are consistent.
No other completed tensor topology is being imported.

The coproduct is continuous for this topology: a target rectangle (M,N)
can see only input total degree<=M+N. Its two iterates on y_n both give
the finite sum over ordered triples i+j+k=n, with y0=1. Freeness then
extends the equality to polynomials and continuity to the completion.
This fills the all-degree topological detail; finite tests are companions.

## Literal source agreement and its limits

Read the pinned Markarian TeX directly, post-blind, at the algebra/action,
harmonic-coproduct, universal-Kummer and path-module proof anchors. Its
digest matches the supplied `de1beb8...6120db` pin. The source W uses
complex coefficients; restricting the abstract word algebra to Q does
not assert rationality of the associator, periods or Hodge comparison.

The source writes y_n=-e0^(n-1)e1 and the positive harmonic middle sum.
Replacing y_n by the positive binary block x_n=-y_n changes the mixed
sum to MINUS x_i tensor x_(n-i). At n=2 a copied positive mixed sum is
wrong by 2 x1 tensor x1, not merely a notation change.

On the source's full universal module T_N, its formula is left
multiplication by binary-letter reversal. In particular rev(y2)=-e1e0,
which is not in the original end-in-e1 subalgebra. Letter reversal J maps
that subspace, including its unit, bijectively to the start-in-e1
subspace, and J(vw)=rev(w)J(v) proves the stated conjugacy. Reversing only
the y-block list would not prove it. The dimensions also stay distinct:
W_N has 2^N basis words, whereas the FULL T_N has 2^(N+1)-1. The receiver
does not silently identify them. Here the informal word "corner" means
these explicitly described subalgebras/submodules; no idempotent eAe
construction is used.

The source's Hodge variation, connection, Betti comparison and analytic
double-shuffle theorem are not constructed by this algebraic receiver.
The path-projective-module passage really supplies the reported broader
mechanism, but not executable arbitrary path data. These authority limits
are correctly retained in the proof and advisory record.

## Checker and workload review

The public decoder enforces exact field sets, coefficient Q, literal
integers rather than booleans, bounded numerator/denominator data, word
weights, ordered cutoffs and tensor size. It tests declared degree bounds
against EVERY literal term before using cancellation or zero coefficient
elimination. Thus a cancelled high term or a zero-coefficient high term
cannot evade the advertised literal-bound rule. Right-law support bounds
cover the concatenated product, not just the individual operands.

The sparse matrix code uses column convention and the correct factor
order in every right-law branch. A unit-column witness is a genuine
nonzero polynomial witness. If no unit witness exists, the regular
operator itself is zero by the proved unit-detection property; only
sufficient independent support bounds permit the exact-zero status.
Otherwise the status is partial. Incorrect right orientation is rejected
even when the low quotient matrix happens to vanish. This is a deliberate
semantic guard, not a claim that the small quotient disproved a law.

The nine-job, five-arm workload reproduces the frozen record exactly.
Equal checker calls do not mean equal work; the reported product and
composition counts are honestly separate metrics, not full runtime costs.
The panel is authored, one mathematical family, and not a blind learning
or independent-discovery experiment. Two predeclared feedback calls repair
the stated cutoff and right-order recipes without changing old receipts.

Both author suites passed (10+4 tests). My separately written
`apoly/theory286_search_review.py` rebuilt bases from binary strings and
full operator columns without calling the author's basis, matrix or
composition helpers. It checked six single-polynomial operators, sixteen
rectangular tensor operators, 1,365 signed binary reversal pairs, generator
coassociativity for n=1..8, eleven extra literal-guard hostiles, and two
low-cutoff right-law guards. The complete frozen workload matched.
Watched author file hashes were unchanged before/after these read-only
tests. The JSON records exact pins and runtime outcomes.

Residual: arbitrary completed laws still need all compatible coefficients
or an independently justified finite support bound. A different native
client still needs its own action and separation theorem. This review
does not close a global benchmark gate or authorize automatic promotion.
