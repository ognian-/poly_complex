# Theory379 geometry: nontrivial response, boundary gluing, and arithmetic producers

Advisory mathematics for root review. Prospective questions and current-atlas
retrieval precede these constructors. No native port or automatic promotion is
claimed. The two public arithmetic programs have exact guards and do not
certify unspecified geometric inputs.

## G1. Integral gluing retains the nonseparating torus

For a connected nodal projective curve with smooth connected normalization
components C_v and labelled oriented nodes e=(v,w), a line bundle with fixed
restrictions L_v is specified by nonzero identifications of the two node
fibres. After choosing fibre trivializations these are q_e in G_m. Changing
component scalar trivializations c_v changes q_e to c_w q_e/c_v. The diagonal
scalar acts trivially. Choose a spanning tree T and fix c at a root. Recursively
set c_w=c_v/q_e on each forward tree edge. All tree gluing values become 1;
the remaining |E|-|V|+1 values are independent coordinates on the quotient.
This argument works over every base ring for unit-valued gluing; the integer
incidence matrix has Smith nonzero factors all 1, as a spanning-tree minor is
unimodular. It is integral, not only a rational rank computation.

The new executor normalizes this actual gluing quotient and rejects a demand
for a product of normalization Jacobians whenever the graph has a cycle.
For two elliptic components with two edges, q=(2,3) normalizes to (1,3/2).
For one elliptic component with one self-node, q=2 survives unchanged. A
single separating edge normalizes completely. Zero gluing is rejected because
it is not a locally free sheaf. Compactification by torsion-free sheaves needs
additional strata and stability; it is not obtained by allowing q=0 in this
program. Source2610.01829 lines473–518 gives the actual separating-node
restriction/gluing statement and retains edge-preserving automorphisms.
Our graph quotient reconstructs why its separating hypothesis matters.

There is an actual new genus-two receiver. On E:y²=x³−x over Q identify
P=(0,0) with O, the point at infinity. This gives an irreducible one-nodal
projective curve C of arithmetic genus 2. Its generalized Jacobian fits

    1 -> G_m -> Pic^0(C) -> E -> 0.

The extension under Ext^1(E,G_m)=Pic^0(E) is the node difference P−O, up to the
orientation sign. One can see it directly from the Poincare line bundle: the
fibre of the gluing isomorphism torsor is Hom(L_P,L_O); as L varies in Pic^0(E),
this is the line bundle evaluating the universal Poincare bundle on O−P.
The point P is nonzero two-torsion since its y-coordinate is zero and
P=−P. Thus the extension is nontrivial, while pullback along [2]:E->E splits
it. Splitting follows from [2]^*(P−O)=2(P−O)=0 in Pic^0(E). It follows that
there is a degree-four isogeny E×G_m -> Pic^0(C) after choosing a splitting of
the pullback. Its kernel has order four; this is not an isomorphism of the
original integral/group receiver. The splitting itself is a retained choice.
The normalization sequence 1->O_C^*->nu_*O_E^*->G_m(node)->1 proves the torus
extension; the Poincare classification and standard elliptic duality are the
explicit geometric imports. This is stronger than the old constant separating
family, but supplies none of the six/fifteen universal closure-cycle pairings.
Exchanging node branches inverts q and negates the extension class; the class
here is unchanged because it is two-torsion, while the torus action is still
inversion. Passing to an unlabelled graph must retain that action.

## G2. A nontrivial compact moment correspondence with an implemented level test

Take Y=(P1_C)^n, n<=6, with positive area scales A_i and circle action
phi_i -> phi_i+w_i theta, where each nonzero w_i is integral. On the dense
cylindrical chart t_i in(-1,1), omega=sum A_i dphi_i wedge dt_i; this extends
smoothly over the two poles on every P1. With the source's infinitesimal
generator v#=-sum w_i partial_phi_i, the moment map is

    mu=-sum w_i A_i t_i.

The source2609.12033 convention is Omega=-omega_can on T*S1, hence the ambient
form of its moment Lagrangian is omega_can - omega_Y + omega_Y. In coordinates
omega_can=dtheta wedge dp. The actual map

    (theta,phi,t) |-> (theta,mu(t),phi,t,phi+w theta,t)

is globally an embedding S1×Y into T*S1×Y^-×Y. Its pullback is zero: the
cotangent term is -sum w_i A_i dtheta wedge dt_i and the action term is the
opposite. Its dimension 1+2n is half of 2+4n. This is a nontrivial compact
Hamiltonian carrier, unlike the preceding trivial CM-surface action.
Y is closed, connected and spin since c1(Y)=2 sum H_i. The source theorem
lines214–223 therefore supplies tautological unobstructedness of L_mu.
This is a source-theorem import, not a computed Floer differential.

All orbit stabilizers are computed exactly. A point whose non-pole coordinate
set is I has finite stabilizer of order gcd(|w_i|:i in I), or the full S1 if
I is empty. For a pole/interior pattern, the attainable moment levels form the
open interval with centre -sum_poles w_i A_i t_i and radius
sum_interior |w_i|A_i. Enumerating these patterns tests freeness and regularity
without sampling. At a free regular level ell, shifting mu by ell gives an
actual embedded response

    Delta_ell=mu^{-1}(ell) ×_{Y//_ell S1} mu^{-1}(ell) in Y^-×Y.

For n=1,w=A=1,ell=0, this is the equator×equator torus. For the changed valid
receiver n=2,w=(1,1),A=(1,2),ell=0, critical values are -3,-1,1,3, and all
meeting strata have trivial stabilizer. Weight2 at the one-sphere equator is
regular but not free; the program rejects it when free embedded composition
is requested. Pole levels and the wrong symplectic/moment signs also reject.
The source geometric-transformation result supplies existence of a bounding
cochain on Delta_ell. It explicitly does NOT say this cochain is zero. No
HF rank, product, disc count, quilt/continuation map or original response
adapter follows just from this level computation.

The normalized Liouville pushforward is also exact: independent t_i are
uniform on[-1,1], so mu is the sum of uniforms on[-b_i,b_i], b_i=|w_i|A_i.
At a regular level ell its density is

    sum_{S subset [n]} (-1)^|S| (ell+sum b_i-2 sum_{i in S}b_i)_+^(n-1)
    / ((n-1)! product_i(2b_i)).

This follows by integrating the positive simplex and inclusion-exclusion on
the box, with the actual normalization retained. It gives density1/2 for the
one-sphere example and1/4 for the changed two-sphere level. A compact supported
piecewise polynomial moment law cannot equal the unbounded Gamma law. This
is an exact shared slice-volume mechanism, not an identification of clocks,
metrics, entropy references or native objects.

## G3a. CM11: actual fat primes and every-power Frobenius fields

The completed receiver is A=Jac(y²=x¹¹−1), with End^0(A_Qbar)=E=Q(zeta11).
Theory378 supplied good ordinary reduction at p=23 and67; we use that result,
not repeat it as a new discovery. The new full Frobenius polynomials are

p23: T10−12T9+67T8−144T7−582T6+5048T5−13386T4−76176T3
     +815189T2−3358092T+6436343;
p67: T10+32T9+463T8+3904T7+23002T6+144704T5+1541134T4
     +17525056T3+139253269T2+644835872T+1350125107.

Exact Sage computation proves that each is irreducible over Q and splits into
ten distinct roots in E. A second finite sum construction computes the
Jacobi sums J(psi^k,phi), where psi(g)=zeta11, phi is the quadratic character
and g generates Fp*. Their product polynomial equals the displayed polynomial
exactly at both primes. Since both p are3 modulo4, these sums have the
correct positive eigenvalue sign for our minus curve. The Jacobi-sum
cohomology identification is standard; the comparison to an independently
implemented hyperelliptic Frobenius algorithm supplies a separate exact check.

Choose any root pi in E. The receipt lists its full power-basis coordinates,
checks pi*bar(pi)=p, and tests every sigma_a:zeta->zeta^a. All nine nonidentity
ratios sigma_a(pi)/pi fail rho^22=1. All roots of unity in Q(zeta11) are mu22
(the standard cyclotomic roots-of-unity theorem). Therefore none of these
ratios is any root of unity. For every positive integer r, an automorphism
fixing pi^r would have ratio an rth root of unity, hence would be the identity.
Galois correspondence gives Q(pi^r)=E for every r>0. This is an all-r proof
using finite exact tests, not a bounded search through exponents.

By the Weil and Honda–Tate classification, irreducible degree2g Frobenius
polynomial makes A_p simple. The ordinary simple case has commutative
endomorphism algebra Q(pi)=E. The same holds over every F_(p^r), because
pi^r still has degree10 and the variety stays ordinary. Every geometric
endomorphism descends to a finite extension, so

    End^0(A_p/Fpbar)=E,  dimension_Q=10.

Good-reduction specialization injects End^0(A_Qbar) into this algebra. Both
have dimension10, hence it is surjective. This verifies the EXACT rational
fat-prime condition of2405.20394v5 lines881–905, equation(fat prime condition),
which compares geometric End^0 dimensions. It does not assert equality of
integral endomorphism orders, integral Tate modules or all cycle lattices.
The source's rational fatness premise is now met at two actual primes; no
arbitrary Kuga–Satake tensor, cycle-weight certificate or proper target
correspondence is supplied by it.

## G3b. Cubic329: a new incidence producer class and its exact span obstruction

Let X be the already verified smooth pinned cubic fourfold, F(X) its smooth
four-dimensional Fano variety of lines, and I its incidence variety, with
q:I->F and p:I->X. Write g=c1(U*) and c=c2(U*) on F, and h=c1(O_X(1)).
Three sufficiently general Plucker hyperplanes cut an actual smooth integral
curve C in F (Bertini and connectedness are imported). Its incidence P1-bundle
I_C is an actual ruled surface with a proper map to X, and

    p_*q^*(g^3)=36 h^2,       p_*q^*(g c)=15 h^2.

Here is a direct intersection computation retaining exceptional terms. Over
X let Q=(C6 tensor O)/O(-h), rank5. P(Q) parametrizes line directions at x;
write xi=c1(O_P(Q)(1)). The universal rank2 plane has determinant class
h+xi and second Chern class h xi. The three successive coefficients of the
cubic restricted to the line vanish in line bundles with Chern roots
2h+xi, h+2xi, 3xi. Their common zero scheme is I and has the expected
codimension3; the filtration is enough for its top Chern product. Thus push
(h+xi)^3 or (h+xi)h xi times their product from P(Q) to X. Since
c(Q)=(1-h)^-1, the projective-bundle formula gives p_*(xi^4)=1,
p_*(xi^5)=-h, p_*(xi^6)=0. The first expanded coefficients of
h²xi4,hxi5,xi6 are69,33,6, hence69−33=36. For the second they are21,6,0,
hence21−6=15. This is an exact Chow calculation in the supplied incidence
family, not merely an ambient rank count.

The image of I_C is a surface: a positive-dimensional family of distinct
lines cannot have a one-dimensional union. If its generic degree is delta,
then delta[S_C]=36h², so [S_C] belongs to Qh². This gives actual new ruled
producers, outside the earlier divisor-liaison construction as a method, but
no enlargement of V=Qh²+Q[S_scroll]. Every codimension3 tautological curve
class ag³+bgc has cylinder class(36a+15b)h². An independent cubic target now
needs a nontautological curve class in F with marked nonzero residual, or a
different correspondence. The computation does not say all curves in F are
tautological, or that the independently marked target exists.

## G3c. CM19 five-branch cubic-symmetry fibres

The new family is the smooth normalization of y19=x^a(x³−1)^b, for1<=a,b<=18
with a+3b nonzero mod19. There are306 choices, genus27, and an actual order3
nondeck automorphism tau(x,y)=(omega x,omega^a y). The quotient is genus9,
with u=x³,v=y/x^a satisfying v19=u^(-6a)(u−1)^b. The complementary Prym has
dimension18 and action by E57=Q(zeta57). This is a five-branch family, distinct
from the old genus18 four-branch involution family.

For deck character -j, put f=floor(ja/19) and
D=floor(j(a+3b)/19)−floor(ja/19)−3floor(jb/19). A basis of holomorphic forms
is x^(f+m)(x³−1)^floor(jb/19) dx/y^j, 0<=m<D. Orders at0, the three simple
roots and infinity establish this formula. Tau has exponent f+m+1−aj mod3.
Each tau bucket has9 forms. Bucket0 is the quotient type; buckets1,2 specify
the full E57 CM type of the Prym. All306 quotient types fail to equal the
prescribed primitive E19 type Phi={1,2,4,5,7,8,9,13,16} under18 relabelings.
Only18 Prym types are induced from E19 (the two nontrivial buckets agree),
and these also fail all18 matches. Therefore this family supplies no copy
of the specified B even through its dimension18 Prym.

For completeness of the latter conclusion: if a dimension18 CM abelian
variety carrying E57 contains the simple ninefold B with End0(B)=E19, its
B-isotypic component is E57-stable (central idempotents of the endomorphism
algebra commute with every field element). E57 has degree36, so that component
has dimension at least18, hence is the whole Prym and is isogenous to B².
The E57 type must then be induced from the E19 type, up to its Galois labels.
Our two-bucket test rejects exactly that possibility. This does not exclude
other isolated fibres, correspondences without such a H1 factor, or the proper
mixed CH2 seed itself. The quotient has ramification degree4 by
Riemann–Hurwitz:2*27−2=3(2*9−2)+4; the two branch points
have ramification index3. Spin transport requires a square root of the
ramification line, and the derivative kills positive metric directions there.

## CM15 producer watch after these constructions

CM15's same-surface H1 maps and sufficient level are completed inputs. The
new nodal curve, compact toric moment carrier, cubic ruled incidence surfaces
and CM19 five-branch curves do not silently replace its missing ordered cup.
For any rational Hodge maps to a projective surface S, that cup is evaluation
on a_*[S] in the Albanese variety. If a_*[S] is in the algebra generated by
divisor classes, the completed six-pair Hodge vanishings and polarization
identity force the exceptional four-cup to vanish, term by term. Thus this
criterion extends from ample complete intersections to any surface with a
divisor-generated Albanese class, including generically finite degree-d
covers with all four maps pulled back from the old zero-cup surface: their
ordered integral is d times zero. Birational modifications with those retained
maps also preserve it. New H1 not descending from the base is expressly not
excluded. The actual next source operand remains a nondivisor Albanese class
or a computed ball/theta rational H1 image with nonzero ordered period; twelve
exceptional cycle directions and integral5 gluing stay separate.

## G4. All orders and weights on the actual elliptic ruled surface

The actual retained carrier is S=P(O_E directsum L), deg(L)=1, over the
elliptic curve E. Theory378's complete weight-five clutching is an input, not
a new result. There is now an all-order obstruction:

    H^0(S,E_(k,m)) = C*(pi^*dz)^m,       every k>=1,m>=1,

for invariant polynomial jet differentials with their usual reparametrization
weight m. Here is a proof that does not extrapolate finite matrix ranks.
Over a simply connected base coordinate disk U, S|U=U×P1. The base jet
variables z',...,z^(k) are fixed by a change of the P1 chart. Decompose a
Green–Griffiths jet polynomial by its base monomial. Each coefficient is a
vertical polynomial jet differential on P1. For positive vertical weight r,
its standard jet-order filtration has graded factors tensor products of
Sym^(l_j)(Omega_P1), with sum j*l_j=r. Each has degree -2 sum l_j<0.
By induction through the filtration its space of global sections is zero.
For r=0 the coefficient is constant along P1. Thus every global jet polynomial
on pi^-1(U) is a polynomial solely in the base jet variables, with coefficients
holomorphic in z. The nontrivial line-bundle transition does not create a new
coefficient: this conclusion is intrinsic, saying it descends from base jets.

Finally, the unipotent group of k-jets of source reparametrizations acts
transitively on one-dimensional regular jets with a fixed first derivative.
Explicitly solve the inverse formal series recursively on z'!=0 and change
parameter to make z''=...=z^(k)=0. An invariant polynomial of weight m is
therefore a(z)*(z')^m on that dense open; the polynomial identity holds on all
jets. Global gluing gives a section of K_E^m, which is one-dimensional since
E is elliptic and dz never vanishes. Conversely (pi^*dz)^m is an actual
section. Hence the displayed identity follows, in characteristic zero; it is
not asserted in positive characteristic where the reparametrization step and
invariant theory differ. Every global invariant jet differential on this
carrier vanishes on a jet whose first base derivative is zero, including all
vertical jets. Raising order or weight cannot repair the old vertical
separation failure. Support/local constructions, other carriers, and retained
spin/metric/Floer comparisons remain live.
