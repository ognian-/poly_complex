# Theory 107 -- relative handles, presentations, and guarded support

Status: scoped unified theory for Works 2399--2466. Date: 2026-09-09.

## 1. The relative handle is the smallest useful comparison object

Let `B` be a pointwise-fixed subcomplex of `K`.  The campaign treats

\[
  SM(K;B)=SM(K)[W_B]
\]

as an induced strategy complex, where the allowed Hasse-pair vertices avoid
`B` at both endpoints.  For the cone on a cycle, write

\[
  R_n=SM(t*C_n;C_n), \qquad S_n\subset R_n
\]

for the root-free spine.  For every n >= 3,

\[
 S_n\cong SM(C_n),\qquad
 \operatorname{lk}_{R_n}(r_a)\cong SM(P_{n-2}),
\]

and no simplex contains two roots.  Therefore

\[
 R_n/S_n\cong\bigvee_{a\in C_n}\Sigma SM(P_{n-2}).       \tag{107.1}
\]

This is stronger than the earlier bounded pattern: it gives an all-size
quotient homeomorphism and the mod-four homotopy type.  It still does not
determine the absolute homotopy type of `R_n`.  In the pure sector and
`n >= 4`, the root cones collapse relative to the pure spine; the exceptional
`n=3` case remains visible.

The essential move is not deletion.  It is *relative deletion plus a retained
cofiber*.  The cofiber records exactly what the fixed interface prevents from
being erased.

## 2. Relative topology meets the finite-presentation packet

For a finite free map over a commutative ring,

\[
 A:R^m\longrightarrow R^n,
\]

retain the two-term complex `[R^m -> R^n]`.  Its homology, mapping cone,
Smith data where available, and Fitting ideals are different observers of one
presentation.  A circle with local-system holonomy `H` has cellular boundary

\[
  H-I.                                                   \tag{107.2}
\]

For `H in SL_2`, the scalar determinant defect is

\[
  \det(H-I)=2-\operatorname{tr}(H).                       \tag{107.3}
\]

This makes the bad locus a determinantal support rather than an unexplained
exception.  The faithful integral `Q8` example shows why the presentation is
not the whole semantic object: its Smith packet sees coinvariants, while
simultaneous conjugacy and centralizers see orbit and isotropy.  Abelianizing
would destroy the latter information.

Equation (107.1) and the algebraic cone of (107.2) are not identified.  They
are adapters sharing the pattern

```text
fixed interface -> attachment/local map -> relative defect -> observers.
```

This is the **Relative Handle--Presentation Principle**.  It transfers
questions and proof shapes while preserving the carrier type.

## 3. Incidence and object-per-dimension acquire a precise role

A face poset cannot distinguish parallel incidences.  The category with two
objects and two parallel arrows has a nerve homotopy equivalent to `S^1`,
whereas its posetal shadow is an interval.  Degree, orientation, multiplicity,
and rank-skip paths are consequently first-class sidecars.

This strengthens object-per-dimension: an object attached in dimension `q`
is not specified by rank alone, but by its boundary map to the lower-rank
interface.  A degree-`d` two-cell yields

\[
  \mathbb Z\xrightarrow{d}\mathbb Z,
\]

whose `Z/d` cokernel, prime factorization, Fitting support in `Spec Z`, and
coefficient-field Betti jumps are one typed packet.  Relative dimension says
where the object attaches; incidence provenance says how; the presentation
says what algebraic defect survives.

## 4. Relative GIT supplies a geometric support test

In the native scalar graded-Ga family

\[
  (x,y)\mapsto(x+s y,y),
\]

the infinitesimal action sends `dx` to `y`.  Its cokernel is `O/(y)`, its
zeroth Fitting ideal is `(y)`, and `D(y)` is exactly the minimal-stabilizer
open, where `x/y` is a slice.  The same divisor is simultaneously:

- failure of infinitesimal surjectivity;
- support of the presentation defect;
- stabilizer jump locus;
- boundary of the explicit quotient chart.

The two-jet fixture repeats the pattern with its first-jet coordinate.  The
HN collision fixture has the same local form, but it remains a local model;
the full sourced non-reductive relative-GIT result is available only behind
its reductivity, grading, finite-generation, and family hypotheses.  No
Kähler-moduli conjecture follows merely by recognizing the packet.

## 5. Condensed sections identify the exact limit boundary

On a finite extremally disconnected test object `S`, the honest condensed
group `underline(Z_2)` has sections

\[
  \operatorname{Cont}(S,\mathbb Z_2)\cong\mathbb Z_2^S
       \cong\varprojlim_n(\mathbb Z/2^n)^S.
\]

The transition maps are surjective and finite-cover descent is exact.  The
sign handle acts by `-2`, hence has zero kernel and `(Z/2)^S` cokernel.

But free linearization does not commute with this inverse limit.  The
compatible family

\[
 \mu_n=(n-1)[0]-\sum_{k=1}^{n-1}[2^k]
\]

has unbounded support and cannot arise from the free abelian group on the
limit.  This negative theorem is a structural gain: a condensed or perfectoid
receiver must retain the correct completed/sheaf carrier and may not be
manufactured from levelwise free objects.

## 6. Fold, ETP, EML, and factorization gain a common defect language

Folding two addressed occurrences to one linearizes as

\[
  \mathbb Z^2\xrightarrow{(1\;1)}\mathbb Z,
\]

whose kernel is generated by the difference of occurrences.  ETP keeps the
two proof addresses; an EML tree-to-DAG fold keeps the same occurrence
residual.  This residual is distinct from the EML primitive's analytic first
jet, which is locally surjective on its logarithm domain, and from logarithmic
branch monodromy.  The framework can now say exactly which fold lost sharing,
which map lost rank, and which analytic sidecar still obstructs globalization.

Factorization reads the support of scalar presentation maps; EML supplies
uniform local generators; ETP supplies addressed derivations; the poly complex
supplies incidence and attachment geometry.  Their intersection is therefore
not “all are polynomials.”  It is that each can expose a guarded local map and
retain the residual of forgetting its richer carrier.

## 7. Stabilization makes response local before statistics enter

For an add-one chain map, kernel, cokernel, and cone form a deterministic
response packet.  In one-dimensional Rips `H_0`, the response is a nearest-gap
functional in `{-1,0,+1}` and stabilizes once the threshold neighborhood is
known.  This is a theorem about locality and finite observation.

The prospectively frozen homogeneous Poisson pilot then passed all six of its
tests, but statistics only improve visibility.  They cannot certify a
relation, export translation invariance to an adaptive atlas, or erase a
negative route.  Likewise, reflective search found two true heldouts missed
by the base allocation; score-free native reconstruction, not the score,
promoted the shared Fitting-supported defect.

## 8. Consequence for the global relation complex

The persistent atlas now holds 2,120 nodes, 3,292 edges, 3,194 higher cells,
43,918 proof routes, and 1,562 residual signatures.  These counts matter only
because their typing does: every new edge records carrier, interface, guards,
loss, reflection status, and authority.  Seven positive and nine negative
heldout routes coexist.  Higher cells retain commutation and lane coherence
rather than selecting one destructive derivation.

Theory 107 is not a global completeness theorem.  Its current open frontier
is:

1. absolute homotopy type of the full cone-cycle relative strategy complex;
2. arbitrary higher attaching maps beyond degree and incidence sidecars;
3. classification or canonicity of relative strong-Morse cores beyond trees;
4. a general solid or perfectoid receiver for the handle packet;
5. application of the relative-GIT theorem to a genuine HN/Kahler moduli family;
6. limit theory for adaptive nonstationary global-atlas search;
7. general nonabelian local systems beyond the faithful Q8 fixture;
8. actual Work2 three-fillers rather than the present registry obstruction;
9. global sheaf and branch semantics for folded EML networks;
10. metric and conditioning transport across nonexact folds.

The mature gain is a reusable way to pose these questions: find the local map,
compute its relative defect, identify its support, preserve every typed
sidecar, and only then ask which adapters are faithful or reflective.

Evidence: [Theory 107 certificate](evidence/Theory107-relative-handle-presentation-v1.json).
