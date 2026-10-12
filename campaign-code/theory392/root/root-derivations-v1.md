# Compatible metrics, closed scales and actual divisor correspondences

These are root's new receiver-local derivations for Theory392, pending independent
review and authoritative integration. Exact scripts and source versions are
separately pinned. None closes a broader parent or invents a native search port.

## Quotient metrics and composition: test56

For a surjection p:V->W with positive metric G on V, put
Q=(p G^-1 p^t)^-1 and S=G^-1 p^t Q. Then pS=I and S(W) is G-orthogonal
to ker(p). For every right inverse T, write T=S+K. The cross term in
T^tGT vanishes and the excess is K^tGK. This is the equality-constrained
Schur remainder, independently applied to the actual chain receiver; the
source2609.34751 supplies the mechanism, with its rank/positivity guards.
For q:W->U, using the quotient metric Q on W gives
S_p S_q=G^-1 p^t q^t(qpG^-1p^tq^t)^-1=S_(qp).
Thus Hilbert minimum-norm sections compose under these compatible quotients.
They need not be chain maps or positive degree-zero sections.

The changed computation uses precisely the actual Theory180 retained last-owner
chain retractions C2->C1->C0->point and the completed391 matrices as inputs.
Start with the finest shear metric, induce both lower metrics by the displayed
quotient formula, and solve all six positive chain problems. Pure-owner support
is imposed first; the full homogeneous chain tangent is retained. Each reduced
quadratic minimizer passes remaining positivity, the right-inverse equation,
chain equation, and exact reduced stationarity. The two-step and three-step
composition defect ranks are5,1,1. The unconstrained Hilbert sections compose
but have chain defects of ranks3,9,0,3,0,0 in the six named cases. This rejects
quotient metrics alone as a solution of the constrained functoriality question.

There is a constructive sufficient condition. For a supplied graded chain
section T and a complete graded kernel basis W, the matrix V=[T,W] is invertible.
Given a positive target metric H, set
G=V^(-t) diag(H,J) V^-1, with any positive graded kernel metric J.
Then T^tGT=H, T^tGW=0, and the quotient metric is H. Consequently T is the
unique minimum among all right inverses, hence also among the positive chain
sections whenever T satisfies that cone. Recursively construct G0,G1,G2 from
the three actual retained sections and J=I. Every direct composite is likewise
orthogonal to its full projection kernel, by the nested orthogonal decomposition.
The six exact solves return the original integral sections and all three
defects vanish. The energy associator therefore vanishes on this declared
chain of receivers. The metric uses retained sections and kernel choices;
it is neither canonical over all arrows nor the original geometric metric.
No graph cycle is erased. Other inputs can require an additional cone solve.

## Closing a periodic direction without discarding H1: test60

Attach the third actual addressed edge in the normal direction to the two-cube
union from391. The resulting n-dimensional subcomplex is the three-edge circle
C3 times an (n-1)-cube, for n=1,2,3, with6*3^(n-1) total cells. Actual signed
boundaries give integral homology Z in degrees0 and1 and zero higher groups.
The normal cycle z=e0+e1+e2 is primitive; its period across one cut is1.

Retain all normal coordinates and use (a=v0+v1,d=v1-v0,e) tangentially.
Tangential scale is the largest factor occupied by d or e. Boundary preserves
that level and the local cube inclusions preserve every level. Positive levels
contract on the highest e->d factor; level0 retains the entire normal circle,
including z. Full local endpoint averaging still disagrees on the common faces.
There is no rational-coefficient escape from that face mismatch.

The tangential integral lattice has index2^[6(n-1)3^(n-2)] for n>1, index1
for n=1. Its H0 and H1 images both have index2^(n-1). Replace the normal
vertices by (a3=v0+v1+v2,d0=v1-v0,d1=v2-v1), and normal edges by(e0,e1,z).
The additional lattice index is3^[3^(n-1)]. Its H0 image index is3*2^(n-1),
while H1 remains2^(n-1). For n=3 these pairs are(4,4) and(12,4).
The determinant formula is the tensor-product determinant rule; the H1 formula
comes from the normal primitive cycle tensored with the tangential H0 image.
The exact computation independently computes each cycle lattice and period gcd.
It includes a wrapped example on axes1,3.

A primitive integral repair replaces every tangential a by the chosen v0 and
uses(v0,d0,d1) in the normal factor. All changes of basis are unimodular.
Projection to the normal circle tensored with the chosen tangential base vertex
is an integral chain projector preserving primitive H0 and H1. It retains a
basepoint and is not normalized Haar averaging. This cleanly separates a
chain splitting from an orthogonal probabilistic splitting.

The original85-period comparison is degree sensitive. A single new normal
cycle is degree1 and cannot directly stand for a degree3 mark. Its ordered
external product with two further normal cycles is the sum of27 actual
3-cells. For all four triples of axes, this equals the corresponding original
harmonic cycle in rows81..84 of the85-row receiver, with primitive coordinate1.
The81 boundary-star marks remain independent obligations. This is an explicit
comparison using the newly retained cycle; the harmonic cycles themselves
were already known. No95-target geometric attachment is supplied.

## Simultaneous nearest metrics with a stated adjoint constraint: test61

Use the actual Theory348 cochains V=C2, W=C3, of dimensions486 and324, and
d=B3^t. We minimize ||H2-G2||_F^2+||H3-G3||_F^2 over positive symmetric
metrics invariant under the actual order-three translation and satisfying
H3 d=d H2. Equivalently their metric adjoint is the *flat* d^t. This constraint
is stated explicitly; it does not preserve the original sheared adjoint.
The two original shear parameters are1/5 and-2/9.

For a general finite d, let P_lambda and Q_lambda be the positive-eigenvalue
spectral projectors of d^t d and d d^t, and P0,Q0 their kernel projectors.
Write U_lambda=d P_lambda/sqrt(lambda), an isometry from P_lambda V to
Q_lambda W. Orthogonal projection of the pair(G2,G3) onto the symmetric
intertwining pairs is

 H2=P0 G2 P0 + sum_lambda (P_lambda G2 P_lambda
                         + d^t Q_lambda G3 Q_lambda d/lambda)/2,
 H3=Q0 G3 Q0 + sum_lambda (Q_lambda G3 Q_lambda
                         + d P_lambda G2 P_lambda d^t/lambda)/2.

To prove this, the intertwining equation and its transpose imply commutation
with d^t d and d d^t. Distinct singular eigenspaces and kernel-to-image blocks
are orthogonal in Frobenius norm. On a positive singular block the two metrics
are unitarily conjugate, so their common minimizing value is the arithmetic
mean after that conjugation. Kernel blocks are unconstrained. This proves
self-adjointness and idempotence of the displayed projection. Each summand is
a positive compression/conjugation; identity is preserved. Thus an input pair
bounded below by cI stays bounded below by cI and the minimizer is positive.
Uniqueness and the exact minimum follow from Pythagoras.

Translation commutes with d and is orthogonal, hence its Reynolds projection
commutes with this projection. Their composite is therefore the nearest point
in the intersection, preserving positivity. On the actual periodic cubical
complex the singular-square spectrum is contained in{0,3,6,9,12}: the full flat
Laplacian is the tensor sum of four three-cycle Laplacians with spectra{0,3,3};
on the coexact/exact pair d^td and dd^t have the corresponding nonzero values.
Rational polynomial spectral projectors suffice. The script applies them to
all low-rank input perturbations and verifies every eigenvalue, translation,
intertwining and orthogonality identity exactly. No floating diagonalization
supplies authority.

The simultaneous minimum squared distance is17903148971/107616802500.
Separate Reynolds averaging leaves a compatibility defect of rank12; the
joint projection has defect0. The original adjoint G2^-1 d^t G3 has translation
commutator rank8. This is also an exact impossibility certificate for preserving
that original adjoint with invariant repaired metrics: the adjoint of an
equivariant d between invariant metric spaces must itself be equivariant.
The source2609.16708 inverse-compression equality applies on the repaired
translation-fixed subspaces because their metric off-diagonal block is zero.
Its displayed source proof supports a non-strict inequality, not the source's
unqualified strict wording. Other degrees, original Psi and infinite domains
are not supplied by this adjacent-degree construction.

## Cylinder depth and Jones construction are different towers: test63

Use all eight length-three binary words. The uniform state and the retained
Markov state with initial(3/7,4/7), transitions((2/3,1/3),(2/5,3/5)) give
strictly positive masses. For each depth k, E_k replaces the values on a
prefix cylinder by their conditional weighted average. Direct summation gives
E_i E_j=E_min(i,j), weighted self-adjointness, and detail ranks1,1,2,4 including
the constant space. This is the finite retained filtration suggested by the
Lang multiresolution mechanism; neither its metric contraction nor an infinite
operator domain is inferred from binary branching.

At a single node with conditional child probabilities p,q, use indicator
coordinates, G=diag(p,q), e1=((p,q),(p,q)). The algebra chain from iterated
finite basic constructions is
C -> C^2 -> M2(C) -> M2(C) direct-sum M2(C) -> M4(C).
The first M2 has the involution X^*=G^-1 conjugate(X)^t G. It is isomorphic to
the ordinary matrix C*-algebra by conjugation with G^(1/2); rational indicator
coordinates keep the arithmetic explicit.

The dual expectation M2->C^2 is diagonal compression. Its index is2I,
using the matrix-unit quasi-basis in orthonormal coordinates. On the two right
columns, the next Jones projection is e2=diag(P0,P1). The next expectation is
the mean(X0+X1)/2, and e3=(1/2)((I,I),(I,I)) inM4. The exact identities are

 e1 e2 e1=diag(pI,qI)e1,
 e2 e1 e2=diag(diag(p,q),diag(p,q))e2,
 e2 e3 e2=e2/2, e3 e2 e3=e3/2, [e1,e3]=0.

Here e1 is duplicated when embedded intoM4. The first adjacent scalar relation
is uniform only when p=q=1/2. The first central index remains(1/p,1/q).
The state extended by diagonal expectation has value p-q on[E01,E10], so it
is nontracial for unequal masses. The script verifies the relations and
conditional-expectation compression on matrix units for all seven prefix
nodes in each state. These fourteen node towers must not be confused with
the four commutative cylinder-depth algebras.

On the actual interval-times-eight-cylinder chain complex, every cylinder
operator acts identically on both vertices and the edge, so it commutes with
the interval boundary. All eight H0 components survive. The connected Work2
cube has H0 rank1, so this is not a chain equivalence to that cube. A child
idempotent still violates multiplicativity under expectation. Bimodule
compression gives a useful replacement operation, not the missing algebra,
Floer or categorical map. The integral lane supplies the independent full-state
shared-recorder connecting path; its actual transition-groupoid product
2-cells are kept distinct from an unprovided original native2-cell adapter.

## Actual regular complement and a rational Chow projector: test66

Use precisely the actual CM11 NS25 lattice over F3 and its C2 child extension,
with the391 matrices Phi:Z[C10]->N and R:N->Z[C10]. They satisfy R Phi=I,
RT=sigma R, and epsilon R=f, the actual Abel trace. Let K=ker R. A saturated
integer basis gives U=[Phi,K] with determinant+/-1, so
N=Phi(Z[C10]) direct-sum K and ker f=Phi(I) direct-sum K integrally and
equivariantly. The new calculation gives rankK40, invariant rank4 and36 unit
Smith factors for ker(norm_T)/(T-I)K: H1(C10,K)=0.

The declared Rosati pairing on N is the block sum of the actual NS Gram
matrix. Its regular/complement cross block has rank9. Thus this integral
trace-preserving split is not an orthogonal split. The rational orthogonal
projector onto Phi has denominator11 and still preserves the Abel trace.
These pairings and complete bases are retained; no identification with the
higher intersection form is made. Every finite integral map extends to c0
with Z_p coefficients. Choosing the lift Phi(e0) shows that the completed
connecting cocycle lies entirely in Phi(I); its K component is0. Consequently
the previously proved2/5-primary extension obstruction survives and the new
complement contributes no H1. No invariant lift of1 is manufactured.

A changed geometric realization is available over rational coefficients.
The inherited list of actual norm-pushforward Abel curves and polarized signed
sums spans a full rank25 pairing lattice. Transform it to the actual marked
NS basis and choose25 explicit independent actual generators W. On the two
copies, coefficients C=R diag(W,W)^-1 express each row of R as intersection
with an actual rational curve C_i. The common denominator is33; the full
retained curve lattice shows33 is also the least common denominator for this
particular R in that family. This bound excludes an integral realization only
inside that retained curve family, not among all possible curves.

Let X be the disjoint union of the two actual five-dimensional abelian varieties,
and D_i the actual divisor columns of Phi. Then deg(C_i.D_j)=delta_ij.
The codimension-five correspondence Pi=sum_i C_i x D_i on X x X is therefore
Chow-idempotent: composing two external-product terms contracts their middle
intersection to its degree. This calculation uses actual cycles and their
intersection degrees, not an inference from numerical idempotence alone.
Its divisor-class action is Phi R. To retain arithmetic equivariance at cycle level, use only the explicit seed
curve C0 realizing the first row of R, and let Ck=sigma^k C0. Choose the seed
divisor B=(1-zeta)^*Theta-2Theta on the first copy and Dk=sigma^k B. Its
Rosati coordinate is -(zeta+zeta^-1), the actual391 seed. These divisors, the
Abel curve and every order endomorphism in Z[zeta,pi,V] are defined overF243;
integral order-basis combinations remain genuine endomorphisms. Thus
sigma=childswap times Gal(F243/F3) has order10 on these actual cycles. Since
R has rows lambda T^(-k), the orbit curves retain exactly the same pairing
identity. The resulting Pi is sigma-invariant in Chow, and sigma^5=swap,
sigma^6=Gal imply ordinary Galois invariance on the split disjoint union.
Galois orbit sums therefore give a rational correspondence overF3. This
refinement, checked by the fresh geometry reader, uses actual orbit
representatives rather than arbitrary representatives of the NS functionals.
The correspondence factors through divisor classes and has zero H1 action.
It supplies no original CM15 surface map or H1/cup comparison.

## New cross-paper question: relative path-length conditioning

Chambers, *Certain subalgebras of the tensor product of graph algebras* (2010),
constructs conditioning by relative gauge degree and recalls the quasi-basis
index definition. Those source claims concern graph C*-algebras. Applying the
same gauge mechanism to the declared finite binary-prefix path space gives
a directly checked new receiver, with no graph-algebra identification.

Let W_N be all binary words of length at mostN. On pairs(u,v), assign grade
|u|-|v|. The circle action is diagonal with that exponent. Its expectation
on End(C^(W_N x W_N)) keeps a matrix unit exactly when its two grades agree.
It is a positive, unital, trace-preserving block compression. The fixed algebra
is the direct sum of full matrix blocks indexed by grades-N,...,N.
For one chosen index j_g in each grade block, the pairs
(E_(i,j_g),E_(j_g,i)), for every i and g, form a two-sided quasi-basis.
Multiplication of matrix units proves both identities and their index is
(2N+1)I. The exact code checks every matrix unit in the displayed finite depths.
The depth-balanced prefix state is also preserved because all diagonal entries
are retained. Growing finite indices along non-unital corners do not prove an
infinite-index theorem for the completed graph inclusion. The source reports
a separate non-finite-index result for its Cuntz tensor inclusion.

This exposes a new explicit bridge question between retained cylinder detail,
path lengths and the actual Conduche/Farsi graph receiver. The successor must
construct conditioning with the actual path endpoints/colour lengths and
state, and test compatible limit inclusions. Prefix shifts are not Cuntz
isometries; endpoint and higher-rank factorization guards remain operative.
