# Theory393 retained choices, complete metrics and path adapters

These are receiver-local mathematical derivations submitted for independent
review. The accompanying exact computations do not admit themselves to the
atlas. `automatic_promotions=0`. There is no new global Lean claim.

## 56. Competing positive sections really conflict

Use the three literal Theory391 gasket inputs a,b,c, of section dimensions
15 by6,42 by15,6 by1. Let T be the retained integral section and S the positive
chain-energy minimizer for the stored original input metric G. The exact
homogeneous-coordinate solve gives ranks(S−T)=5,14,1. Both are graded chain
sections of the same p and both satisfy the degree-zero positivity constraints.
Their midpoint is therefore feasible. In the split metric
H=V^(-t)diag(I,I)V^(-1), V=[T,ker p], the identity T^t H(S−T)=0 holds.
The original G strictly prefers S; the split H strictly prefers T. These are
literal comparisons of the actual stored metrics, not an identification of all
shears with a geometric Cayley–Menger tensor.

For any positive-definite H and W=S−T,

    Q_H((S+T)/2)=(Q_H(S)+Q_H(T))/2−tr(W^t H W)/4.

The last term is strictly positive when W is nonzero. Thus two distinct
specified sections cannot both minimize one fixed positive-definite energy on
this common convex feasible set. The obstruction persists after imposing
positivity and the chain equations. It does not prohibit compatible metric
choices for other diagrams. It shows precisely why the previous construction,
which makes one retained family minimal, cannot simultaneously make every
alternative retained choice minimal. This consumes the constrained Schur
remainder from2609.34751 with its equality/positivity distinction intact.

## 60. Two periodic directions and all85 chain marks

The new literal receiver is T² with three edges on each circle, times zero,
one or two single intervals. It is assembled from9 addressed cubes, including
wrap-around faces. Its total cell counts are36,108,324. The four-dimensional
case is in the separately declared completed torus. Its degree3 boundary
cycles are then compared in the original retained3-skeleton; no retained C4
is invented.

Each circle has the integral basis

    v0, d0=v1−v0, d1=v2−v1, e0, e1, z=e0+e1+e2.

The differential sends e0 to d0 and e1 to d1, and kills z. This is the direct
sum of two unit contractible pairs and integral H0,H1. Each interval has
v0,d=v1−v0,e with de=d. Tensoring gives a unimodular basis and an integral
contraction onto H*(T²), with ranks1,2,1 and no torsion. Actual signed boundary
conjugation and the determinant are checked in every displayed dimension.

Replacing each v0 by the sum of all its circle/interval vertices is the
unnormalized averaging lattice. The surviving H0,H1,H1,H2 indices are

    9·2^(n−2), 3·2^(n−2), 3·2^(n−2), 2^(n−2).

They are evaluated by actual integral cuts; the primitive basis has all four
indices1. The ordered cubical diagonal gives cut cocycles alpha0,alpha1 with
pairings alpha0 cup alpha1=1 and alpha1 cup alpha0=−1 on the nine-cell torus.
Their squares vanish. This is an integral cup computation, not just a rational
spectral splitting. It retains the two origins/cuts.

The actual324 by85 marked matrix consists of all81 columns of B4 and the four
ordered triple-circle harmonic cycles. Its rank is84, its84 nonzero Smith
factors are1, and its sole integral relation is the sum of the first81 columns.
Every column is checked against the retained boundary and original integral
top-coordinate decoder. This now compares all85 chain marks simultaneously.
The original85/95 geometric attachment, physical itinerary and Hodge-cycle map
remain separate missing producers.

Lang's dyadic group uses coordinatewise mod2 addition and Walsh characters.
The two periodic translations here have order3. An exponent2 dyadic group has
no subgroup of order3, so its group-character conclusion cannot be transported
to this C3×C3 translation action by renaming the scales. The primitive chain
and cup constructions above remain valid independently. A binary refinement
realization of these retained choices is a successor question.

## 61. Nearest metrics on every retained degree, then the explicit completion

Consider first the actual complex of dimensions81,324,486,324, with d=B^t.
The separate completed case adds the81-dimensional C4. The objective is the
sum of squared Frobenius distances to identity metrics except for the literal
degree2 and3 shears with parameters1/5 and−2/9. The constraints are symmetry,
commutation with the order3 coordinate translation, and H_(k+1)d_k=d_k H_k.
Since H is symmetric, this also intertwines the flat adjoints.

The Hodge decomposition is an orthogonal sum of harmonic spaces and paired
positive-singular-value spaces. The positive squared singular values are
3,6,9,12. On each pair d/sqrt(lambda) is an isometry. Pinch away cross terms
between these reducing spaces, retain the harmonic blocks, and replace a pair
of transported blocks by their average. This is the trace-orthogonal unital
completely positive projection onto the graded commutant of d and d*. Average
the commuting coordinate translation as well. The two projections commute:
translation commutes with d,d* and their spectral projections. Hence their
composition is the orthogonal projection onto the stated common constraint.

This proves uniqueness of the Frobenius minimizer and its strict positivity:
the input G is bounded below by a positive scalar times the identity, and a
unital positive projection retains that lower bound. The exact implementation
uses rational spectral polynomials and low-rank shear terms, so no irrational
choice of singular vectors or floating-point eigensolver is needed. The saved
low-rank certificate reconstructs every metric. All differential, translation
and full-Laplacian intertwining equations are checked exactly. The minimum
squared distances are9317736241/53808401250 in the retained complex and
9459649991/53808401250 in the completion. The projection norm identity is
checked as an additional certificate; the preceding reducing-space argument,
not that scalar identity alone, proves optimality.

The actual one-step coordinate prism sends a cell without axis0 to its
axis0-sweep, with the standard orientation, and sends other cells to zero.
It gives d_chain P+P d_chain=T−I in all degrees of the completed torus. In the
retained top degree its defect has rank80, because the missing C4 term cannot
be suppressed. Thus a whole translation homotopy cannot be inferred on the
retained top complex. Even in the completion the nearest metrics do not
intertwine the prism: the successive defect ranks are18,56,56,18 (retained
lower-degree ranks18,56,50). Compatibility with d,d* and the Laplacian is
strictly weaker than compatibility with this actual sweep. The positive gasket
split metrics likewise depend on chosen complements; there is no supplied
carrier map identifying the gasket and torus metrics.

## 63. Actual recorder paths admit a first cup correction

The input is the frozen pair of complete-state first-macro paths, of lengths
788 and500. Every tape/history/head/control coordinate is retained and every
vertex in each path is distinct. Their product has394000 literal squares;
all square boundary contributions are added and the surviving2576 external
edges checked. This is the same declared product CW receiver as the original
1288-edge connector, not a new primitive square in one deterministic run.

Give a path with n edges the faithful vertex weights
w_j=(j+1)/((n+1)(n+2)/2). These are an explicit retained state, not the physical
clock or PF law. On its cochain DGA, let E average degree-zero cochains and
kill degree-one cochains. Define

    h(u)(j)=sum_(e<j)u_e−sum_e tailmass(e)u_e,
    tailmass(e)=sum_(j>e)w_j.

Then dh=identity on edge cochains, hd=identity−iE on vertex cochains, and
Eh=0. The first two identities follow by adjacent subtraction/telescoping;
the third follows from the definition of tailmass. Every actual edge-basis
column is checked. On A(X) tensor A(Y), use E_X tensor identity_Y and h_X
tensor identity_Y. This is a deformation retraction onto B=1 tensor A(Y).
The ordered cubical product makes E a unital graded B-bimodule cochain map;
the same vertex average is state preserving.

Let P=iE, m be the cochain product, and set

    K=h tensor identity+P tensor h,
    F2=E m K.

The second tensor term carries its usual Koszul sign. Direct expansion gives
dK+Kd=identity−P tensor P. Since E and m are cochain maps, and E is the identity
on B, it follows that

    E m−m(E tensor E)=d_B F2+F2 d_tensor.

This is the explicit first cup homotopy. For the step function after the
midpoint, the actual path covariance and F2(df,f) agree and are nonzero:
13002/69169 and5250/27889. Thus the first map is not multiplicative, but its
defect on this connected product is homotopic to zero. The earlier obstruction
on the disconnected-cylinder H0 algebra does not apply to this connected
receiver. A whole A-infinity or Floer construction has not been supplied.

On the vertex Hilbert space the same E gives e M_f e=M_(Ef)e. For unequal
weights the commutative-to-scalar first index is the central diagonal1/w_j;
it is not a scalar subfactor index. Vertex operator compression, the cochain
bimodule, and the first cup homotopy are distinct structures with a common
retained average. Their full original recorder/physical adapter remains open.

## 66. The fixed NS lattice forces denominator10

Use the actual two-copy NS lattice and the retained integral splitting
U=[Phi,K] from392, with K of rank40 and action T_K of order10. Put A=T_K−I.
The exact Smith form LAV=S has rank36 and36 unit factors. The last four rows
F of L identify the free coinvariants. Let Z be an integral basis of ker A.
Then FZ has Smith factors10,10,10,10 and determinant of absolute value10000.

Every invariant linear map K→K^G factors through the coinvariants. A retraction
must therefore have coordinate matrix M satisfying M(FZ)=identity. The unique
rational solution is (FZ)^(-1), and its composition with F has denominator10.
There is no integral equivariant retraction onto this specified fixed lattice.
Equivalently its rational projection is Q=(1/10)sum_(j=0)^9 T_K^j.

On NS50 the rank14 projector

    Pplus=Phi R+K Q Kleft

preserves the retained Phi/R splitting and all five fixed NS directions. It
has denominator10, is idempotent and commutes with the actual action. Clearing
the denominator gives J²=10J, not J²=J. The whole fixed averaging projector
also has denominator10. This is a new exact fixed-lattice constraint alongside
the older denominator11 Rosati projection and retained-family denominator33
Chow realization. Their images and normalizations differ, so the denominators
cannot be compared as competing minima for one problem. This does not exclude
integral equivariant projectors onto other images, does not construct a Chow
correspondence for Pplus, and does not supply original CM15 H1/cups.

## 71. Compatible actual PF stages, with their phase center retained

The old triangular all-prefix spaces of total degree at most2 and3 have
different endpoint sizes. At31 of35 endpoints, the old matrix size does not
divide the new size. An endpoint-preserving unital homomorphism M_n→M_m would
make C^m a sum of n-dimensional simple M_n modules, so divisibility is necessary.
The naive corner inclusion is not unital and the normalized PF state changes
from denominator6 to10. This rules out that proposed endpoint-preserving
unital repair, not all maps between the two direct sums.

Instead retain the six base multidegrees(a,b) with a+b≤2 and at stage k use
all actual phase paths of degrees(a+k,b+k). Each stage remains the direct sum
of full matrix algebras indexed by the actual35 endpoints. Append one blue
and one red edge and define

    E_(mu,nu) -> sum_e E_(mu e,nu e).

The common endpoint of mu,nu makes the tail set identical. Unique path
factorization proves multiplication and adjoints, and partitions every next
stage path exactly once, proving unitality and injectivity. All complete paths
and base-degree labels remain distinct. The actual counts are307→552→1044;
the first two old-stage matrix-unit checks number2901 and10092.

The actual PF equation for the balanced tail adjacency is
A_bal x=lambda_blue lambda_red x. Therefore summing successor path weights
x_endpoint/(6 lambda_blue^a lambda_red^b) reproduces each predecessor weight.
Every finite stage state is faithful and normalized. Appending(1,1) preserves
relative degree, so the equal-grade conditional expectations intertwine these
embeddings. Every endpoint retains grades−2,−1,0,1,2 and finite index5I.

The balanced adjacency has three closed strongly connected components of
sizes11,11,13. Their nonzero central projections persist through the inclusions.
Thus this declared AF inductive system is not simple. The newly found paper
2610.01460 constructs a simple AF algebra from a free H-minimal Cantor action
and an F2-amenable action. Those producers are absent here, and simplicity
already fails. That theorem is not an automatic bridge from a PF diagram.

The compatible finite algebras and expectations define a unital inductive
system. They are not asserted to be the mixed-length monomials of the original
graph algebra: prefix-overlap/Cuntz relations would require a separate faithful
realization. No infinite-index conclusion, completed quasi-basis, native
recorder cup map or metric transport is inferred.

## 72. Search surprise: correct DPP conditioning can break the chain

The atlas returned2609.20556, whose explicit Schur identity says that for an
orthogonal projection K and an admissible selected coordinate set S,
Ktilde=K−K(:,S)K(S,S)^(-1)K(S,:) is the orthogonal projection onto the remaining
subspace with those coordinates zero. This follows by choosing an orthogonal
basis adapted to the independent selected rows; it does not require a choice
of integral basis or a chain structure.

Apply this to K=identity−p^t(pp^t)^(-1)p on the actual six-cell point-quotient
gasket. K is a rational orthogonal projector and commutes with the literal
boundary. For each of the six one-cell selections, Ktilde is symmetric and
idempotent of rank4. Its four-coordinate principal minors are nonnegative
and sum to1, exactly the projection-DPP law by Cauchy–Binet. All admissible
minors are enumerated. Nevertheless every conditional projector has boundary
commutator rank1. Correct positivity, Schur conditioning and volume weights
therefore do not supply a chain-compatible choice. The source never claims
that they do.

The next question is to condition on observation spaces closed under the
differential and its adjoint, or whole singular pairs, and compare the surviving
distribution with the full-complex metric construction. This is a new persistent
paper-to-execution connection between retained choices, volume sampling and
the atlas guard. A sampler would propose choices; exact chain/cup checks would
still decide admissibility.
