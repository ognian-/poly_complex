# Theory279 — independent review of repeated mixed places and dg jets

ADVISORY independent receiver-local reconstruction; `automatic_promotions=0`.
Main alone admits claims. The frozen author proof and packet were not edited.
The reviewed proof SHA256 is
`9f59e22d9291b4b8b871b18ddccceb07a1e402df091483e73777d843d131af75`;
the reviewed packet SHA256 is
`087d0cbf717be1175077883291efc3f2868793a65b086c79ccd88bd59e18f137`.
The author campaign baseline is `bc224f56132d652ea8eb3d18b9de4e9fd31a8e06`;
the working HEAD observed during review was
`46ac89a924c036527565446546b2fb251f6aef18`.

## Verdict and review boundary

Accept the stated guarded claims. No blocking mathematical defect was found.
This verdict rests on the reconstruction below, not agreement with the author
or the finite tests. The all-r coefficient sequence, its native realization,
the two different selected places, the finite quadratic separability argument,
and the enriched relative dg model survive independent attacks.

The reviewer first reconstructed the mathematical arguments and then read the
author code. Necessary inherited inputs were inspected in Theory278 and its
independent review and the relevant receiver, compactness, cotensor and
free-action passages of Theory276–277. The solid foundations are inherited,
not independently rebuilt here. No corpus or external source was used, no
old campaign was broadly replayed, and no atlas or grammar was changed.

One sign convention deserves explicit retention: the “equal diagonal” action
in the exterior argument means the action on the A factor with Koszul
totalization. It does not mean identical unsigned diagonal entries for an
odd element in a shifted right-module basis. This is an explicit reading of
the author's stated Koszul convention, not a needed correction of the theorem.

## 1. Actual integral lattices, all multiplicities

Let P=2z^2-z+2, eta=P(z), omega=2z. The monic quadratic relation for omega
over Z[eta]/eta^r makes O_r free on eta^j and omega eta^j, 0<=j<r.
Its rational map into Q[z]/P^r is an isomorphism. Thus it embeds into D_r:
the source is torsion-free, and primitive Gauss divisibility embeds D_r into
its rationalization. The equality D_r=O_r[z] and z=omega/2 then establish
the ambient inclusion into O_r[1/2]. This does not assume D_r is a finite
free Z-module.

The lifted positive root a(eta) exists for every r by solving its coefficients
successively: P'(alpha)=4alpha-1 is a 2-adic unit, the linear coefficient
is its inverse, and each further equation has that same unit coefficient.
All a_j are integral. The negative branch b=1/2-a has 2b=1-2a invertible
in Lambda_r=Z_2[eta]/eta^r. Also 2b-2a=1-4a is a unit. These are precisely
the hypotheses for the finite free coefficient CRT

    O_r tensor Z_2 = Lambda_r x Lambda_r,
    omega maps to (2a,2b).

For D_rn=sum_(k=0)^n z^k O_r, completion therefore gives
Lambda_r x 2^-n Lambda_r. The positive summand cannot enlarge because
a is integral; the negative summand is exactly the displayed fractional
lattice because 2b is a unit. O_r already supplies both integral summands
independently, so no density argument is hidden here.

D_rn/O_r is finite and killed by 2^n. Flatness of Z_2 and the elementary
identity Z_2/2^n=Z/2^n identify this actual finite quotient with its
completed quotient. Negative evaluation is consequently an isomorphism
onto 2^-n Lambda_r/Lambda_r, not merely a map between groups of guessed
equal rank. These maps commute with the lattice inclusions. Taking their
union proves the exact sequence

    0 -> O_r -> D_r -> (Q_2 tensor Lambda_r)/Lambda_r -> 0.

Its kernel, surjectivity and specified map are all checked before native
realization. It is eta/omega-linear. It is not z-linear, since z need not
preserve O_r. The smaller Z[omega] lattice has index
product_(j=0)^(r-1) 2^(2j)=2^(r(r-1)); the rejected naive repetition is
correctly retained as a hostile rather than used in the proof.

## 2. Native variance, finite-cell killing and the jet filtration

Contravariant cotensor reverses the short exact coefficient sequence. After
the displayed shift and t-localization it yields

    V_r -> Z_(P^r) -> R^(2r)[1].

The third term comes from the finite free lattice O_r. Exact Q kills that
finite R-cellular term. Identifying T_r with r copies of T_2 therefore gives
an actual equivalence span with W^r; no ordinary section calculation is
promoted into a native map. Products and cotensors precede t-localization.

Precomposition transposes coefficient multiplication. In the dual eta basis
it gives the upper shift J_r, not its inverse or the opposite shift.
The supplied Z_2 action extends to the specified Q_2 action only after Q,
because W is rational. At that point omega/2 recovers the original L.

The parameter v=b-beta has integral coefficients and unit linear term.
Its powers are a triangular Z_2 basis, compatible with truncation. In that
dual basis L=beta+J_r and P(L)=J_r(d+2J_r), d=4beta-1 a unit. The last-to-first
entry of P(L)^(r-1) is d^(r-1) times the identity of nonzero W. If
q=P^k h with gcd(h,P)=1, h(beta+J_r) is invertible: h(beta) is nonzero in
the specified field action and the remaining part is nilpotent. This proves
the exact Q[z] annihilator (P^r) for all r, not only an upper bound.

The coefficient quotient D_r->D_(r-1) gives the first r-1 dual coordinates.
Its kernel eta^(r-1)D_r is a copy of D_1; in the v basis eta^(r-1) is
d^(r-1)v^(r-1), explaining the indicated unit rescaling of the last quotient.
Thus the printed triangle is compatible with the coefficient construction.
An L-equivariant section would satisfy P(L)s=0. Its penultimate coordinate
forces d times its last coordinate to vanish, contradicting a section of
the last-coordinate projection. This uses no Q_2-linearity of s and no
assumption that the native endomorphism complex is discrete.

## 3. Positive place and operation order

Modulo 2^n the factor 2z+2alpha_n-1 is an actual polynomial unit: its
constant is odd and its nonconstant part is nilpotent. The coefficient
quotient by P^r is therefore the quotient by (z-alpha_n)^r. The latter is
free of rank r over Z/2^n with its specified dual Jordan action. The native
monic recurrence splitting gives the claimed (R/2^n)^r[1] model, retaining
the action alpha_n+J_r. The root residues and coefficient bases reduce
compatibly, so the actual native diagram, not merely its separate terms,
has this model.

The limit is taken inside N after t-localization. Its nonzero constant
class is inherited from the reviewed completion argument. Rational W_(P^r)
has zero termwise 2-completion. Thus the opposite selected roots under Q
and completion do not assert an integral two-place decomposition, a Z_2
action on uncompleted R, or commutation of Q with this limit.

## 4. Ordinary maps and the correct finite separability boundary

For x=left beta and y=right beta on M, both satisfy
x^2-x/2+1=y^2-y/2+1=0 and commute. Subtraction gives
(x-y)(x+y-1/2)=0. On the unequal factor, y=1/2-x and
(x-y)^2=-15/4. Hence delta^3=-(15/4)delta and the printed e_0,e_1 are
complementary idempotents. The finite separable algebra F tensor_Q F
splits into equal and conjugate factors. The equal factor is a projective
bimodule summand, so coherent F-linear maps are exactly e_0 M with no
additional derived-invariants term.

For the jet pair the free-action resolution gives the entire fiber of
delta+Delta. The two operators commute and Delta^(r+s-1)=0. On e_1 the
finite geometric inverse is genuine; its whole derived fiber is zero.
On e_0 one obtains Delta acting on A-valued matrices. Over F the scalar
Sylvester matrix has kernel and cokernel dimension min(r,s); reducing
that scalar matrix gives A^min(r,s) plus A^min(r,s)[-1] additively even
when A has arbitrary internal cohomology.

An important hostile passes: e_0 is generally NOT an algebra projection
on ordinary endomorphisms. For the rational regular representation of F,
field conjugation c has e_0(c)=0 but c^2=1 and e_0(c^2)=1. The proof does
not use such a projection to transport composition. Instead the actual
restriction functor from F-linear polynomial objects induces a
quasi-isomorphism of Hom complexes on these jets; that functor already
preserves composition. This distinction is what makes Section 6 valid.
Nothing in the argument forces full Q_2-linearity of native maps.

## 5. Compactness and the enriched model

W is compact in K, not asserted compact in N. In K_F its coherent mapping
functor is a finite separability-idempotent summand of its ordinary mapping
functor. Forgetful functors preserve coproducts, so this summand also
commutes with coproducts. Thus W is compact in K_F.

For U=Free_u(W), adjunction identifies End(U) with Hom(W,directsum W).
Compactness gives A[u]. Under composition a finite polynomial of coefficient
endomorphisms composes by convolution, with u central. This is an algebra
identification, not merely matching cohomology groups. Derived Yoneda on
the object U and its finite cones is fully faithful. Consequently the cones
of u^r correspond to the semifree right A[u] modules P_r. Their Hom
complexes compute derived Hom (no projectivity of the underlying complex
A over Z is needed). The two-cell modules are h-projective over A[u].

Reversing the finite cyclic basis identifies the cone object with the upper
Jordan action; z=beta+u then gives X_r. The actual fully faithful restriction
from Section 4 transports the enriched category with its composition.
This proves the relative dg model without requiring W to generate K or
computing its unknown native endomorphism algebra A.

## 6. The exterior model, including genuine dg coefficients

For the scalar two-cell complex K=[F[u] --u--> F[u]], its endomorphism
complex has differential

    h |-> (u h,u h),       (a,b) |-> u(a-b).

Define p in degree zero by (a,b)|->b(0) and in degree one by q|->q(0).
The inclusion sends a scalar to the constant equal diagonal and epsilon
to the constant degree-one map. A chain homotopy from the identity to ip is

    H_0(a,b)=(b-b(0))/u,
    H_1(q)=((q-q(0))/u,0).

Direct substitution gives dH+Hd=1-ip in all three degrees, including
degree minus one. The inclusion is a dg algebra map and epsilon^2=0.
This proves the scalar quasi-isomorphism explicitly, not by dimensions alone.

For general dg A use the totalized model A tensor_F K. Then
End(P_1) identifies with A tensor_F End(K) using Koszul signs. For homogeneous
a and f the action on a' tensor k is
(-1)^(|f||a'|) aa' tensor f(k). In this convention A acts on its own
factor, and epsilon anticommutes with odd elements of A. In a shifted
right-module basis the corresponding diagonal entries acquire the standard
degree signs; omitting them would not define the asserted dg map.
Tensoring the preceding quasi-isomorphism over the field F proves
A tensor_F exterior_F(epsilon) as a dg algebra, retaining d_A. It says
nothing about formality of A or a square-zero model for higher r.

## 7. Checks, provenance and remaining debt

`apoly/theory279_solid_review.py` imports no author code. It independently
reduces polynomials in the ordinary rational z-power basis, reconstructs
the corrected integral lattices, and checks their Smith invariants for
r=1..4 and n=0..5. It checks the separability/off-factor inverse for four
jet pairs, the nonmultiplicative-projector hostile, the explicit scalar
exterior deformation retract, and Koszul/Leibniz identities with the graded,
noncommutative dg coefficient companion End(Q --1--> Q), whose differential
is nonzero. These all pass. The current author's 12 tests also pass.

The successful execution used actual SymPy 1.14.0 in the apoly-audit4
environment through the glibc-local wrapper with PYTHONDONTWRITEBYTECODE=1.
An initial optional broad Sage import failed because Singular was not on
PATH; no Sage result is claimed. The independent exact checks require only
SymPy and passed without that optional backend. This infrastructure failure
did not alter any assertion or cause any author artifact to be modified.

These are finite companions, not evaluations of a solid category, independent
training families, proofs by sampling, or Lean verification. Main owns the
campaign's recurrent halo, corpus and trajectory-policy lanes and admission.
The actual A, its Q_2-linear subalgebra, multiple bad primes/nonsplit local
extensions, general t-dependent operators and a geometric/perfectoid native
receiver remain open. Standing hard obligations and fixed-E exchange are
unchanged.
