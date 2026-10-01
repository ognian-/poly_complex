# Theory342 — native three-dimensional tertiary cover comparisons

Native advisory construction based on parent closure
`1d3fb6acfc80014f4af381f503bdc185569cbb58`, prospective foundation
`09c4989bb3c075622c1e3ad08bbbe2c1dbc76c7c`, and frozen blind packet SHA-256
`0f69e729f8cc39e41fa2ac51e10713da41a38e42c9dfafcec72a81416f3bd2cb`.
Root alone adjudicates atlas/grammar authority. `automatic_promotions=0`.
No mirrored literature was read during this native construction.

Precise construction chronology, retained rather than retrospectively cleaned:
the six questions and twelve exact declarations were frozen and root-read;
root then authored `theory342-prospective-review.md`, whose final paragraph
released native testing. This agent read that authored release, announced its
interpretation, and patched only the new native module. Root's additional
request to hold until committing arrived immediately after that patch. No
constructor execution or tests occurred before root's explicit NOW release
with the committed foundation and blind digest. Tests and the following
native computations occurred after that release. Thus the file write followed
the authored declaration adjudication, but not its commit; execution followed
the committed freeze. These are distinct events.

## 1. Receiver and actual finite geometry

Fix finite n>=1, three integers M,N,K>=3, and positive integer triples
`(p_r,q_r,s_r)` for 0<=r<n. Put `(M_0,N_0,K_0)=(M,N,K)` and multiply
the three axes at each stage. The actual finite native chain is

    X_r=R^3/(M_r Z × N_r Z × K_r Z),
    X_n -> ... -> X_1 -> X_0.

Every X_r has its own row-major vertex order
`v(x,y,z)=x+M_r(y+N_r z)` and its own periodic Freudenthal simplicial
mesh. In each unit cube, each permutation π of the three coordinate axes
gives the tetrahedron whose lifted vertices are the successive coordinate
increments from the cube origin. Its dx∧dy∧dz orientation on the sorted
vertex basis is `sgn(π) sgn(entered vertex IDs)`. Retain every face of every
tetrahedron, its normalized integral lift (first ordered vertex at its actual
grid coordinate), and ordinary signed deletion incidences. These are actual
3-cells, not hypothetical higher cells added to the 2D parent.

The unquotiented Freudenthal triangulation is compatible on cube faces and
translation-invariant. For axes at least three, projection modulo the periods
does not collapse a simplex or identify two opposite ±1 edge displacements.
The retained simplices have unique integral lifts up to common deck
translation; normalizing the first vertex removes that ambiguity. This proves
the normalized lift compatibility used by the constructor. The ordinary
simplex boundary has ∂²=0; adjacent oriented tetrahedra have cancelling face
incidences, including seams. The oriented sum is the torus fundamental cycle.
For V=MNK the actual cell counts are `(V,7V,12V,6V)`.

For each interval i<=j independently construct the lattice inclusion cover
`c_ij:X_j->X_i`, including the actual identity cover when i=j. Its simplicial
projection P sends a sorted source simplex to its sorted image with the
actual vertex-permutation sign. Every full target simplex has exactly
`deg(c_ij)` compatible full lifts. Their signs are the inverse orientation
signs, which over Z are the same ±1 signs. T sums these full signed lifts.
Address each lift at the preimage of that simplex's least target vertex; all
sheet triples occur exactly once. Distinct full lifts of one simplex have
disjoint vertex sets. Faces lift uniquely inside a chosen full lift, so

    ∂P=P∂,  ∂T=T∂,  PT=deg(c) Id,  TP=Σ actual signed deck maps.     (1)

The degree identity on oriented fundamental 3-chains is checked as well.
Uniqueness of successive simplex lifts and multiplication of permutation
signs prove, for every split including endpoint identities,

    P_ij=P_ik P_kj,          T_ij=T_kj T_ik.                       (2)

Native sheet addresses at different least-image vertices need not have the
same raw digits. The proof compares actual simplex maps, not those digits.
Coefficients are Z; orientation, grading, variance and full-simplex guards
are part of the receiver. There is no normalized trace or sheet division.

## 2. Integral AW homotopy, with all input differentials retained

The tensor differential is

    d(x⊗y)=∂x⊗y+(-1)^|x| x⊗∂y.

For a degree-r Hom map use `∂Hom Q=dQ-(-1)^r Q∂`. On an oriented
simplex the AW diagonal is the ordered front/back sum, with the permutation
signs of the input and both factors when an entered order differs from the
sorted basis. It is not antisymmetrized.

The necessary Theory339 tensor-simplex contraction is valid in dimension
three: `h=c_left⊗Id + η_left ε_left⊗c_right`. A cone with a repeated
vertex is zero. On the augmented simplex tensor it satisfies
`dh+hd=Id-ηε⊗ηε`; therefore it contracts every positive-degree cycle.
This is an integral identity on actual simplex faces.

For a source simplex σ, let its second order be the increasing order of its
target images, and anchor at the preimage of the least target-image vertex.
Construct the order homotopy recursively, with each face's own anchor:

    H(σ)=h_σ(Δ_source(σ)-Δ_target-order(σ)-H(∂σ)).                 (3)

The inner chain is a cycle by induction and the AW chain-map equation; it
has positive degree. Thus `dH+H∂=Δ_source-Δ_target-order` exactly. Each
term is supported in σ×σ. Summing its signed full lifts and projecting the
first tensor factor gives the actual integral degree-one map L_ij and

    dL_ij+L_ij∂
      =(P_ij⊗Id)Δ_j T_ij-(Id⊗T_ij)Δ_i=:D_ij.                   (4)

No closed-input condition, global cohomology inversion, fitted primitive,
or analytic source cast occurs in (3)–(4).

## 3. Native recursive J on triangles AND tetrahedra

Define degree-zero actions on correctly typed native maps by

    A_a Q=(P_a⊗Id)Q T_a,     B_b Q=(Id⊗T_b)Q.

By (1)–(2), A and B commute with ∂Hom, commute with each other, and satisfy
the expected interval composition equations. For consecutive blocks a,b,

    R(a,b)=L_ab-A_a L_b-B_b L_a,       ∂Hom R=0.                (5)

R is supported separately in each actual `τ×full ab-lift σ`.
The primary edge equation is strict, so R vanishes on vertices and edges.
Here is a local proof, which also anticipates the tertiary sign. For a fixed
full lift σ of a degree-d simplex τ, use the common base vertex labels to
denote the stagewise least vertices by m0,m1,m2; let ε be the full lift sign.
The FULL-RIGHT component of L is

    L^(1,d)(τ;σ)=ε [m0,m1]⊗σ.                                  (6)

In (3), face terms have right degree at most d-1. The full-right diagonal
difference is `[source least]-[target-order least]`, both with coefficient
+1 on the sorted full right simplex; its cone gives exactly (6). Actual
signed transport makes successive lift signs multiply to ε. Consequently

    R^(1,d)(τ;σ)=ε([m0,m2]-[m1,m2]-[m0,m1])⊗σ
                =-ε ∂[m0,m1,m2]⊗σ.                            (7)

Brackets mean oriented simplices, with repeated vertices zero. For an edge,
three minima lie in a two-vertex set; (7) is zero, and its only possible
bidegree is (1,1). This proves the edge equation used above.

Construct J recursively on every actual input simplex, not just on faces
of dimension two:

    J(τ)=h_(τ,σ)(R(τ)+J(∂τ)) sheet by sheet.                    (8)

Because `dR=-R∂` and the already constructed faces satisfy `dJ=R+J∂`,
the inner chain in (8) is a positive-degree cycle on each full lift. Faces
inherit their unique lift inside that full σ; no distinct sheets mix. Thus

    dJ-J∂=R.                                                   (9)

J is zero on vertices and edges. On a triangle it has only bidegree (2,2)
and agrees with the necessary parent chosen left-cone J. On a tetrahedron
it can have bidegrees (2,3) and (3,2); its J(∂τ) term is REQUIRED. Simply
reusing `J=cone R` while ignoring that term would not prove (9).
The right cone summand is inactive in (8), because its inner chain has
positive left degree. Its full-right component is therefore exactly

    J^(2,d)(τ;σ)=-ε [m0,m1,m2]⊗σ.                              (10)

This preserves, rather than promotes, the parent proof's dimension guard.

## 4. Explicit canonical tertiary law and its complete boundary

For actual consecutive blocks a,b,c put

    Ω=J(a,bc)+A_a J(b,c)-J(ab,c)-B_c J(a,b).                     (11)

Expanding (5) proves ∂Hom Ω=0, with no search or agreement criterion.
Its vertex/edge columns are zero. On a triangle it is a degree-four local
cycle in `Δ²×Δ²`; the coefficient of one base face times each full right
triangle detects the unique top coefficient. The local top boundary is
injective, hence Ω is zero on triangles. This is the valid 2D parent input,
not a claim that the 3D associator must be zero.

For a base tetrahedron τ and full composite lift σ, define m0,m1,m2,m3 as
the least vertices in the four actual carriers, transported by their actual
projections to the common base vertex set. Let ε be the full composite lift
sign. Equation (10) gives the entire (2,3) component

    Ω^(2,3)(τ;σ)
      =-ε([m0,m1,m3]+[m1,m2,m3]-[m0,m2,m3]-[m0,m1,m2])⊗σ
      =-ε ∂[m0,m1,m2,m3]⊗σ.                                  (12)

This forces the following NATIVE, INTEGRAL degree-three map:

    Q(τ)=-Σ_(full σ lifts) ε [m0,m1,m2,m3]⊗σ,
    Q=0 on all lower-dimensional inputs.                       (13)

If four minima repeat, their bracket is zero. If all are distinct, they
are exactly the four vertices of τ; the term is a signed actual
`τ⊗σ`, not a fabricated cell. Its coefficient has absolute value one.

It remains essential to prove the other bidegree, not infer it from one
observed coefficient. Let `Z=Ω-(dQ+Q∂)`. The full-right components cancel
by (12); Q∂ is zero because Q is zero on triangle inputs. Since Ω is a Hom
cycle and ∂Hom²=0, Z is also a cycle. On each tetrahedron and full sheet Z
has only bidegree (3,2), so it is `τ⊗z_σ`. Its (2,2) boundary component is
`∂τ⊗z_σ`. The coefficient at the base face obtained by deleting τ's least
vertex is exactly z_σ, hence z_σ=0. Disjoint sheet vertex sets prevent
inter-sheet cancellation. This proves the FULL equation

    dQ+Q∂=Ω                                                     (14)

for all finite native parameters, including every identity block.

Independently, the receiver constructs Q by the positive-degree contraction
recurrence `Q(τ)=h(Ω(τ)-Q(∂τ))` and verifies exact equality with (13). The
independent test oracle instead reads Q's coefficient directly from Ω at
`(τ without its least vertex)⊗σ`, then checks all eight boundary terms.
Neither construction solves for a primitive by fitting global matrices.

Local degree-six boundary injectivity proves uniqueness of this
carrier-supported Q: on each τ×σ the top group is generated by τ⊗σ, whose
base-face⊗σ boundary coefficient is ±1. This is LOCAL injectivity only.
The global product of two torus fundamental 3-cycles is a nonzero degree-six
cycle, retained as a hostile control. Global H6 vanishing is not used.

An exact choice criterion follows: the canonical Ω is strictly zero iff no
full tetrahedron lift has four distinct transported stagewise minima.
Otherwise Q and Ω are nonzero, with each full-sheet coefficient retained.
Thus room for degree three is not itself a discovery; actual minima and
the complete native boundary decide it.

## 5. Exact nonzero default, without erasing the primary defect

The default actual chain doubles axes in order z,y,x:

    3×3×3 <- 3×3×6 <- 3×6×6 <- 6×6×6.

All have actual cell counts `(V,7V,12V,6V)`. The base has 702 total basis
cells. There is one nonzero canonical Q column, on

    τ=(0,18,24,26),     σ=(86,87,93,129),     Q(τ)=-τ⊗σ.

The source coordinates are `(2,2,2),(3,2,2),(3,3,2),(3,3,3)`. Its full lift
sign is +1. The actual carrier minima are `[0,18,42,86]`; projected to the
common base they are `[0,18,24,26]`, so (13) gives coefficient -1.

All eight signed associator terms are retained:

    -(18,24,26)⊗σ +(0,24,26)⊗σ -(0,18,26)⊗σ +(0,18,24)⊗σ
    +τ⊗(87,93,129) -τ⊗(86,93,129)
    +τ⊗(86,87,129) -τ⊗(86,87,93).

The canonical Q digest is
`7a2057c1a0ac4108ed840ca2a18e4ceaf71c182df5f5772551b566af249e129b`;
the Ω digest is
`e3a97bfb3eb93ffa01d0e017d5be7097606e469bca20cb78d54b4aaa501a026f`.
These count one mathematical family, not eight independent examples.
The transported primary residual E has 586 signed terms in 39 input
columns, digest
`5b54373b0a8b023b47e4231aacda7ccf070f5d3a515940526a6b3337a47c8cbd`.
It is NOT discarded after constructing the higher comparisons.

Pre-publication correction is retained explicitly. A pre-execution guess
said xyz might be a zero tower because one selected tetrahedron repeats
its minima. The first 12-test run, 47.037 seconds, failed exactly two
guessed-vanishing assertions: that xyz has zero Q, and that its gauge control
starts at zero. The independent full boundary oracle and explicit formula
agreed on all six axis orders. The full mesh contains all SIX tetrahedron
axis words: EVERY permutation of three distinct axis doublings has one
nonzero Q term (and eight Ω terms), on its corresponding tetrahedron.
The guess confused a selected simplex with the entire receiver. It is not
an obstruction or evidence that the construction failed its boundary law.
Corrected zero controls use a repeated-axis xyx chain and actual identity
stages, whose native minima really repeat.

The six full-mesh controls each have E=586 terms in 39 columns, Ω=8 terms
in one column, and Q=1 term in one column. The actual nonzero cells are:

| Axis doubling order | Base tetrahedron | Full source tetrahedron |
|---|---|---|
| xyz | (0,2,8,26) | (86,122,128,129) |
| xzy | (0,2,20,26) | (86,92,128,129) |
| yxz | (0,6,8,26) | (86,122,123,129) |
| yzx | (0,6,24,26) | (86,87,123,129) |
| zxy | (0,18,20,26) | (86,92,93,129) |
| zyx | (0,18,24,26) | (86,87,93,129) |

Each Q coefficient is -1, each full lift sign is +1, and the transported
minima are the listed increasing base vertices. All six distinct E/Ω/Q
digests and native-minimum receipts are frozen by `certificate()`.
The repeated-axis xyx control has E=162 terms in 18 columns and canonical
Ω=Q=0, with two routes in one value fibre. Gauge=1 on that same actual
chain leaves E unchanged and has Ω=16 terms, Q=2 terms, both in one input
column, with two value fibres. The all-identity four-stage control has
E=Ω=Q=0 and retains five routes in one value fibre.

## 6. All finite proof routes remain reconstructible

For each interval set

    W_ij=Σ_(r=i)^(j-1) A_(i,r) B_(r+1,j) L_(r,r+1),
    E_ij=L_ij-W_ij.                                            (15)

Actual endpoint identity actions remain. Equation (2) gives
`W_ij=A_ik W_kj+B_kj W_ik`; the D sums telescope by (4), hence
`∂Hom E_ij=0`. Neither conclusion identifies E with zero.

For every full ordered binary tree T on the stage OCCURRENCES of [i,j],
set its one-stage leaf filler to zero and at a root split k define

    F_T=J(i,k,j)+A_ik F_right+B_kj F_left.                      (16)

Using (9) and induction proves `dF_T-F_T∂=E_ij` for EVERY tree.
The two three-block parenthesizations differ by exactly Ω, including actual
outer transports for an internal rotation, and this difference is the
boundary of its correspondingly transported Q. In this 3D receiver the
secondary maps need NOT be equal. Default three-stage reconstruction has
two Catalan routes and TWO distinct full secondary-map value fibres.

The interval forest retains each nonempty interval, every possible split,
the pairwise J reference, actual B action on the left child, actual A action
on the right child, and each atomic stage's position. There are
`n(n+1)/2` nonempty nodes and `binom(n+1,3)` split backpointers; with
identities there are `(n+1)(n+2)/2` actual interval cover objects.
The split recurrence recovers exactly `C_(n-1)` ordered binary root routes.
Its completeness follows by the unique root split and independent child
choices, not by equality of route values.

Folding groups only EXACTLY EQUAL full maps and stores the full fibre of
route IDs and literal ASTs over each such value. Hashes are checked against
full map equality; they are not a mathematical quotient. Identity stages
retain their occurrences: the all-identity four-stage control has FIVE
different ASTs and one value fibre with FIVE proof backpointers. No proof
route is identified with another.

The complete explicit forest is O(n²) nodes plus O(n³) split edges. Signed
maps have their own cell-count, sheet-count and integer-bit costs. The
carrier itself can grow exponentially with n. Full AST expansion separately
has output size Theta(n C_(n-1)). Expansion budget zero retains the complete
forest; it is not a no-path result. An insufficient positive budget is
rejected, rather than silently dropping routes.

## 7. Honest secondary gauge control and cochain jets

An explicitly DECLARED gauge chooses a degree-three U supported on the
first base tetrahedron and its first actual full lift, and changes only
`J(0,1,2)` by `∂Hom U=dU+U∂`. This degree-two change is a Hom cycle,
so its R boundary is unchanged. For the full three-stage comparison its
effect is `Ω -> Ω-B_c∂Hom U`, and the unique tertiary filler changes by
`Q -> Q-B_c U`. The bounded control uses xyx, whose canonical Q is zero,
then a nonzero native boundary gauge. Canonical and gauged data stay
separately named; this noncanonical control is not presented as the source
of the canonical zyx discovery.

For integral cochains a of degree p and b of degree q, set
`K=(a⊗b)Q_r` and `Z=(a⊗b)∂Hom Q_r`. The FULL nonclosed equation is

    Z=K(δa,b)+(-1)^p K(a,δb)-(-1)^r δK(a,b).                  (17)

The runtime checks (17) for L (r=1) and Q (r=3), with actual lower jets;
its map identities include J (r=2). Nothing assumes closed inputs or
erases differential terms. Degrees outside actual 0,1,2,3 are zero,
not additional cells. Tests exercise all sixteen native degree pairs.

## 8. Literal interface and authority limits

Module `apoly/theory342_overlap.py` supplies `fixture(mode)`, `certificate()`,
`receive_packet(packet)` and `execute(packet)`; the last two alias the strict
analyzer. Its typed signature is
`NativeThreeDimensionalCoverInput -> NativeThreeDimensionalCoverComparison`.
Modes are `graded-transfer`, `tertiary-comparison`, and `fold-fibres`.
Every mode builds the same actual signed geometry and comparison maps;
they vary the requested cochain pair and route expansion profile.

Root's pre-publication inspection found vacuous *evaluated* default degree
pairs although the full native map equations were nonzero. This was corrected
before publication: `graded-transfer` now uses (p,q)=(1,2), with 97 nonzero
degree-three D values; `tertiary-comparison` uses (2,3), with one nonzero
degree-three Ω value, +10 at base tetrahedron index 23, including the
nonzero Q(δa,b) jet. `fold-fibres` retains (3,3) to evaluate the actual top Q,
while its evaluated Ω lies above the native input dimension and is explicitly
empty. These are distinct, disclosed degree profiles, not a claim that every
cochain evaluation detects every map. All sixteen degree pairs remain tested.

The literal pilot accepts base axes 3..4, three or four stage occurrences,
each stage sheet axis 1..2, total sheet degree at most eight, integral
cochain degrees 0..3 and values -64..64, declared gauge -2..2, and route
budget 0..64. All data are literal int/string/list/dict: bool, float,
fractional coefficients, extra fields, modified incidence, reordered
carriers, changed orientation, source rule, authority and promotion flag
are rejected. The all-finite written argument is separate from these
execution bounds and remains restricted to this actual native family.

Independent checks reconstruct Boolean-cube chains, integral target-to-source
simplex lifts, all interval AW/L/R/J maps, Q from a boundary coefficient,
all signed tensor boundaries, repeated/identity/gauged controls, proof
fibres, route deletion and budget attacks, changed literal geometry,
wrong Hom/Koszul signs and a cross-sheet fake Q. A global H6 cycle is
retained as a counterexample to an invalid global injectivity cast.

These are native written mathematical arguments plus bounded exact and
independently reconstructed companions. They are not Lean/kernel-certified
geometry, an arbitrary-cover coherence package, a general higher-dimensional
functor, or an algebraic cycle producer. No Hodge cycle-class comparison,
rational algebraic spanning result, filtered-period realization or standing
benchmark hard gate is discharged. Root's corpus, benchmark and trajectory
lanes remain separate; this native packet does not manufacture receipts for
those clients. The strongest successor frontier is a carefully typed
arbitrary-dimension minimum-bracket comparison hierarchy, not an unguarded
cast from this 3D tertiary construction.

Validation receipt: after the two explicitly retained conjecture corrections,
all twelve independent tests passed in 59.288 seconds. After root's
nonvacuous degree-profile correction, all twelve passed again in 56.382
seconds, using the absolute Sage10.9 Python through the glibc launcher;
the actual interpreter was Python3.12.13, conda-forge. The full certificate
CLI output generated and parsed successfully. The separate advisory
`theory342-native-geometry-review.json` retains commands, exact native
counts, profile values, failures/corrections, authority and non-claims.
An additional bounded four-stage `(z,y,identity,x)` sentinel retained ten
pairwise J sites, five three-block comparison sites and five literal routes
in value fibres of sizes two and three. All routes reconstruct E, and the
five tertiary values with actual outer A/B transport and pentagon signs
`+,+,+,-,-` sum exactly to zero. This final sentinel is not an expanded
universal receiver claim.
