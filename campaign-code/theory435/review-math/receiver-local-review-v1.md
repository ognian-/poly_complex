# Theory435 independent skeptical mathematical review

Baseline commit: `5bf84d767df1da87ea7d4feecfb318ab3b4ee8fa`.
Reviewer scope: the K3 family projector, the actual degree128 octic surface,
and the cylinder pairing for the actual moving degree896 surface. This is an
advisory review for root adjudication; no atlas or grammar change is authorized
by this packet. `automatic_promotions=0`.

**Verdict.** No blocking mathematical defect was found in these bounded proof
packages. I recommend acceptance of the stated receiver-local claims with the
guards below. The finite algebra was independently reconstructed without
importing any submitted checker. Written geometric arguments and standard
intersection/Hodge theorems remain distinct from the exact computation. There
is no Lean certificate, original24 marking, integral-lattice identification,
general Hodge-conjecture claim, or certified novelty conclusion here.

The independent reconstruction is `independent_checks_v1.py`, with frozen
receipt `independent-checks-output-v1.json`. It uses the alternate coefficient
field Q(s,c), s²=2, c⁴=−2 for the octic. Its input digests and the additional
reviewed addenda are collected in `review-manifest-v1.json`.

## K3: actual boundary geometry supports the all-fibre Chow identity

The hypotheses are characteristic zero, a(a²−1)≠0, and c³=a²−1; the
correspondence is over the field with c adjoined. Picard ranks mean geometric
ranks after passage to C, as stated explicitly in `paper-theorem-v1.md`.

1. The sextic branch curve is smooth: a singular point would have u=0, while
   the binary sextic then has a simple zero. The affine quotient maps and
   degrees 6,8,2 are compatible. The common involution changes the signs of
   z_C,r,v, while w=Xu² recovers z_C² at the generic point of the image.
   Thus the joint proper pushforward is exactly twice the reduced image,
   including at isogenous fibres. Dividing the eventual norm by four, rather
   than two, is essential.

2. The localized graph calculation really has an inverse: X=w/u², Y=V/u³,
   and the displayed formulas recover T,Z from t,u,V,w. The valuation at a
   generic component over a simple nonzero root of P_a(t) is one. Hence P_a
   is not a cube in the surface function field, even over an algebraic
   closure. This proves geometric integrality of the cubic localized graph.
   The proper image, not a naive homogeneous closure formula, defines W.

3. For an equivariant resolution f:Y→S, the refined graph composition is
   supported on Y×_S Y. Its dominant components are the six deck graphs with
   multiplicity one. Any other dimension-two component must be a product of
   two contracted curves over one point; a proper generically finite surface
   morphism has only finitely many positive-dimensional fibres. This is the
   requisite support statement before applying Chow localization. It avoids
   incorrectly inferring support merely from equality on an open product.

4. The proposed classification of those contracted curves is valid. A curve
   exceptional for π has constant g-image. Otherwise its image in C_a×D
   either lies in the complement of the finite-coordinate product chart,
   hence in a coordinate curve, or meets that chart. In the latter case its
   constant f-image fixes t; finiteness of C_a→P¹ forces its first projection
   to be a point. Therefore every actual boundary curve maps to a coordinate
   elliptic fibre or a point. The exterior h¹ projector kills such a fibre
   in Chow because it kills the fundamental class of one elliptic factor.
   Translation of the other factor does not alter this argument.

5. The elliptic involution sends A=R dR/s to −B and B=dR/s to −A;
   dT/Z=A−B. The two intermediate degree-two traces give p_*A=4ω_+
   and p_*B=−4ω_+. Consequently p_*σⁿp* has differential
   4(ζ₃ⁿ+ζ₃²ⁿ). This is 8 or −4. Differential injectivity for homomorphisms
   of characteristic-zero elliptic curves proves the corresponding equality
   in Hom, even when extra CM endomorphisms exist. Normalized divisor
   correspondences on the product of pointed curves identify this Hom with
   the h¹ Chow-motive morphisms. On the second factor the norm is 2αⁿ.
   Summing gives 48Π; reduced multiplicity gives CCᵗ=12Π.

6. Independently differentiating b³=P_a(t)/t³ gives
   dt/w=3b db/(2η), hence the varying holomorphic trace −3/c. The rank-four
   self-adjoint projector P=CᵗC/12 contains H²⁰. Its rational orthogonal
   complement is entirely (1,1), and Lefschetz (1,1) supplies its eighteen
   algebraic directions. The mixed elliptic (1,1) classes are Hom_Q; this
   group has rank zero or two because E_ω has CM. Therefore ρ=18 or20,
   and P is a transcendental projector exactly in the nonisogenous case.

The special-fibre correction was also scrutinized. At a=3 the rational
degree-three pointed map from y²=x³+1/4 has the stated target and differential;
its x-map has degree three. The graphs of ψ and ψα have squares zero and
intersection degree deg(ψ(1−α))=9. Subtracting F1+3F2 gives mixed Gram
[[-6,3],[3,−6]]. Pullback via Cᵗ scales this by12. The inverse Gram shown
in the packet is correct, so the product-divisor correspondence is idempotent,
is fixed on both sides by P, and can be subtracted from P. This establishes a
rational Chow idempotent realizing the rank-two transcendental part. The
a=1/3 degree-one case and the general explicit degree-n isogeny formula have
the same argument. Rational coefficients are indispensable here.

Hostile cases considered: arbitrary divisors on an isogenous elliptic product
are not killed by Π; the mixed isogeny graphs above are explicit counterexamples.
The proof only cancels actual coordinate boundary images. At a=3, the fixed
a=2 trace −c² would be −4 instead of −3/2. The three singular parameters are
excluded. Neither a single numerical j-value nor a differential alone supplies
an isogeny: the written rational map does. A universal rank-four
transcendental claim is false at the two exhibited jumping fibres.

Accepted scope: the fibrewise rational Chow identity, its explicit rank-four
summand and trace, the geometric Picard18/20 classification, and the explicitly
constructed CM correction. The relative statement is only spreading over some
nonempty open; it gives no all-base simultaneous resolution or multiplicity-free
specialization of a naive graph closure. Kummer/Inose identification, integral
marking, and novelty remain open. The separately executed Kumar–Kuwata donor
comparison is not an identification of S_a; this review did not independently
recompute that optional comparison transformation.

## Octic: global cycle, nonplane class, and two routes to the square

Work over C on the literal signed smooth Fermat octic. Independently rebuilt
ideal arithmetic verifies I∩(J:I)=J, dimension R/(I+(J:I))=2, reducedness and
degree128 of I, degree256 of J, and degree128 of the residual E. It verifies
the four torus CI components, their reducedness, saturation and degree16, the
radical support equality including T0,T1, and primality of T0,T1.

The local boundary argument is decisive rather than a degree guess. At the
generic point of T0, Q1 eliminates x0 with x1,x5 units. Q2 becomes x2⁴ times
an element nonzero in the integral boundary function field. T0 is not a
component of I; locally the residual therefore equals the complete
intersection J and has length four. The swap gives T1. This corroborates the
global symmetry/degree calculation. Thus

    [S]=24h²−Σ_{c⁴=−2}[Z_c] in CH²(X_C).

The primary source was checked directly: Villaflor, arXiv:1812.03964v5,
Theorem1.1 and Corollary8.1, with its page2 and Proposition5.1 treatment of
possibly singular complete intersections. The coefficient at n=4,d=8 is
−2!/8=−1/4 for the interleaved Jacobian and the stated Ω convention. The
source does not require these reduced Z_c to be smooth. [Primary theorem](https://arxiv.org/pdf/1812.03964v5#page=1).

In the alternate exact coefficient field, all four literal factorizations,
Jacobian determinants and their reductions reproduce Q_S exactly. There are
eight nonzero monomials; none satisfies any of the fifteen complementary
coordinate pairings. The Fermat Jacobian monomials are independent character
lines, so this proves nonvanishing outside the complex, hence rational, span
of all coordinate planes. It is stronger than a support-only possibility and
does not identify a column in the original24 marking.

For the residue square, independently obtained P²=−2³¹M and
det Hess(F)=56⁶M give primitive square1024 and total square3072 under the
source formula. The two negative signs in F matter: their product in the
Hessian is positive. The complete residue Gram was independently recomputed:

    [320  64   0   0]
    [ 64 320   0   0]
    [  0   0 320  64]
    [  0   0  64 320].

The subsequently supplied `geometric-gram-proof-v1.md` gives a genuinely
different proof of this same Gram. It withstands review. Since dF=Σg_i df_i
on Z_c and X is smooth, the g_i cannot vanish simultaneously on Z_c. An
invertible g_i locally eliminates one equation, making Z_c→X a regular
codimension-two embedding even at singular points of Z_c. Its normal bundle
has total Chern class (1+2h)²(1+4h)/(1+8h), with c1=0,c2=20h²;
self-intersection is therefore320. Opposite roots c,−c meet at sixteen
points, each with two nonzero surviving binary coordinates. On Z_c, the
variables x2,x5 are local regular parameters there, and the other ideal
restricts to (x2²,x5²), of length four. These form a regular sequence, so
no higher Tor correction changes the proper intersection. The remaining
root pairs have empty projective intersection. This yields the displayed
Gram without a residue normalization assumption, and then S²=3072 from
the Chow identity. The new addendum's exact output agrees with the
independently computed Gram; its geometric arguments were read, not treated
as consequences of that numerical agreement.

The Aoki comparison is a necessary limitation. The pinned original Aoki1987
Remark2.2, printed page388, already gives the p=2 standard curves and their
nonzero character components; Theorem1.4 gives the relevant construction
closure. The modern tuple convention yields 2(1,5,6,4)−(4,4).
The map-level addendum is also consistent: after r=s=1, the four preimages
are exactly the roots λ⁴=i/U_target; the second quartic follows from
V/U=1/t=−t. The indicated phases turn each source curve into the standard
Aoki curve. Thus the proper product-graph pushforward is4[Z_c]. This is
prior algebraicity, not a new Hodge class or a novelty certificate.

Hostile cases: omitting T0,T1 gives erroneous degree192; replacing residual
length four by reduced support one fails the local x2⁴ calculation; applying
a smooth normal-bundle formula directly to singular S is unnecessary and
unsupported. Neglecting the Ω determinant under a diagonal phase changes
the character coefficient. A nonzero character outside one plane family
alone would be insufficient, which is why all fifteen were tested.

Accepted scope: the actual global Chow decomposition, the exact primitive
class polynomial, exclusion from all coordinate-plane spans, square3072,
and explicit comparison with standard Aoki/Shioda source constructions.
Original24 calibration, integral saturation/orbit lattices, individual older
zero-dimensional Segre corrections, and effective moving continuation of
this particular S remain separate obligations. The new global route avoids
needing those local Segre terms; it does not compute their individual values.

## Moving surface: the actual cylinder pairing and primitive integral cycle

The geometric hypotheses are smooth plane curves of a common degree d in
disjoint coordinate planes, over C. Their separated hypersurface is smooth
because the two gradient blocks cannot vanish simultaneously. Blowing up its
two curve sections is the restriction of the ambient blowup of P5 along its
two coordinate planes. Since neither plane is contained in X, there is no
extra total-transform divisor component. This gives the displayed projective
line bundle model with equation λ^d f+μ^d g=0.

On B=C×C', D=P_B(O(−1,0)⊕O(0,−1)) is a smooth divisor. The normal map
from O(d,0)⊕O(0,d) to O(dH) is surjective because λ and μ do not vanish
simultaneously. Its kernel has c1=d(a+b−H), whose fibre integral is −d.

The exceptional orthogonality argument is sufficient. For each codimension
three blowup centre C there are exactly two exceptional degree-four summands,
j_*p*H²(C) and j_*(ξ p*H⁰(C)). The intersection of D with that exceptional
divisor is B as a section, and the relevant restrictions are linear
combinations of the two factor divisor classes. Their products with
α∈H¹(C)⊗H¹(C') vanish. The local equations λ=0 and f=0 establish the
transversality needed for restriction. The exceptional pairing is
nondegenerate and orthogonal to q*H⁴(X), so q*Jα=i_*π*α.

It follows by self-intersection that (Jα,Jβ)=−d(α,β). The sign is confirmed
by the mixed Künneth sign: the form on H¹⊗H¹ is the negative tensor product
of the two alternating forms. The projective-bundle relation gives
π_*H²=a+b, so Jα has zero intersection with h². Weak Lefschetz identifies
this with primitivity. This proves an injective rational cohomological
cylinder with the claimed polarization factor, not a Chow-endomorphism
identity on all classes.

For the actual Theory418 maps, the retained smooth base and degree-six
isogeny, together with the two degree-sixteen curve morphisms, are essential
inputs. Their fibre divisor has square zero and projection degrees16,96.
Consequently γ=Z−96A−16B is integral, mixed, and has square−3072.
The target line away from the coordinate planes recovers its two points,
so the direct pushforward multiplicity is one. The two displayed cones have
degree8. Thus Xi=S_Z−96K_s−16K_t is an integral algebraic cycle of degree
zero, with primitive class and square24576. It follows that its class is
nonzero on that retained base.

Citation refinement: Stacks0FVA is an excess-pullback blowup formula. It is
relevant, but does not by itself state the additive Betti decomposition used
above. That splitting should be identified as the standard smooth-centre
blowup cohomology input, or given its own source. The projection formula is
indeed Stacks0FFC. This is an attribution qualification, not a mathematical
obstruction to the written argument. [Blowup excess formula](https://stacks.math.columbia.edu/tag/0FVA),
[proper projection formula](https://stacks.math.columbia.edu/tag/0FFC).

The arithmetic checker does not accept or verify equations for arbitrary
curves, so its integers alone cannot reject a singular curve or certify map
degrees. Its explicit `geometric_premises_verified_by_this_arithmetic=false`
qualification is necessary. The sample genera in its abstract form test
need not be genera of plane curves of the sample degree; those cases test
only the algebraic pairing, not existence of new geometric inputs.

Hostile cases: using the ambient degree64 for this direct pushforward is
wrong; the target recovers the actual source pair and line parameter. Dropping
the mixed sign would give the wrong polarization. Individual cones need not
be ambient multiples of h², so Xi is not identified with the primitive part
of S_Z by an unproved cone simplification. Unequal curve degrees require a
different model and are outside the theorem. The even-factor join-period
theorem is not applicable to this correspondence on two odd-dimensional
factors.

Accepted scope: the cylinder pairing theorem under the stated geometric
hypotheses, and the nonzero primitive integral algebraic cycle Xi on the
actual retained moving family. The original24 columns, their finite-group
projections, broader inverse-map exceptional corrections and extension
across the excluded base points remain open.

## Recovery and reopening

Every accepted claim depends on the pinned literal equations, fields, maps,
orientations and smoothness domains. Reopen the relevant conclusion after
a changed map or generic degree, changed surface ideal, boundary-support
counterexample, residue convention change, or attempted integral/marked
upgrade. Changes confined to optional source comparisons do not erase the
independent proofs, but their own claims require renewed review. This packet
does not close any broader parent obligation merely because these examples
pass. Root alone performs authoritative integration.
