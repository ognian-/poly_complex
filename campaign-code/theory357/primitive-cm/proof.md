# One actual primitive quartic CM switch, with a divisor-product alternate route

Advisory receiver-local proof for compiler-cm-primitive-field-extension.
The root proposed the actual curve and route; questions/proposals were frozen
before these checks. Existing CM source conditioning is disclosed. No first
origin, all-CM theorem, exotic-cycle or Kuga–Satake claim is made.

Let C be the smooth projective model of `y²=x⁵−1` over C, and let
`B=Jac(C)` with its principal theta polarization. The polynomial has five
simple finite roots and one branch at infinity, so Riemann–Hurwitz gives
genus2. The regular differentials `dx/y` and `x dx/y` form a basis.
The curve automorphism `(x,y)->(zeta5*x,y)` extends over infinity and
induces phi on B, preserving the principal polarization. Its pullback
eigenvalues on H^{1,0} are zeta and zeta², with conjugate eigenvalues
zeta⁴ and zeta³ on H^{0,1}. Thus its rational characteristic/minimal
polynomial is Phi5, which is irreducible over Q. Rational H1 is rank1
over `K=Q(zeta5)`. The only proper nontrivial subfield is the real
quadratic Q(sqrt5); hence the CM type{1,2} is primitive. This establishes
the primitive type without asserting a general CM-field surface producer.

## Complete labels and rational Betti normalization

All four underlying abelian surfaces are the same B; their K actions send
zeta to phi^r, for `r=(1,4,3,2)`. In representatives1,2 of the conjugate
pairs, their complete types are (++),(--),(+-),(-+). They satisfy the
non-permutation sign relation `v1+v2=v3+v4=0`. A source eigenlabel lambda
corresponds to the **physical** phi eigenindex `lambda*r^-1 mod5`.
For source labels(1,1,c,c), meaning numericalindices(1,1,4,4), these
physical indices are(1,4,3,2), all distinct. Treating all four source
labels as identity would repeat physical eigenindices and lose this test.

Choose any nonzero rational Betti vector v. Since Phi5 is irreducible,
`v,phi*v,phi²*v,phi³*v` is a rational basis. Put
`nu=integral_B v wedge phi*v wedge phi²*v wedge phi³*v`, a nonzero
rational number; no integral symplectic marking or analytic-period
algebraicity is assumed. The eigenvectors `e_j=P_j(phi*)v` have K
coefficients in this basis, where

`P_j(T)=(1/5)sum_(m=0)^4 zeta^(-jm) T^m`

reduces using `T⁴=-1-T-T²-T³` to the degree3 polynomial with coefficients
`(zeta^(-jm)-zeta^(-4j))/5`, m=0,1,2,3. This is equal to the usual
Lagrange interpolation projector on the four nontrivial eigenvalues.
The exact companion verifies all four eigenlabels, projector sums and
orthogonality. It computes

`e1 wedge e4 wedge e3 wedge e2 = (sqrt5/25) v wedge phi*v wedge phi²*v wedge phi³*v`,

where `sqrt5=-1-2zeta²-2zeta³`, and the factor's square is1/125.
Consequently `k=nu*sqrt5/25` lies in K*, by rational Betti cup/evaluation
operations. Arbitrary complex scalings of holomorphic differentials are
not used as an algebraic scalar witness. The four maps `f_i:S=B->B_i`
are literal identity morphisms of the underlying surfaces; their rational
Hodge pullbacks select these four forms with the nonzero period k.

## Entire Poincaré divisor kernels and variance

Let theta denote the actual principal polarization class. It is phi*-invariant
and can be uniquely written
`theta=a e1 wedge e4+b e2 wedge e3`, a,b in K. There are no other invariant
H1 wedge H1 eigenspaces. Principal normalization gives

`integral theta²/2=1=-ab*k`, so `a*b=-1/k` and both coefficients are nonzero.

This identity retains the actual theta normalization. The code's additional
formal invariant rational two-form is an exterior consistency check only;
it is not substituted for this actual geometric theta.

Use the actual normalized Poincaré line bundle on B×B' identified through
the principal polarization. It can be represented by
`P=m*Theta tensor pr1*Theta^-1 tensor pr2*Theta^-1`, with class
`m*theta-pr1*theta-pr2*theta`. Thus its **entire** class is the mixed class

`a(e1_old e4_new-e4_old e1_new)+b(e2_old e3_new-e3_old e2_new)`.

This also follows from Rosati phi†=phi^-1: only opposite physical
eigenindices can pair. For each physical j, the actual K-coefficient divisor

`D_j=sum_(m=0)^3 [(zeta^(-jm)-zeta^(-4j))/5]*(phi^m,id)^*P`

applies P_j(phi*) on the **old cohomology leg**. The displayed sum consists
of pullbacks of genuine line bundles along genuine algebraic morphisms.
There is no formal K-valued point endomorphism P_j to be cast into a morphism.
The entire classes for j=(1,4,3,2) are respectively
`a e1_old e4_new`, `-a e4_old e1_new`,
`-b e3_old e2_new`, `b e2_old e3_new`.
They are pure opposite-label kernels. Pullback variance is essential; a
pushforward projector would require its transported dual action.

The curve/Jacobian/automorphisms and line bundles are actual algebraic
objects over C (indeed number fields after choices). Q-coefficient Chow
means rational cycle coefficients on that fixed complex object; it does
not mean every displayed morphism descends to Q. Their K-linear combinations
are explicit combinations of actual rational-coefficient divisors.

## Proper surface route, exact degree and alternate divisor product

Let A=B1×B2×B3×B4, dimension8, and let z=f_*[B] be the diagonal surface
cycle in CH^6(A). On A×A' pull the four D_j from their old/new pairs and
multiply. Moving the new degree1 factors after all old factors entails
six swaps, with positive total sign. Thus the product class is
`t_alpha t_beta`, where

`t_beta=a²b²*(e4_slot1 e1_slot2 e2_slot3 e3_slot4)=k^-2*t_e`.

Proper pushforward along the A factor gives an actual K-coefficient cycle
W with class `k*t_beta=k^-1*t_e`. Its output codimension is
`6+4-8=2`. Replacing the Poincaré divisors by graphs of phi would instead
use codimension2 per kernel and output `6+8-8=6`, so that tempting route
fails the target degree before any claimed period is considered.

There is a shorter independent route: on output slots(1,2), use D_4's
construction, and on slots(3,4), use D_2. Their product has entire class
`(-a*b)*t_e=k^-1*t_e`, the same as W. This is equality of cohomology
classes, not an asserted Chow rational-equivalence relation between the
two construction routes. Multiplying either actual K-cycle by k realizes
the normalized pure class t_e. The output is therefore already a product
of projected Poincaré divisors; the non-permutation *relabelled* CM switch
does not make it an exotic Hodge class or a general primitive-CM advance.

Expand the actual K-coefficient cycle in the rational field basis
(1,zeta,zeta²,zeta³). Each coefficient is an actual Q-coefficient Chow cycle
on A'. Rational Betti coefficient extraction commutes with rational proper
pushforward and cycle class. The exact tensor has256 monomials and its four
rational coefficient vectors have rank4. Independently, its four Galois
conjugates lie on four distinct first-slot physical eigenlines, so they
are independent; the embedding matrix of the field basis is invertible,
which identifies the same four-dimensional rational component span.

The precise output is a primitive quartic-field, non-permutation typed
surface/divisor realization, with a direct divisor-product proof and exact
normalization. Remaining debt for numeric native coordinates is the actual
integral/rational Betti marking and theta coordinates of this Jacobian;
the written construction holds for every such rational cyclic marking.
General primitive CM fields/types, complete universal cycle targets, and
Kuga–Satake correspondences remain open. The inherited source surface
criterion supplies the conceptual route; this example reconstructs its
actual maps, divisors, signs and proper target degree independently.
