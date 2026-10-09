# Actual genus-four anti-part: rational degree-two quotients and a 3-primary CM obstruction

This packet is advisory for Theory362 root adjudication. It supplies written receiver-local mathematics and exact computational checks, not an atlas admission or a benchmark discharge. The full five inherited conic/Prym questions and P1–P9, current source/configuration/manual and the actual root prospective genus-four query were frozen in `prospective-freeze-v1.json` before exact constructor selection. Automatic promotions = 0. This packet investigates P7 and the related compiler/genus2/integral-saturation facets; it does not close P1–P6 or P8–P9.

## The complete curve and an actual Klein four action

Work over Q, in characteristic zero, on the nonsingular projective normalization of

    S: 4w³ = s⁶ − 1.

The already retained involution is σ(s,w)=(-s,w). Define

    τ(s,w)=(1/s,-w/s²).

Exact substitution gives F∘τ=-F/s⁶ for F=4w³-s⁶+1. Thus τ is a function-field automorphism; τ²=1 and τσ=στ. A function-field automorphism extends uniquely to the nonsingular projective curve. This extension is essential: the formula on the displayed affine patch alone is not an everywhere-defined morphism. At infinity put r=1/s,W=w/s²; its equation is 4W³=1-r⁶. Both affine and infinity patches are smooth. τ exchanges the three s=0 points with the three points at infinity, so none of these six points is fixed.

The only fixed points of τ have s²=1 and w=0; there are two. For στ the fixed equations are s²=-1 and w³=-1/2, giving six distinct geometric points; στ likewise exchanges zero and infinity. The existing σ has six fixed points. Riemann–Hurwitz for genus(S)=4 therefore gives

    g(S/τ)=2,   g(S/(στ))=1,   g(S/σ)=1.

These fixed-point counts include all projective charts. They are not assertions about a characteristic-three reduction: no such reduction is used.

## An explicit genus-two quotient over Q

Set

    k = w/(s²−1),
    y = (s+s⁻¹)(4k³−1).

Both functions are τ-invariant. Direct elimination gives

    C: y² = 64k⁶ − 20k³ + 1.                         (1)

The degree-six polynomial in (1) is squarefree. Conversely, if u=y/(4k³-1), then s satisfies s²-us+1=0 and w=k(s²-1). Thus the displayed map S→C is a genuine degree-two quotient, not a rank comparison. It extends over all missing points because the source and target are nonsingular complete curves. σ descends to (k,y)→(k,-y), the hyperelliptic involution. In particular the entire H1(C) transfers into the anti-σ part of H1(S).

The full V4 invariant field is Q(k): its extension to Q(S) is obtained by the two displayed quadratics and has degree four because the four distinct automorphisms σ,τ,στ,1 fix k. Hence S/V4 is rational. The original coefficient4 is retained throughout; no cube root has been adjoined or suppressed.

## A second actual quotient is the original elliptic curve

For στ set

    x=s−s⁻¹,   t=w/s.

They satisfy

    B: 4t³=x³+3x.

Conversely s²-xs-1=0 and w=ts, so S→B has degree two. On B the functions

    X=12t/x,   Y=36/x

satisfy Y²=X³-432, with dense inverse x=36/Y,t=3X/Y. They therefore extend to a Q-isomorphism between the complete smooth B and the original Fermat elliptic curve E in its standard Weierstrass model. The original E:A³+B³=C³ has the usual rational Weierstrass map X=12C/(A+B),Y=36(A-B)/(A+B); its inverse is equally rational. No j-invariant-only identification is used.

σ acts on B as (x,t)→(-x,-t), hence as (X,Y)→(X,-Y). All of H1(B) is anti-σ.

## The genus-two Jacobian has two actual elliptic quotients

Put z=2k. Equation (1) becomes y²=z⁶-(5/2)z³+1. The additional Q-involution

    h(z,y)=(z⁻¹,y/z³)

is valid; it is not a presumed symmetry of a numerical period matrix. Its product with the hyperelliptic involution is h'=(z⁻¹,-y/z³). Each has two fixed points on the complete curve: h fixes the two points over z=1, and h' those over z=-1; the zero/infinity points are exchanged. Their quotients therefore have genus one. Explicit functions are

    u=z+z⁻¹,
    v+=(y(z+1))/z²,
    v−=(y(z−1))/z².

They satisfy the actual Q quartics

    D+: v+²=(u+2)(u³-3u-5/2),
    D−: v−²=(u-2)(u³-3u-5/2).

The points (u,v+)=(-2,0) and (u,v−)=(2,0) provide rational origins. The maps are degree two, since z²-uz+1=0 reconstructs the omitted coordinate. The quotient maps extend on the smooth complete curves.

The following rational Weierstrass coordinates are exact:

    D+→E+:  X+=12-18/(u+2),  Y+=-36v+/(u+2)²,
    D−→E−:  X−=12-2/(u-2),   Y−=-4v−/(u-2)².

Their equations are

    E+: Y+²=X+³-432,
    E−: Y−²=X−³-480X−+4048.                         (2)

Dense inverses recover u from X± and v± from Y±, so these are Q-isomorphisms of the complete elliptic curves. E+ is literally the original E. E− has j=-12288000, whereas j(E)=0. Thus E− is **not geometrically isomorphic** to E, even after K=Q(sqrt(-3)) or an arbitrary extension. This is a decisive hostile control against an unmarked E³ identification.

The two involutions h,h' generate a Klein four group with the hyperelliptic involution. Its full quotient is Q(u); consequently the associated elliptic transfers are complementary after inverting2. The actual degree-two maps, and not the genus count, construct this splitting.

## Integral homology, isogeny degrees and polarization guards

All statements here concern characteristic-zero curve/Jacobian correspondences with complex orientation. On homology let f! denote integral transfer and f* integral pushforward. For a degree-two quotient by an involution a,

    f* f! = 2,   f! f* = 1+a.

These follow from the actual graph correspondences; equality is an equality of free Betti operators, not an integral Chow diagonal assertion. Since the full V4 quotient is rational, its H1 invariants vanish. On the anti-σ module L−=ker(1+σ)⊂H1(S,Z), the orthogonal projectors

    (1+τ)/2,   (1+στ)/2

sum to the identity. Therefore the actual transfers induce

    H1(C,Z_(3)) ⊕ H1(B,Z_(3))  ≅  L−⊗Z_(3).       (3)

Applying the degree-two elliptic quotient maps of C similarly gives

    H1(E,Z_(3))² ⊕ H1(E−,Z_(3))  ≅ L−⊗Z_(3).    (4)

No denominator divisible by3 occurs in (3) or (4). Without inverting2 the direct sums need not equal the saturated anti-lattice; the projectors have real denominators. They are not allowed as integral native casts.

For completeness the induced Jacobian maps also retain their polarization sizes. Standard ramified-cover Jacobian facts are stated explicitly as theorem inputs: for S→S/σ, the norm kernel P is connected, the pullback of J(S/σ) is injective, and its intersection with P is the pulled-back 2-torsion of that elliptic curve. These can also be proved by lifting homology loops and using a path to a branch point; they are not exact-polynomial outputs. Thus J(S/σ)×P→J(S) has degree4. The V4 transfer map from the three quotient Jacobians to J(S) has pullback polarization 2 times each principal polarization (cross terms vanish by incompatible involution characters). Its degree is 2^4=16. Consequently

    J(C)×B → P

has degree4 and a kernel killed by2. The bielliptic transfer E+×E−→J(C) likewise has degree4, kernel killed by2, and pullback polarization twice the product principal polarization. Composing gives E+×E−×B→P of degree16 and kernel killed by4. The induced polarization on P pulls back to

    4λ_E+ ⊕ 4λ_E− ⊕ 2λ_B.

Equivalently the restriction of the principal polarization of J(S) to P has degree4 and elementary-divisor type(1,1,2). These numerical conclusions use the preceding curve/Jacobian theorems; they are written-theorem authority, not a Sage homology matrix. In particular the product splitting is not a principally polarized isomorphism and cannot erase integral2-primary gluing. The finite curve/Jacobian kernels can nevertheless be labeled explicitly, without claiming the old compact GL10 coordinates.

For E+×E−→J(C), let u_i be the three roots of q(u)=u³-3u-5/2, and let T_i± be the three nonzero2-torsion points (u_i,0) on the displayed quartics, with origins respectively(-2,0) and(2,0). The two pullbacks of (u_i,0) are the same pair of Weierstrass points on C. The pullbacks of the two origins are both hyperelliptic degree-two fibers and hence linearly equivalent. It follows that f+*T_i+=f−*T_i− in J(C). The kernel is exactly the graph of the Galois-equivariant isomorphism E+[2]→E−[2], T_i+→T_i−. It has four elements and is killed by2; identifying the three algebraic roots does not pretend those points are individually Q-rational.

For J(C)×B→P, put A(k)=16k³-1 and B0(k)=4k³-1. The exact factor identities on S are

    B0(k)=3s²/(s²-1)²,
    A(k)=3(s²+1)²/(s²-1)²,
    y=3s(s²+1)/(s²-1)².

Thus C is y²=A(k)B0(k), and B is Y_B²=432B0(k), X_B=12k. If a_i are the three roots of B0, write W_i=(a_i,0) for the corresponding Weierstrass points of C and T_i=(12a_i,0) for B's nonzero2-torsion. The inverse images of W_i and T_i in S are the same two points (one over s=0 and one over infinity), so their pulled-back divisors agree. Define ι:B[2]→J(C)[2] by ι(T_i)=[W_j-W_k], where {i,j,k}={1,2,3}. The choice of order of j,k does not matter for2-torsion. Since T_j-T_k=T_i and the three Weierstrass differences are the three nonzero elements of an order-four subgroup, this is a Galois-equivariant injection and f_C*ι(T)=f_B*T. Consequently the degree-four anti-kernel is precisely the graph {(ι(T),T):T∈B[2]}.

Finally, if ψ:E+×E−→J(C) is the first degree-four transfer, the full degree-sixteen kernel is explicitly the finite Q-group scheme

    {(a,b,T): T∈B[2], ψ(a,b)=ι(T)}.

Each of the four T has four lifts. The kernel is killed by4 because ψ has kernel killed by2 and ι(T) is2-torsion. These formulas determine actual source kernel/gluing classes; they still supply no compact-cycle basis, old index243 comparison, or affine correction.

An independent degree proof uses the labeled kernels instead of the norm/polarization degree computation. For every ramified degree-two curve map here, pullback on Jacobians is injective: a nontrivial kernel2-line bundle would define an étale double cover through which this ramified degree-two map factored, a contradiction. On J(C)×B→P the two images have opposite τ characters, so either cross push-pull vanishes (Hom of abelian varieties is torsion-free). A kernel point (a,b) must therefore have 2a=2b=0. Its projection to B[2] is injective, giving at most four elements; the displayed graph already supplies four. The kernel is exactly that graph and the map has degree4. The same argument applies to E+×E−→J(C), using h and h' and the explicitly identified 2-torsion graph. This reconstructs both degree-four maps directly from actual divisor classes, without importing the ramified Prym polarization-type formula. The polarization computations above then follow from degree-two transfer adjunction, vanishing cross terms and the known kernel degrees. Both proof paths are retained; neither calculates the unrelated compact GL10 marking.

## Retained choices: the bielliptic split is not deck-equivariant

Let ρ(s,w)=(s,ζ₃w) over K. It commutes with σ and τ, so the first anti splitting J(C)×B→P respects this actual deck action. On C, ρ(k,y)=(ζ₃k,y). The additional chosen bielliptic involution instead satisfies

    hρh=ρ⁻¹,   hρ≠ρh.

These identities are exact on the function field. Hence the further E+×E− decomposition is a chosen Q splitting whose three h-projectors are rotated by ρ. It does not provide a diagonal deck/CM marking. On the genus-two holomorphic basis dk/y,kdk/y, ρ has eigenvalues ζ₃,ζ₃²; on the B=E differential it has ζ₃. Those eigenvalues do not turn the unmarked product maps into the pre-existing marked CM receiver. The central CM field of End⁰(E+×E−) and this noncentral deck action must not be conflated. Thus this actual curve furnishes a substantive retained-splitting/parallel-choice example: the degree-two splitting is legitimate, but demanding compatibility with the second action reopens its adapter obligation.

## A real CM-order obstruction at3, with explicit isogenies

The last factor is CM but has a different order. Exact Sage/FLINT Hilbert class-polynomial and CM-discriminant outputs are

    H_-3(T)=T,    H_-27(T)=T+12288000,
    disc End(E_C)=-3,   disc End(E−_C)=-27.

These are independent software cross-checks. The CM-order conclusion also has a shorter receiver-local proof that avoids relying on a Hilbert class-polynomial classification: the explicit automorphism (X,Y)→(ζ₃X,Y) on E gives O_K=Z[ζ₃]⊂End(E), hence equality because O_K is maximal. The explicit degree3 K-isogeny φ:E→E− identifies End⁰(E−) with K and gives 3O_K⊂End(E−), since φaφ^∨ is integral for every a∈O_K and represents 3a under that identification. Every elliptic endomorphism is integral, so Z+3O_K⊂End(E−)⊂O_K. The quotient O_K/(Z+3O_K) has order3, leaving exactly the two possible orders. The maximal order is impossible: its unit ζ₃ would supply a nontrivial order3 automorphism, whereas the short model (2), with both a=-480 and b=4048 nonzero, has origin-preserving automorphisms only ±1 (the standard scaling equations require u⁴=u⁶=1). Therefore End(E−)=Z+3O_K. This written argument uses the standard elementary characteristic-zero elliptic endomorphism/order and dual-isogeny facts, not a polynomial-root recognition as a proof boundary. [The Sage primary documentation](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/cm.html) documents its Hilbert class-polynomial operation and interval-arithmetic implementation; its [number-field curve documentation](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_number_field.html) documents CM discriminants and fields of endomorphisms. The local installed source/version is pinned in the manifest rather than pretending the mutable documentation webpage is an immutable paper source.

Thus geometrically End(E)=O_K and End(E−)=Z+3O_K. A prime-to3 isogeny would be invertible in Hom⊗Z_(3), conjugating their localized endomorphism rings. Those rings have different3-adic discriminant valuation and cannot be isomorphic. **Every isogeny between these two elliptic curves has degree divisible by3**. The same argument blocks a prime-to3 isogeny E²×E−→E³ even with mixed factor maps: their rational endomorphism algebras are M₃(K), but their integral centers are respectively Z+3O_K and O_K. A prime-to3 isogeny would identify these centers after localization at3, contradicting their discriminants. Thus allowing off-diagonal maps does not cancel this conductor obstruction. This survives extension to K or C. Consequently (4) cannot be changed to an E³ decomposition by a prime-to3 isogeny, whether or not its components are mixed.

Here are actual isogenies rather than a declaration of isogeny. For y²=x³+ax+b and a Q-stable kernel pair ±P with x(P)=α, put β²=α³+aα+b, T=3α²+a and U=5α³+3aα+2b. Vélu's pair formulas are

    x' = x + 2T/(x-α) + 4β²/(x-α)²,
    y' = y[1-2T/(x-α)²-8β²/(x-α)³],
    a' = a-10T,   b'=b-14U.

Each asserted kernel is checked by the degree-three division polynomial, and each resulting curve identity is checked exactly. The rational pair may have nonrational individual points; only its stable kernel scheme is required.

* Over Q, apply α=0 to E (a=0,b=-432). The target is E0:y²=x³+11664. Then apply α=-36 to E0. The target is y²=x³-38880x+2950992, which maps to E− by (x,y)→(x/9,y/27). The composite E→E− has degree9 over Q. This supplies a actual Q isogeny, without suppressing its3² degree.
* Over K, the rational order-three point (12,36) on E gives the α=12 quotient y²=x³-4320x-109296. If d²=-3, then (x,y)→(x/(-3),y/(-3d)) identifies that quotient with E− over K. Hence a degree3 E→E− exists over K. Neither this map nor its inverse correspondence is a3-local isomorphism.

The only Q-stable degree-three kernel pairs on E have α=0 or12, as its division polynomial has rational roots only0 and12. Their quotients are not Q-isomorphic to E− (exact Sage checks). This rules out a Q degree-three isogeny specifically; the displayed degree9 composite is not asserted to be a globally minimal Q isogeny.

The obstruction is also a useful reopening direction: E− gives a conductor3 CM factor that can be retained as an actual geometric source, instead of forcing it into E. A compact3-local incidence operator may use the genus-two or E− source directly. A Fourier/CM projector requiring the maximal-order E marking has an additional receiver obligation at3. This is not a proof that every possible matrix for all conic components is singular modulo3; the actual conic-cylinder operator is a different construction.

## Conserved parent obligations, strongest successor and nonclaims

P7 receives actual Q degree-two quotient maps, explicit E− rather than a fabricated E³, controlled2-primary Jacobian kernels and explicit Q/K3-primary isogenies. Its wider original request for actual kernels/polarizations in the receiver marking remains partial: the two source kernels are now labeled as finite Galois-stable graph schemes, but their old GL10 coordinates, the curve-to-compact cylinder matrix and chosen CM-marking action are not calculated here.

P1 global conic-bundle gluing, P2 relative Fano normalization at all seven nodes, P3 incidence variance/signs, P4 exact Nagel–Saito operator premises, P5 old index243 versus the new actual compact producer, P6 affine boundary corrections, P8 complete norm/fold/history gluing and P9 actual watched post-admission search retain all literal tests. Curve decomposition does not establish them by proximity.

The strongest successor combines the actual genus-two/E− source with the conic incidence rather than recasting it to E³. Test the coefficient and marking boundaries of the source's identity operator on free compact H3, then measure the actual kernel and all newly supplied compact columns. Separately compute the Prym finite norm gluing and any conductor3 CM marking. Keep the old compact index243, affine boundary Z/3, nonsplit Z/9+(Z/3)^4 quotient, weight denominator3^73 and all Hodge/KS/octic target maps unchanged until receiver-local proofs address them.

No native interface, atlas relation, grammar rule or standing gate is edited by this packet. No mirror is rewritten or redownloaded. There is no automatic promotion, no Hodge benchmark solution, no formal Lean proof of these geometric assertions, and no identification of an arbitrary CM abelian variety from the three factors of this particular curve.
