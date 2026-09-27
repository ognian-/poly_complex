# Theory292 — the actual orthogonal complement, limiting flag, and flat Hodge bound

Receiver-local proof with exact computational companions; baseline
`396544ed7a16d16c1f3ea611f6314e70f5ce98fa`; automatic_promotions=0.
The receiver is the inherited smooth split octic, its rational e-projector,
rank24 residue basis `b0,...,b23`, and actual Gauss–Manin matrix M. Write
Delta=T²−4. The rational basis chart requires T*Delta != 0; the geometry is
smooth whenever Delta != 0. The fixed Theory291 native generators are
A=e[Z], B=rho_q^*A, with Gram(A,B)=32 I2.

New conclusions: their genuine orthogonal complement has an explicit rank22
connection; the limiting Hodge **flag**, not merely its dimensions, is computed
in a pinned horizontal frame; the maximal real flat subsystem of type(2,2)
over an open parameter set is exactly the known native plane. In particular a
flat family of algebraic cycles over a finite cover cannot add a complementary
e-class. This last conclusion does not classify isolated-fibre Hodge classes.

## 1. A geometric, rational orthogonal projector

For the actual rational intersection pairing define

    Pi(alpha) = ((alpha.A) A + (alpha.B) B)/32.                 (1)

The verified Gram matrix proves Pi²=Pi, self-adjointness, rank2, and rational
Betti descent. Its kernel is L-perp, where L=span_Q(A,B). This is not the
rank22 kernel of the old marked-W period observer.

Here is an independent geometric identification of (1) in the actual residue
basis. The three inherited global automorphisms have characters
`((a0+1) mod4,(a1+1) mod4,(e+1) mod8)`. Invariance of intersection means two
character spaces pair only if their characters are inverse. The two native
lines lie in (3,3,2) and (1,1,6), which are mutually inverse. Thus all other
six blocks pair to zero with L.

On the two remaining blocks use the ACTUAL linear automorphism

    sigma:(x0,x1,x3,x4) |-> (zeta8*x3,x4,zeta8^-1*x0,x1),
    sigma(x2,x5)=(x2,x5).                                    (2)

It has order2 and determinant1, so its volume character is +1. Since
zeta8^4=zeta8^-4=-1, substituting (2) fixes F_T, including both signs of its
mixed terms. Direct numerator substitution exchanges b8,b9 and b12,b13,
and fixes b2,b18,b5,b19. Consequently the native lines are its −1 eigenspaces,
while the respective three-dimensional sums are +1 eigenspaces. A +1 and a
−1 eigenvector are orthogonal under an invariant pairing. Nondegeneracy of
Gram(A,B) then identifies the full orthogonal complement and proves

    Pi|_(b8,b9) = Pi|_(b12,b13) = (1/2) [[1,-1],[-1,1]],
    all other matrix entries of Pi are zero.                  (3)

The rational coefficients of (3) alone would not prove rational Betti descent;
formula (1) supplies that authority. Likewise sigma need not itself be defined
over Q as an algebraic automorphism: its action on integral Betti cohomology
preserves the pairing, which is exactly what the argument needs.

## 2. The induced rank22 connection and Hodge subbundles

Take every basis vector except b9,b13, replacing b8 by b8+b9 and b12 by
b12+b13. Let C be this explicit 24×22 embedding, with that increasing-index
order. The exact identities are

    Pi C=0, rank C=22, [M,Pi]=0, M C=C M_perp.                 (4)

Thus nabla(b C)=b C M_perp is the induced Gauss–Manin connection on the
geometric orthogonal complement, not an arbitrary coordinate truncation.
All six unaffected symmetry blocks keep their original matrices. The two
changed blocks, in orders (b2,b8+b9,b18) and (b5,b12+b13,b19), are

    [ -3/(2T)    21/(8T Delta)               0                 ]
    [  4/T      -(3T²+8)/(2T Delta)         7/(8T Delta)       ]
    [  0         12/T                     -(3T²+28)/(2T Delta)]

and

    [ -1/(2T)     5/(8T Delta)              0                 ]
    [  4/T       -(T²+8)/(2T Delta)         5/(24T Delta)      ]
    [  0          12/T                    -(T²+20)/(2T Delta)]. (5)

Every entry of the full22 matrix and the embedding is frozen in
`theory292-hodge.json`. The rational-coordinate callable `projector()` does
not assert that an arbitrary rational de Rham coordinate vector is a rational
Betti class or is algebraic.

By the actual smooth-projective residue theorem, F³ is spanned by pole≤2
basis entries (indices0–5) and F² by pole≤3 entries (indices0–17). These are
the actual Hodge subbundles, not eigenspace labels. Since L is algebraic and
flat, Pi is of Hodge type(0,0); F³_perp has rank6 and F²_perp has rank16.
The complementary Hodge numbers are (h31,h22,h13)=(6,10,6). All these statements
are about the new geometric L; the inherited W intersect smooth F²=0 is
unchanged and W is not relabeled as L.

## 3. The actual limiting flag in the canonical extension

Retain x=T−2 and each exact Theory291 rational gauge P, normalized matrix A,
and canonical residue C0. Choose the constant diagonalizer Q frozen in this
receipt, C0 Q=Q D, and let H(0)=I be the convergent holomorphic gauge from
Theory291, now in these diagonal coordinates. Its defining equation is

    H^-1 (Q^-1 A Q) H+H^-1 H'=D/x.

Thus the row frame

    u = b P Q H x^-D                                          (6)

is horizontal on a chosen fourth-root cover x=z⁴ and generates its
strip-zero canonical extension. Write W=4D: its diagonal entries are in
{0,1,2,3}. The actual F^p frame E_p in the original b-coordinates has, in
the horizontal frame (6), coordinates

    K_true = z^W H^-1 Q^-1 P^-1 E_p
           = (z^W H^-1 z^-W) K_alg,
    K_alg  = z^W Q^-1 P^-1 E_p.                              (7)

The omitted analytic gauge is harmless for THIS limit for a precise reason:
H^-1=I+O(x)=I+O(z⁴), and every nonconstant conjugated entry has order at
least 4+w_i−w_j≥1. Therefore z^W H^-1 z^-W=I+O(z). This matrix is holomorphic,
invertible at0, and has value I. It acts continuously on the Grassmannian,
so K_true and K_alg have identical limiting subspaces even when their
displayed columns have poles or dependent leading terms. One must saturate
the whole column module, not take separate columnwise limits.

The executable does that saturation exactly by Pluecker coordinates: compute
all maximal minors of K_alg as rational functions of z, choose a nonzero minor
of least valuation, right-multiply by its square submatrix inverse, and
evaluate the resulting regular matrix at0. Minimality guarantees every entry
is regular, by Cramer's rule. The pivot becomes an identity matrix, so the
limit retains the full subbundle rank. No numerical integration, unknown
initial period value, or arbitrary Hodge grading occurs in this step.

Here is the complete flag. Within each row `u1,...,un` means (6) in exactly
that row's stored Q-order; the receipt contains Q, pivot minors, valuations,
limiting bases, and the limiting Pi. An entry lists a spanning subset.

| character | weights W | F-infinity³ | F-infinity² |
| --- | --- | --- | --- |
| (0,2,2) | 2,3 | u1 | u1,u2 |
| (0,2,6) | 1,2 | 0 | u1 |
| (1,1,2) | 0,2,3,3 | u2,u3 | u1,u2,u3,u4 |
| (1,1,6) | 0,1,1,2 | u1 | u1,u2,u3 |
| (2,0,2) | 2,3 | u1 | u1,u2 |
| (2,0,6) | 1,2 | 0 | u1 |
| (3,3,2) | 0,2,3,3 | u2 | u2,u3,u4 |
| (3,3,6) | 0,1,1,2 | 0 | u1,u2 |

F-infinity⁴=0 and F-infinity¹ is all24. In the (1,1,6) block the native
line is u2−u3; in (3,3,2) it is u3−u4. The complementary F-infinity² is
obtained by replacing the former pair by u2+u3 and the latter pair by
u3+u4. Every other table entry is unchanged. Its dimensions are (6,16,22).

On the prescribed actual R-cover, x=R⁸ h(R), h(0)=−1. Choose the inherited
branch and z=R² h(R)^(1/4); then (6) is literally the same horizontal frame
pulled back, and the table is unchanged. If instead one chooses a frame
normalized using R-powers and a different unit/root normalization, the
constant change of frame must also be applied to the table. No branch-free
identification with a guessed central fibre is asserted. The calculation
determines the limiting filtered vector space in its stated frame; it does
not supply the full integral limiting lattice or its Betti period matrix.

## 4. Descent, the two geometric classes, and monodromy

On a⁸=4−T² let h_plus=a^10 v_plus, h_minus=a^6 v_minus as in Theory291.
For the component b=a the verified geometric identity and rho_q action give

    A=−256i(h_plus+h_minus), B=256(h_plus−h_minus).             (8)

A positive local loop around T=2 sends a to zeta8 a, hence sends h_plus to
i h_plus and h_minus to −i h_minus. Therefore

    A |-> B, B |-> −A,
    monodromy_(A,B) = [[0,-1],[1,0]]                           (9)

with the displayed column convention. It preserves 32 I2, has exact order4,
and has no nonzero fixed vector. L and Pi descend to the punctured T-base;
an individually nonzero flat class in L does not become single-valued there
or on a double cover. A fourth-order local cover trivializes its classes;
the inherited eighth-order native scheme cover certainly does. Deck a↦−a
acts trivially on (8), which is class descent, not a claimed descent of an
individual defining ideal. Rational-function de Rham sections v_plus and
v_minus and rational Betti flat generators remain distinct notions.

The full normalized residue multiplicities were (4,6,8,6) at
(0,1/4,1/2,3/4). Removing the actual lines gives (4,5,8,5) on L-perp.
The complement still has exact order4 monodromy and trivial monodromy after
the fourth cover, without any new resonant-exponentiation shortcut.

## 5. A sharp flat-type obstruction beyond the native plane

This argument uses the genuine Hodge subbundles over the smooth base and
the genuine Betti real structure, not coefficient conjugation on Q(T).
For a horizontal coordinate column y, y'=-M y. Let R0 select all pole4
coordinates. A horizontal section remains in F² on an open set only if

    R0 y=0, R1 y=0, R2 y=0, ...,
    R_(j+1)=R_j'−R_j M.                                     (10)

One may retain independent rows after each step: differentiating a rational
row combination gives rows already retained plus the same new derivative
span. The finite procedure stops at a differential-stable row module. Its
kernel is consequently a flat subbundle, and it is exactly the maximal
complex flat subsystem K of F². In particular the computation is not merely
a first-order tangent Hodge-locus test.

The receipt includes the exact stable row matrices, their derivative
coordinates, and nonzero rational minors. The full result is

| character | dimension | increasing row ranks | final minor | rank K |
| --- | --- | --- | --- | --- |
| (0,2,2) | 2 | 0 | 1 (empty) | 2 |
| (0,2,6) | 2 | 1,2 | 6/T | 0 |
| (1,1,2) | 4 | 0 | 1 (empty) | 4 |
| (1,1,6) | 4 | 1,2,3 | 288/T³ | 1 |
| (2,0,2) | 2 | 0 | 1 (empty) | 2 |
| (2,0,6) | 2 | 1,2 | 6/T | 0 |
| (3,3,2) | 4 | 1,2,3 | 288/T³ | 1 |
| (3,3,6) | 4 | 2,4 | 36/T² | 0 |

The two one-dimensional kernels are exactly b12−b13 and b8−b9. Thus rank K=10.
The two whole rank2 blocks and one whole rank4 block are complex flat F²
subsystems, not extra rational Hodge subsystems.

To impose reality, let bar denote conjugation of H_Betti,R tensor C **in
each same fibre**. Each global algebraic automorphism, however complex its
coordinate coefficients, is a continuous map on the actual fibre and induces
an integral, hence real-linear, map on Betti cohomology. Therefore conjugation
commutes with its action and sends a root-of-unity eigencharacter to its
inverse. This does not conjugate the parameter T or coordinate functions.
It exchanges (0,2,2) with (0,2,6), (2,0,2) with (2,0,6), (1,1,2) with
(3,3,6), and the two remaining one-line blocks with each other. The first
three pairs meet a zero kernel on one side. Consequently every real flat
section lying in F² lies in the remaining two-dimensional complex span.
Conversely L is already an actual rank2 rational algebraic flat subsystem,
so its real sections supply equality:

    maximal real flat (2,2) subsystem = L_R,
    maximal rational flat (2,2) subsystem = L_Q.              (11)

Here a real F² vector in weight4 is of type(2,2), since it belongs to both
F² and bar(F²). This is the precise reason the complex rank10 is not the
answer. No rational-fullness assumption was inserted.

A proper flat algebraic-cycle family on any finite cover gives a rational
flat Betti class of type(2,2) on every simply connected unramified open set.
There the cover is a local isomorphism and (10)–(11) apply unchanged. Its
e-projection therefore lies in L; its L-perp projection is zero. This rules
out a complementary class from ANY such varying family on this one-parameter
receiver, not only the bounded factor ansatz. At a singular cover branch
one works first off the branch; continuation preserves the conclusion.
It does not exclude additional Hodge or algebraic classes supported at a
special individual fibre, nor classify all cycles modulo rational equivalence,
nor prove an all-fibre Hodge conjecture. Reopening a generic complementary
flat-cycle search now requires changing the receiver/base family or finding
an error in an explicit guard above; special-fibre searches remain legitimate.

## 6. Sources, exact checks, and authority

The inherited residue connection and Theory291 normalized lattices are
necessary inputs to this new proof, not replayed as a trust ritual. After
root's fresh blind freeze, the following mirrored primary input was reread
read-only: Heal–Kulkarni–Sertoz arXiv2007.13786, `source/gauss.tex` lines163–185
(actual smooth-projective residue/pole filtration), SHA256
`3d3710c047c820138dbab1cabdd552b8c32cf082f367b4baecc51af1a7c04333`.
The volume convention changes signs of representatives, not these subspaces.
The Theory291 native CI source pins are independently reread and retained in
`theory292-native-cycles.md`. No singular-central residue theorem is used.

Companions: `apoly/theory292_hodge.py`, `apoly/theory292_hodge_cycles.py`,
`tests/test_theory292_hodge.py`. Hostiles reject coordinate deletion as an
orthogonal complement, residue-only Hodge inference, unsaturated columnwise
limits, treating all ten complex flat F² directions as real, and accepting
new tilted ideals without ambient containment. These are receiver-local
arguments with exact companion computations, not Lean-verified theorems.
The rational Gram plane and all prior counterexamples are retained unchanged.
