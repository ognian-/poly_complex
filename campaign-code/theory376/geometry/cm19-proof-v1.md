# CM19: one cyclic seed, and an exact obstruction to the divisor calculus

This is advisory receiver-local mathematics. The actual primitive polarized
ninefold B, its integral cohomological lattice Z[zeta19], the rank-six
determinant subspace D in H3(B,Q), and the elliptic C with
y²=x³−152x+722 are the pinned Theory374/375 inputs. The physical integral
Betti marking of B remains missing. The physical C5 marking is a separate
completed input and is not reopened here. All cycle groups below have rational
coefficients on smooth projective complex varieties.

The literal question and prospective proposal were frozen in
question-proposal-seal-v1.json. The local source-before-constructor receipt pins
the actual reviewed query and the complete source surface criterion, whose
same-surface nonzero period remains a hypothesis. The exact computation is
cm19_seed_v1.py and CM19-one-seed-cyclic-producer-reduction-v1.json.

## 1. An actual algebraic degree-343 endomorphism

Put E=Q(zeta19), eta=zeta+zeta^7+zeta^11 and K=Q(eta). The exact polynomials are

    minpoly(eta) = x6+x5+2x4−8x3−x2+5x+7,
    minpoly(eta³) = x6−29x5+257x4−740x3+1457x2−946x+343.

In particular Q(eta³)=K. Multiplication by eta preserves the supplied
cohomological lattice Z[zeta19]; its full integral 18 by 18 matrix has
determinant343. Dualizing gives a homomorphism of the actual analytic torus B
with this cohomological pullback. It is holomorphic since E acts by Hodge
endomorphisms. The classical theorem that a homomorphism of complex abelian
varieties is algebraic makes this an actual algebraic isogeny [eta]:B→B.
Its degree is the absolute determinant343. No principal polarization, chosen
coordinate equation of B, or explicit integral physical marking is assumed.
This use of the dual lattice is necessary: an arbitrary rational Hodge
endomorphism would first require denominator clearing.

On D=Res_K/Q det_K H1(B,Q), a K-scalar eta acts by eta³. Thus the actual
pullback [eta]* on D is multiplication by a=eta³. In the existing rational
basis w_l=sum_j sigma^j(eta)^l d_j, this sends w_l to w_(l+3), reduced by
the polynomial of eta. The six columns 1,a,...,a5 have determinant−391363
in the basis 1,eta,...,eta5. The computational receipt supplies this integer
matrix, its rational inverse and the full integral endomorphism matrix.

## 2. Algebraic mixed-degree isolation

Let R_X=[2]_X* act on cycles by pullback. On H^i(X,Q), R_X is 2^i. Define

    q_C(u) = (u−1)(u−4)/((2−1)(2−4)),
    q_B(u) = product_(0≤i≤18,i≠3) (u−2^i)/(8−2^i).

These rational polynomials define actual rational linear combinations of
pullbacks along algebraic graphs. Consequently

    Gamma^mix = q_C(R_C) q_B(R_B) Gamma

is an actual rational CH2 class whenever Gamma is one. Its cohomology class
is exactly the H1(C) tensor H3(B) Künneth component of cl(Gamma). A theorem
that these particular polynomials are idempotents on the entire Chow ring is
not needed or claimed. They are idempotent on cohomology and realize the
required cohomological projectors algebraically.

All mixed Hodge classes in this Künneth component form the six-dimensional
space W already computed in Theory375. The H1(C) tensor D inclusion exhausts
W. In particular there is no further ordinary-divisor part inside W to remove:
the ordinary45 directions of H4(C×B) lie outside this mixed component.
The nonzero-seed condition is cl(Gamma^mix)≠0, not merely cl(Gamma)≠0.
For example, any nonzero product of divisors fails this condition.

## 3. Every nonzero rational seed generates all six directions

Retain L=Q(sqrt(−19)) and the fixed rational Hodge comparison
H1(C,Q)=L, D(1)=K. The CM type on K is induced from L, so

    W ≅ Hom_Hdg(H1(C)(−1),D) = Hom_L(L,K) ≅ K.

The first identification uses the actual polarization/Poincaré pairing on C;
the order, Tate twist and its rational normalization must be retained in any
measured Betti matrix. Write the map associated to a seed as f_z(x)=zx for
z in K. A nonzero seed gives z≠0. For j=0,...,5 define actual proper cycles

    Gamma_j = (id_C × [eta]^j)* Gamma^mix.

Their maps are f_(a^j z). Indeed pullback of the target B component in the
cross-cycle acts by [eta]* on the H3(B) output; this is not pushforward or
the trace map. Multiplication by nonzero z is invertible in K. Therefore

    det[z,az,...,a5z] = Norm_K/Q(z) · (−391363) ≠ 0.

This proves cyclicity for every nonzero rational mixed seed, not just the six
test examples. The examples test normalization and coefficient reconstruction.
The zero seed is the exact hostile control, with determinant zero.

The existing basis 1,eta,eta² of K over L now gives all three required maps
simultaneously. If O_z denotes the displayed six-column rational matrix,
solve

    O_z c_r = coordinates(eta^r),  r=0,1,2.

Then sum_j c_(r,j) Gamma_j acts exactly by f_(eta^r). The receipt supplies
these three rational coefficient rows for six distinct nonzero trial z.
For an actual seed, its full marked rational Betti coordinate z is necessary
before claiming the three prescribed maps. Rational denominators are allowed
in CH_Q; this gives no integral saturation assertion. Replacing the abstract
basis by physical B periods remains a separate marking obligation.

Once these three correspondences are actually supplied, the earlier proper
intersection formula using the nine divisors on C³ produces the nine balanced
H6 directions on B, and hence its six exceptional projections. The new result
reduces the initial cycle input to one nonzero mixed rational proper cycle.
It constructs no such seed, and therefore no exceptional CH2 or CH3 cycle.

## 4. A stable obstruction for the whole divisor/isogeny calculus

The independent complete-sign two-factor check gives Hom_Hdg(H1(C),H1(B))=0,
hence Hom(C,B)=Hom(B,C)=0 up to isogeny. For every r,s, on A=C^r×B^s,
the Künneth decomposition of H2 has no Hodge class in
H1(C^r) tensor H1(B^s). The Lefschetz (1,1) theorem consequently places every
divisor class in the direct sum H2(C^r) ⊕ H2(B^s).

Consider the rational cohomological calculus generated by these divisors on
all powers, their products and external products, rational linear combinations,
pullbacks and proper pushforwards along homomorphisms, translations, and the
Poincaré Fourier transforms and their composites. Every generated class has
even degree in the aggregate C-block and even degree in the aggregate B-block.
Products add even degrees. Homomorphisms are block diagonal by the vanishing
of cross Hom; pullback preserves the block degrees, and pushforward shifts
each block degree by twice the corresponding relative dimension. Translations
act trivially on cohomology. The Poincaré class has no cross-isotypic component;
in each individual block its Fourier operation changes i to 2 dim(block)−i,
which preserves parity. Equivalently its exponential and integration retain
even aggregate parity directly. Graphs of homomorphisms and the cohomological
projectors just constructed obey the same rule.

The desired H1(C) tensor H3(B) has odd degree in both blocks. Its intersection
with this entire generated calculus is therefore zero. This proves a bounded
producer-class obstruction including all divisor products on arbitrary powers,
isogeny transport, graph correspondences built from them, Pontryagin products
and Fourier conversion. It does not prohibit arbitrary algebraic cycles.
An existing proper cross-cycle seed would leave this calculus immediately.

This also rejects a tempting same-surface construction. A complete-intersection
surface in any C^r×B^s has divisor-generated class and thus pairs to zero with
one selected C H1 factor and three selected B H1 factors. A generically finite
cover or resolution multiplies the same integral by its degree, so cannot
repair its vanishing. For a surface dominated by a product of two curves,
pull back the four H1 classes to that product. Each surviving cup term pairs
two classes on each curve. One pair necessarily contains its C class and a B
class. Such a pairing induces a Hodge map H1(C)→H1(B)^*(−1), which is zero
by the same cross-Hom calculation and B polarization. Thus every term vanishes.
For a rational dominant map resolve its graph; blowups preserve H1 and its
fourfold integral, so the argument still applies in characteristic zero.

The exact source surface criterion remains viable only with a surface outside
these producer classes and actual rational H1 maps/nonzero ordered period.
The source theorem's existence claim is not promoted by this receiver-local
obstruction.

## 5. A new finite Fermat-quotient exclusion

For the degree19 Fermat curve x19+y19=1, holomorphic differentials
x^(a−1)y^(b−19) dx have a,b≥1 and a+b≤18. Their eigencharacters are
(a,b,c), where a+b+c=19 with each entry nonzero mod19. Acting on a character
by k∈(Z/19)^× gives a holomorphic line exactly when

    <ka> + <kb> + <kc> = 19,

with representatives 1,...,18. The opposite sum38 gives its antiholomorphic
conjugate. This differential basis proves the CM-type test directly; it is
not an appeal to an unverified taxonomy of CM abelian varieties.

Exhaust all306 ordered nonzero triples with a+b+c=0 mod19. They yield60
distinct literal nine-element types. None equals the actual Phi, and none
equals any of its18 Galois relabelings. Hence no rational H1 character-orbit
factor of this degree19 Fermat Jacobian has the actual CM19 type. In
particular the straightforward three-branch degree19 cyclic quotient route
does not realize this B with the prescribed E-action. The calculation is
exhaustive only in that family. Curves of other degrees, higher branch counts,
higher Fermat varieties and general cycle correspondences remain open.

## Residual and successor

The strongest remaining producer is one actual rational proper
Gamma∈CH2(C×B) with nonzero mixed projection, together with its full marked
Betti coordinate z. This is a concrete weaker input than six separately
constructed cycles. Seek it using a non-tautological surface satisfying the
four rational-map and ordered-period criterion, or another proper-cycle
construction outside the parity-preserving calculus. Retain the independent
physical CM19 integral marking and all original CM15/cubic329/KS receivers.
No parent, standing hard gate, or native execution port is closed here.
