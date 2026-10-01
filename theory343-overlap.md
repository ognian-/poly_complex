# Theory343 — integral native four-dimensional pentagon attachments

Advisory native work at baseline `384ff2f444a2b35aecf5aff5aaba4991aaaea181`,
released only after foundation commit
`f15b1c50c96c401e3232a5c4019dfb87cc44d49b` and an explicit root message.
The frozen blind packet SHA256 is
`08d580ac227a432459d80010647640d8b9bca596e26296b44239eae7bd98d7b2`.
Preparation read the parent receiver and proposed bounds; no constructor,
proof file, tests or native execution preceded the release. Root adjudicates
all mathematical authority. `automatic_promotions=0`.

## 1. A genuine receiver, not extra cells attached to a 3D torus

Fix finite n>=1, four periods M,N,K,H>=3, and n ordered occurrences of
positive integral four-tuples of sheet factors. Multiply the four periods
stagewise and define X_r=R^4/(M_r Z × N_r Z × K_r Z × H_r Z).
Every X_r has its own periodic Freudenthal triangulation: all 24 orders of
the four unit-coordinate increments in every unit cube. The entered vertices
are the successive partial increments from the cube origin. The native vertex
order is x+M_r(y+N_r(z+K_r w)); simplex bases are sorted vertex tuples.
The dx∧dy∧dz∧dw fundamental coefficient is
`sgn(axis word)*sgn(entered vertex IDs)`. All faces are retained, with the
ordinary signed deletion boundary. For V=M_r N_r K_r H_r the cell counts are

    (V,15V,50V,60V,24V), total150V.                            (1)

One counting proof assigns a simplex to its coordinatewise least lifted
vertex and the ordered nonempty blocks of coordinates incremented by its
successive edges. A k-simplex has k ordered nonempty disjoint increment blocks
from a subset of the four coordinates; their count is
`sum_(s=k)^4 binom(4,s) k! S(s,k)` for k>0, giving 15,50,60,24;
vertices give 1. This counts actual cells, not an ambient tensor group.

Cube-face compatibility and translation invariance give the triangulation
on the quotient. Periods>=3 prevent vertex collapse or ambiguity between
opposite unit displacements. A retained simplex has a unique integer lift up
to common deck translation. Normalize at its least ordered vertex's actual
grid point; every other coordinate is determined by its unique -1,0,+1
periodic difference. Thus the indexed construction is lossless: from a cell
index one reconstructs its vertices, every normalized integer lift, boundary
incidence and fundamental coefficient. No hash substitutes for this data.
Adjacent fundamental4-simplices cancel on every face, including seams.
The simplex deletion formula proves ∂²=0.

For each interval i<=j the actual lattice inclusion c_ij:X_j→X_i is built
independently, including endpoint identity covers. P_ij sends each sorted
source cell to its sorted image with the actual permutation sign. T_ij sums
every full compatible lift with that same ±1 sign. Address a lift at the
preimage of the least target vertex; its four sheet digits occur exactly once.
Distinct full lifts of one simplex have disjoint vertex sets. Unique face
lifting inside a chosen full simplex proves

    ∂P=P∂, ∂T=T∂, PT=deg(c)Id, TP=Σ signed actual deck maps,
    P_ij=P_ik P_kj, T_ij=T_kj T_ik.                             (2)

The last equalities compare actual signed cells, not raw sheet digits at
different anchors. Coefficients are Z; there is no division by sheet count.
These statements also provide a direct integral-coordinate proof path
independent of the executable projection/lift membership checks.

## 2. Hom grading and the local contraction

Use d(x⊗y)=∂x⊗y+(-1)^|x| x⊗∂y and
`∂Hom F=dF-(-1)^r F∂` for a map of Hom degree r. The AW diagonal uses its
entered front/back vertex order, with signs for the input and both factors
when expressed in the sorted basis; it is not antisymmetrized.
The necessary parent simplex-product contraction is dimension-independent:

    h=c_left⊗Id+η_left ε_left⊗c_right,
    dh+hd=Id-(ηε)⊗(ηε).                                       (3)

The second summand is present only when the left degree is zero, so its
Koszul sign is +1. Repeated-vertex cones vanish. Formula (3) follows by
expanding the two tensor boundary terms and the augmented simplex identity
`∂c+c∂=Id-ηε`; mixed terms cancel. It contracts positive-degree cycles
integrally on the actual simplex product. It is NOT global acyclicity.

For a source simplex σ, order its vertices by target images and anchor at
the preimage of the least target vertex. The AW order-change homotopy is

    H(σ)=h_σ(Δ_native(σ)-Δ_target-order(σ)-H(∂σ)).              (4)

Each face uses its own anchor. By induction and the AW chain-map equation
the inner chain is a positive-degree cycle. Hence `dH+H∂` is the diagonal
difference. Sum the signed full lifts and project the first factor to obtain

    L_ij:C(X_i)→C(X_i)⊗C(X_j), degree1,
    ∂Hom L_ij=(P_ij⊗Id)Δ_j T_ij-(Id⊗T_ij)Δ_i=:D_ij.           (5)

There is no closed-input assumption or fitted global primitive.

## 3. Canonical J and Q really include the new input dimension

For correctly typed maps define `A_a F=(P_a⊗Id)F T_a` and
`B_b F=(Id⊗T_b)F`. Equation (2) implies that they commute with ∂Hom,
with one another, and with their respective interval compositions. Define

    R(a,b)=L_ab-A_a L_b-B_b L_a,
    J(τ)=h(R(τ)+J(∂τ)),                 ∂Hom J=dJ-J∂=R,        (6)
    Ω(a,b,c)=A_a J(b,c)-J(ab,c)+J(a,bc)-B_c J(a,b),
    Q(τ)=h(Ω(τ)-Q(∂τ)),                 ∂Hom Q=dQ+Q∂=Ω.        (7)

The h in (6)–(7) is applied separately on every actual
`τ×full composite lift σ`. Faces inherit their unique lift inside σ;
disjoint full-sheet vertex sets prevent sheet mixing. For a Hom cycle C of
degree r, the general recursion is

    F(τ)=h(C(τ)+(-1)^(r+1)F(∂τ)), degree r+1.                 (8)

Assuming the equation on faces, expansion gives d of the inner chain zero;
positive-degree contraction then gives ∂Hom F=C. This retains every input
differential. In particular J on a4-simplex has bidegrees(2,4),(3,3),(4,2),
and Q has bidegrees(3,4),(4,3). Reusing only the old tetrahedral Q formula
on4-inputs would OMIT both the(4,3) terms and the necessary Q(∂τ).

Here is a second proof path, identifying the full-right coefficients rather
than solving global matrices. Let m0,...,mr be the least vertices at successive
block endpoints, transported to the common base simplex; let ε be its full
lift sign. An oriented bracket means sorted simplex with permutation sign,
and is zero if its vertices repeat. For input degree d the full-right parts
are

    L^(1,d)= ε[m0,m1]⊗σ,
    R^(1,d)=-ε∂[m0,m1,m2]⊗σ,
    J^(2,d)=-ε[m0,m1,m2]⊗σ,
    Ω^(2,d)=-ε∂[m0,m1,m2,m3]⊗σ,
    Q^(3,d)=-ε[m0,m1,m2,m3]⊗σ.                               (9)

For L, (4)'s face terms have right degree<=d-1; coning the difference of
the two least-vertex factors gives its displayed edge. Actual transport
multiplies all intermediate lift signs to ε. Expanding R and Ω gives their
bracket boundaries. R has positive left degree, so the right-cone summand
in J is inactive; J has left degree>=2. Similarly Q has left degree>=3.
Coning the displayed full-right boundaries at m0 gives (9), including
degenerate brackets; input-face terms again have smaller right degree.

J=0 below input degree2, and Q=0 below input degree3. One can see this
without guessing: the displayed full-right terms vanish by repeated minima;
the residual Hom cycle on a triangle is at the local top tensor degree,
whose boundary is injective. The same induction proves the stated lower
vanishings. Q on tetrahedra is exactly the parent four-minimum formula;
Q on4-simplices must still be reconstructed by (7).

## 4. The next signed differential, derived rather than presumed

For four consecutive blocks a,b,c,d define the actual pentagon residual

    Π=A_a Q(b,c,d)-Q(ab,c,d)+Q(a,bc,d)
                       -Q(a,b,cd)+B_d Q(a,b,c).              (10)

This is the bar differential δQ. Its differential is zero: substituting
∂Hom Q=δJ gives δ²J=0. To be explicit, internal merged-block terms occur
twice with opposite signs; the two outer terms commute by A_a B_d=B_d A_a;
the doubly left/right outer terms cancel by interval composition. This is
receiver-local algebra using (2), not an appeal to an associahedral analogy.

On input degree<=2 every term Q is zero. On a tetrahedron Π has total
degree6 and only possible bidegree(3,3). Its full-right coefficient is
`-ε∂[m0,m1,m2,m3,m4]`, zero because five vertices are chosen from four.
Thus Π is exactly zero there. Equivalently, it is a local top cycle and the
top boundary is injective. This proves the actual all-finite canonical3D
four-block pentagon as a guarded corollary using the parent Q construction,
not merely its old mixed-stage sentinel. Identity and repeated block stages
are allowed, and are not erased as occurrences.

For a base4-simplex τ and full lift σ, (9) and (10) give

    Π^(3,4)(τ;σ)=-ε∂[m0,m1,m2,m3,m4]⊗σ.                    (11)

All three alternating internal terms and both actual outer actions have been
retained in deriving (11). Define the native Hom-degree4 map

    S(τ)=-Σ_full σ ε[m0,m1,m2,m3,m4]⊗σ on4-inputs;
    S=0 on lower inputs.                                    (12)

Five distinct minima are precisely the actual five vertices of τ. Therefore
(12) contains actual(4,4) tensor cells, integral coefficients of absolute
value1, and no fabricated cell. Its candidate Hom differential is

    ∂Hom S=dS-S∂.                                           (13)

S∂ is zero here because S is zero on tetrahedra; its MINUS sign is nevertheless
part of its grading and the general recurrence (8). To prove every component,
not just(3,4), put Z=Π-∂Hom S. It is a Hom cycle, is zero on all proper input
faces, and its(3,4) part is zero by (11). On each full sheet the only remaining
bidegree is(4,3), so Z(τ)=τ⊗z_σ. The(3,3) part of its boundary is
`∂τ⊗z_σ`. Read the coefficient at the base face obtained by deleting τ's
least vertex: this is exactly z_σ. Hence z_σ=0 separately in every sheet.
We have proved the COMPLETE equation

    dS-S∂=Π                                                  (14)

for every finite native4D parameter and every four consecutive nonempty
blocks (including blocks whose maps are actual identities). A third proof
path reconstructs S by `h(Π+S∂)` and independently extracts its coefficient
from Π at `(τ without its least vertex)⊗σ`, then checks all ten tensor-boundary
terms. No global invertibility, cohomology vanishing or fitted primitive occurs.

Local top boundary injectivity also proves uniqueness of this carrier-supported
S. It does NOT imply global injectivity: the tensor of the two oriented torus
fundamental4-cycles is a nonzero global degree8 cycle, and there are no native
degree9 chains. Its exact coefficient recipe is retained, without dumping
its millions of Cartesian terms. This is a hostile counterexample to a global
acyclicity cast.

## 5. Actual proof routes, rotation edges and the S attachment

Set `W_ij=Σ_r A_(i,r) B_(r+1,j)L_(r,r+1)` and `E_ij=L_ij-W_ij`.
The D sum telescopes, so E is a Hom1 cycle, not necessarily zero. An ordered
binary tree on stage OCCURRENCES has secondary map

    F_leaf=0,
    F_T=J(i,k,j)+A_ik F_right+B_kj F_left,
    dF_T-F_T∂=E_ij.                                         (15)

The five four-leaf trees are retained separately. Write their oriented
pentagon vertices as

    T0=(((ab)c)d), T1=((a(bc))d), T2=(a((bc)d)),
    T3=(a(b(cd))), T4=((ab)(cd)).

The upper path T0→T1→T2→T3 has degree3 edge maps
`B_d Q(a,b,c), Q(a,bc,d), A_a Q(b,c,d)`.
The lower path T0→T4→T3 has `Q(ab,c,d), Q(a,b,cd)`.
The differential of each edge is exactly the difference of the corresponding
FULL secondary route maps, including the outer transports. The upper path
minus the lower path is Π, whose differential is zero and whose native
degree4 attachment is S by (14). In4D the two degree3 paths need not be equal;
they are compared by an actual nonzero higher cell. This is the new coherence
relation, not a claim that common boundaries identify proofs.

The complete interval forest has n(n+1)/2 nodes and binom(n+1,3) split
backpointers, retaining every atomic occurrence. Unique root split proves
that it reconstructs all C_(n-1) routes. Full AST expansion costs
Theta(n C_(n-1)), separately from O(n²+n³) indexing and geometric cell/sheet
costs. Lazy route recipes are exact global constructions. The default
runtime groups only exactly equal maps ON THE ENTERED SLICE; such groups
are explicitly not full-map fibres. Distinct slice values certify distinct
full maps, while equal slice values do not justify merging global proofs.
Every full AST remains reconstructible regardless of its slice group.

A declared boundary gauge chooses native degree4 V on the first base4-cell
and its first full(0,3)-lift and changes only `Q(0,1,2,3)` by `∂Hom V=dV-V∂`.
Its Ω boundary is unchanged. Equation (10) changes Π by `B_d ∂Hom V`, and
S changes by `B_d V`. Canonical and gauge maps are separately named. This
gauge is not the source of the canonical witness.

## 6. Nonvacuous released witness and exact operational scope

The default stages double w,z,y,x:

    (3,3,3,3)←(3,3,3,6)←(3,3,6,6)←(3,6,6,6)←(6,6,6,6).

The actual base cell of index119 is τ=(0,54,72,78,80). Its source lift is
σ=(518,519,525,561,777), with grid coordinates
`(2,2,2,2),(3,2,2,2),(3,3,2,2),(3,3,3,2),(3,3,3,3)`.
The actual minima are `[0,54,126,258,518]`, their common images are
`[0,54,72,78,80]`, sheet address is(1,1,1,1), and ε=+1.
The released exact execution gives `S(τ)=-τ⊗σ` and all ten Π boundary terms:
the five base-face⊗σ terms have signs `-,+,-,+,-`, and the five τ⊗source-face
terms have those SAME signs because the left degree is4.
All five route maps have distinct values on this slice. The primary E is
retained, not erased after building comparisons.

Default `quaternary-comparison` uses actual full indexed integral cochains:
a is degree3, equal1 on τ with its least vertex deleted and zero otherwise;
b is degree4, equal1 on σ and zero otherwise. Evaluated Π is -1 at τ.
The full nonclosed identity for degree-r F is

    (a⊗b)∂Hom F=K(δa,b)+(-1)^p K(a,δb)-(-1)^r δK(a,b).        (16)

Here r=4 and(p,q)=(3,4), so S(a,b)=0 on degree3, S(δa,b)=-1 at τ,
the other two jets are zero, and the nonzero differential jet is REQUIRED.
`fold-fibres` uses(4,4), evaluates S=-1, and explicitly reports the Π
evaluation above the native dimension as empty. `graded-transfer` uses(1,3)
with full reconstructed affine indexed cochains; its actual measured values
are in the advisory receipt. All25 degree pairs are within the native grading.

The executable pilot accepts base periods3..4, exactly four stage occurrences,
sheet factors1..2 and total degree<=16, integral coefficients[-64,64], gauge
[-2,2], and route expansion0..64. It also requires the sum of all occurrence
cell counts<=400000. The all-finite proof above has no such budget bound.
Default global models contain376650 occurrence cells and194400 final cells;
the explicit Hom equations are checked on the31 nonempty faces of ONE addressed
native4-simplex, with every recursively forced local carrier recurrence checked. The result
lists the31 equation-check addresses and all materialized kernel addresses
separately. It does not claim global Hom-column exhaustion.

The occurrence recipe retains all five occurrence positions, periods, counts,
basis order, lift/deletion rules, and orientation. Its decoder constructs ALL
actual native indexed cells. Cochain recipes retain axes, degree, full count,
cell order and either exact affine parameters, strictly addressed sparse
coefficients, or contiguous indexed chunks. The decoder reconstructs the
entire integral vector; missing, duplicate, reordered or extra data are
rejected. No dynamic imports, paths, source discovery or digest-only authority
are accepted. The unchanged shared1MB/5000-list/depth/node limits still apply
to ingress; a flat31104-entry cochain fails, while its exact indexed recipe
passes without raising the limit. A full-column iterator needs a separately
declared sufficient column budget; insufficient budgets are rejected.

These are guarded native written arguments with bounded exact companions,
not Lean-certified geometry, arbitrary-cover coherence, a general arbitrary-
dimension higher functor, an algebraic-cycle producer, a Work2 shared-boundary
repair, a Hodge comparison or a discharged standing benchmark hard gate.
The strongest successor is the typed arbitrary-dimension hierarchy with its
actual gauge-dependent next attachments and selective reusable proof kernels.
