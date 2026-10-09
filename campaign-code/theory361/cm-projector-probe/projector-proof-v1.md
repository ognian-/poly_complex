# Theory361 bounded CM graph-projector successor probe

This packet refines the existing `t361-cm-elliptic-cube-map-resolution`
facet. It is advisory research with an independently reconstructed written
argument under the explicit foundations below. Root alone may admit a result.
`automatic_promotions = 0`; the full parent, integral marking, affine producer,
and standing Hodge targets remain pending. The original question/proposal and
the separate scoped-Hodge question/proposal were frozen before this proof.

## Literal receiver, provenance, and foundations

Use the actual compact threefold

    X = {Z0^3+Z1^3+Z2^3+Z3^3+Z4^3=0} ⊂ P4,
    E = {A^3+B^3=C^3} ⊂ P2,       K = Q(zeta), zeta^2+zeta+1=0.

The pinned `theory361-compact-adjudication.md` admits the following necessary
input from its pinned compact-followup proof: on E³, the five sections

    (C1C2C3, eta A1C2C3, eta B1A2C3, eta B1B2A3, eta B1B2B3)

have base locus S12={B1=C2=0}, S13={B1=C3=0}, S23={B2=C3=0}.
Blowing S12, then strict S13, then strict S23 gives a smooth projective M and
a genuine dominant morphism f:M→X of generic degree 9. The three rounds each
have nine geometric elliptic curve components, and the strict transforms are
isomorphic to their original curves. There are 54 transverse pairwise crossing
points and no triples. The raw graph is singular and is not this M. The choice
eta=-1 gives a Q-defined f0 and Q-defined M; eta=-zeta² gives the originally
chosen K-defined f. Their target difference is the projective automorphism

    tau:[Z0:Z1:Z2:Z3:Z4] ↦ [Z0:zeta² Z1:zeta² Z2:zeta² Z3:zeta² Z4],
    f = tau ∘ f0.

No previous exact geometry is replayed as a trust ritual. It is used as a
necessary input to the new graph proof. The question freeze pins the observed
commit `168edd72170b1c96ea4aa3baf31794751c181648` and actual bytes of the
adjudication, construction proof, relevant atlas/grammar manifests, and search
configuration. No atlas, grammar, search, ledger, mirror, or work record is
edited by this probe.

Explicit standard imports are: integral intersection theory on smooth
projective varieties, its graph-defined pullback and projection formula;
proper pushforward by generic field degree; associativity of correspondences;
smooth codimension-two blowup and projective-bundle formulas in Chow groups
and motives; the cycle-class map and integral Poincaré/Gysin compatibility;
weak Lefschetz, adjunction, Chern–Gauss–Bonnet, Künneth, and the exterior-algebra
cohomology of an elliptic curve product; semisimplicity of polarizable rational
Hodge structures. These foundations are not Lean-checked here. The graph
intersection, projector algebra, actual center descent, ranks, and special
elliptic divisor construction are reconstructed below. Primary references
crosscheck the imports, not the receiver-local conclusions: [Stacks graph
pullback](https://stacks.math.columbia.edu/tag/0B0H), [proper
pushforward](https://stacks.math.columbia.edu/tag/0AZC), [correspondence
composition](https://stacks.math.columbia.edu/tag/0FFZ), and [Vial §5,
especially Theorem 5.3](https://ems.press/content/serial-article-files/26216).
No source from the read-only mirrors was modified or redownloaded.

## Graph identities in Chow, not just on cohomology

Fix the covariant convention: a class c in CH³(A×B) for threefolds acts by
`c_*a = prB_*(prA*a · c)`. Thus A=[Γ_f] in CH³(M×X) acts as f_* and
B=[transpose Γ_f] in CH³(X×M) acts as f*. Composition is
`d∘c = pr13_*(pr12*c · pr23*d)`, and Δ is the identity. This declaration
avoids the opposite graph naming convention in contravariant motive texts.

For A∘B the ambient product is X×M×X. The graph pullbacks impose respectively
`x=f(m)` and `x'=f(m)`. Each graph is a regular codimension-three embedding;
the two constraints use independent outer X coordinates. More explicitly,
their tangent spaces consist of `(df(v),v,w)` and `(u,v,df(v))` and together
span the whole ambient tangent space. They therefore meet transversely along
the smooth copy of M given by `(f(m),m,f(m))`, with multiplicity one. This
does not require f to be flat, finite, etale everywhere, or a submersion.
The projection to X×X is `(f,f)=Δ_X∘f`, so proper pushforward gives

    A ∘ B = (f,f)_*[M] = 9 Δ_X          in CH³(X×X; Z).       (1)

The equality is integral at the correspondence level. It implies
`f_*f*=9 id` on Chow groups and on all integral cohomology. The projection
formula gives the independent check `f_*([M]·f*a)=f_*[M]·a=9a`.

Now set

    p = (1/9) B ∘ A                     in CH³(M×M; Q).

Associativity and (1) give `p²=(1/81)B(AB)A=(1/9)BA=p` exactly modulo
rational equivalence. Also `pB=B` and `Ap=A`. Consequently `(M,p)` is
isomorphic to h(X) in the pseudoabelian category of rational Chow motives:
the mutually inverse maps are B and A/9. This is stronger than an idempotent
only modulo homological or numerical equivalence. It also holds with
coefficients Z[1/3]. It is a signed rational algebraic cycle class, with no
effectivity assertion. [The definition of Chow motives explicitly allows
such idempotents.](https://stacks.math.columbia.edu/tag/0FG9)

The reverse integral composition BA is a refined fiber-product
correspondence on M×M. There is no derivation here of `BA=9Δ_M`, or of
`BA=sum Γ_g` for the nine generic deck transformations. Generic inverse
branches are not a global fiber-product intersection calculation. Even a
degree-one smooth blowup b has `Γ_b transposeΓ_b=Δ` but
`transposeΓ_b Γ_b` kills its exceptional motive summands. Thus removing the
exceptional geometry from the reverse composition is an invalid inference.

## An explicit exact middle-degree projector and unmarked Q-descent

Let h=c1(O_X(1)), so ∫_X h³=3. Define, using exterior products,

    epsilon_i = (1/3) h^(3-i) × h^i,   i=0,1,2,3,
    pi3 = Δ_X − epsilon_0 − epsilon_1 − epsilon_2 − epsilon_3.      (2)

Here epsilon_i realizes the cohomological projector onto H^(2i)(X). For
exterior-product composition the middle pushforward has degree
`∫h^i h^(3-j)`, which is 3 when i=j and vanishes in the pushforward to a
point when i≠j. Hence `epsilon_j epsilon_i=delta_ij epsilon_i` exactly in
Chow, not only under realization. Therefore pi3 is an exact idempotent.
Transposition exchanges epsilon_i and epsilon_(3-i), so pi3 is self-transpose.
Weak Lefschetz gives H¹=H⁵=0 and rank-one H²,H⁴, so its Betti realization
projects onto precisely H³. A rational point can instead define epsilon_0
and epsilon_3; the hyperplane-only choice (2) makes invariance exact without
any premise about the rational equivalence of points.

The corresponding projector on M is

    q = (1/9) B ∘ pi3 ∘ A.                                      (3)

Equation (1) and pi3²=pi3 give q²=q, pq=qp=q, and q is self-transpose.
Its Betti image is f*H³(X,Q), of rank ten. In Chow motives `(M,q)` is
isomorphic to `(X,pi3)` via `B pi3` and `pi3 A/9`. It realizes degree three
only. None of these identities relies on conjectural algebraicity of
Künneth projectors or a general Hodge conjecture: (2) is the actual cycle.

Both p and q are Q-defined even when described through the chosen K map.
Indeed f=tau f0 and the transpose of an automorphism graph is its inverse.
It cancels from `B A`. Moreover tau preserves h as a Chow divisor class,
so it commutes with each epsilon_i and pi3; it cancels from `B pi3 A` too.
Thus p_f=p_f0 and q_f=q_f0 exactly in rational Chow. This descends these
unmarked projectors. It does not descend the chosen marked graph, individual
CM endomorphisms, a K-marked basis, or a native orientation/chain comparison.

## The actual blowup summands and their field guard

For one smooth curve blowup b:Y'→Y, let j:F=P(N_C/Y)→Y' and r:F→C.
The codimension-two blowup map on cohomology or Chow groups is

    Phi(u,v) = b*u + j_*r*v,
    Psi(w) = (b_*w, −r_*j*w).

These formulas are compatible with products by a smooth projective test
variety. The off-diagonal composites vanish since `r_*r*v=0` for a P¹
bundle. The diagonal exceptional composite is the identity because
`j*j_*r*v = c1(N_F/Y') r*v = −xi r*v` and `r_*xi=1`. The base diagonal
is the identity by b_*b*=id. The standard blowup formula supplies
surjectivity, hence Phi and Psi are inverses and are algebraic motive maps.
The sign uses the complex normal orientation and the lines convention
`N_F/Y'=O_F(-1)`.

Applying it in the actual ordered three rounds, over K (or C), yields

    h(M_K) ≅ h(E_K³) ⊕ (h(E_K) ⊗ L)^⊕27,                      (4)
    H³(M,Z) ≅ H³(E³,Z) ⊕ H¹(E,Z)(−1)^⊕27.                    (5)

L denotes the Lefschetz motive, realized by Q(-1) in cohomological degree
two. The 54 crossing points create no additional point-blowup terms: the
strict center curve is the blowup of a smooth curve at Cartier points and
is still the same curve. There are three ambient curve-blowup rounds.

Over Q one must not replace each round by nine separately Q-defined E's.
The coordinate point schemes B=0 and C=0 are each `Spec Q ⊔ Spec K`.
Their product is

    T = Spec Q ⊔ 4 Spec K,

since `K⊗_Q K ≅ K×K`. Each whole smooth center is Q-isomorphic to E×T,
including its strict transform. Thus the Q-defined version of (4) is

    h(M_Q) ≅ h(E³) ⊕ [h(E) ⊗ h(T) ⊗ L]^⊕3.                   (6)

Geometrically h(T) splits into nine units. Arithmetic descent retains its
Artin factor. Combining (3),(4), the exact Chow motive h³(X_K) is a retract
of a tensor/direct-sum construction from this CM elliptic motive and L.
The same is true of the full h(X_K) using p. It belongs to the category of
Chow motives generated by this E and Tate motives under sums, tensors,
twists, and direct summands; in particular it is geometrically of abelian
type. Over Q the safe generating category also includes h(Spec K).
This is an exact Chow category-membership statement, without semisimplicity
or an explicit five-elliptic-factor Chow isomorphism.

## Rational H³ and its CM type

Put V=H¹(E,Q). The geometric ranks from (5) are `binomial(6,3)+27·2=74`.
H³(E³) has Hodge numbers (1,9,9,1), and the blowups add (0,27,27,0), giving
(1,36,36,1). Künneth gives a useful full alternate decomposition:

    H³(E³) = V⊗V⊗V ⊕ V(−1)^⊕6.

The CM torus has eigencharacters e and bar(e) on V. In its triple tensor,
the two pure-cube characters give a rational rank-two summand W with types
(3,0),(0,3). The other six characters are three copies of V times the
norm character, hence three copies of V(-1). This decomposition is rational:
complex conjugation pairs its two CM characters, and polarizable rational
Hodge structures are semisimple. Thus

    H³(M,Q) ≅ W ⊕ V(−1)^⊕36.                                  (7)

The cubic has no H³,⁰ by adjunction K_X=O_X(-2). Independently of any
marked period computation, `c(T_X)=(1+h)^5/(1+3h)` gives c3=-2h³ and Euler
characteristic -6. The four rank-one even Betti groups then give b3=10,
and the Hodge numbers are (0,5,5,0). Since f* is an injective Hodge map,
its image in (7) cannot have a W constituent. V(-1) is simple with
endomorphism field K; every ten-dimensional rational Hodge subobject of
its 36-fold sum is isomorphic to its five-fold sum. Consequently

    H³(X,Q) ≅ H¹(E,Q)(−1)^⊕5                                  (8)

as an unmarked rational polarizable Hodge structure. Its Mumford–Tate group
is a torus, so it is of CM type. Equation (8) is not a marked integral
lattice isomorphism or an exact Chow isomorphism to five elliptic motives.
No maps realizing its chosen five-fold decomposition were computed.

## Actual algebraic Hodge inputs, and a scoped algebraicity transfer

The already available cycles are concrete inputs:
`Γ_f ∈ CH³(M×X)`, p and q in CH³(M×M;Q), and pi3 in CH³(X×X;Q).
Their cycle classes are rational classes of type (3,3) on exactly those
products. The compact-followup incidence cycles remain in CH²(E_q×X) and
realize the actual cylinder H¹(E_q)(-1)→H³(X). H³ itself has odd degree and
contains no ordinary (p,p) classes: CM type concerns its Hodge structure,
not algebraicity of a degree-three cohomology vector.

There is a stronger *scoped* rational Hodge conclusion for this receiver,
which can be reconstructed without importing a general CM-abelian Hodge
conjecture. Give E the Q-origin [1:0:1]. The actual K-automorphism
`rho:[A:B:C]↦[A:zeta B:C]` fixes this origin. The differential dB/A² on
C=1 extends holomorphically and has rho-eigenvalue zeta; its conjugate has
eigenvalue zeta². On E^n choose corresponding e_i,f_i. Its cohomology is
the exterior algebra on these 2n generators.

Use the n coordinate point divisors D_i, and for each i<j the two actual
divisors `x_i=x_j` and `x_i=rho(x_j)`. Subtracting D_i+D_j from their
classes gives, up to a common nonzero normalization and sign, the mixed
classes

    e_i f_j + e_j f_i,
    zeta² e_i f_j + zeta e_j f_i.

The coefficient determinant zeta-zeta² is nonzero. Together with the
coordinate classes e_i f_i they span all n² degree-two (1,1) directions.
All these divisors are actual algebraic cycles over K, with rational
cycle coefficients. Every degree-2p (p,p) monomial is a balanced wedge
`e_I f_J`, |I|=|J|=p, and is a product of the mixed degree-two directions.
Therefore products of these divisors span the whole (p,p) subspace over C.
Because the spanning classes themselves are rational, a maximal independent
subset is a rational basis: every rational (p,p) class has rational
coefficients in that basis. This proves rational Hodge algebraicity for
each E^n using only this explicit elliptic divisor construction. The
classical statement is crosschecked in [Milne, *Shimura varieties and
moduli*, p.519, Step 1](https://www.jmilne.org/math/xnotes/svhIP.pdf), but
the construction here does not assume the much broader CM claim.

Tensoring (4) expresses the motive of M^r×E^s as a direct sum of motives
of E^a with Tate twists, through algebraic correspondences over K. Hence
every rational Hodge class on M^r×E^s is algebraic. For

    F=f^r×id : M^r×E^s → X^r×E^s,       degree(F)=9^r,

the same graph/projection calculation gives `F_*F*=9^r id`. If alpha is
a rational Hodge class of codimension p on X^r×E^s, choose an algebraic
beta with class(beta)=F*alpha. Then

    alpha = class((1/9^r) F_*beta).                              (9)

Thus every finite self-product of this actual compact Fermat cubic, and
its mixed products with this actual E, satisfy rational Hodge algebraicity
over C; cycles may be taken over K in this construction. This is a scoped
advisory conclusion under (4) and the displayed source-divisor proof. It
is not a statement about all CM abelian varieties, integral Hodge classes,
arbitrary tensor realizations, or cycles over Q. The coefficient division
and the field are part of (9). A homological-motive five-elliptic-factor
isomorphism can then be obtained from (8) by this mixed-product algebraicity;
an exact Chow isomorphism would require an additional argument, such as a
separately verified nilpotence theorem and lift. That upgrade is not used.

## Integral, affine, native, and standing-target hostile controls

For the free compact middle lattice, f* and f_* are honest integral maps
and `f_*f*=9 id`. Hence f* is injective, `coker(f_*)` is killed by 9,
and both maps split after localization at every prime ell≠3. Torsion in
`H³(M,Z)/f*H³(X,Z)` is likewise killed by 9: if n·m=f*a, then
`n(9m−f*f_*m)=0`; torsion-freeness of H³(M,Z) implies
`9m=f*f_*m`. None of this supplies a splitting at 3.
In particular Z[1/3] in the Chow statement means that 3 is inverted;
it is not Z_(3), where division by 9 is unavailable.

The middle pairing satisfies

    <f*a,f*b>_M = 9 <a,b>_X.

Thus a symplectic basis would give Gram 9J on its rank-ten pullback image,
with determinant 9^10, but the basis and its 74 source coordinates have
not been marked. Its possible saturation defect is 3-primary, bounded in
exponent by 9. The bound does not compute that defect or the target image.
The literal map [3]:E→E has degree 9 and pullback 3 id on H¹; its image
has index 9. Its product with two elliptic identities gives the same
geometric hostile in dimension three. Degree 9 therefore cannot imply an
integral inverse or primitivity. The arithmetic receipt also exhibits
integer push/pull matrices satisfying the degree and pairing identities
whose rational projector has entries 1/3.

The new map is compact. Exceptional complete P¹ fibers cross the coordinate
boundary. Neither p nor q gives a map of the native affine chain complex,
an integral lift avoiding that boundary, or a splitting of its mixed Hodge
extension. The previously frozen compact producer index 243 with quotient
(Z/3)^5 is fully compatible with the degree bounds above. Its relative
position is uncomputed. The whole open Y³-family index 729, its boundary
Z/3 defect, and nonsplit Z/9 plus four Z/3 extension therefore remain.

The unmarked rational retract does not give the GL10(Z) matrix against the
stored W3 basis, integral orientations, exceptional pushforward coordinates,
pairings with its marked producers, a new mod-three direction, or the
native 84-coordinate affine seam fillings. A rational Hodge isomorphism
such as (8) loses precisely the integral data still needed there.
Nor has q been compared with the complete retained fiber of ordinary
integral complements or with the deck-equivariant module comparison maps.
The measured 3^73 obstruction and the independently retained parallel
splitting obligations persist; choosing this rational source projector
does not replace, select, or transport that full complement fiber.

Finally, (9) has receiver X^r×E^s. The standing octic, cubic329, and marked
Kuga–Satake tensor are different receivers. No comparison morphism,
polarization-preserving marked embedding, coefficient/twist match, or
target Hodge-class identification with them was supplied. The availability
of algebraic projector classes here rejects neither their residuals nor
their obligations. All such casts are rejected; every broader parent
remains pending.

## Falsifiers, residuals, and bounded conclusion

Equation (1) fails if the source is the singular raw graph, the alleged
morphism is undefined at a seam, its generic field degree is not nine, or
the asserted smooth projective hypotheses are removed. Equations (2)–(3)
would fail with a wrong cubic degree, incorrectly graded exterior products,
or a graph/transposition convention reversal. Equation (4) would change
under different centers or genuine ambient point blowups; replacing (6)
by 27 individual Q elliptic summands erases the actual descent factor.
Equation (9) fails if the source is changed to a general CM abelian variety
without the displayed divisor generation, or if algebraic blowup maps are
replaced by nonalgebraic vector-space identifications. The exact arithmetic
receipt checks the finite portions of these guards; it does not prove the
geometric foundations.

The strongest bounded construction is the Q-defined rational (indeed
Z[1/3]-coefficient) algebraic Chow projector (3), its exact h³(X) retract,
the correctly descended source decomposition, rational CM H³ identification,
and the separately scoped transfer (9) for literal X/E products. It is an
advisory refinement, not an authoritative promotion. Still needed are actual
marked integral push/pull and exceptional operands, the three-primary image
and saturation computation, separate affine boundary repairs and native
comparison, and any actual standing-target bridge. No kernel-checked proof,
learned promotion, or parent closure is claimed. Fresh campaign-wide halo,
corpus, and trajectory lanes are owned by root; this bounded probe supplies
mathematical feedback rather than rerunning those lanes.
