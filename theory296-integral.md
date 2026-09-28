# Theory296 — exact Pham calibration and the saturated marked lattice

Advisory mathematical packet for main-agent adjudication. Campaign baseline
`d4e7d57b6`; inherited inputs are the Theory293 actual cycle columns and
Gram matrix, the Theory294 definition of the integral lattice, and the
Theory295 oriented compact periods. `automatic_promotions=0`.

The receiver-local conclusion is

    Lambda = H^4(X0,Z) intersect span_Q(A,B,C,D)
           = Z(8A) + Z(8B) + Z(8C) + Z(8D),
    Gram(8A,8B,8C,8D) = 2048 I4, det(Lambda)=2^44.

Here the Betti classes use the precise Theory293 marking; the branch chosen
for the displayed signed coordinates has a^2=zeta8+zeta8^3. Changing this
square-root sign reverses all four named classes and does not change Lambda.
In particular A,B,C,D are **not** integral, despite their integral mutual
Gram matrix 32 I4. The least positive integral multiple of each is 8.
The exact index over the inherited integral sublattice is

    [Lambda : 1024(ZA+ZB+ZC+ZD)] = 128^4 = 2^28.

This is a lattice/intersection theorem, not an integral algebraic-cycle
generation theorem. It does not assert integral Chow representatives for
8A,...,8D, effectivity, equations on curved germs, or an integral degree-64
correspondence. Its authority is a receiver-local proof with explicitly
source-scoped integral topology and cycle-class conventions, supported by
exact finite arithmetic; it is not Lean verification.

## 1. The explicit compact cycle is an integral module generator

Use the Theory295 affine chart x5=1 and x2=eta*y2, eta=exp(pi*i/8),
with other affine coordinates unchanged. Thus Q=sum_(j=0)^4 yj^8=1.
Let Delta be its positive real simplex, oriented by dy0...dy3, and let
u_j multiply y_j by zeta=zeta8. Its compact integral four-cycle is

    delta = product_(j=0)^4 (1-u_j) Delta.

The source bridge missing in Theory295 is now explicit. In
[Degtyarev–Shimada, arXiv:1405.4683v2, section2, pp.5–6,
Theorem2.1](https://arxiv.org/pdf/1405.4683v2), the affine equation is
sum z_i^8=-1; their simplex D is eta times the positive simplex, and
their sphere is S=product_(i=1)^5(1-gamma_i^-1)D. Their declared
orientation has the four negative coordinate tangent vectors positive,
so in dimension four it agrees with ours. Their theorem identifies S
as a generator over the integral coordinate-norm quotient.

The actual complex isomorphism R:y -> eta*y commutes with every deck
action and preserves the chosen real simplex orientation. Therefore

    R_*delta = product(1-gamma_i)D
             = (-1)^5 product(gamma_i) S = -U*S.          (1)

The multiplier -U is an integral group-ring unit. This is an **exact unit
comparison**, not an inference from full nonzero character support or
from equal rational ranks. Thus the deck translates of delta generate
affine middle homology integrally.

The integral affine-to-projective Gysin sequence identifies their image
with primitive middle homology, not primitive cohomology modulo a duality
convention. The required exact sequence, together with perfect full
intersection pairing, is stated in
[Looijenga, arXiv:1005.1733v1, section2 pp.3–5](https://arxiv.org/pdf/1005.1733v1).
Consequently all u^b delta generate

    L = ker(deg:H4(X0,Z) -> Z), deg(c)=<h^2,c>,

integrally. The 16807 affine basis translates need not be independent in
L; their projective image has rank14707 and a rank2100 radical was removed.
No matrix determinant of 16807 purported projective basis vectors is used.

## 2. Separate the three normalization factors

Write omega_alpha^std=Res(x^(alpha-1)Omega_std/F0^3), with the positive
tube convention integral Res=(1/(2pi*i)) integral tube. All four characters
used here have pole order3. Theory295's radial residue already includes
1/(3-1)!=1/2. The factorial-normalized tensor chart of Theory294 is not
being used in this calculation.

The Theory293 actual algebraic de Rham column is P_J/4 in the inherited
Omega_inh=-Omega_std convention. The **topological Betti** Poincare dual
is that algebraic de Rham cycle class divided by (2pi*i)^2. This factor
is not optional: the mirrored Villaflor source `s1.tex`, the coboundary
period proposition, gives one factor2pi*i per codimension; `s4.tex`,
proof of the intersection corollary, explicitly divides a wedge integral
by (2pi*i)^n. Thus for any compact oriented four-cycle c,

    <J,c> = -(1/(4*(2pi*i)^2)) integral_c
                                      Res(P_J Omega_std/F0^3).       (2)

The divisor/pole factorial, the inherited-volume sign, and the Tate
normalization are three different operations. Earlier unqualified
phrases identifying P/4 with a rational Betti column must be read through
this comparison when actual numerical integral periods are requested.
The connection and rational spans are unchanged by the common Tate factor.

## 3. Gamma cancellation gives exact absolute intersections

Let omega=zeta+zeta^3, so omega^2=-2, and choose a^2=omega. In the ordered
four-character list

    alpha6 =(1,1,6,5,5,6), alpha9 =(3,3,2,7,7,2),
    alpha14=(5,5,6,1,1,6), alpha17=(7,7,2,3,3,2),

the six-factor Gamma products are respectively

    product Gamma(alpha_j/8)
      = pi^3 sqrt(2) * (4,2,4,2).                       (3)

For example, duplication gives
Gamma(1/8)Gamma(5/8)=2^(3/4)sqrt(pi)Gamma(1/4), and
reflection gives Gamma(1/4)Gamma(3/4)=pi sqrt(2).
Their squared product proves the first and third cases; duplication
at3/8 has power2^(1/4) and proves the other two. This is an analytic
identity, not recognition of approximate Gamma constants.

In Theory295 formula(1), replace the denominator Gamma(1-alpha5/8)
by Gamma(alpha5/8)sin(pi*alpha5/8)/pi. Here sin is sqrt(2)/2 in all
four cases, eta^alpha2=zeta^(alpha2/2), and Gamma(3)=2. Division by
(2pi*i)^2 then gives, exactly in Q(zeta),

    integral_delta omega_alpha^std / (2pi*i)^2
          = (omega/32768,omega/65536,omega/32768,omega/65536).       (4)

Multiplying (4) by the actual Theory293 columns P_J/4 and the minus sign
in (2) produces the following complete compact-translation intersection
matrix. Rows are c_r=u0^r delta; columns are A,B,C,D:

    8 * (<J,c_r>)_(0<=r<8,J=A..D) =
        [[ 0, 1, 0, 0],
         [ 0, 0,-1, 0],
         [-1, 0, 0, 0],
         [ 0, 0, 0,-1],
         [ 0,-1, 0, 0],
         [ 0, 0, 1, 0],
         [ 1, 0, 0, 0],
         [ 0, 0, 0, 1]].                              (5)

Every five-coordinate deck translate has one of these eight rows. Indeed
the four alpha are the unit multiples1,3,5,7 of alpha6 modulo8. For
b in(Z/8)^5 put r=alpha6_firstfive dot b mod8. Then the phase for the
unit-multiple character is zeta^(unit*r), exactly as for u0^r.
The companion checks this for all32768 deck exponents, not just a chosen
handful. Since all other residue-character components of J are zero,
there are no omitted period conditions.

## 4. Why these integer pairing conditions are sufficient

Testing integral pairings only against L would ordinarily identify its
dual L^*, not L. We do **not** treat the primitive lattice as unimodular:
it has discriminant8. The following actual plane removes that ambiguity.

Inside the signed Fermat X0 take

    Pi = {x2=x0, x5=x1, x4=eta*x3}.

It is a literal linear P2 contained in X0 and has degree1. The inherited
e projector kills its class. A direct character check is enough: the
pairing(0,2),(1,5),(3,4) could support an e-character only if the equal
odd entries alpha3,alpha4 summed to0 modulo8, which never happens.
The ambient class is also killed by e. Since e is self-adjoint and fixes
A,B,C,D, we get <v,Pi>=0 for every v in their rational span V.

For any h in H=H4(X0,Z), the element h-deg(h)Pi belongs to L. Hence

    H = L + Z Pi                                                 (6)

as abelian groups (not as orthogonal lattices). Full H is torsion-free
and has perfect integral intersection pairing by integral Lefschetz and
Poincare duality. Equivalently, torsion-free follows from H3=H5=0 and
the universal-coefficient theorem. If v in V has integral pairings with
all translates in(5), source-backed integral generation gives integral
pairings with L; its pairing with Pi is zero; (6) gives integral pairings
with every h in H. Full unimodularity then forces v in H. This proves
sufficiency without any uncomputed primitive gluing assumption.

For v=aA+bB+cC+dD, (5) says exactly a/8,b/8,c/8,d/8 are integers.
This proves the announced saturated lattice. All four basis vectors are
primitive **within V intersect H**; no claim about primitive classes in
the full ambient lattice is needed to obtain the exact basis.

The integral-coordinate algorithm on the supplied marked rational
four-space is therefore `(a,b,c,d) -> (a/8,b/8,c/8,d/8)`, with membership
if and only if these four outputs are integers. It does not infer that
an arbitrary unmarked de Rham column lies in this Betti four-space.

## 5. A reduced Pham presentation and hostile cross-checks

Let q_H be the rational character-orbit projector onto V in homology,
using **pushforward** deck characters; its group-ring formula is

    q_H=(1/8^5) sum_(b in (Z/8)^5)
                       [sum_(u in{1,3,5,7}) zeta^(-u*alpha6 dot b)] u^b.

Equation(5) and Gram32I give genuine projected Pham coordinates

    q_H delta=B/256, q_H u0 delta=-C/256,
    q_H u0^2 delta=-A/256, q_H u0^3 delta=-D/256.          (7)

Thus q_H L=(1/256)L0, whereas L intersect V=8L0. Projection and
intersection are emphatically different integral lattices. Their index
is 2048^4=2^44. Formula(7) equivalently writes the saturated basis as
2048 times the four projected Pham generators with the displayed signs.
Those rational group-ring expressions represent integral homology classes
by section4; we have not printed a 14707-coordinate integral lift or a
global Smith form. Neither is needed for the reduced exact saturation.

As an independent normalization check, the n=4 Pham intersection
polynomial has Fourier value

    Q(alpha)=(1-zeta^(sumfive alpha_j))
                         product_(j<5)(1-zeta^(-alpha_j))=4

on each of the four characters. Coefficient extraction yields
(q_H delta)^2=4*4/8^5=1/2048. This agrees with (B/256)^2 from the
inherited Gram matrix. Omitting the pole3 factorial would multiply the
period-derived norm by4 and fail this check; an overall orientation
reversal changes all signed columns but not their norms or saturation.

Tests reject float/irrational coordinate inputs, nonintegral
individual A despite A^2=32, half-basis combinations such as
4(A+B+C+D), and all multipliers1..7 of each named class. They separately
check the complete deck-phase reduction, exact Gamma-derived period
coefficients and the independent Pham norm. No character-support argument
alone is used to decide integrality.

The supplied four-tuple's status as actual marked Betti coordinates is an
independent input premise, not something this arithmetic checker can
authenticate. Arbitrary de Rham columns without their comparison map are
outside its receiver contract.

## 6. Denominators that this result does not erase

The degree64 rational domination in Theory295 and the signed divisors
D_j=(1/32)sum cos(...)[L_ab] remain rational constructions. Their
denominators do not compute the new Betti lattice and are not canceled
by it. Conversely the fact8A is integral does not prove that the inherited
signed rational Chow expression for8A has an integral representative:
the operator1024e is integral on cycles, whereas integral cohomology can
have smaller denominators than that explicit representative.

There is also a separate **literal scheme-orbit improvement** of the Chow
denominator. For g=(B,D,Q,H) in G put r=B-2Q mod8. The group condition
gives D-2H=-r, and B,D,r have the same parity. Pullback of the actual
Theory293 ideal therefore gives just the eight schemes

    Z_r: (x2^2-a*zeta^r*x0*x3,
          x5^2-a*zeta^(-r)*x1*x4,
          x0^4+(-1)^r*x3^4+i*((-1)^r*x4^4+x1^4)), r=0,...,7.

Each occurs64 times in the512-element group average. Put tildeZ_r=tau^*Z_r;
its first quadratic parameter changes sign and the second does not.
Consequently, in the rational Chow group and hence on actual Betti classes,

    16A = sum_(r=0)^7 ([Z_r]-[tildeZ_r]).                (8)

Every term is an actual integral degree16 surface, since it is an
automorphic image of Z_A. The same formula transported by rho_q,rho_0
gives integral signed-cycle representatives for16B,16C,16D. The companion
checks all512 group elements and the two distinct eight-scheme orbits.
This is not inferred from the newly integral cohomology basis.

Thus the quotient of Lambda by its integral algebraic-cycle classes is
killed by2: it is a quotient of Lambda/(16L0)=(Z/2)^4. We do not claim
it has a nonzero element or exact exponent2. In particular the stronger
statement that every8A,...,8D has an integral Chow representative remains
open here. The G-average has two nonzero even-n primitive character
components, so one cannot silently halve(8) by discarding them. The
historical index Lambda/(1024L0)=(Z/128)^4 remains correct but is no longer
the best integral-Chow bound. Minimal Chow denominators and relative
curved-germ cycle equations remain open.

## 7. Provenance and validation

Source intake occurred only after the root's frozen blind packet release.
The Gamma cancellation, intersection matrix, degree-one-plane complement,
and proposed8-span were discovered before this intake. The new source
removed the named exact-generator guard, rather than supplying a guessed
receiver conclusion.

- Degtyarev–Shimada PDF v2 SHA256:
  `84af32303dac2fbeb60869f13b3ff629afe0dde77e1facd1d650fb33fa720f99`.
  Read anchors: section2 pp.5–6, Theorem2.1, and section4.1 p.11.
- Looijenga v1 source and digest are inherited from Theory293; reread
  section2 pp.3–5 as a necessary input to the new integral proof.
- Read-only mirror `../poly-assist/sources/arxiv/1812.03964v5/source.tar`:
  `intro.tex` SHA256 `0ee429a8e0e35e562b9358bdd6cde953aca73957023396a6401be119f0083d66`;
  `s1.tex` SHA256 `4f0077da10afb35c59a4417df668e4f30c71653771276d23a418eede2b0b8de0`;
  `s4.tex` SHA256 `b12c67b81796fc049cfb43f52a09485a54988b097cc15c11ac6355022425f856`.
  Imported normalization anchors: the coboundary-period proposition and
  the proof of the intersection corollary. No mirror file was changed.

The exact companion is `apoly/theory296_integral.py`; its bounded suite is
`tests/test_theory296_integral.py`. Execution uses the audited
`/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -B` through
`/home/ogi-agent/.local/bin/glibc-local-run`, absolute repository paths,
and no bytecode generation. An initial module-style unittest invocation
failed because the chroot did not supply the repository on sys.path;
the explicit-path discovery recipe repaired only the harness. Mathematical
tests passed after that repair. Main-agent integration owns any atlas,
coordinate-registry, benchmark, or roadmap promotion and all commits.
