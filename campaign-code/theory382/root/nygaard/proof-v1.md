# An actual supersingular elliptic Nygaard carrier

This is a root construction awaiting fresh independent review. The prospective
question, atlas query and source proposal precede implementation. Finite
projective cuts, fixed-cut coefficient completion and Theory381's projective
iteration limit are inputs. The new carrier has an indecomposable slope-half
Frobenius module, an actual special-fibre Hodge line and parity-sensitive
integral Nygaard quotients.

## Geometric origin, coefficients and retained marking

Let E0 over F3 be y²=x³−x with its point at infinity. The discriminant is64,
a 3-adic unit, so the same equation defines a smooth elliptic curve over Z3.
The affine points over F3 are (0,0),(1,0),(2,0), hence #E0(F3)=4 and its
Frobenius trace is0. The elliptic Frobenius relation gives π²=[−3].
On M0=H¹_cris(E0/Z3), the integral crystalline/Dieudonné comparison supplies
a free rank-two module, F,V with FV=VF=3, and det F=3. These are explicit
geometric imports, not conclusions from a chosen matrix.

Modulo3, F is nonzero of rank1: if F(M0) were contained in3M0 its determinant
would be divisible by9. Its square is0. Choose e1 whose reduction is not in
ker F and put e2=F e1. Then e1,e2 are independent modulo3, hence form a Z3
basis, and the retained matrices are

    A = [[0,-3],[1,0]],   F=A,   V=-A.

This basis is a retained local choice; it is not a specified physical period
marking. Oda's Hodge comparison identifies H⁰(E0,Ω¹) with V M0/3M0,
which is the line spanned by e2 modulo3. It is also ker(F modulo3).

For the source's geometric setting, base change the smooth lift to O_C,
where C is the source's complete algebraically closed nonarchimedean extension
of Q3, and let k be its actual residue field. W=W(k) need not have trivial
Witt Frobenius. On M=M0 tensor_Z3 W retain

    F=A sigma,    V=-A sigma^-1,    V²=-3 sigma^-2.

Only the separately callable arithmetic port specializes sigma=id on Z3.
The written geometric result keeps every twist over W(k).

## The middle summand is an actual Raynaud object

Li–Yang2604.03062v1, Lemma3.58, identifies the degree-one diagonal Raynaud
cohomology of an abelian variety with the unipotent Dieudonné part and the
shifted multiplicative part. Here V is topologically nilpotent because
V²=-3 sigma^-2, so the whole middle crystalline module is the unipotent
part. Its Raynaud internal degree is0; its external cochain degree is1.
In particular the Raynaud operator F on this middle part is the crystalline
F, without an extra factor3 from total degree1.

To pass from diagonal cohomology to a genuine geometric summand, use the
actual automorphism [-1]:E→E. Pullback acts as +1 on the degree-zero and
degree-two diagonal curve objects and as −1 on the degree-one object. The
degree-two assertion follows from the degree-one map on the fundamental
class; the degree-zero object is the unit. Since2 is a unit in W,

    epsilon_minus=(1-[-1]^*)/2

is an idempotent in the Z3-linear derived Raynaud category. Its image has
only degree-one diagonal cohomology. The bounded diagonal t-structure
therefore identifies that image with M placed in external degree1 and
internal degree0. This uses an actual functorial geometric projector and
the source's diagonal comparison; it does not replace an arbitrary complex
by its total cohomology. The even summands are not claimed new here.

## Apply the source's finite iterated diagram

The finite relative prism and crystalline specialization are exactly those
of2610.05892, sections2–3. Its derived Raynaud modification has, below cut r,
the component p^{s(r-i-1)}V^s on internal degree i, with source sigma_*^s M;
the wall differential is dV^s. On this actual middle object i=0 and all
differentials vanish. Consequently the odd summand of the specialized
finite quotient is

    K_(s,r)=[ sigma_*^s M --3^{s(r-1)}V^s--> M ], degrees(0,1), r,s>=1.

Let T=3^{r-1}(-A). Identify the twisted source by the specified coefficient
map x↦sigma^-s(x). In those coordinates the matrix is B_s=T^s. The map
K_(s+1,r)→K_(s,r) has source matrix T and target identity. Before this
coordinate identification its source contains sigma^-1. The chain square
B_s T=B_(s+1) and all iterated composition identities hold literally.

Set c=2r−1. At s=2a, B_s=(-1)^a3^{ac}I. At s=2a+1,
B_s=(-1)^a3^{ac+r-1}(-A). Since the Smith orders of A are1,3, the two
3-adic elementary exponents are

    s(r-1)+floor(s/2),    s(r-1)+ceil(s/2).

The map is injective; the only finite-cone cohomology is degree1 with these
two cyclic orders, and its length is s(2r−1). Exponent0 denotes the zero
cyclic summand. For r=1 the successive pairs are(0,1),(1,1),(1,2),(2,2).
The odd/even distinction is integral information lost by replacing the
module by two independent slope-half scalar coordinates. No such integral
scalar decomposition exists.

## A geometric Hodge line need not admit a Frobenius-stable lift

Already over Z3, a rational F-stable line would give an eigenvalue lambda
in Q3 with lambda²=-3. Its valuation would satisfy2v3(lambda)=1, impossible.
Thus even rational splitting of this rank-two F-module into two lines is
impossible over Q3. Over W(k)[1/3], the same assertion for rank-one
F-isocrystal summands follows from slopes: the module has slope1/2, whereas
a rank-one module over this unramified field has integral valuation slope.
This is an obstruction to a Frobenius-stable rank-one lift, not to the
existence of the special-fibre Hodge line, an arbitrary W-linear complement,
or an extension after adjoining a ramified scalar and changing the category.

This actual example distinguishes a geometric retained filtration from an
F-equivariant splitting and supplies a concrete guard for normalization,
object-per-dimension and the compiler. It is an indecomposable Frobenius
carrier; it does not establish an arbitrary nontrivial prismatic extension.

## One genuine compatible homotopy on every iteration flag

Let e=s(r-1)+ceil(s/2), the larger Smith exponent. Multiplication by3^e on
K_(s,r) is nullhomotopic by H_s=3^e B_s^-1. In the retained coordinates,

    H_(2a)=(-1)^a I,    H_(2a+1)=(-1)^a A.

Both identities B_s H_s=H_s B_s=3^e I hold. H_s commutes with A and T,
hence preserves every actual Nygaard lattice T^jM simultaneously. In
particular it preserves the full-rank geometric stages VM and V²M, whose
first reduction is the actual Hodge line. The descended Z3 matrices and
retained lower homotopy give literal inputs to Theory381's simultaneous
lattice-flag solver, now on this geometric receiver with actual linear
descended Frobenius. That finite call is not a proof of semilinear descent
over an unspecified base. Over W(k) the displayed formulas themselves retain
the corresponding coefficient twists.

## The iteration limit and the still separate specialization question

T²=-3^{2r-1}I in the specified source coordinates. Hence the source tower
has zero derived inverse limit: on its product, 1-shift has inverse

    (a_s) ↦ (sum_(j>=0) T^j a_(s+j))_s.

The entries converge uniformly 3-adically on compact test spaces. The
homogeneous equation has only zero solutions, since even powers of T
are divisible by arbitrarily large powers of3. The constant target tower
has inverse limit M and no derived higher limit. Therefore

    Rlim_s K_(s,r) = M[-1].

The uniform contraction computes this in solid W-modules as in the admitted
Theory381 product argument. A finite perfect solid W-module P is dualizable,
so relative derived solid tensor with P commutes with this limit. For
P=W[1/3], every finite cone becomes contractible while M[1/3][-1] is nonzero;
unrestricted exchange still fails. This is a new actual slope-half receiver
of the mechanism, not an independent general dualizability theorem.

The inverse limit here is taken after crystalline specialization. On the
original A_inf tower, write the source objects as E_s and the fixed target
as K. If both W tensorL_A Rlim E_s and Rlim(W tensorL_A E_s) vanish, then
the exact cone triangles identify the specialization-limit comparison with
the identity of W tensorL_A K. The second vanishing is established on this
odd specialized receiver above. The first is not supplied by finite source
perfection or the pointwise comparison: W is not assumed finite perfect
over A_inf. It remains a named missing producer, with the original prism,
completed tensor conventions and any Tor/product hypotheses retained.
No perfectoid descent, original-poly map or native composition port follows.

The finite program checks the marked cone, transition, Smith factors, Hodge
line and common scalar homotopy. Its numerical bounds are cut1..8,
iteration1..12, and unimodular two-by-two integer basis entries at most16.
The written geometric and infinite statements have separate source-dependent
authority and require independent review.
