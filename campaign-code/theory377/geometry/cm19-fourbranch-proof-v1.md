# CM19: actual four-branch curves and a failed new H1 splitting

Use the already supplied polarized ninefold B with E=Q(zeta19) and type Phi={1,2,4,5,7,8,9,13,16}. This fixes the Hodge receiver; an arbitrary genus-nine factor is not interchangeable with B. The prior three-branch exclusion is a bounded necessary input, not a universal exclusion of cyclic covers. The new class is the smooth projective normalization X_lambda of y^19=x(x-1)(x-lambda)^5 for lambda !=0,1. All four branch points have ramification index19, with residues (1,1,5,12); Riemann–Hurwitz gives 2g-2=-38+4*18=34, so g=18 and H1 is E-rank two.

Here is a direct differential calculation, avoiding an imported character convention. For y^N=product(x-a_i)^b_i with three finite branch points and B=sum b_i, a differential of eigencharacter zeta^(-j) is

    P(x) product(x-a_i)^floor(j*b_i/N) dx/y^j.

At a finite branch point its order is N floor(j*b_i/N)-j*b_i+N-1, which is nonnegative. At infinity, use x=t^-N and y asymptotic to t^-B: holomorphicity is equivalent to deg(P)<=floor(jB/N)-sum floor(j*b_i/N)-1. Thus the dimension for character k=-j is -1+sum_{all four i}((-k*b_i) mod N)/N. All residues here are nonzero; the formula also gives the correct zero-dimensional spaces.

The exact new enumeration tests all 5526 ordered nonzero branch quadruples modulo19 summing to zero. An E-line of type Phi can lie in H1 only if 0<=d_k-1_Phi(k)<=1 for every k. Exactly1842 ordered quadruples (89 unordered multisets) meet this necessary condition. For (1,1,5,12), the dimensions for k=1,...,18 are

    2,2,1,2,2,1,1,2,1,1,0,1,1,0,0,1,0,0.

This repairs the overly restrictive constructor class consisting only of three-branch factors. It does not construct an E-rational Hodge projector or a cycle. The differential computation was independently checked against the finite-branch floor formula; the old three-branch exact-target comparison is retained as a hostile control only.

We then tested an **actual new H1 map**, rather than inferring one from the dimensions. At lambda=1/2 put t=x-1/2. The equation is y^19=t^5(t²-1/4), and tau(t,y)=(-t,-y) is an involution commuting with E. It fixes exactly the ramification points t=0 and t=infinity. Consequently its quotient has genus9. Explicit invariant functions are u=t², v=y/t, with quotient equation v^19=u^-7(u-1/4). This is an algebraic degree-two map on the smooth projective normalizations.

For j=1,...,18 a basis of holomorphic differentials is t^(floor(5j/19)+m) dt/y^j, where 0<=m<floor(7j/19)-floor(5j/19). Tau acts by (-1)^(floor(5j/19)+m+1-j). Taking its +1 and -1 eigenspaces yields respectively the quotient CM type

    {1,2,4,5,7,8,10,13,16}

and the Prym CM type

    {1,2,3,4,5,6,8,9,12}.

An exact comparison over all18 automorphisms k->a*k mod19 rejects both as the target Phi. Thus this particular genuine double-cover splitting fails to produce the required B-map. It also demonstrates concretely why passing total character multiplicities does not certify the desired factor. No exclusion is asserted for other lambda, other covers, nondeck correspondences, or an independently supplied B Hodge map.

Orthogonal primary check: Borowka, *Non-simple principally polarised abelian varieties*, DOI 10.1007/s10231-015-0527-6, Theorems6–7. Its double-cover polarization conclusions concern specified types inside a principally polarized Jacobian, with explicit dimension/parity and branch assumptions. The actual B polarization type (1,D,...,D), D=2078263380961757791, is not automatically the type (2,...,2) in Theorem7. Neither that theorem nor the existence of this quotient identifies B with a Jacobian. This independent source guard agrees with the direct type rejection above.

A future successful input must give an E-rational rank-one Hodge idempotent for the actual curve periods with image type Phi (or an actual algebraic correspondence inducing that image), plus the ordered mixed (1,3) surface-period comparison. The existing single-seed facet already records these residuals; no duplicate pending companion is needed. The six-dimensional determinant_K mechanism can then amplify one proper nonzero mixed CH2 seed, but these new covers have not supplied it. The even-block divisor/isogeny/Fourier obstruction remains unchanged for that restricted construction algebra.

Authority: explicit geometric construction and differential proof; finite enumeration computational; primary polarization theorem source-scoped; no native realization, nonzero period, cycle, or atlas promotion.

## A genuine varying-period test

The four-branch family also admits a concrete monodromy test, beyond the isolated involution. In the character k=16 (j=3), the actual holomorphic differential is dx/y³. For a lifted path from0 to1, completed to a closed cycle by subtracting its nontrivial deck translate, its period is a nonzero constant times

    (-lambda)^(-15/19) integral_0^1 t^(-3/19)(1-t)^(-3/19)(1-z*t)^(-15/19) dt,
    z=1/lambda.

Choose first a simply connected domain with |z|<1 and consistent branches. The factor from closing the lifted path is nonzero since zeta19^3 !=1. Termwise integration gives a nonzero beta constant times F(a,b;c;z), with a=15/19, b=16/19, c=32/19. Independently, the exact integrand identity

    [z(1-z)∂z²+(c-(a+b+1)z)∂z-ab] w
      =∂t[-a*t(1-t)/(1-zt)*w]

proves the differential equation; the endpoint terms vanish since b and c-b are positive. Analytic continuation then applies on the punctured lambda line.

The primary monodromy theorem is Beukers–Heckman, *Inventiones*95 (1989), Propositions3.2–3.3 and Theorem3.5, read and pinned before this constructor. Numerator eigenvalues are zeta19^15,zeta19^16 and denominator eigenvalues are1,zeta19^13. They are disjoint. In the Levelt companion basis A and B have these respective characteristic polynomials and A^-1 B differs from identity by rank one. Our exact cyclotomic calculation checks these facts, finds a one-dimensional simultaneous centralizer, and, more strongly, verifies that neither of the two A-eigenlines is B-invariant. Thus the full monodromy representation is irreducible. A single nonzero period and its continuations span this two-dimensional solution space; the corresponding curve eigenspace has rank two, so this is the full eigenspace period local system, up to the displayed scalar twist. Scalar twists do not change invariant subspaces.

Consequently there is no E-rank-one flat sub-local system over the full base P1 minus{0,1,infinity}. A globally defined flat projector intended to provide B uniformly in this family is rejected. This is **not** a claim that no special fibre has a B-factor, nor a claim about a projector after finite base change, nor a numerical proof that an individual period is transcendental. At lambda=1/2 the special quotient/Prym splitting above is fully compatible with irreducible varying monodromy: a fibre decomposition need not extend horizontally. The remaining successful route must locate and certify special-fibre Hodge data, use an appropriately justified base change, or supply a different correspondence.
