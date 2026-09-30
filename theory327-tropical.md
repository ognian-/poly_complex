# Theory327 — native filling compiler and an algebraic theta-isogeny lift

This advances two different receivers. Endpoint synthesis is over a named
finite rational offset space. The theta client is a specified family of
projective complex abelian surfaces. Neither is a universal cycle algorithm.
`automatic_promotions=0`.

## 1. A terminating constructive consequence of complete moments

Retain Theory326's endpoint theorem for U=Q^m, a finite Q-subspace R of R,
1<=p<=m, and endpoint coefficients Λ^p U. The obstruction module is

    E_p = ⊕_(k=0)^(m-p) Λ^k R ⊗ Λ^(p+k) U,
    [x]β ↦ exp(D_x)β.

A native segment has displacement s u and coefficient u∧η. This is not an
arbitrary straight segment with an arbitrary coefficient. Complete zero
moments mean precisely a finite rational sum of these segment boundaries.
This necessary input is the proved finite-log quotient in
`theory326-tropical.md`, not a new blanket acceptance of the source paper.

Here is a terminating synthesis procedure for **exact rational coordinates
in the declared offset basis**. Enumerate finite-height rational vertices,
offset lengths and directions, enlarging numerator/denominator bounds.
For every admissible segment and every basis η of Λ^(p-1)U construct its
endpoint-boundary column. Include all intermediate vertices as rows, not
just the requested endpoints. Solve the resulting finite rational system
for the requested chain. A solution is a literal segment certificate whose
boundary is reconstructed independently. If all moments vanish, a finite
certificate exists; every coordinate, direction and coefficient in it
occurs at some enumeration height. At that height Gaussian elimination
finds a solution. Thus this enumerator terminates. A nonzero complete
moment rejects before enumeration.

This separates decidable obstruction, guaranteed eventual construction,
and practical cost. It supplies no complexity bound and no oracle for
rational relations among arbitrary unnamed real numbers. The implementation
uses a finite coordinate-product pool (cap128 vertices); a miss in that pool
requests enlargement, never proves nonfillability.

### A native two-segment result that observer vanishing alone did not supply

Take m=4,p=2,R=span_Q{1,sqrt(2),sqrt(3)} and β=e1∧e2. The chain

    [e1+sqrt(2)e2]β - [0]β

has every moment zero: D_xβ=0. Its displacement has rational tensor rank2
in R⊗U, so it is not s u with rational u. One allowed segment cannot give
this boundary. The compiler introduces the Steiner vertex e1 and finds
two allowed segments, 0→e1→e1+sqrt(2)e2, with coefficient β. Thus the
minimal number is **two**, not a guessed zero-observer shortcut.

The combined input adds

    [sqrt(3)e3+(1/2)e4](e3∧e4) - [0](e3∧e4).

Its four-segment certificate is built by exact linear elimination from the
sixteen-vertex candidate pool, without supplying the certificate in the
input. The moment grades are (6,12,3). We do not claim the combined
certificate is minimal. Restricting the first input to its two endpoints
fails the bounded pool while the full construction succeeds.

A hostile four-endpoint chain with coefficient e3∧e4, offsets e1 and
sqrt(2)e2, has zero moments0 and1 but nonzero moment2

    (1∧sqrt(2)) ⊗ (e1∧e2∧e3∧e4).

It is genuinely nonfillable. The same checker therefore distinguishes
missing intermediate geometry from a true native boundary obstruction.

## 2. Specify the complex family, rather than infer a lift from homology

Put t=sqrt(2), Π=((2,t),(t,2)). For Re(s)>0 let

    A_s = C² / (Z² + i s Π Z²),
    θ_s(z) = Σ_(n∈Z²) exp(-π s nᵀΠn + 2πi nᵀz).

Π has eigenvalues 2±t>0. The standard integral alternating pairing on
the marked real/imaginary lattice is a positive Riemann form. Consequently
each A_s is projective; Chow/GAGA makes its analytic theta zero divisor
algebraic. These are
standard source-authorized analytic-to-algebraic premises, not finite
Python conclusions. Milne's *Abelian Varieties*, Chapter I, Theorem2.8,
states the polarizability criterion; Section6 gives projectivity.
[Primary notes](https://www.jmilne.org/math/CourseNotes/AV.pdf).
The analytic/algebraic coherent-sheaf comparison is the projective theorem
in [Serre's original GAGA paper](https://numdam.org/articles/10.5802/aif.59/).
The theta series, compact convergence and its exact quasi-periodicity
are given by [DLMF21.2](https://dlmf.nist.gov/21.2) and
[DLMF21.3](https://dlmf.nist.gov/21.3).

For real s→+∞ collapse z=x+i s y to y modulo ΠZ². Its Fourier exponents
are q_n(y)=nᵀΠn/2+nᵀy. Their corner set is the old theta graph, translated
by (-1,-1). At that vertex the three minimum terms have n=0,e1,e2.
Indeed, with u=n1+n2,v=n1-n2,

    q_n(-1,-1)=(2+t)u²/4+(2-t)v²/4-u.

For u≤0 or u≥2 it is positive except n=0; for u=1 it is
(2-t)(v²-1)/4, with exactly v=±1 giving zero. At the other vertex
(-1-t,-1-t), substitute n↦(1,1)-n; the minimum is -t and its terms are
e1,e2,e1+e2. The common walls give exactly the three old primitive
directions and lengths t,2-t,2-t.

This corner set is an actual analytic tropical limit of the theta divisor,
not only a coefficient match. On a compact set off the walls a unique
minimum term dominates. The remaining Fourier sum tends uniformly to zero
relative to it. For a quantitative tail, positive definiteness gives
q_n≥(2-t)|n|²/4-C on any compact y-set; beyond a fixed radius its tail is
bounded by a convergent Gaussian sum. The finitely many competing terms
have a positive gap on each closed off-wall set.

On an open edge the two leading terms can be given opposite phases;
their normal complex derivative is nonzero. At a vertex take phases
e^(2πi/3),e^(4πi/3), so 1+U+V=0 and the two-variable gradient is nonzero.
Uniform Fourier convergence with derivatives and the implicit function
theorem supplies nearby zeros of the full series. This proves local
approximation of every point of the corner graph; compactness on the
marked torus and the off-wall exclusion prove the limit assertion.
No numerical sample is being used as a substitute for these estimates.

**Important obstruction:** this irrational analytic ray is not the usual
single-parameter Puiseux model obtained by putting q=e^(-2πs) in these
theta coefficients. No finite base change makes both 1 and t integral
valuation exponents. That is a precise obstruction to this particular
algebraic one-parameter recipe, not to all possible degenerations of these
surfaces. Each individual fiber and divisor remain algebraic.

## 3. A non-scalar marked cycle with a native algebraic producer

The matrix M=((1,2),(2,1)) commutes with Π and preserves both period
lattices. Therefore f_M:z↦Mz is an actual complex isogeny on A_s, of
degree(det M)²=9. Its pullback

    D_s = div θ_s(Mz)

is an actual algebraic divisor. Its Chern matrix is S=MᵀM=((5,4),(4,5)).
This supplies a new algebraic lift, not merely an integer multiple of the
old theta class and not a search-generated abstract adapter.

The tropical covering has degree |det M|=3, not9. Write J=adj(M)=
((1,-2),(-2,1)). There are three lifts A_j=M⁻¹Πj e1 and
B_j=M⁻¹(B+Πj e1), j modulo3, of the old two vertices. The diagonal edge
joins A_j to B_j; the two other edges join A_j to B_(j+1). Each old edge
of length l and direction u lifts with length l/3 and primitive direction
-Ju. The endpoint period is the integral vector

    M⁻¹((j+k1-j')e1+k2 e2),  j'=j+k1+k2 modulo3,

where k is the old edge's period label. These labels are retained explicitly.
The exact executable receiver constructs all six vertices and nine edges,
checks all endpoints, balancing, primitive tangents and periods over
Q(sqrt(2)). No coarse graph alone supplies these checks.

The displacement/coefficient tensor is JΠJᵀ=ΠJ². Relative to the original
marked period basis its full cycle matrix is

    J² = adj(S) = ((5,-4),(-4,5)).

The adjugate is essential: Poincare duality for a divisor on an abelian
surface complements the Chern indices. Using S itself as the homological
cycle matrix would get both off-diagonal signs wrong. The exact finite
flux reconstruction and the pulled-back alternating Chern form independently
give this same marked class.

## 4. Fold loses local genus even when it preserves the full marked class

The lifted graph is connected (its edges advance the sheet class j by1).
It has b1=9-6+1=4. Nevertheless D_s has arithmetic genus

    p_a(D_s)=1+D_s²/2=1+det(S)=10.

This adjunction computation applies to the divisor; interpreting it as
the genus of a smooth connected curve requires that additional hypothesis.
It is not silently asserted for every parameter s.

The missing six are visible locally, not a fitted correction. After
Laurent-monomial normalization and torus inversion (and the sheet's
coordinate translation), each leading Newton triangle is the image under
Mᵀ of the unimodular triangle. It has area3/2, three primitive boundary
edges and exactly one interior lattice point. In the first normalized
triangle that point is (1,1); the raw second-vertex triangle instead has
vertices (1,2),(2,1),(3,3) and interior point (2,2). The normalized initial
Laurent curve is 1+XY²+X²Y=0, whose projective closure is

    XY(X+Y)+Z³=0.

In characteristic0 this cubic is smooth: its Z derivative forces Z=0 at
a possible singularity; its X,Y derivatives then force X=Y=0. Hence each
of the six local initial curves has genus1. We have the exact enriched
identity

    graph genus4 + sum(vertex genera)=4+6=10.

This is not a claim that we constructed a global semistable model for the
irrational ray. It is a rigorous local-initial-geometry/adjunction consistency
test and a concrete **genus fold residual6**. A bare graph or marked-cycle
matrix cannot recover it. Keeping Newton packets, phase maps and vertex
genera restores information discarded by that projection.

## 5. Consequences and remaining inputs

Work2 now constructs incident fillings beyond theta products. Poly and
factorization supply a terminating rational constructor and a local cubic
whose genus the fold must preserve. Object-per-dimension relates endpoint,
chain, Fourier and local-curve degrees through actual maps. The specified
complex isogeny supplies a native algebraic lift and shows why a full marked
tropical class is necessary but still not sufficient for reconstructing
complex geometry. Classical Hodge in arbitrary degree is unchanged: no
arbitrary Hodge class, phase lift or algebraic subvariety algorithm has been
produced. Next: a second independent higher-codimension lifting client,
effective filling bounds, and an actual compatible analytic/log model that
globalizes the local genus packets.

Exact evidence: `theory327-tropical-evidence.json`; code/tests:
`apoly/theory327_tropical.py`, `apoly/test_theory327_tropical.py`.
