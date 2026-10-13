# Theory395 root constructions and limits

These derivations concern actual named inputs. The code and finite receipts
test their algebra; neither a numerical check nor this document is a Lean
proof. Root integration and independent review remain necessary. Automatic
promotions are zero.

## The actual AF scale operator and modular localization

Use the tagged balanced-tail AF system of Theory393 and the corrected
nontracial PF state of Theory394. Write its finite stages as A_k. The
one-step positive weighted partial traces compose compatibly and preserve
the PF state phi. The retained density rho=cD lies in A_0, is positive,
invertible and has six eigenvalues. It implements phi relative to the
faithful finite reference trace. All A_k are invariant under its modular
action. Thus the finite-stage conditional maps extend to normal
phi-preserving expectations on the nine-factor von Neumann closure M.
Their L2(phi) extensions are orthogonal projections: the matrix-unit
adjoint identity is checked on all10092 next-stage units, including actual
offdiagonal nontracial weights. Tower composition gives E_j E_k=E_min(j,k).

For this new construction put E_n=E_{A_(3+3n)}, n>=0. The union is
L2-dense, so E_n tends strongly to1. Set Q_n=E_n-E_(n-1), n>=1, and
lambda_n=16^n, lambda_0=0. Define

    L x = sum_(n>=1) lambda_n Q_n x,
    Dom L = {x: sum lambda_n^2 ||Q_n x||_phi^2 < infinity}.

Orthogonal direct sums give a positive selfadjoint operator. Finite-stage
vectors have finitely many details and form an operator core, as their
truncations converge in the graph norm. For t>0,

    exp(-tL) = sum_(n>=0) [exp(-t lambda_n)-exp(-t lambda_(n+1))] E_n.

The coefficients are positive and sum to1. This norm-convergent convex
sum of normal unital completely positive phi-preserving maps is normal,
unital, completely positive and phi preserving. Its L2 spectral expansion
proves the semigroup law and strong continuity. On the AF Cstar algebra,
finite-stage approximation also gives norm continuity at0 for each element.
Its kernel is A_3, not merely the nine-dimensional center.

The actual35-vertex balanced incidence matrix satisfies C^2=6C for
C=A^3. Multiplying the six-tag path counts proves N_(k+3)=6N_k for k>=3.
Consequently dim A_3=104436 and dim A_(3+3n)=104436*36^n. The detail
multiplicity is35*104436*36^(n-1). The operator has compact resolvent and

    integral_0^infinity t^(s-1)[Tr_H exp(-tL)-104436] dt
      = Gamma(s) * 3655260 * 16^(-s)/(1-36*16^(-s)),
      Re(s)>log(36)/log(16).

Tonelli proves the formula for real s in this range; absolute convergence
then gives the complex half-plane. The lower bound on the convergent
geometric series also proves the precise abscissa. This is the Hilbert
trace, not the normalized algebra trace or the state phi. Copying binary
Cantor multiplicities into this different actual matrix receiver would
give the wrong exponent.

The OAI290 primary source's general smooth-localization lemma applies
before its additional scalar-centralizer assumption. On this actual
receiver, the modular frequencies are the19 distinct values
(u log2+v log3)/3 recorded in the exact receipt. Localization is explicitly

    P_omega(x)=sum_(rho_i/rho_j=exp omega) p_i x p_j.

Finite sums of bounded left/right multiplications give bounded operators;
smooth interpolation at the finite spectrum also realizes the source's
Fourier prescription. The right multiplier is
x^flat=rho^(-1/2)x rho^(1/2), since x rho^(1/2)=rho^(1/2)x^flat.
For a pure band, rho x=exp(omega)x rho, giving the exact predual eigen-law.
Every stage expectation commutes with these bands.

The bounded positive L2 generator K=ad(log rho)^2 is the generator of
Gaussian averages of modular automorphisms, hence its semigroup is normal,
unital, completely positive and phi preserving. It commutes with L.
For kappa>=0, L+kappa K has the same operator domain and finite AF core.
Exact band multiplicities scale by36 on each coarse step, giving

    Tr_H exp[-t(L+kappa K)]
      = g_kappa(t) [1+35 sum_(n>=1)36^(n-1)exp(-16^n t)],
    g_kappa(t)=sum_omega M_3(omega)exp(-kappa omega^2 t).

The bounded spectral shift preserves the heat/Mellin abscissa, but the
unshifted rational Mellin formula above is asserted only at kappa=0.
For positive kappa the joint kernel has dimension20844, the actual
A_3 centralizer. Nonscalar retained tag projections are fixed by every
modular average. Thus the source's subsequent scalar-centralizer ergodic
and bounded-recovery theorems cannot be imported here. This supplies a
new actual offdiagonal AF generator, not the original graph inclusion,
physical itinerary generator, cup correspondence or geometric H1 map.

## Binary metric obstruction on the original periodic carriers

The inherited all-prism classification is H=A tensor identity on the
exterior fiber, with A a positive translation-invariant origin metric.
For one coordinate, canonical subdivision sends a vertex j to2j and an
edge j to the sum of edges2j and2j+1. Take coarse frequency1 on Z/3.
Its vertex image has squared Fourier amplitudes1/4 at fine frequencies1
and4 on Z/6. Its edge image has squared amplitudes3/4 and1/4. The same
fine origin metric therefore gives an edge-minus-vertex squared norm
of3a_1>0. Both cannot equal their common coarse Fourier weight.

On the actual four-coordinate carriers, tensor with zero frequencies in
the other coordinates. Every alias with first frequency1 contributes a
strictly positive multiple of its Fourier weight; those with first
frequency4 contribute zero. The contradiction persists, including on
the retained0..3 skeleton. No arbitrary metric or arbitrary alternative
refinement is excluded. Fine degree-k metric2^(-k)I makes the actual
subdivision isometric, but then H_(k+1)P=(1/2)PH_k. This explicitly
changes the old all-prism metric guard. MissingC4 remains missing.

## Literal marks versus reducing-mode observations

The actual85 integral top-cycle columns have rank84. Fourier transforming
the actual columns, rather than substituting a homology dimension count,
gives rank4 at character0 and rank1 at each of the80 other characters.
Every character is present. Any graded idempotent commuting with all
four prisms, their flat adjoints and boundary is A tensor identity,
with a scalar on each character. Fixing all85 columns forces every scalar
to1. Thus only the identity satisfies all those requirements. Positive
DPP conditioning or a changed observation basis cannot evade this exact
obstruction. After addingC4,80 marked cycles become boundaries; preserving
only completed homology is a different and weaker receiver condition.

## Actual concurrent cell, finite transfer and an integral cup detector

Take square(0,0) in the actual788-by500 full-state recorder product.
Its four full-state pairs and directed edges are pinned in the receipt.
Its signed boundary is w=a+b-c-d. Initially retain the graph and a free
2cell. Collapse the explicit tree a,b,d, retaining the actual cycle w
and face f. Integral i,p,h satisfy pi=1, dh+hd=1-ip and the side
conditions. Attach the explicitly based word (a b c^-1 d^-1)^m.
The changed boundary delta(f)=m w has h delta=delta h=0. The source's
finite linear perturbation equations therefore have no higher correction
and transfer exactly to d(f)=m e. Original m=1 is contractible;
m=2 retains Z/2 in integralH1. These other powers are declared new
attachments, not old machine transitions.

The primary polygon source works overF2. Its inverse-letter formula on
the forest-reduced word gives, for evenm, the loop square (m/2 mod2)f.
Independently, the normalized cyclic bar2-chain
sum_(j=1)^(m-1)[g^j|g] has boundary m[g], and the1-cocycle sending g^j
to j evaluates its Alexander–Whitney square as sum j=m(m-1)/2.
These agree whenever the nonzeroF2 loop cocycle exists. For m=2 the
square is nonzero. Merely multiplying the old cubical diagonal's
middle term bym instead gives zero and does not model this actual
attaching word. Rationally contracting with1/m loses both torsion and
the mod2 detector. Full source normal-faceG4, cyclicG5, original85/95
attachment and physical-state claims are not inferred.

## Retained parallel transport is stricter than flat holonomy

For the current gasket finite-HPL family,
i_delta=(1-h delta)i and p_delta=p(1-delta h). Side conditions give
p_delta' i_delta=1 for every pair of parameters. Thus abstract retained
transport has identity holonomy. It is a chain map exactly when the
products alpha beta agree, since the effective differential's changing
entry is-alpha beta. Distinct projections nevertheless satisfy PQP=P
and QPQ=Q. If both were orthogonal for one positive ambient form, the
projection norm identity forces imP=imQ and hence P=Q. Therefore no
two distinct members admit one common positive orthogonalizing metric,
even after dropping the old B/Bt commutation requirement. This is a
new two-receiver obstruction; the original prescribed geometric arrows
and Work2 polarization are still separate inputs.

## All finite bar coherences and refinement naturality

For the actual path DGA and the chosen faithful triangular expectation E,
the cumulative primitive h obeys dh+hd=1-iE, hi=Eh=h^2=0; constants
form the retained sub-DGA. This applies equally to A(pathX) tensor
A(pathY), retaining the second factor with the usual tensor signs.

Suspend by |sa|=|a|-1, put b1(sa)=-s da and
b2(sa,sb)=(-1)^|a|s(ab). The differential and associativity identities
give (b1+b2)^2=0 on the reduced tensor coalgebra. Put H=-s h s^-1,
P=iE in suspension and K_n=sum_j P^tensor j tensor H tensor1.
Then delta K_n=1-P^tensor n. Set F1=E and, recursively,

    R_n = sum_i F_(n-1)(1^i tensor b2 tensor1)
            - sum_(r+s=n)b2(F_r tensor F_s),
    F_n = -R_n K_n.

All tensor products use suspended Koszul signs. The already satisfied
lower morphism equations and b^2=0 imply delta R_n=0. Because the
retained image is a sub-DGA and higher F_j vanish on fully retained
inputs, R_n P^tensor n=0. The Hom-complex Leibniz rule, with |R_n|=1,
then gives delta F_n=R_n. This induction supplies an algebraic
A-infinity retraction at every finite arity, not an analytic infinite
series. The tensor coalgebra direct sum is conilpotent: each fixed
word length uses finitely many terms. The code checks exact equations
through arity4 on both actual full paths, with nonzero fourth components.

For binary monotone collapse p, give fine vertices2j and2j+1 weights
w_j/2 for j<n and vertex2n weight w_n. These weights are all positive,
and p_* pushes them to the original triangular weights. Its strict
cup pullback commutes with E,P and the cumulative h. The bar recursion
is therefore natural in every finite arity; fourth-order values are
also checked explicitly on the actual path refinements. Subdivision
vertices are geometric vertices, not newly supplied machine states.
This does not identify the selected state with a physical/PF state,
construct a primitive single-recorder2cell, or provide a Floer adapter.

## A nonzero H1 correspondence with the retained NS action

On the actual special-characteristic X=J11 disjoint-union J11, let e be
the existing rational Chow idempotent with the specified rank14 action
M on the NS50 lattice. Its product-cycle representative has symmetric
divisors as output factors. Let c be the transpose graph of the actual
inversion[-1], and f=(Delta-c)/2. Then f²=f, and f e=0 holds as a
Chow-correspondence identity because inversion fixes each symmetric
output divisor. No assertion that e f=0 is needed. Put

    g=(Delta-e)f,       E=e+g=e+f-ef.

In any unital noncommutative ring with e²=e, f²=f, fe=0, direct
multiplication gives g²=g and eg=ge=0. Hence E²=E. This is an actual
rational cycle constructor using the original divisor/curve cycles
and inversion graph, with the same inherited descent. It is an
application of retained complements; the extra fe=0 hypothesis is
proved locally, not inferred from source proximity.

Inversion acts by(-1)^k on H^k of an abelian variety. Thus E keeps the
specified NS action M, acts as identity on H1(X) of dimension20,
and in fact retains every odd cohomological degree. This supplies a
current retained-compatible non-divisor correspondence with nonzeroH1.
It still supplies no map from the originalCM15 surfaces or between
characteristic-zero and this characteristic3 receiver.

There is a sharp next obstruction. Each component has H2=wedge²H1;
the totalH2 dimension is90. A multiplicative graded projector fixing
allH1 must fix every wedge and hence all90 dimensions ofH2. The
constructed E has H2 rank14, so it cannot preserve the full cup algebra.
The next question is a partialH1 image whose wedges fit the retained
H2 target, or an explicitly changed NS action, together with the actual
original receiver maps. Rational construction also discards the
integral torsion sectors. H1 positivity alone cannot close those gaps.
