# Theory258 — supplied-input finite constructors and a corrected fold section

Baseline: `dc82908204e6f6958f482cb10d36b84745a2721a`. This is the bounded
constructor lane. It did not receive the Theory258 blind questions or key.
The main campaign owns adjudication and atlas/grammar authority changes.
`automatic_promotions = 0` throughout.

The advance over Theory257's finite native checkers is an executable map from
fully supplied mathematical data to newly calculated objects: complete
witnessed quotient relations or operations; integral kernel complexes and
inclusions; rational homology complexes with actual SDR maps; positive rational
transports or negative cuts; and finite affine lift fibres with torsor maps.
No record ID, source proximity, acceptance flag, or source schema stands in
for these inputs.

There are five primitive mechanism families. The additional fold-retraction
helper composes two of them; it is not counted as an independent sixth family.
The general arguments below are receiver-local mathematical derivations;
runtime receipts are exact finite computations, not formal proofs.

## Interfaces and scope

`apoly/theory258_constructors.py` exports `construct(kind, payload)`. JSON
objects have exact field sets. Integers exclude booleans. Rational scalars are
integers or strings such as `"-2/3"`, never floating-point approximations.
Matrices are row-major; `boundaries[d-1]` is `C_d -> C_(d-1)`. Empty dimensions
are represented by the explicit ranks, including a degree-zero rank for the
zero complex. Every chain is checked for the actual equation `d²=0`.

| Kind | Required supplied inputs | Constructed output |
| --- | --- | --- |
| `quotient_descent` | `quotient`, `target_size`, closed `operation` table | Complete relation with representative-pair fibres; an operation exactly when every fibre is single-valued; otherwise an explicit congruence defect |
| `signed_chain_fold` | Integral `source` and `target` chains; degreewise `targets` and unit `signs`; `coefficient="Z"` | Actual kernel ranks, boundary matrices, inclusion matrices, fold matrices, chosen fibre bases |
| `rational_chain_contraction` | `ranks`, `boundaries`, `coefficient="Q"` | Homology representatives, projection, inclusion, contracting homotopy, rank decomposition |
| `rational_hall_transport` | Nonnegative rational `left`, `right`, and finite `support` | Exact nonnegative edge weights recovering both marginals, or a negative Hall cut and partial flow |
| `finite_affine_lift` | Source/target cyclic moduli, integer matrix, rhs, explicit enumeration budget | Image, kernel, entire lift fibre, chosen origin and kernel-to-fibre bijection; or exact image obstruction; or budget stop |

Each chain object, including nested fold source and target, has exactly
`ranks`, `boundaries`, and `coefficient`. Fold payloads also have the outer
`coefficient`. All fold columns must map to one signed target basis vector;
collapsed/zero columns and coefficients other than ±1 are outside this
constructor. Degreewise surjectivity is required onto the explicitly supplied
target, not inferred by replacing that target with its image.

Envelope outcomes are `constructed`, `obstructed`, `rejected`, and
`budget-stop`. Malformed data are rejected. Mathematical postcondition failures
are internal errors and are not swallowed or reclassified as obstructions.
A failed scalar quotient may still return `constructed` for the explicitly
different relational receiver; `operation=null` and the congruence defect
prevent that branch from masquerading as functional descent.

## 1. Witnessed quotient construction, with the Theory257 correction retained

For a surjection `q:X->Y` and a binary operation `m` on the supplied finite
set `X`, define

\[
W_{ab}^{c}=\{(x,y):q(x)=a,\ q(y)=b,\ q(m(x,y))=c\}.
\]

The constructor iterates each source pair exactly once, so the nonempty sets
`W_ab^c` partition `q^-1(a) × q^-1(b)` and supply the complete relational
direct image. Their union retains all `|X|²` addressed representative pairs.
The target relation is functional exactly when `q(m(x,y))` is constant on
each representative-pair fibre. Surjectivity makes every such fibre nonempty.
In that case its sole output defines the unique descended operation. In the
other case the constructor returns two source pairs in one input fibre with
distinct outputs, an exact failure of congruence.

This uses [Theory257 K1](theory257-portable-kernels.md), including its correction
to the older [relational transfer source](relational-residual-transfer-theorem.md):
the unsaturated square is lax in general; it is not unconditionally equal.
The old source sentence is not silently reinstated by reading its finite data.

Native binding: `/models/1` of the pinned relational-transfer archive supplies
`F7/{±1}`. All computed witness fibres are compared literally with the native
packets. Inputs `([1],[1])` have outputs `[0,2]`, with four source pairs.
A fresh `Z/6 -> Z/3` addition instance constructs the actual `3×3` addition
table. The latter is a changed finite input, not a new source theorem.

## 2. Signed integral fold kernels, not merely fibre ranks

Let `q_d(e_s)=σ_s e_t`, where `σ_s∈{±1}` and every target basis vector occurs.
Choose one `b_t` in every fibre. The vectors

\[
k_s=e_s-\sigma_s\sigma_{b_t}e_{b_t}\quad(s\ne b_t)
\]

form an integral basis for `K_d=ker(q_d)`. They are in the kernel since
`σ_b²=1`. For any kernel vector its coefficients at the nonbase indices
uniquely determine the base coefficient by the signed zero-sum condition;
this gives both spanning and independence. The same argument works over a
commutative ring with these units, but the executable receiver is explicitly
integral. It does not silently switch its coefficient category.

Let `I_d` be the basis inclusion, and `r_d` select the nonbase coefficients.
Then `r_d I_d=1`. This selector need not be a chain map on the whole source.
Only after verifying the supplied square

\[
q_{d-1}d_C=d_Dq_d
\]

does `d_C I_d` land in `K_(d-1)`. Consequently

\[
\delta_d=r_{d-1}d_C I_d,\qquad I_{d-1}\delta_d=d_C I_d
\]

constructs the actual kernel differential. Injectivity of `I` and `d_C²=0`
give `δ²=0`. The code independently checks the displayed matrices. Degreewise
rank conservation is `rank C_d = rank D_d + rank K_d`. The kernel submodule
and restricted differential are independent of the chosen fibre bases;
the basis matrices and graded splitting are not canonical.

This extends the executable content of [Theory257 K3](theory257-portable-kernels.md).
The native client is the actual factor-coordinate star-to-interval chain map
in [Work199](work-199.md), extracted by parsing the four literal matrices in
`_factor_coordinate_chain_map` of the pinned Python source. No Sage function
or old gate is executed. The original source matrices are

\[
d_C=\begin{pmatrix}-1&0&0\\0&-1&0\\0&0&-1\\1&1&1\end{pmatrix},
\quad d_D=\binom{-1}{1},
\quad q_0=\begin{pmatrix}1&1&1&0\\0&0&0&1\end{pmatrix},
\quad q_1=(1,1,1).
\]

The new constructor returns `K_0=Z²`, `K_1=Z²`, `δ_1=-Id`, and the actual
inclusion matrices. A deliberately noncommuting sign change is rejected.
The parallel-edge-to-interval control instead returns `K_0=0`, `K_1=Z`:
kernel ranks do not imply kernel acyclicity. No general TL collision theorem
or arbitrary topological quotient claim is made.

## 3. Rational chain contraction and rank conservation

For each finite-dimensional rational chain group choose

\[
C_d=B_d\oplus H_d\oplus L_d,\qquad
B_d=\operatorname{im}d_{d+1},\quad
B_d\oplus H_d=\ker d_d.
\]

Gaussian elimination chooses an independent set of actual incoming boundary
columns for `B_d`, extends it by kernel vectors to choose `H_d`, and uses the
standard basis vectors at outgoing pivot columns for `L_d`. These outgoing
pivots are exactly those used to choose the next group's incoming boundary
basis. Thus `d:L_(d+1)->B_d` identifies those chosen bases, without an
unproved solver call or a presumed contracting homotopy.

Take `i:H->C` to be inclusion, `p:C->H` the component projection, and let
`h:C_d->C_(d+1)` invert `d` on `B_d` and vanish on `H_d⊕L_d`. On the three
summands separately,

\[
pi=1,\qquad 1-ip=dh+hd,\qquad h^2=hi=ph=0.
\]

Both `i` and `p` are chain maps to the zero-differential homology complex.
The implementation constructs all these matrices and checks every equation,
including the zero-dimensional cases. It also retains the decomposition
matrices and

\[
\dim C_d=\operatorname{rank}d_{d+1}+\dim H_d+
\operatorname{rank}d_d.
\]

Summing with alternating signs gives the Euler conservation law. None of the
chosen representatives or SDR maps is asserted natural or canonical.

The native coefficiented `P1` input comes from the actual archived ranks and
boundaries in [Work2154](exceptional-p1-coefficient-recovery.md). The constructor
recovers `H=(Q,0,Q)` and, in particular, `h_0=(0,-1)`, `p_0=(1,1)`,
`i_0=(1,0)^t`. It does not recover a scheme, line bundles, or an intersection
pairing. A hostile `Z --2-> Z` becomes acyclic after explicit rationalization,
with `h=1/2`; its integral `Z/2` homology is not preserved. A payload claiming
integral coefficients is rejected by the rational constructor.

## 4. Positive rational transport or an exact negative cut

The [finite Hall–Farkas theorem](hall-farkas-receiver-theorem.md) supplies the
general argument. Necessity of `a(A)≤b(N(A))` follows by summing nonnegative
supported weights. For sufficiency, use source-to-left capacities `a_i`,
support-edge capacities equal to total mass `M`, and right-to-sink capacities
`b_j`. Deterministic breadth-first augmenting paths perform exact rational
max-flow. The usual shortest-augmenting-path termination bound is
combinatorial; no floating convergence assumption enters.

If the flow value is `M`, residual reverse support capacities give the output
weights, and both marginals are rechecked coefficientwise. Otherwise let `A`
be the reachable left vertices in the final residual graph. Since total flow
is less than `M`, a support edge from a reachable left vertex cannot be
saturated at capacity `M`. Hence the reachable right vertices are exactly
`N(A)`. The cut has capacity

\[
M-a(A)+b(N(A))=\text{flow value}<M,
\]

so the returned slack is exactly `flow value-M<0`. This is a certificate about
the supplied support and marginals, not about all possible supports. Zero
mass is handled directly by the zero flow.

Native positive input `R00` supplies
`a=(1/4,3/4)`, `b=(2/3,1/3)` on the complete `2×2` support. The actual output
weights in row-major order are `(1/4,0,5/12,1/3)`. The native hostile connected
support `{(0,0),(1,0),(1,1)}` with
`a=(2/3,1/3)`, `b=(1/3,2/3)` returns `A={0}`, `N(A)={0}`, slack `-1/3`, and
max-flow `2/3`. Linear component balance does not discharge positivity.
Neither transport uniqueness nor canonical coupling is claimed.

## 5. Finite affine fibres, with well-definedness before enumeration

Let `A=∏ Z/s_i`, `B=∏ Z/t_j`, and let the supplied integer matrix `M` have
the corresponding shape. It defines a homomorphism exactly when
`t_j | M_ji s_i` for every pair of cyclic generators. This guard is checked
before any search. Within the explicit enumeration budget, the constructor
computes the image, kernel, and every solution of `M x=b`.

If there is no solution, the target residue is absent from the complete
computed image. If `x0` is one solution, `x↦x-x0` gives a bijection between
the fibre and the kernel, with inverse `k↦x0+k`. The code returns that actual
bijection. The lexicographically chosen origin is a computational convention,
not an intrinsic pointing of the affine fibre.

The pinned [normalization source](apoly/normalization_obstruction.py) at
Work1332 supplies both `2x=0` and `2x=1` over `Z/2`. The first has two lifts;
the second has none, despite the same two-element homogeneous kernel.
A fresh product-group input `Z/4×Z/6 -> Z/2×Z/3`,
`(x,y)↦(x+y,y)`, with rhs `(1,2)` produces four actual lifts. This validates
genuinely product-group input, not just a single cyclic lookup. If the source
cardinality exceeds the budget, no nonexistence claim is made; the receipt
names the required cardinality and reopening condition. General Chow
cycle-class image membership is outside this finite receiver.

## 6. A real composition: correcting a section using the computed kernel

`rational_fold_retraction(payload)` first constructs the integral signed-fold
kernel and explicitly extends scalars to `Q`. It then consumes that actual
kernel as the next constructor's input. If its homology is nonzero, the
short exact sequence of complexes shows that this supplied surjective fold
cannot be a rational chain-homotopy equivalence. The returned residual is
the nonzero kernel homology with cycle representatives, scoped to this map.

If the kernel is acyclic, its computed contraction satisfies
`δh+hδ=1`. Choose a graded section `s` of `q`, using the signed fibre bases.
It is not presumed a chain map. Its error

\[
e=d_Cs-sd_D
\]

lands in the kernel because `q e=d_D-d_D=0`. Write `e=I e_K`, using the
kernel inclusion `I` and the selector `r` only on this known kernel-valued
error. Since `d_C²=d_D²=0`,

\[
\delta e_K+e_Kd_D=0.
\]

Now define

\[
s'=s-Ih e_K.
\]

Then `q s'=1`, and

\[
d_Cs'-s'd_D
=I(e_K-\delta h e_K+h e_Kd_D)
=Ih(\delta e_K+e_Kd_D)=0.
\]

Thus the correction constructs an actual chain section. Set `P=1-s'q`.
This is a chain map with image in `K`. Defining

\[
H=Ih rP
\]

gives `d_C H+H d_C=P`, because on the kernel `r d_C I=δ` and
`δh+hδ=1`. Also `qH=0`, `Hs'=0`, and `H²=0`; these follow from `qI=0`,
`Ps'=0`, `PI=I`, `rI=1`, and `h²=0`. All equations are rechecked on the
returned source/target matrices. A selector is never assumed to commute with
differentials outside the kernel.

For a nontrivial native example, change orientations of the Work199 source
by signs `(1,-1,1,-1)` in degree zero and `(1,-1,1)` in degree one, and reorder
its edges by `(1,0,2)`. These are explicit integral basis changes, not a new
native realization. The source boundary becomes

\[
d_C=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-1\\-1&1&-1\end{pmatrix}.
\]

The computed kernel boundary is
`[[1,-1],[0,-1]]`; its inverse supplies `h_K`. The initially selected degree-one
section `(1,0,0)^t` has nonzero kernel-valued defect `(1,0)^t`. The correction
produces `s'_1=(0,-1,0)^t`, and the actual source homotopy is

\[
H_0=\begin{pmatrix}0&1&0&0\\0&1&-1&0\\0&0&-1&0\end{pmatrix}.
\]

The degree-zero section is
`[[1,0],[0,0],[0,0],[0,-1]]`. This shows a real calculated intermediate
repairing a failed chain equation, not a recipe whose producer is still
missing. The fixture happens to have integral output matrices; the reusable
composite promises only rational equivalence. A second fixture has kernel
`Z --2-> Z` and requires a half-integral homotopy after rationalization.
It therefore blocks promotion to an integral homotopy-equivalence statement.

## Evidence, validation, and boundaries

The source-pinned constructor receipt is
`adjudication/theory258/constructor-native-v1.json`. It stores seven literal
native-data cases, all inputs and outputs, the nonzero section correction,
source digests, code digest, baseline, and `automatic_promotions=0`.
No old campaign gate was replayed: old data are necessary input to the new
generic constructors and composition. The source readers use pinned local
files only; they do not access the blind key or manage the corpus mirror.

Focused validation runs with

```sh
PYTHONPATH=apoly python3 -m unittest discover -s apoly -p test_theory258_constructors.py -v
```

The suite checks exact equations independently with direct rational matrix
products; 60 signed star orientations, 256 max-flow-versus-Hall-subset cases,
all 16 binary operations on a two-element set with both quotient types,
nontrivial rational complexes, zero dimensions, malformed coefficient and
shape neighbours, noncommuting folds, nonacyclic kernels, affine budget stops,
and integral-torsion loss. Native source data and general arguments are
separate authority layers. No Lean/kernel-checked status is claimed here.

The strongest successor is a more general supplied chain-map receiver with
collapsed columns and integral obstruction/Smith data, followed by comparable
native realizations. Those inputs must be constructed and checked; neither
this finite constructor lane nor its source proximity supplies global
Kähler, solid/condensed, Chow, or apartment clients automatically.
