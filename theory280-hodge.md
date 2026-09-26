# Theory280 — full boundary normalization and the actual product-open trace

ADVISORY mathematical argument for independent reconstruction and main
admission. Baseline `e46e760af8b05f00c936f682456d6a20d09f3776`;
`automatic_promotions=0`. The blind four-client packet was frozen first.
Coefficients are Q; complex characters diagonalize finite rational actions.
The actual X, K_+, N_+, nu_+, degree-four product map and rational projector
of Theories277–279 are retained. No trace value or Chow decision is asserted.

The advance is an actual localization sequence and trace factorization,
not another dimension comparison between abstract source varieties:

    0 -> B -> e H_c^4(U) -> A_c -> 0,
    dim B=2, weight(B)=3; dim A_c=2, weight(A_c)=4;
    t_K(eta) = (1/4) Tr_P(p_+^* eta_tilde).                 (1)

Here eta_tilde is ANY lift of eta in the displayed sequence. Its entire
ambiguity B is killed by the proper product pullback. Thus the literal
open product map can now compute the full affine trace without an arbitrary
extension across the removed divisors. The pullback itself remains unknown.
Separately, blowing up the full image curve T realizes the normalization
and includes both previously omitted q=0 points.

## 1. One projector on every stable stratum

Retain k^4=-4, zeta=exp(2*pi*i/8), and

    X: a^2+(b^4-d^4)^2-q^8-h^8+1=0,
    N_s: q^2=s*k*u*v, h^8=1+(u^4+v^4)^2,
    nu_s(u,v,q,h)=(i(v^8-u^8),h*u,h*v,q,h).

The order-512 group G consists of diagonal maps with a fixed and phases
(B,D,Q,H) satisfying 2(Q+H)-B-D=0 mod8. Put tau:q->i*q and

    e=((1-tau^*)/2)(1/512) sum_(g in G) g^*.                (2)

This group-algebra operator is a rational idempotent on ordinary OR
compactly supported cohomology of any G- and tau-stable subvariety:
tau commutes with G and tau^2 belongs to G. Under duality its adjoint
replaces each element by its inverse. The average is unchanged and
tau^-1=tau on G-invariants. Thus (2) on H_c^4(X) is exactly the adjoint
E_A^c of Theory279, not a new receiver. Set A_c=e H_c^4(X). The inherited
argument gives dim_Q A_c=2 and pure type(2,2), weight4; e H_c^3(X)=0
since H^5(X)=0 and X is a smooth fourfold.

The three cuts h=0, d=0, and C:=b^4+d^4=0 are stable under these maps.
For C this uses B,D of the same parity, so both fourth powers acquire
the same scalar. Every localization map below therefore commutes with e.

## 2. The h and d cuts are acyclic in this projector

The divisor X_h={h=0} is the smooth affine threefold

    a^2+(b^4-d^4)^2-q^8+1=0.

The inherited weighted global/local argument and shifted TS apply with
the unused h variable omitted. Its reduced cohomology is in degrees2,3,
of ranks7,126; every summand has q->zeta*q character j=1,...,7.
The element (B,D,Q,H)=(0,0,1,-1) is in G and restricts to exactly this
q rotation on X_h. Hence G kills its reduced cohomology. H^0 is killed
by (1-tau)/2. Smooth duality, including its Tate twist, implies

    e H_c^m(X_h)=0 for every m.                            (3)

Similarly X_d={d=0} is the smooth diagonal fibre
a^2+b^8-q^8-h^8+1=0. Its reduced cohomology is H^3, with all q
characters1,...,7; (0,2,1,0) in G acts there only by q rotation.
The intersection X_d intersect X_h is the analogous smooth diagonal
surface and has the same nontrivial-q control. Thus the compact-support
localization sequence, first on X and then on X_d, proves that extension
by zero gives an MHS isomorphism

    e H_c^m(X') -> e H_c^m(X),    X'=X|_(h*d!=0), all m.   (4)

This is not pullback of compact supports by an open embedding: the map
in (4) is extension by zero. No compact support is silently restricted
to a nonproper open subvariety. For the diagonal fibres used here the
radial exhaustion has only the critical level |c|: in the positive
weighted norm every active diagonal variable forces the same Lagrange
magnitude. The algebraic contraction/nearby-cycle map of Theory278
therefore supplies the MHS bridge as well, with these finite actions.

## 3. The C cut has a nonzero, exactly identified boundary channel

Let D'=X' intersect {C=0}. Since d!=0, it is the DISJOINT union of four
components b=lambda*d, lambda^4=-1. Each is the open d*h!=0 in

    Y: a^2+4*d^8-q^8-h^8+1=0.                            (5)

G acts transitively on the four components. The stabilizer G_0 of one is

    B=D,       Q+H-B=0 mod4,

of order128. Invariants of the induced four-component cohomology are
the G_0 invariants on (5); tau preserves each component and commutes
with this identification. Denote its analogous idempotent by e_0.

Deleting d=0 or h=0 from Y changes no e_0 compact cohomology. On d=0,
(B,D,Q,H)=(1,1,1,0) acts just by q rotation; on h=0 use (0,0,1,-1).
The intersection is treated by either witness. These are elements of
G_0. Each smooth diagonal stratum has reduced q characters1,...,7,
and its H^0 is tau-even. Localization proves the claim, not a guess
from the dimension of an open variety.

The smooth affine threefold Y has reduced cohomology only in degree3,
with 343 one-dimensional characters over C. Label them (n,j,k), where
n is the d exponent and j,k are the q,h exponents, each from1,...,7;
a->-a has its usual sign. Invariance under G_0 is equivalent to

    j=k,       j even,       n=-j mod8.

Necessity follows from Q+1,H-1; Q+4; and B+1,Q+1. Conversely the
character exponent is j(Q+H-B), divisible by8 for these modes. Thus
the three G_0-invariant lines are

| n,j,k | tau | Hodge type of H^3(Y) | weight |
|---|---|---|---|
| 6,2,2 | -1 | (2,1) | 3 |
| 4,4,4 | +1 | (2,2) | 4 |
| 2,6,6 | -1 | (1,2) | 3 |

For an independent spectral check their weighted sums are respectively
1/2+(n+j+k)/8 = 7/4,2,9/4. Repeated twisted TS gives exactly the table;
the integer middle row has weight4 and is removed by (1-tau)/2. An
ordinary tensor of the four reduced H^0 fibres would give wrong weights.

Poincare duality on Y sends H^3(Y) to H_c^3(Y)=H^3(Y)^*(-3).
It exchanges the two selected Hodge types and keeps weight3. Its other
compact cohomology is H_c^6, which is tau-even and killed. The deleted
strata and induced representation argument therefore prove

    B:=e H_c^3(D') has rank2, pure weight3,
    B_C has types (2,1) and (1,2),
    e H_c^m(D')=0 for m!=3.                              (6)

In particular this boundary is NOT acyclic in e. Deleting C=0 as though
it behaved like h=0 or d=0 loses a genuine non-Tate boundary object.
This is a concrete hostile control for any proposed product-open adapter.

## 4. The actual localization sequence, with its variance

Put U=X|_(h*d*C!=0), with open inclusion j:U->X'. For its closed
complement i:D'->X', use the distinguished triangle

    j_! Q_U -> Q_X' -> i_* Q_D' -> j_! Q_U[1].

Compact global sections and the exact rational idempotent e give the
long exact sequence in mixed Hodge structures. Equations(4),(6) and
e H_c^3(X')=0 extract the actual short exact sequence

    0 -> B --partial--> e H_c^4(U)
      --j_!--> A_c -> 0.                                (7)

Thus the middle space has rank4, with W_3 exactly B and weight4 quotient
A_c. It is not identified with a direct sum and no rational or MHS
splitting is claimed. The map to A_c is extension by zero through
U->X'->X. Every eta in the full affine adjoint receiver has a lift, and
two lifts differ exactly by the specified rank-two B, not by an
unspecified collection of infinity or deleted-boundary terms.

## 5. Proper pullback kills precisely the known ambiguity, not the trace

Let N=N_+, nu=nu_+, and N_U=nu^-1(U). The complement N\N_U is an
algebraic subset of complex dimension at most1. Therefore its H_c^3
and H_c^4 vanish, and compact localization gives an isomorphism

    j_N!:H_c^4(N_U)->H_c^4(N).                           (8)

The finite map nu is proper, and nu_U:N_U->U is its proper base change.
The square of these maps and open inclusions is Cartesian. Base change
for extension by zero gives the commutative square

    H_c^4(U)       --j_!--> H_c^4(X)
       | nu_U^*                 | nu^*
       v                        v
    H_c^4(N_U)     --j_N!--> H_c^4(N).                   (9)

Both vertical arrows genuinely preserve compact support because both
maps are proper. Since (8) is an isomorphism, (9) already proves
nu_U^*(partial B)=0. No arbitrary compactification is needed for this.

Now retain the literal Theory277 product

    F°={H0^8-W^8=1, H0*W!=0},
    C°={Y^4=1+R^8, Y!=0},       P=F° x C°,

and choose c_+^2=k. Its map r:P->N_U is

    h=H0, v=W/Y, u=R^2 W/Y, q=c_+ R W/Y,

with p_+=nu_U r: P->U. The inverse adjoining description is
R=q/(c_+v), Y^4=(u^4+v^4)/v^4, W=vY. Its right side is a unit on
N_U, hence r is the actual finite etale degree-four mu4 torsor.
The image K_+ intersect U is closed in U and nu_U is finite. Thus
p_+ is proper into U. It is NOT asserted proper into X.

P is a connected smooth product of two nonempty open curves. Ordinary
compact-support Kunneth, not twisted TS, gives

    H_c^4(P)=H_c^2(F°) tensor H_c^2(C°)=Q(-2),
    Tr_P=Tr_F° tensor Tr_C°,
    Tr_P r^*=4 Tr_N_U.                                  (10)

Complex orientations fix the positive degree4. Combining(8)–(10), for
any lift eta_tilde in (7), proves the full-affine identity

    t_K(eta)=Tr_N nu^*eta
            =(1/4)Tr_P p_+^*eta_tilde,
    <cl(j_support*c),eta>=-(1/4)Tr_P p_+^*eta_tilde.       (11)

The cycle class in the last line is Tate-twisted by(2), so the target
is Q(-2), as clarified in the Theory279 review. The support inclusion
is written j_support to distinguish it from the present open j.
The minus sign is inherited from cl(j_support*c)=-cl(K_+).

There are two independent reasons the right side is lift-independent:
the Cartesian proper-pullback square(9), and the fact that algebraic
proper pullback is an MHS morphism from B of weight3 to H_c^4(P) of
pure weight4. Every such morphism is zero by the weight filtration.
The latter is also an explicit guard against a spurious boundary value.

This does NOT show p_+^*=0 on the weight4 quotient. It replaces the
unevaluated two-coordinate normalization trace with the well-defined
map induced by this SAME embedding into U:

    (e H_c^4(U))/B=A_c -> H_c^4(P)=Q(-2).                (12)

Source genera or H_c^4(P)'s one-dimensionality cannot determine(12).
An actual compact-support cocycle lift and its pullback/integral are
still required. The ordinary curve-product Kunneth operation(10) must
not be confused with the twisted Milnor-fibre TS operation in Section3.

## 6. The blowup normalizes K over the entire h=0 image, including q=0

Let T={b=d=h=0}={a^2=q^8-1} in X. It is a smooth connected affine
curve; I_T=(b,d,h) is a regular codimension-three ideal. Its normal
bundle is globally framed by b,d,h, so the exceptional divisor of
Bl_T X is E=T x P^2.

The finite normalization pulls I_T back to (h*u,h*v,h)=(h), an
invertible ideal on the integral N_s. The blowup universal property
therefore gives a lift N_s->Bl_T X. It lies entirely in the h-chart,
whose affine equation after b=h*u,d=h*v is

    a^2+h^8(u^4-v^4)^2-q^8-h^8+1=0.                   (13)

In that chart the lift is the closed immersion defined by
a=i(v^8-u^8), q^2=s*k*u*v, h^8=1+(u^4+v^4)^2.
Direct substitution verifies(13). It is proper over X: a map from an
X-proper scheme to an X-separated scheme is proper, by its closed graph.
Its image is the closure of the h!=0 part of K_s, hence the strict
transform of the SAME reduced K_s. Consequently

    strict_transform_(Bl_T X)(K_s) is isomorphic to N_s. (14)

This is normalization, not complete resolution: the eight inherited
A1 points at u=v=q=0,h^8=1 persist away from the blowup center.

At h=0 the finite map D_s:=N_s intersect {h=0}->T has two exact
presentations. Over a+i!=0 it is

    u^8=(a+i)^2/4, u invertible, v=q^2/(s*k*u).

Over a-i!=0 use

    v^8=(a-i)^2/4, v invertible, u=q^2/(s*k*v).

These opens cover T. Each monic polynomial has invertible derivative
8u^7 or8v^7. The inverse formulas satisfy q^2=s*k*u*v,
(u^4+v^4)^2=-1 and a=i(v^8-u^8), since q^8=a^2+1 and k^4=-4.
Thus D_s->T is finite etale of degree8 over ALL T, not only T°.
At q=0 the two actual fibres are

    a=i:  u^8=-1,v=0;       a=-i: u=0,v^8=-1.          (15)

Each has eight distinct points. No ramification or extra sheet is
introduced there; only the first u-chart ceases to be valid at a=-i.
The strict transform meets E along the reduced multisection
(a,q;[u:v:1]) given by these equations. This also follows scheme-theoretically
from the closed immersion(14): E pulls back to the reduced Cartier
divisor h=0. Hence the multiplicity is one everywhere on this stratum.
Because H^i(T,Q)=0 for i>=2, H^4(E,Q)=Q*xi^2, and both signs give

    cl_E(D_+)=cl_E(D_-)=8*xi^2.                        (16)

The previous ordinary exceptional detector obstruction now extends
across q=0. It still says nothing about the ambient trace value or
Chow equality. No full affine normal-cone embedded-vertex claim is
needed; the actual blowup strict-transform and intersection are enough.
Projective infinity is not a point of T and is not covered by(14)–(16).

## 7. Checks, source roles, and the remaining mathematical input

The independent-from-old-code companion checks the new 128-element
stabilizer against all343 diagonal characters, the Hodge types, the four
cut witnesses, the blowup-chart identity, BOTH boundary etale charts,
their discriminants and q=0 fibres, and the degree/sign coefficients.
Five tests pass in apoly-audit4. It does not execute geometry, MHS
functors, compact-support cochains, traces or Chow groups. Initial runs
exposed a symbolic-expression equality normalization issue and a launcher
module-path issue; expanded polynomial equality and an absolute script
with explicit repository PYTHONPATH resolve them, with no changed formula.

The read-only corpus packet supplies a new historical exact-source
reading of Steenbrink's relative cup products and mixed-cone weight
warning, and a focused new Saito reading of the extension-by-zero and
oriented compact-trace mechanism. These sources support the functorial
guards, not the value of(12); the local geometry and cut computations
were derived manually. The recorded corrected Wave37 dispositions are
not used as new mathematics or silently reopened.

Strongest successor: construct compact-support representatives for the
weight4 quotient of(7), retaining the exact partial map from B, and
evaluate p_+^* into the product top trace. A nonzero value proves actual
affine Chow nonvanishing; zero on both quotient coordinates proves only
homological triviality. The full support-pushforward kernel, rational
equivalence beyond homology, specified projective endpoint, infinity
corrections and second-block transport remain. All fifteen standing
hard obligations remain open; main alone can admit these scoped claims.
