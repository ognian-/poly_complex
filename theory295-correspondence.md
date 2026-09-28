# Theory295 — actual curve domination and rank24 rational algebraicity

Baseline `c4996fefc` (Theory294). Receiver-local proof and exact companion,
submitted for main-agent adjudication; `automatic_promotions=0`. The blind
geometric investigation preceded external source intake. The native family,
rational projector e, Fermat character comparison, and four marked rational
classes A,B,C,D are inherited from Theory293–294.

**Outcome, including the section8 strengthening.** On every smooth fibre of
the actual two-parameter octic, every rational (2,2) class in the full inherited
rank24 e-sector is algebraic over C. An explicit rank-eight refinement
contains all four inherited marked classes and therefore the rank-two Hodge
planes on every mixed curved germ. The proof uses an actual
degree-64 rational map, exact equivariance, a two-dimensional algebraic sector
of a Fermat surface, Lefschetz (1,1), and controlled blowup corrections. It
does not identify unrelated ODEs or replace Betti rationality by polynomial
coefficient rationality.

This is a pointwise existence theorem for signed rational cycles. Explicit
equations for those cycles, a relative cycle family on a marked branch, and
an integral/Pham normalization remain separate obligations.

## 1. A literal generically finite map to the native receiver

Let B={(s,t):(s²−4)(t²−4) != 0}. Define smooth plane curves and a fixed
smooth Fermat surface

    C_s: z^8=x^8+y^8+s*x^4*y^4,
    C_t: w^8=u^8+v^8+t*u^4*v^4,
    T:   A^8+B^8-C^8-D^8=0.

The curves have genus 21. Put Y=C_s×C_t×T, a smooth projective fourfold.
The following multihomogeneous formula is a rational map to X_{s,t}:

    Psi([x:y:z],[u:v:w],[A:B:C:D])
      =[A*w*x:A*w*y:C*z*w:B*z*u:B*z*v:D*z*w].              (1)

For the native octic polynomial F, the exact polynomial identity is

    Psi^*F=(A*w)^8*(x^8+y^8+s*x^4*y^4-z^8)
           +(B*z)^8*(u^8+v^8+t*u^4*v^4-w^8)
           +(z*w)^8*(A^8+B^8-C^8-D^8).                    (2)

The companion checks (2) before imposing any source equations. Generically,
normalize z=w=1. For a target point X, choose independently

    A^8=X0^8+X1^8+s*X0^4*X1^4,
    B^8=X3^8+X4^8+t*X3^4*X4^4,

and take [x:y:1]=[X0/A:X1/A:1], [u:v:1]=[X3/B:X4/B:1],
and [A:B:C:D]=[A:B:X2:X5]. This gives exactly 8×8 preimages on a
nonempty open set. Thus Psi is dominant and generically of degree 64.

Formula (1) has a base locus; it is not asserted to be a morphism everywhere.
Let Gamma be its graph closure, and define the rational cohomological
correspondence Gamma^*:H4(X,Q)→H4(Y,Q). Graph closure, rather than a
naive substitution through the base locus, is essential below.

## 2. The actual rational rank-eight projector

Let zeta=zeta8, and let h act on X by

    h:(x0,x1,x2,x3,x4,x5) ->
      (zeta*x0,zeta^-1*x1,x2,x3,x4,x5).

It preserves both perturbations. The idempotent

    p_diag=(1/8)*sum_(j=0)^7 (h^j)^*,       P=e*p_diag       (3)

is consequently an actual algebraic rational correspondence over all B.
It commutes with inherited e. Its rationality is rationality on the actual
Betti representation: every geometric automorphism induces an integral
map on singular cohomology, even if its coordinate formula uses zeta.

At the Fermat point the inherited e-characters are

    alpha=(a,b,2n,-n,-n,2n) mod8, n odd,

with all entries nonzero and sum zero mod8. The h-invariant ones have a=b.
There are exactly eight, characterized by a+n=0 mod4. The companion
enumerates them and independently compares them with the inherited frame.
Hence W=im(P) is a rank-eight rational local subsystem on the connected
smooth base B. All four actual initial classes A,B,C,D lie in W at zero,
so their marked flat continuations lie in W wherever defined.

This rank-eight projector is an additional geometric restriction, not an
assertion that the entire inherited rank24 sector is exhausted.

## 3. Exact graph transport and its small Fermat-surface receiver

All actions used here preserve the source families. Lift h to the first
curve by [x:y:z]→[zeta*x:zeta^-1*y:z]. Lift the inherited group element
(B0,D0,Q0,H0), satisfying

    2(Q0+H0)-B0-D0=0 mod8,

to [u:v:w]→[zeta^B0*u:zeta^D0*v:w] and the T action
C→zeta^Q0*C,D→zeta^H0*D. Its condition implies B0+D0 even, so this
really preserves C_t. Lift rho_q² to C→i*C on T. These are equivariant
with (1). The two deck actions

    delta_s: z→zeta*z, A→zeta*A,
    delta_t: w→zeta*w, B→zeta*B                          (4)

fix Psi projectively, each multiplying all six target coordinates by zeta.
Graph closure is invariant under the same actions. Therefore Gamma^*W
lies in the simultaneous lifted e,p_diag and deck-invariant subspace of
H4(Y,Q). These are commuting rational finite-group projectors.

Compute that source subspace at s=t=0, where all factors are Fermat. Write
curve characters as (a,b,l) and (a',b',l'), and surface characters as
beta=(A0,B0,C0,D0). Each character has nonzero entries and zero sum mod8.
Use pullback-character conventions on all factors, not a mixture of
homology-action inverses. The exact constraints are:

    a=b=p,                                             (p_diag)
    (a',b',C0,D0)=(-n,-n,2n,2n), n odd,                (e)
    l+A0=0, l'+B0=0 mod8.                             (deck)

The second line follows from the annihilator of the actual order-512
group: it consists exactly of (-n,-n,2n,2n), n mod8. The rho_q² minus
projector then requires n odd. The program exhausts this finite group,
rather than assuming the annihilator formula.

Curve character sums give l=-2p,l'=2n. Hence A0=2p,B0=-2n. The surface
sum is zero only if p+n=0 mod4. Thus the **only** surface characters are

    (2,2,6,6), (6,6,2,2).                               (5)

Exactly eight tensor character lines survive. Their curve/surface triples
are the literal lifts of the eight target characters:

    alpha -> ((alpha0,alpha1,-alpha0-alpha1),
              (alpha3,alpha4,-alpha3-alpha4),
              (alpha0+alpha1,alpha3+alpha4,alpha2,alpha5)). (6)

Other Kunneth degrees do not supply missed components. The smooth surface
T has H1=H3=0. Its H0,H4 and ambient H2 carry the trivial diagonal
character and are killed by the rho_q² minus-projector. Primitive H2(T)
has all four character entries nonzero. If either curve contributes H0
or H2, its z- or w-action is trivial, so the deck condition would force
A0=0 or B0=0, respectively. This is impossible for primitive H2(T).

Let M_Q⊂H2(T,Q) be the rational character-orbit summand (5). Both
characters have coordinate sum16 and hence Hodge type (1,1). They form
one Galois orbit, so M_Q is a rational rank-two Tate Hodge structure.
The finite group actions and the Kunneth decomposition extend over B;
their eigenspace ranks are locally constant by smooth proper transport.
Consequently the Fermat computation proves on **every** smooth fibre

    Gamma^* W ⊂ H1(C_s,Q) tensor H1(C_t,Q) tensor M_Q.     (7)

No nonzero-pullback assumption or equality of (6) with a period matrix is
needed: (7) is a containment proved by actual equivariance. It remains
valid if Gamma^* has a kernel on W; the resolution argument handles that
possibility rather than presuming injectivity.

## 4. Actual divisors spanning M_Q and source algebraicity

On T use the 64 actual lines

    L_ab: A=zeta^a*C, B=zeta^b*D, 0<=a,b<8.

Their self-intersection is 2−8=−6 by adjunction. Distinct lines intersect
once if exactly one index agrees, and are disjoint otherwise. Define

    D_j=(1/32)*sum_(a,b) cos(pi*(a+b-j)/2)*[L_ab], j=0,1. (8)

Every cosine in (8) is 0 or ±1; these are signed rational divisors,
not transcendental scalar combinations. Their coefficient sums vanish,
their characters are exactly (5), and the companion computes

    Gram(D0,D1)=-(1/4)*I2.                              (9)

Thus D0,D1 are an actual algebraic rational basis of M_Q.

Take v in W_Q∩H22(X), and put gamma=Gamma^*v. By (7), (8), and (9),

    gamma=gamma0 tensor [D0]+gamma1 tensor [D1],
    gamma_j=-4*(pr_CsCt)_*(gamma cup pr_T^*[D_j]).        (10)

Each gamma_j is a rational class of type (1,1) on the smooth projective
surface C_s×C_t. Lefschetz (1,1) gives a signed rational divisor E_j
with class gamma_j. For completeness, multiply by an integer to obtain
an integral class modulo torsion. Its image in H2(O)=H02 is zero; the
exponential exact sequence therefore lifts it to a holomorphic line
bundle. Projectivity algebraizes that bundle, and a meromorphic section
gives a divisor. This is the standard proof recorded in
[Deligne, *The Hodge conjecture*, section2(iii)](https://publications.ias.edu/sites/default/files/hodge.pdf).
It proves existence, not an algorithm for finding E_j equations.

The actual codimension-two rational cycle

    Z_Y=E0×D0 + E1×D1                                  (11)

on Y has class gamma. This step uses no conjecture about codimension-two
cycles on arbitrary products of curves or arbitrary abelian varieties:
the fixed surface factor has already been restricted to rational Tate
classes, so only divisor algebraicity is invoked.

## 5. Resolution corrections: why rational domination really suffices

Principalize the base ideal of (1). In characteristic zero this gives
a sequence q:Ytilde→Y of blowups along smooth projective centers and
a morphism p:Ytilde→X with p=Psi∘q where defined. The source remains a
smooth projective fourfold and deg(p)=64. This is the specific consequence
of [Wlodarczyk, *Simple Hironaka resolution in characteristic zero*,
Theorem1.0.1](https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf)
needed here. Codimension-one blowups are identities and may be omitted.

The graph correspondence is

    Gamma^*=q_* p^*.

The blowup cohomology decomposition is induced by algebraic pullbacks,
exceptional Gysin maps and powers of O(1); it therefore respects rational
Hodge structures and cycle classes. In degree four a blowup along a
smooth center Z of codimension c contributes

    sum_(j=1)^(c-1) H^(4-2j)(Z,Q)(-j).                 (12)

This is the cohomological version of the explicit blowup decomposition
in [Nie, *Blow-up formulas and smooth birational invariants*, (1.19)
and Proposition3.8](https://irma.math.unistra.fr/~lfu/Activities/supporting%20files/Nie_Blow%20up%20formulas%20and%20smooth%20birational%20invariants.pdf).
Only H2(Z)(−1) and H0(Z)(−2) can occur in (12). Their rational (2,2)
classes are supplied by divisor classes and connected components of Z,
respectively. In particular every rational (2,2) class in the exceptional
kernel of q_* is algebraic. Iterating the decomposition proves this for
the full q. No Hodge conjecture for surface H2 is being assumed: its
needed (1,1) part is exactly the proved Lefschetz case.

Since q_*q^*=id, the class

    epsilon=p^*v-q^*gamma

lies in ker(q_*), is rational of type (2,2), and is therefore represented
by a rational cycle Z_exc. Then

    Z_X=(1/64)*p_*(q^*Z_Y+Z_exc)                       (13)

is an actual signed rational codimension-two algebraic cycle with class
v. The equality follows from p_*p^*=64 id for the **morphism** p, by the
projection formula. Pullback of cycles along q here means the usual
Chow pullback between smooth varieties, not merely strict transform.

We explicitly do **not** assert Gamma_*Gamma^*=64 id for a rational map:
base-locus corrections can invalidate that shortcut. Formula (13) retains
those corrections, and also handles the case gamma=0.

This proves the advertised theorem for W on all of B. For the marked
Theory294 germ r(t)=kappa_k*r(s), every rational class in V_k is therefore
algebraic at every point of that germ. The conclusion is not an explicit
flat family of cycles over the germ and is not an effectivity/integrality
claim.

## 6. An independently demonstrated elliptic reduction

The source curves admit more geometry than the proof requires. On C_s
in the chart y=1, put

    v=z²/x, W=x⁴-x^-⁴.

These give the degree-eight quotient

    D_s: W²=v⁸-2s*v⁴+s²-4,                            (14)

the invariants of (x,z)→(i*x,zeta*z). D_s has genus three. In this
paragraph v is a curve coordinate, not the cohomology class of section5.
The native differentials descend literally:

    dx/z²=v²*dv/W,       x²*dx/z⁶=dv/W.                (15)

Choose c with c⁴=s²-4, on the finite etale cover of the smooth s-base.
The involution sigma:(v,W)→(c/v,c²*W/v⁴) has quotient

    E_s: Z²=q⁴-4c*q²+2c²-2s,
    q=v+c/v, Z=W/v².                                  (16)

The complementary involution gives q_minus=v-c/v and
Z²=q_minus⁴+4c*q_minus²+2c²-2s. It is isomorphic to E_s via
q=i*q_minus, Z unchanged. Differential pullbacks are respectively

    (v²-c)*dv/W,       (v²+c)*dv/W.                    (17)

They are independent because c != 0 and span the anti-invariant
holomorphic forms for v→-v. The degree-two quotient maps and their
trace correspondences consequently give an isogeny of the associated
Prym with E_s×E_s. This is an algebraic correspondence, not an ODE match.
The third elliptic factor is the quotient (v,W)→(v²,W).

For the binary quartic in (16), I=40c²-24s and J=-448c³+576cs;
j=6912 I³/(4I³-J²) yields j(E_0)=8000. Also c(s)/c(0) is the inherited
local gauge (1-s²/4)^(1/4). These exact facts suggest a useful elliptic
isogeny route to **explicit** divisors. We do not yet identify the marked
k=1 class with a specified degree-six isogeny, nor infer the required
Betti marking from j=8000. That remains an explicit-construction frontier.

## 7. Evidence and strict residuals

The companion checks exact map containment, the order-512 annihilator,
all eight source/target character lifts, the two surface character types,
the rational line Gram matrix, both curve quotient equations, differential
pullbacks and the elliptic j-value. Six bounded tests pass under the pinned
audit Python; pytest is absent, so tests are invoked directly by name.

The theorem is a mathematical proof using standard source-verified
resolution, blowup and divisor theorems; the finite program is not a
formal proof of those theorems. Source intake supplied only these named
premises after the blind freeze. No external source supplied or promoted
the receiver-local map (1), projector transport (7), or cycle formula (13).

Remaining distinctions are substantive: pointwise algebraicity is now
proved for rank8, but relative-family realization, explicit native cycle
equations, minimal denominators/integral saturation, the compact Pham
comparison, and the other sixteen dimensions of the rank24 e-sector are
not discharged. Old narrow complete-intersection obstructions are entirely
compatible with this correspondence-and-divisor construction.

## 8. Stronger closure: the diagonal projector is unnecessary

The preceding rank-eight proof was frozen first as the constructive elliptic
refinement. A subsequent hostile check removed p_diag while retaining all
actual e and deck conditions. It found a stronger exact fact: **every rational
(2,2) class in the full inherited rank24 e-sector is algebraic on every smooth
X_{s,t}.** This section supersedes the rank16 algebraicity debt stated above;
the other residuals remain unchanged.

Here is the entire additional argument. Without p_diag the first curve has
arbitrary nonzero character (a,b,l), not necessarily a=b. All e and deck
equivariance from section3 remains literal. The e condition still gives

    (a',b',C0,D0)=(-n,-n,2n,2n), n odd.

The second curve's character sum and delta_t-invariance give B0=-2n.
The projective surface character sum then forces

    A0+B0+C0+D0=0  =>  A0=-2n mod8.                    (18)

Consequently beta is still (-2n,-2n,2n,2n), exactly the rational Tate
orbit (5). The first deck constraint merely requires l=2n, equivalently
a+b=-2n; it does not require equal first-curve entries.

The exhaustive program now finds 24 source tensor lines, and projecting
them back by (6) gives exactly all 24 inherited native e-characters, with
no extra or missing line. In particular the six first-curve characters
with a+b=-2n supply the larger first-curve receiver; no elliptic-square
claim is made for that entire receiver. The same Kunneth-degree exclusion
and fixed finite-group continuation prove

    Gamma^* im(e) ⊂ H1(C_s,Q) tensor H1(C_t,Q) tensor M_Q (19)

on the entire smooth base. Sections4–5 apply word for word to (19): the
divisor theorem works on C_s×C_t regardless of its genus or elliptic
decomposition. Thus the full rank24 claim follows without any new Hodge
conjecture premise, period comparison, or injectivity assumption.

The rank-eight projector remains useful: it contains the four known marked
classes and exposes the actual E_s² Prym correspondence for an eventual
explicit divisor/isogeny algorithm. It is not needed for the existential
algebraicity theorem. This strengthening says neither that the pointwise
rational Hodge rank is 24 nor that all 24 flat classes remain Hodge; it says
that whichever rational classes in that sector are (2,2) are algebraic.
There are now seven bounded exact tests. Relative cycle families, explicit
cycle equations, integral comparison and all primitive sectors outside e
remain open.
