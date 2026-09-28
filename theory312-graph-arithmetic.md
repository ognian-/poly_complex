# Theory312 — actual varying graphs, dual arithmetic and native survival

Advisory mathematical lane; main-agent receiver-local adjudication is required.
Baseline `a8e34abb06b52b73d01df9eea2d00b88af38cc32` (closed Theory311).
The companion JSON pins the inherited map/resolution arguments and the exact
Theory311 atlas/grammar manifests. No atlas or grammar is changed here.
`automatic_promotions=0`.

## Outcome and exact scope

The two actual degree16 varying elliptic channels on each native octic curve
give an explicit graph construction on the diagonal `t=s`, and a literal
degree-two isogeny gives a second construction on the anti-diagonal `t=-s`.
Both channels are retained under the native deck action. Exactly **16 surface
characters** survive the graph-times-divisor construction. Their rational
receiver has rank64; its rational Hodge dimension is16 on the non-CM isogeny
locus and32 on the CM isogeny locus, and0 when the two elliptic curves are not
isogenous. All these classes lie in the already accepted Tate-surface
rank6300 receiver. The uniform10635/4072 accounting is unchanged.

The advance is explicit arithmetic, not a newly counted all-fibre summand:
literal maps, signed mixed graph divisors, exact intersection and cup-dual
formulas, a principal rational-equivalence witness, exact native pairings,
and a bounded obstruction to using this mechanism in the non-Tate4072.

Work is over C with Q cycle coefficients. The base is
`(s^2-4)(t^2-4)!=0`. Root choices and labelled isogenies live on named finite
étale covers; no individual labelled-cycle descent is asserted. No integral
generation, effectiveness, full curve decomposition, all-period inversion,
general Hodge theorem, or priority claim is made. The companion checks are
exact computational receipts; they are not a formal proof of the geometry.

## 1. Actual Work2 arithmetic on a product of elliptic curves

Fix pointed elliptic curves E,F and an actual nonzero group isogeny
`phi:E->F` of degree n. Put

    V={O_E} x F, H=E x {O_F},
    D_phi=Gamma_phi-H-nV, N_phi=D_phi/n.                       (1)

The graph is a smooth elliptic curve, with trivial normal bundle in the
abelian surface, hence square0. Alternatively it is a fibre of the smooth
map `(P,Q)->Q-phi(P)`, so its square0 follows from disjoint fibres. The exact
intersections are

    V^2=H^2=Gamma_phi^2=0, V.H=1,
    Gamma_phi.V=1, Gamma_phi.H=n,
    D_phi.V=D_phi.H=0, D_phi^2=-2n.                         (2)

The multiplicities in `Gamma_phi.H=n` count the actual scheme-theoretic
kernel; characteristic zero makes this reduced, but transverse intersection
or reducedness is not silently required to define the intersection number.
For another actual isogeny psi of degree m,

    Gamma_phi.Gamma_psi=deg(phi-psi),
    D_phi.D_psi=deg(phi-psi)-n-m,                            (3)

where `deg(0)=0` also covers the self-pairing. These equations do not turn
three arbitrary integers into existence of a pair of isogenies.

Thus in the ordered basis `(V,H,D_phi)` the Gram matrix and cup-dual basis are

    [[0,1,0],[1,0,0],[0,0,-2n]],
    (H,V,-D_phi/(2n)).                                      (4)

For degree-normalized mixed divisors,

    N_phi^2=-2/n,
    N_phi.N_psi=(deg(phi-psi)-n-m)/(nm),
    dual(N_phi)=-D_phi/2.                                   (5)

For `[m],[r]` on one elliptic curve, (3) becomes `-2mr`; it is not
`-2m^2r^2`. Graph degree, graph mixed class, and normalized inverse
correspondence are different quantities.

### Actual cup tensor and its sign

Choose symplectic rational bases `(e_s,f_s)`, `(e_t,f_t)`, normalized by
`integral e_s wedge f_s=integral e_t wedge f_t=1`. Write

    phi^*e_t=a e_s+b f_s, phi^*f_t=c e_s+d f_s;
    det [[a,c],[b,d]]=n.

Pairing the graph with decomposable tests gives, exactly,

    [D_phi]=c e_s tensor e_t-a e_s tensor f_t
              +d f_s tensor e_t-b f_s tensor f_t.           (6)

Indeed `integral_Gamma u_s wedge v_t=integral_E u_s wedge phi^*v_t`.
For two mixed tensors the product has the Koszul sign

    (u tensor v).(u' tensor v')
       =-(integral_E u wedge u')*(integral_F v wedge v').    (7)

Equations (6),(7) give square `-2(ad-bc)=-2n` independently of the geometric
intersection proof. For the diagonal the mixed class is
`-e tensor f+f tensor e`, not the sign-reversed tensor.

### A literal principal rational-equivalence witness

Use smooth Weierstrass models with origins at infinity and their actual
x-coordinate functions. Let `K=ker(phi)`, and define on E x F

    R_phi(P,Q)=(x_F(Q)-x_F(phi(P)))
                  * product_{R in K, R!=O_E}(x_E(P)-x_E(R)). (8)

Every factor has an actual divisor. First,

    div(x_F(Q)-x_F(phi(P)))
       =Gamma_phi+Gamma_{-phi}-2H-2 sum_{R in K}({R}xF).

Second, `div(x_E-x_E(R))=[R]+[-R]-2[O_E]`, including a double zero for
nonzero two-torsion. Since K is inversion-stable,

    div product_{R in K,R!=O}(x_E-x_E(R))
       =2(sum_{R in K}[R]-n[O_E]).

Consequently the actual equality of principal divisors is

    div(R_phi)=Gamma_phi+Gamma_{-phi}-2H-2nV
              =D_phi+D_{-phi}.                              (9)

This proves rational equivalence, not just equality of Betti classes.
For the diagonal, the empty product is1 and the witness is simply
`x(Q)-x(P)`. Pullback and exterior product transport (9) as a Chow relation
where used below. It does not prove Chow faithfulness for arbitrary cycles.

On the pi1-sandwiched elliptic correspondence block, transpose graph is the
polarization adjoint and
`D_phi^t o D_phi=n*pi1_E`, `D_phi o D_phi^t=n*pi1_F`.
In cohomology this is ordinary pullback/trace; in rational divisor
correspondences it follows from the pointed-curve Jacobian correspondence
already pinned in Theory311. The inverse on this block is `D_phi^t/n`.
This is not a claim that an unsandwiched graph divided by n is inverse in
every Chow degree.

## 2. The native maps, orthogonal channels and ramification

Retain the actual quotient from Theory311:

    C_s: x^8+y^8+s*x^4*y^4=z^8,
    h_s:C_s->H_s, v=z^2/(xy), W=x^4/y^4-y^4/x^4,
    H_s: W^2=v^8-2s*v^4+s^2-4.                              (10)

This is the degree8 quotient by
`g:(x,y,z)->(zeta8*x,zeta8^-1*y,z)`. The eight points `z=0` have
stabilizer of order2, generated by g^4; no other nontrivial stabilizers occur.
Thus its ramification divisor has degree8, in agreement with
`2g(C_s)-2=40=8*(2g(H_s)-2)+8`.

Choose `c^4=s^2-4`, and put

    q_+=v+c/v, q_-=i*(v-c/v), Z=W/v^2,
    E_s^c: Z^2=q^4-4c*q^2+2c^2-2s,
    J_s^c: Y^2=X(X^2+8cX+8(c^2+s)).                          (11)

The same target quartic receives both maps. The literal birational adapter is

    X=2(Z+q^2)-4c, Y=2qX;
    q=Y/(2X), Z=(X+4c)/2-q^2.                               (12)

Smooth compactification extends it to an isomorphism. Compose to obtain
`f_+,f_-:C_s->J_s^c`, each of degree16.

The involution

    tau:(v,W)->(c/v,c^2 W/v^4)

fixes the q_+ map and induces `(q,Z)->(-q,Z)` on the q_- target. The latter
acts as -1 on H1. Hence the two H1 images are orthogonal for the polarization.
Pullback/trace gives the exact full matrix

    f_i,* f_j^* = 16 delta_ij id on H1(J_s^c).               (13)

Each quotient `H_s->E_s^c` has four ramification points: for q_+ they lie
over `v^2=c`, and for q_- over `v^2=-c`. These have two W values each,
because `s!=+-2` and `c!=0`. Thus ramification degree is4. Composition gives
`deg R(f_i)=8+8*4=40`. These maps are finite and ramified, not étale.

The native deck `delta:z->zeta8*z` takes `(v,W)` to `(iv,W)` and satisfies

    (q_+,Z) o delta=(q_-,-Z),
    (q_-,Z) o delta=(-q_+,-Z).

On H1 the two target transformations act respectively by -1 and +1.
In the ordered multiplicity basis `(f_+^*,f_-^*)`, therefore,

    M_delta=[[0,1],[-1,0]], M_delta^2=-I.                    (14)

The second target transformation may include translation with the chosen
quartic origin; only its stated H1 action is used. In particular no false
pointed group-map equality is deduced from its differential. The rational
rank4 varying receiver is `V_s=H1(J_s^c) tensor Q^2`. Neither one-channel
image is deck stable. Each basis vector projects nontrivially onto both
eigenlines of eigenvalue `i` and `-i`, with

    P_i=(I-iM_delta)/2, P_{-i}=(I+iM_delta)/2.                (15)

For either sign and either channel, dual pairing of its projected images is
half of the channel pairing: `16/2=8` times the J pairing. This factor8,
not16, is essential in the native arithmetic below.

## 3. Diagonal and literal degree-two anti-diagonal graph producers

On `t=s,c_t=c_s`, take the identity `J_s^c->J_t^c`, degree1.
There is also a uniform literal isogeny on the anti-diagonal; no modular
polynomial or equality-of-j argument is needed. Write `B=8(c^2+s)` and set

    xi=X+8c+B/X, eta=Y*(1-B/X^2).

Substitution in the source cubic gives

    eta^2=xi*(xi^2-16c*xi+32(c^2-s)).

Choose one square root `sqrt(-2)` and define

    psi_s:J_s^c -> J_{-s}^c,
    (X_t,Y_t)=(-xi/2, eta/(2*sqrt(-2))).                     (16)

The displayed target is exactly the target cubic in (11) at parameter -s
with the same c. The map extends across its poles, fixes the origin, and
has degree2 with kernel `{O,(0,0)}`: the equation for X at a generic xi is
quadratic, and the Y equation then determines Y. Both curves are smooth,
so this nonconstant pointed morphism is an actual elliptic isogeny.
It is unramified, as follows either from the nonzero differential below
or Riemann--Hurwitz.

    psi_s^*(dX_t/Y_t)=-sqrt(-2)*dX/Y,
    psi_{-s} psi_s=[-2], dual(psi_s)=-psi_{-s}.              (17)

The composition follows because pointed elliptic homomorphisms are
determined by their differentials over C. Independently, the companion
symbolic checker compares both composed rational coordinates with the
negative tangent-duplication formula and gets exact zero remainders modulo
the source cubic. Thus the two-isogeny normalization is not inferred merely
from a numerical degree.

The root change `c->ic` on the same parameter is covered too. The literal
scaling

    J_{-s}^c -> J_s^{ic}, (X,Y)->(iX, i^(3/2)Y)             (18)

is an isomorphism after the indicated finite root choice. Composing (16)
with (18) gives the degree2 branch-transition isogeny. In normalized
`u=s/c^2` coordinates it is the expected `u->-u` isogeny. The signs of the
square roots change a labelled map by an actual elliptic automorphism;
they do not create an additional parameter locus.

For a general isogeny locus the same construction works once an actual
isogeny is supplied. A j coincidence alone is not accepted by the executable
recipe. The recipe currently supports the identity and (16), with exact
degrees1 and2; it does not pretend to synthesize arbitrary isogenies.

## 4. Exact surface support, with actual line divisors

On the signed surface `T:A^8+B^8-C^8-D^8=0`, a primitive character is
`beta=(a,b,c,d)`, entries1 through7 with sum0 modulo8. K is generated by
the simultaneous native-curve and A or B scaling from Theory297. By
(14),(15), native invariance requires `a,b in {2,6}`. There are26 such
primitive surface characters.

The graph mixed divisor has Hodge type(1,1), so a graph-times-surface-divisor
cycle has no component outside the rational Tate part of H2(T). Among
these26 characters the exact surviving set is

    S={(2,6,c,8-c),(6,2,c,8-c): 1<=c<=7}
          union {(2,2,6,6),(6,6,2,2)}.                      (19)

There are16 characters, forming two Galois orbits of size4 and four of
size2. This is not promoted from a Tate test: every character in (19) has
a literal line producer. Choose `lambda^8=-1`, `zeta=zeta8`.

For the first14, use the64 lines

    L_rs: A=lambda*zeta^r*B, C=lambda*zeta^s*D.              (20)

They carry precisely primitive characters with `a+b=c+d=0`. For the last
two, use

    L'_rs: A=zeta^r*C, B=zeta^s*D,                           (21)

which carry `a+c=b+d=0`. These are lines on the actual signed surface.
Within either family, one line has self-intersection `2-8=-6`; two distinct
lines intersect with multiplicity1 exactly when their first or their second
index agrees, and otherwise are disjoint. Their tangent directions in the
smooth surface at a common coordinate point are distinct, so the stated
intersection multiplicity is1.

For (20), define over Q(zeta)

    D_beta=(1/64) sum_{r,s} zeta^(ar+cs) [L_rs].             (22)

It is exactly the beta-character projector applied to `[L_00]`; for (21)
use exponents a,b instead. The intersection calculation gives

    D_beta.D_{-beta}=(-6-1-1)/64=-1/8.                     (23)

Thus every intended coefficient is nonzero. For a complete Galois orbit O,
`D_O=sum_{beta in O}D_beta=p_O[L_00]` is a rational signed algebraic divisor
with square `-|O|/8`. Its rationality means rational coefficients on complex
subvarieties, not that each line is individually defined over Q. The complete
orbit projector is the actual finite-group graph average of denominator512.

All ten rejected characters in the26-character deck-compatible slice belong
to non-Tate rational orbits. Some individual complex components have type
(1,1), but the entire rational orbit does not. No rational divisor has a
component there: the cycle class is rational and of type(1,1), while a
non-Tate orbit has a Galois conjugate of type(2,0) or(0,2). This explains
both the exact support and the scope of the negative result.

## 5. Actual K survival, degree64 transport and native cup duals

Fix any actual phi in Section3 or otherwise supplied, degree n, and one
orbit O of (19). On `Y=C_s x C_t x T`, form the signed rational cycle

    Z_phi,O = K_average((f_+ x f_+)^*D_phi x D_O).           (24)

This is a product and finite average of actual algebraic cycles. One can
equally use any of the four ordered plus/minus channel pairs. Projecting
onto beta selects deck eigenvalues `zeta^-a,zeta^-b` on the two curves.
Each of these projections is nonzero by (15), and the graph mixed tensor
is nonzero by (2). The two multiplicity projections are one-dimensional;
they cannot cancel that nonzero tensor. The selected surface line is
nonzero by (23). Therefore the beta component of (24) is nonzero for every
beta in O. The mixed divisor has no H0/H2 curve component in cohomology;
K would kill those components as well because a,b are nonzero.

Let Gamma_Psi be the inherited resolved native graph of degree64. Both
first surface entries are nonzero, so Theory297's exceptional exclusion
and Theory298's equal-rank source/target identification apply. Define

    C_phi,O=(1/64) Gamma_Psi,* Z_phi,O.                     (25)

This is an actual native rational codimension-two cycle and
`Gamma_Psi^*[C_phi,O]=[Z_phi,O]`; it is nonzero. The denominator64 is the
native map degree, not the curve-product degree256.

For two isogenies phi,psi between the same E,F, use the same channel and
same surface line seed, and put `B(phi,psi)=D_phi.D_psi`. In each beta/-beta
pair the two projected channel pairings contribute `8*8=64` by (13),(15),
and the surface contributes `-1/8`. Summing the orbit gives

    Z_phi,O.Z_psi,O=-8*|O|*B(phi,psi),
    C_phi,O.C_psi,O=-(|O|/8)*B(phi,psi).                    (26)

In particular

    Z_phi,O^2=16*n*|O|,
    C_phi,O^2=n*|O|/4.                                     (27)

The factor1/64 in the second line of (26) follows from the degree identity
on the resolved source receiver. Ramification of f_i causes no change:
finite-map pullback/trace uses degree16, not étaleness.

Choose a surface coordinate g whose eigenvalues on O are all distinct:
use C when O has size4 (its exponents are odd), and A for an orbit of size2.
Then

    C_phi,O, g^*C_phi,O, ..., (g^(|O|-1))^*C_phi,O           (28)

are rational native cycles with Gram matrix

    G_ij=(n/4) sum_{beta in O} zeta^(beta_g*(i-j))
         = (n*|O|/4) delta_ij.                             (29)

The exact root traces vanish for all nonzero differences in this range.
Their cup duals inside their span are `4/(n|O|)` times the same cycles.
For N_phi instead of D_phi, the diagonal Gram value is `|O|/(4n)` and
the dual multiplier is `4n/|O|`. Equations (26),(29) also provide cross-Hom
pairings without pretending that an arbitrary Hom basis is orthogonal.
This is an explicit marked basis and cup dual for the present graph span,
not the absolute period calibration of every inherited native coordinate.

## 6. Rank, sharp obstruction and unchanged clients

For the named receiver

    R=K_average(V_s tensor V_t tensor H2(T)_S),

each beta in (19) retains one multiplicity line on each curve and both
elliptic H1 factors, hence dimension4; there are16 such beta. Therefore
`rank R=64`. The multiplicity/surface invariant factor is a rational
rank16 Hodge structure of pure type(1,1). Polarization thus identifies
its rational middle Hodge classes with16 copies of
`Hom(J_s^c,J_t^d) tensor Q`.

For nonisogenous curves this Hom group is0. On an isogeny locus it has
rank1 for non-CM elliptic curves and rank2 for CM elliptic curves. Actual
graphs of a rational Hom basis, combined with (28), span all these
directions: every member of Hom tensor Q is a rational combination of
actual homomorphisms, and a nonzero such homomorphism is an isogeny.
Thus the exact Hodge dimensions for this rank64 receiver are0,16,32.
On the generic diagonal the dimension is16; at CM diagonal points it is32.
The anti-diagonal degree2 graph provides16 explicit independent directions
regardless of whether additional CM endomorphisms are present.

All16 surface characters are Tate. Consequently (25) stays inside the
inherited rank6300 algebraicity receiver. It does not add16 or32 to10635,
nor subtract anything from4072. Indeed **any** cycle built by pulling a
J_s x J_t divisor and multiplying by a T divisor is annihilated by the
non-Tate surface projector, before or after K averaging and native transport.
This is a sharp mechanism-specific obstruction, not absence of other cycles
or rational Hodge classes in the whole4072. A different, non-decomposable
correspondence would be needed to cross that boundary.

The varying j-map is nonconstant, as inherited from Theory311. Thus
non-CM diagonal points are very general, and isogeny with one fixed target
occurs in a countable union of proper algebraic loci on the root cover.
Neither statement is upgraded to a single nonempty Zariski open avoiding
every CM or isogeny point. The explicit anti-diagonal is a parameter locus,
not an all-pairs construction.

## 7. Exact evidence, hostiles and residuals

The Python module checks the literal quartic/cubic maps, both deck channels,
the two-isogeny and its negative-duplication composition, the complete
26-to16 support, Galois orbits, exact elliptic/native Gram matrices and strict
recipe guards. An independently coded Fourier intersection test uses the
64-line intersection pattern and cyclotomic polynomial `z^4+1`, not the
claimed norm as input. The general cup test exhausts625 small integral
matrices and reproduces the determinant sign. Eleven tests pass with:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly
    /home/ogi-agent/.local/bin/glibc-local-run
    /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python
    -m unittest discover -s /home/ogi-agent/github/poly_complex/tests
    -p test_theory312_graph_arithmetic.py -v

The audited runtime needs the absolute discovery path; a first attempt with
relative `tests` was rejected as non-importable by its wrapper. That failed
invocation did not constitute a failed mathematical test.

Hostile controls retain: dropping one deck channel; using the non-Tate
`(2,2,2,2)` or `(2,2,1,3)` as a surface-divisor target; inferring a map from
j equality; confusing16,64,256; forgetting ramification40; reversing the
Koszul/cup-dual sign; treating receiver rank64 as a Hodge dimension; and
counting locus-bound graphs as a uniform rank increment. The executable
recipe rejects unsupported targets, fake equal-j producers, wrong degrees,
Boolean/inexact residues, and coefficient or receiver changes.

No external literature or mirrored corpus was needed in this bounded lane;
the main campaign manages its separate recurrent literature/halo/policy
lanes. No mirror file was accessed. Inherited results were used only where
they are necessary inputs to the new native proof, not replayed wholesale.

Remaining debt: a non-Tate varying-varying producer, full varying curve
decomposition/monodromy, integral images, effective cycles, arbitrary native
period inversion, and the optional literal adapter to the boundary Prym
j2048 curve. This lane has not supplied that Prym adapter, and no equality
of j-invariants is presented as its substitute.
