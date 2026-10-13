# Theory395 skeptical review of the interleaved AF repair and Schur boundary

The revised actual interleaving construction and its coefficient-4 Markov
repair are valid with the guards below. The Schur boundary calculation is
also valid. This review is receiver-local mathematics and independent finite
reconstruction; it is not a native-service admission or a formal proof.

The independent checker imports only the previously supplied Theory393
receiver, not the new constructor. It reconstructs the three-step continuation
words by separately traversing the blue and red graphs. It checks all 104,436
literal A3 matrix-unit restrictions, all 11,052 recorded path copies and their
exact PF weights, and a new stage with 66,312 labelled paths. It reconstructs
the Schur solution using Fourier eigenvalues, then checks the literal matrices.
The output is `independent-checks-v1.json`.

## Actual finite inclusions and the all-stage argument

Index the 35 vertices by the endpoint positions in the two roses. Three steps
preserve each pair of positions in {0,1,2}². There are nine blocks of sizes
d in {1,2,3,6}, and on a block the three-step incidence is the constant matrix
with every entry 6/d. This is independently counted from actual edge words;
in particular C²=6C. The PF endpoint masses are constant within each such
block. Write v=6/d. At stage 3 the matrix sizes in that block are all c v.
Consequently the inclusion factors as

    ⊕_(i=1)^d M_(c v)  →  M_(6c)  →  ⊕_(j=1)^d M_(6c v).

The first map is block diagonal. In target j the second map consists of v
copies, with the q-th copy associated to the q-th lexicographically ordered
actual three-step word from each old endpoint to j. The recorded partitions
do not merely compare dimensions: the checker reconstructs their individual
path labels and checks each old matrix unit's paired image against its actual
same-tail prefix inclusion. Distinct copies have disjoint matrix indices,
so they give a unital *-homomorphism on every intermediate matrix unit.

Across all nine components, dim(A3)=104,436 and dim(B0)=419,004, leaving
314,568 dimensions in B0⊖A3. Every actual extended diagonal path has exactly
one sixth of its prefix's PF weight. The six copies therefore preserve the
state. The independent changed-stage check reconstructs 66,312 stage-9 paths
and verifies that each endpoint size is six times its stage-6 size. More
generally C²=6C and the displayed factorization prove by induction that
c_(n+1)=6c_n and A_n⊂B_n⊂A_(n+1) for A_n=A_(3+3n). The labelled B_n→B_(n+1)
inclusion consists of six copies. No A3⊗M_(6^n) identification follows: A3
has 35 finite central summands, while B0 has nine.

The chosen six-copy indexing supplies a chosen identification of the tail
with M2⊗M3. It does not select a canonical binary/ternary order. This choice
must remain in any future service or geometric comparison.

## State, normal expectations and the Markov correction

On each B0 block choose its normalized matrix trace and weight the nine
central blocks by their PF masses. The given PF state has a positive
invertible diagonal density D relative to that finite trace. Since the old
endpoint decomposition makes D block diagonal, D lies in A3. The six-copy
inclusions extend the trace and copy D unchanged. Thus on the von Neumann
closure the state is a faithful normal bounded-density perturbation of this
finite trace, with D already in every algebra under consideration.

Each A_n, B_n and chosen M2 intermediate algebra is invariant under conjugacy
by D^(it). Equivalently, the finite trace expectations onto these subalgebras
preserve D and therefore preserve the PF state. Their normal extensions are
the PF-preserving conditional expectations and are orthogonal projections in
L²(phi). Expectations onto nested algebras compose to the smaller one.

Let R_n be the binary intermediate between B_n and B_(n+1). Set

    b_n=(26·6^n−6)/5,   t_n=(46·6^n−6)/5,
    L_s = Σ_n [b_n(E_Rn−E_Bn)+t_n(E_B(n+1)−E_Rn)].

The source comparison is the conditional, telescoped, s=2 cylinder formula
with nonempty binary/ternary branching. The Farsi source read window
`campaign-code/theory389/integral-history/sources/farsi-1701.05321v1.txt`,
lines 1625–1704, explicitly guards nonempty branching and its measure
identification. This construction does not establish the global forced-vertex
Dixmier/Pearson–Bellissard operator or a canonical equality of its measure
with the original graph's measure. In particular, the conditional normalized
tail formula must not silently become an unconditioned global PF formula.
The noncommutative extension above is an intrinsic chosen AF construction.

For S=4(E_B0−E_A3)+L_s the successive martingale weights on
A3⊂B0⊂R0⊂B1⊂R1⊂B2⊂… are

    0, 4, 4, 8, 30, 54, … .

They are nondecreasing and tend to infinity. If the projections in this list
are F_j and their associated weights are lambda_j (lambda_0=0), then for t>0

    exp(−tS)=Σ_(j≥0) [exp(−t lambda_j)−exp(−t lambda_(j+1))] F_j.

The coefficients are nonnegative and sum to one. The series converges in map
norm because the coefficient tail tends to zero. Each F_j is normal UCP and
state preserving, so the series is normal UCP and state preserving. At t=0
the semigroup is the identity, and strong L² continuity follows on the dense
finite AF union, then by contraction. Its kernel is exactly A3 because every
other martingale weight is positive. Equal first two weights cause no issue.

Coefficient 6 instead of 4 gives a positive finite-rank correction and the
same domain, but its first weights 0,6,4,8 are not nondecreasing. The displayed
convex-expectation proof then fails. This review neither claims coefficient 6
is UCP nor claims its UCP property is impossible by every other argument.

## Form and operator domains without source/A commutation

Put alpha=log(6)/log(16), T=L_A^alpha, and let T_B be the analogous 6-scale
martingale operator on the B filtration, with kernel B0. Because every A_n
and every B_m are nested, their expectations commute. On

    U_n = ran(E_Bn−E_An),   V_n=ran(E_A(n+1)−E_Bn),

T has weight 6^(n+1) on both U_n and V_n. For n≥0, T_B has weight 6^(n+1)
on V_n and U_(n+1); its weight on U0 is zero. Therefore on B0-perpendicular,

    T_B ≤ T ≤ 6 T_B.

These coefficient comparisons also give equality of their operator domains
up to the finite-dimensional U0 summand, and equality of form domains.

Separately, source and B expectations are nested. On the binary and ternary
details,

    b_n/6^(n+1)=13/15−1/(5·6^n),
    t_n/6^(n+1)=23/15−1/(5·6^n).

Thus (2/3)T_B≤L_s≤(23/15)T_B. Squaring the pointwise spectral coefficient
bounds gives equality of operator domains and equivalent graph norms for
this second comparison. Its form domains likewise agree. Neither argument
requires an A expectation to commute with a binary R expectation.

On U0, S has weight 4 and T has weight 6. Combining the two comparisons on
B0-perpendicular with this finite summand gives

    (1/9)T ≤ S ≤ (23/15)T,
    Dom(S)=Dom(T)=Dom(L_A^alpha),
    Dom(S^(1/2))=Dom(L_A^(alpha/2)).

The constants are justified global bounds, not asserted optimal constants
on the full labelled receiver. Crucially, form comparison alone would not
prove equality of operator domains for noncommuting operators; the two
separate nested spectral comparisons supply that stronger conclusion here.
Truncation by E_Bn commutes with the source decomposition and converges in
its graph norm. Hence finite AF vectors are an operator core for S. The
corresponding statement for T follows from its A truncations.

## Hilbert heat trace

The binary detail over B_n has dimension 3 dim(B_n); the ternary detail has
dimension 32 dim(B_n), since 4−1=3 and 36−4=32. Since
dim(B_n)=419,004·36^n, the trace is exactly

    Tr(exp(−tS)) = 104436 + 314568 exp(−4t)
      + 419004 Σ_(n≥0) 36^n [3 exp(−b_n t)+32 exp(−t_n t)].

Both b_n and t_n are bounded above and below by positive constants times
6^n. The spectral zeta series therefore converges exactly for Re(s)>2,
with divergence at real s≤2, by comparison to Σ(36·6^(−s))^n. Integrating
the heat trace after subtracting the finite kernel adds Gamma(s), with the
same right half-plane. This is the spectral/Mellin abscissa; the heat trace
itself is finite for every t>0. None of these are normalized algebra traces.

## Schur boundary and cross-grade obstruction

For a real symmetric circulant 6×6 form the equality
S1ᵀHS1=S0ᵀHS0 forces Fourier eigenvalues

    (a,0,b,3a,b,0).

Here S0 sends coarse vertices to even vertices and S1 sends a coarse edge
to its two consecutive fine edges. The checker verifies the actual chain-map
identity. Positivity is precisely a,b≥0; the two zero directions are forced
even before positivity is imposed. Hence no strictly positive form in this
receiver class satisfies simultaneous cross-grade isometry.

The squared Frobenius objective against I is

    (a−1)^2 + 2 + 2(b−1)^2 + (3a−1)^2
      = 10(a−2/5)^2 + 2(b−1)^2 + 12/5.

Its unique minimizer is a=2/5,b=1, already positive semidefinite, with cost
12/5 and eigenvalues 0,0,2/5,1,1,6/5. The root matrix is exactly this form.
Its equality KKT multiplier is (12/5,18/5) **for the objective one half of the
squared Frobenius norm**. For the unhalved objective used to report the cost,
the multiplier is twice that vector. This normalization clarification does
not change the optimizer, feasibility, cost or zero PSD dual multiplier.

Fixing the coarse metric to I forces a=1/2,b=2, giving the unique rank-4
positive semidefinite circulant form in the receipt. Its fourth tensor power
has origin rank 4^4=256 in dimension 6^4=1296. The two one-dimensional
pullbacks are I, so every tensor subdivision degree has an isometric
pullback and consequently preserves the norms and pairings of all already
supplied marked chains. It remains degenerate on the ambient fine complex.

Finally, a unital entrywise nonnegative kernel has constant eigenvalue 1
and all eigenvalues of modulus at most 1. The equality would then require
alternating eigenvalue 3, a contradiction. A positive semidefinite Gram form
must not be reclassified as such a Markov transition kernel.

These conclusions apply to the stated translation-invariant, all-prism
metric receiver and the canonical binary chain subdivision. They do not
obstruct every possible metric, changed prism adjoint or subdivision.

## Integration qualifications and successor

Admit the repaired construction only with the actual intermediate tower,
coefficient 4, retained six-copy ordering, conditional source normalization,
and distinct Hilbert trace. Preserve the failed A3 tensor identification and
coefficient-6 CP gap as bounded historical controls. The separately sealed
earlier broad global claim remains superseded, not retrospectively repaired.

The source/A commutator need not be assumed zero to use the domain theorem.
The separate post-review discovery `retained-order-discovery-v1.md` now proves
commutation and sharp constants for the actual retained lexicographic order,
and gives an exact noncommuting alternate-order control. A strict typed
intermediate-expectation service remains a useful next probe. The original graph,
physical generator, geometric metric/cup adapters and four-colour/875-start
claims remain open. This local reconstruction closes none of those parents.
