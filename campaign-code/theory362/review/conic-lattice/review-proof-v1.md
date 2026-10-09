# Independent Theory362 conic and integral lattice review

This is a fresh skeptical advisory review, with automatic_promotions = 0. It does
not mutate the atlas, grammar, corpus mirror or Git. Baseline:
4183f1fd4142a42048b8e6ebdd7cc9f0d4f93913. Campaign opening and observed HEAD:
f13f249ba0c52ca22d0de318fd3fc270a1743479. The four-client blind packet was sealed
before this conditioned review, as the parent task states. The review consumes
the sealed source packet rather than presuming agreement with its author.

The bounded result is that I found no mathematical break in the claimed free
Betti operator identities or the two different image indices. Their exact
scope is essential: the source supplies rational Chow identities; the review
reconstructs integral identities on free complex Betti groups. The image of
all **normalized component curve** loops has index 16, while the image of the
integral anti-lattice has index 64. Neither result is a native marked GL10
matrix, an integral Chow decomposition, or an affine lift.

## 1. Primary source and independent provenance check

The source is Nagel–Saito, arXiv:0806.1507v2. Source archive SHA256:
ced79abf3742073622cc65ea7d84c0d5a7fd2a017e429239a293b3cb4b236413.
Extracted TeX SHA256:
8adabf27fafda3672c0ed7e26c819c2f341ed516ab42b90e9bccfac19c9ab26e.
PDF SHA256:
fa369aa3512bcc82ef34b342ca2dd4ccc2150d28e23ddc42a32b8598ea3cd79f.

The new checker independently checks all 28 manifest byte pins, decompresses
the source archive and matches it to the TeX, and checks all nine selected
passages against their stated primary line intervals. No source is downloaded
or mirrored by this reviewer.

The actual statements read were the introduction, lines 79–199; normalization
and monodromy, lines 244–358; correspondence variance, lines 361–404; the
operator construction, lines 754–789; completeness, lines 831–870; and the
intersection proof, lines 878–955. Theorem 2 applies to a smooth projective
threefold with plane-conic fibres over a projective surface over a perfect
field of characteristic different from 2. It explicitly retains reducible
nodal discriminants and normalized component covers. Its construction is
compatible with field extension; field extension is not an integral marking
argument. Proposition 2.5 computes the matrix with diagonal -1 and off-diagonal
1. The coefficient -1/2 in the middle projector is therefore fixed by the
geometry. Completeness is proved in the source, including its phantom-motive
step; it is not supplied here by a dimension count.

## 2. Actual receiver reconstruction

Let X be the smooth Fermat cubic in P4 over Q, and let L be the line
Z1 = -Z0, Z3 = -Z2, Z4 = 0. Fix the splitting of Q5 into L's two-dimensional
vector space and the complementary vector space with coordinates (u,v,w).
The vector over [u:v:w] is

    (A+tu/2, -A+tu/2, B+tv/2, -B+tv/2, tw).

Hence the cubic restricts to

    t [3u A² + 3v B² + (t²/4)(u³+v³+4w³)].

This directly reconstructs the residual quadratic Q. Under replacement of
the base representative by (u,v,w)/r, the fibre coordinate becomes rt; the
ambient vector stays fixed and Q becomes Q/r. In the convention that P(E)
parametrizes vector lines, the third summand is the tautological O(-1), so
E = O² ⊕ O(-1). Q is a section of O_P(E)(2) tensor p*O(1).

P(E) is the incidence closure of the projection from L, hence the blowup of
P4 along L. The first normal derivative of the cubic on L is
(3A²,3B²,0), which is never zero simultaneously. Removing the single factor
t therefore gives the actual strict transform Bl_L X, with no extra vertical
component. At t = 0 its equation uA²+vB² = 0 agrees with the projectivized
normal-kernel equation. Smooth-center blowup is the imported general theorem
which establishes smoothness and projectivity globally. Independently, the
rank-one local form mA²+nB²+C² has nonzero base derivative (A²,B²) along its
double line C = 0. Rank-two degenerations have one nonzero base derivative.
These rule out singular total-space points on the singular fibres.

Writing Hc = u³+v³+4w³, the determinant is a nonzero constant times uvHc.
Hc is smooth; u = 0 and v = 0 meet outside it; each meets it transversely in
three points. Thus there are seven nodes and no triple point. The coefficient
matrix has rank one at each node. No base point annihilates all three
coefficients, so all fibres are nonzero plane quadrics. Constancy of the plane
quadric Hilbert polynomial gives flatness of this conic hypersurface family.
This flatness is different from the nonflat finite Fano cover below.

## 3. Fano cover and literal normalizations

Near the sole reduced line of a rank-one fibre every line lies in the dual
chart C = alpha A + beta B. Restriction of the local quadratic gives

    m + alpha² = 0, n + beta² = 0, 2 alpha beta = 0.

Over characteristic zero its total ring is k[alpha,beta]/(alpha beta), mapping
to the nodal base by m = -alpha², n = -beta². The normalized branches have
ramified square maps; the involution is (alpha,beta) -> (-alpha,-beta) and
fixes each branch. The node fibre has ring
k[alpha,beta]/(alpha²,alpha beta,beta²), length three. Thus this is a reduced
nodal total cover of generic degree two, not an everywhere flat degree-two
cover. The local charts divide existing nonzero coefficients, not unspecified
square roots: at u=v=0 divide by Hc/4; at u=Hc=0 with v=1 divide by 3 and
use (m,n,C) = (u,Hc/12,B); use the symmetric chart for v=Hc=0.
These computations work over the actual node residue fields.

On u=0,v=1, line factorization has B = ty/6 with
y² = -3(1+4w³). This yields the stated T and its actual incidence family.
The symmetric line component yields the second T. On Hc=0,u=1, setting
v=-s² gives A=sB and 4w³=s⁶-1, with involution s -> -s. This yields S and
the stated incidence family. At infinity, r=1/s and W=w/s² satisfy
4W³=1-r⁶, with r -> -r. The S cover of Hc has six branch points, not an
unramified base handle. The two T covers have four branch points each.
Odd zero/pole valuations prove that all three double covers are geometrically
connected; the resulting genera 1,1,4 are subsequent checks.

Their smooth compactifications are the unique normalizations of the generic
line-choice fields. The local Fano calculation controls every omitted node.
The universal rank-two vector subbundle of the relative Grassmannian pulls
back to each smooth cover and gives a proper P1 bundle I_j. Its map to Y is
the actual line incidence. At u=v=0 the residual support t=0 maps to L under
blowdown, but is retained as a full exceptional line in Y. Dropping this fibre
would change the correspondence. At the remaining nodes it is the actual
double-line support. The two T incidences reproduce existing cone families.

## 4. Variance, signs, coefficients and off-diagonal compositions

For p_j:I_j -> D_j and g_j:I_j -> Y define

    C_j = (g_j)_* p_j^*,   B_j = (p_j)_* g_j^*.

Their integral correspondence cycles have codimension two on D_j x Y and
Y x D_j. The underlying Betti maps are

    C_j: H¹(D_j,Z)(-1) -> H³(Y,Z),
    B_j: H³(Y,Z) -> H¹(D_j,Z)(-1).

The twist records weight, and does not invert an integer. Complex orientation
defines the proper Gysin map. Projection and fibre integration give, in the
displayed order of odd factors,

    <C_j a,h>_Y = <a,B_j h>_D.

No additional minus sign arises from moving a factor through an even-degree
fibre integration. The minus sign in BC is the self-intersection sign in the
source's transverse surface calculation.

The relative composition B_i C_j is supported in D_j x_P2 D_i. For i != j
this support is zero-dimensional because the two discriminant components
meet at finitely many nodes. A degree-zero relative curve correspondence is
a dimension-one cycle, so there is no such off-diagonal term. There is no
point-supported dimension-one nodal correction. The actual finite covers,
their maps to the same base, and composition compatible with absolute
realization are needed for this argument; arbitrary abstract maps between
equal-rank lattices would not pass it.

## 5. Integral free-Betti derivation, without integral Chow promotion

Let V be the direct sum of H¹ of T,T,S. All V groups are free. Weak Lefschetz
gives H₂(X,Z)=Z, so universal coefficients makes H³(X,Z) free; its known
rank is ten. Integral blowup cohomology adds H¹(L,Z)(-1)=0 in degree three.
Thus H=H³(Y,Z) is identified with H³(X,Z) integrally, and PD makes its
alternating middle pairing unimodular. These are explicit imported general
topological theorems, not outputs of a finite matrix computation.

Let sigma be the direct-sum involution, B=(B_j), C=sum C_j, and
P=(1-sigma)/2 over Q. The source proposition and off-diagonal vanishing yield

    BC = sigma - 1.

The rational equality becomes an integral equality in End(V) because the
realized operators are integer maps and End(V) is torsion free. Completeness
and H¹(P2)=H³(P2)=0 yield on H_Q

    id = -(1/2) C P B.

Applying B and using BC=-2P gives B=PB over Q. Therefore (1+sigma)B=0
integrally. B lands in A=ker(1+sigma) inside V. The completeness identity is
now CB=-2 id over Q, and hence integrally in End(H), which is torsion free.
On A, BC=-2 id. Thus C:A -> H is injective, 2H is contained in C(A), and

    C: A tensor Z[1/2] -> H tensor Z[1/2]

is an isomorphism with inverse -B/2. This implies actual Z_(3) generation
and isomorphism, with no hidden factor three. It uses the actual geometry
and source completeness, not source/target rank agreement.

Rational Chow equality by itself does not imply equality in integral Chow
or equality on torsion Betti groups. The End(V) and End(H) torsion-free
argument is the precise additional reason here. Adding a Z/3 target summand
with both maps zero on torsion preserves all rational identities but breaks
CB=-2 on that summand. This hostile control forbids extending the result to
uncontrolled torsion or an affine target. No integral or Z_(3) Chow motive is
established by this review.

## 6. Primitive branched pullback and exact lattice arithmetic

For q:S -> Hc, choose any compact base homology loop avoiding the branch
points. If its lift changes sheets, concatenate a conjugate small loop about
one branch point. The added loop is null in compact base homology and reverses
the sheet monodromy. The corrected loop lifts closed and pushes forward to
the desired class. Hence q_*:H₁(S,Z) -> H₁(Hc,Z) is onto. Duality implies
q*:H¹(Hc,Z) -> V_S is primitive. Its rational image is the invariant
subspace by transfer. Both this image and ker(sigma-1) are primitive of the
same rational span, hence coincide integrally. Call this lattice I.

Its rank is two and its pairing is twice the unimodular base pairing, so
det(I)=4 and I*/I=(Z/2)². The ramification assumption is indispensable:
for an etale torus double cover with homology map diag(2,1), deck translation
acts trivially on H¹ but pullback has index two and is not primitive.

The anti-lattice A_S equals I perpendicular. Indeed invariants and
anti-invariants are rationally orthogonal, and for any orthogonal integral
class sigma(a)+a is both rationally invariant and orthogonal to I, hence zero.
Primitivity of I and unimodularity of V_S imply that the pairing map
V_S -> I* is onto: extend an integral functional from primitive I to V_S,
then represent it by a vector using unimodularity. Its kernel is A_S. Thus

    V_S/(I+A_S) = I*/I = (Z/2)²,
    det(A_S)=4.

A_S has rank six, with alternating elementary divisors (1,1,2). The two T
anti-lattices are their entire H¹ and have unimodular pairings. Therefore
the full A has rank ten and determinant four.

Adjunction and BC give <Ca,Cb>_H=-2<a,b>_V on A. The image lattice
L_anti=C(A) therefore has pairing determinant 2^10 times 4 = 2^12.
Unimodularity of H yields [H:L_anti]=64. Its quotient was already shown to
be killed by two, so H/L_anti=(Z/2)^6.

The kernel of C on V is exactly I. One inclusion follows from BC=0 on I
and injectivity of B implied by CB=-2; the converse follows immediately
from BC. Consequently

    L_full/L_anti = C(V)/C(A) = V/(I+A) = (Z/2)².

Hence [H:L_full]=16 and H/L_full=(Z/2)^4. This is the image of all integral
loops in the **smooth normalized component curves**, and does not claim an
index for unspecified nodal-graph cylinder chains.

The independent finite model in independent_checks_v1.py uses two exchanged
lifted base handles and four anti handles, with integral symplectic forms.
It verifies adjunction, BC, CB, primitive I, anti determinant, finite gluing,
and Smith factors. The anti image has factors 1^4,2^6; the full source has
factors 1^6,2^4. This model checks the arithmetic and makes the finite gluing
explicit. It is not the physical receiver's GL10 marking; the actual index
deduction above follows from the receiver-local pairing and identities.

## 7. Hostile controls and commitments that remain open

The new checker has 20 passes; the initial system-Python invocation failed
before executing any mathematical check because SymPy was absent. Running
the repository's pinned Sage Python runner resolved that environment issue.
The failure is retained separately. None of the source packet's 78 finite
checks was rerun as a trust ritual.

The following controls and residuals remain explicit:

- Odd torsion defeats rational-to-integral lifting; the claim is free Betti.
- An etale base handle defeats primitive-pullback identification; S is
  actually branched at six points.
- Distinct discriminant components require the finite support argument,
  and all seven nodes and the exceptional central fibre are retained.
- Diagonal averaging P=(1-sigma)/2 contains halves. It cannot replace A by
  an integral direct summand or silently erase the finite gluing.
- The Q-defined curve S keeps coefficient 4, its involution, and its degree-two
  genus-one quotient. j-invariant/rank matching, cube-root field changes,
  or order-three quotient guesses do not identify an integral E-power.
- The old index-243 producer has not been physically identified in this H
  by this review. Only under that same-lattice identification, with quotient
  killed by three, does the coprime sum argument prove L_old+L_full=H.
  Native GL10 coordinates, a named missing mod-three cycle, and comparison
  with the ten/thirty cone columns remain missing.
- For the actual S line, the five coordinate-boundary points have ratios
  t/B=0,-2s,2s,2/s²,-2/s² on the generic open. No filling of the resulting
  five loop-times-meridian boundary tori is supplied. This relative fibre
  obstruction is not a proof of global affine impossibility.
- The three-vertex/seven-edge gluing graph and its five free graph loops
  remain invariant information beyond normalized anti-cohomology. Finite
  (Z/2)² lattice gluing does not conserve nonabelian or full-tail history.
- Native current-backend admission, source/receiver port integration, field
  descent, affine mixed-Hodge sections and all standing benchmark receiver
  obligations remain with the main campaign. No hard benchmark gate closes.

P1–P4 receive the bounded source-scoped and independently reconstructed pass
above. P5 is narrowed by intrinsic indices but remains open for the physical
marking and historical producer comparison. P6–P9 and all broader parent
commitments remain partial. Reopen this review after changed incidence maps,
source version, coefficient target, branch/field guard, compact marking, or
an actual affine chain producer.
