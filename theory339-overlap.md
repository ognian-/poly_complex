# Theory339 — graded signed-cover projection homotopy and secondary comparison

This is a native advisory packet. Parent Theory338 closes at
`0bf3b5e4c062cf6dea2a504aee0be67dadee5f11`; the Theory339 prospective questions
were committed at `96fd22705`. The fresh blind role remained unexposed to
those questions until its halo froze at SHA-256
`c3dd0334815551377e8fb933102b352ec9266a6cf1f8f3cdb57cea1842b86744`.
The construction below, its literal executor and ten independent tests
precede this role's mirrored-source challenge. `automatic_promotions=0`.

## 1. Actual receivers and chain conventions

Retain Theory338's actual rectangular carriers

    X0=R²/(MZ×NZ), X1=R²/(pMZ×qNZ), X2=R²/(rpMZ×sqNZ),
    X2 --g--> X1 --f--> X0, h=fg.

Here M,N>=3 and p,q,r,s are positive integers. Each carrier retains its own
row-major ordered simplicial mesh, integer lifts and orientation dx∧dy.
The actual signed projection u_* and signed sheet transfer T_u are integral
chain maps, and h_*=f_*g_*, T_h=T_gT_f on every native simplex. These proved
Theory338 identities are necessary inputs, not retested merely as a ritual.

For an ordered simplex σ=[v0,...,vn], ∂σ=Σ_i(-1)^i σ\vi, and

    Δ(σ)=Σ_i [v0,...,vi]⊗[vi,...,vn].

The tensor boundary is d(x⊗y)=∂x⊗y+(-1)^|x|x⊗∂y. If the target order
reorders the vertices of σ as w0,...,wn, write Δ^u(σ) for this AW expression
with the whole reordering sign and the separate front/back orientation signs.
This is not an unsigned diagonal. It is the ordinary AW diagonal conjugated
by a change of vertex ordering, hence a chain map. Both diagonals have the
same vertex augmentation and are supported on the product of σ with itself.

## 2. An integral local recursive homotopy, with no fitted primitive

On an oriented simplex carrier, fix a vertex a and put
c_a[v0,...,vk]=[a,v0,...,vk], with repeated vertices zero and every remaining
oriented simplex converted to its ordered basis. The cone identity is

    ∂c_a+c_a∂=Id-η_a ε,

where ε is the ordinary degree-zero augmentation and η_a(1)=[a]. On the
tensor product of two simplex carriers use

    h_{a,b}(x⊗y)=c_a x⊗y+(η_a ε x)⊗c_b y.

The second term is supported only in left degree zero; its Koszul sign is
therefore +1. Direct expansion gives

    d h_{a,b}+h_{a,b}d=Id-(η_a ε)⊗(η_b ε).             (1)

Define H_u(v)=0 on vertices. Recursively on each ordinary ordered simplex σ,
let a be its preimage of the least target-image vertex and set

    z_σ=Δσ-Δ^uσ-H_u(∂σ),    H_u(σ)=h_{a,a}(z_σ).      (2)

Every proper face uses its own least-target-image anchor. Inductively,
d z_σ=0, because both diagonals are chain maps and
dH_u(∂σ)=(Δ-Δ^u)(∂σ). Its tensor augmentation is zero: on positive
total degree the augmentation vanishes, and on vertices the difference is
zero. Equation (1) therefore gives dH_u(σ)=z_σ. Thus in every degree in
which this ordered simplicial covering receiver is present,

    dH_u+H_u∂=Δ-Δ^u.                                (3)

Everything is over Z. No covering-degree division, linear-system fitting,
homology-level existence inference or source theorem is used. The recursive
argument works in arbitrary simplex dimension when a covering has unique
compatible simplex lifts; the realized atlas candidate here remains the
actual two-dimensional rectangular family, not an arbitrary-cover receiver.

For an edge e whose target images are reversed, (2) gives H_u(e)=-e⊗e;
otherwise H_u(e)=0. For the six permutations of a source triangle 012,
where the permutation lists the target-image ranks of 0,1,2, the explicit
signed output is:

| ranks | H(012) |
|---|---|
| 012 | 0 |
| 021 | 012⊗12 |
| 102 | -01⊗012 |
| 120 | -02⊗012+012⊗12 |
| 201 | -01⊗012+012⊗02 |
| 210 | -02⊗012+012⊗12+012⊗01 |

The table is independently boundary-checked; it is not the construction's
input or a copied dense certificate.

## 3. Full projection law including all nonclosed input terms

Define the degree+1 map

    L_u=(u_*⊗Id)H_u T_u:C(Xtarget)→C(Xtarget)⊗C(Xsource).

There is an exact signed sheet identity

    (u_*⊗Id)Δ^u T_u=(Id⊗T_u)Δ_target.                 (4)

Indeed a signed lift of a target simplex and its target-ordered front/back
faces produces the ordinary target front with the signed lift of the back.
Each back-face lift extends uniquely to that simplex lift; the whole lift
and front reordering signs cancel, leaving precisely the back-face transfer
sign. Summing actual sheets proves (4), including periodic seams.
Equations (3)--(4) prove the native graded projection homotopy

    D_u:=(u_*⊗Id)Δ_source T_u-(Id⊗T_u)Δ_target
        =dL_u+L_u∂.                                  (5)

For a∈C^i(Xtarget), b∈C^j(Xsource), let
K_u(a,b)=(a⊗b)L_u, of degree i+j-1. Tensor pairing of (5) gives

    t_u(P_u a∪b)-a∪t_u b
      =δK_u(a,b)+K_u(δa,b)+(-1)^i K_u(a,δb).         (6)

Here P_u=u_*^* and t_u=T_u^*. There is no closed-input hypothesis in (6).
Degrees outside the realized C^0,C^1,C^2 are zero, not additional native
cells. For closed one-cochains, (6) reduces exactly to Theory338's law:
the reversing-edge formula in §2 gives

    K_u(a,b)=t_u(-I_u(e)(P_u a)(e)b(e)).              (7)

Thus the canonical closed (1,1) filler is preserved literally. The default
nonclosed (1,1) fixture has both differential-input terms nonzero, and its
raw defect is not δK. Dropping either term or changing the (-1)^i sign
fails an exact native-array check.

## 4. A genuine nonzero secondary tower residual

Define the two-stage degree+1 map and its difference from the direct map:

    L_path=(f_*⊗Id)L_g T_f+(Id⊗T_g)L_f,
    R=L_h-L_path.                                     (8)

Expanding (5) using the actual strict projection/transfer compositions gives
D_h=(f_*⊗Id)D_g T_f+(Id⊗T_g)D_f, hence

    dR+R∂=0.                                         (9)

On vertices R=0. On edges the least-target inversion identity of Theory338
gives R=0 coefficient by coefficient even for arbitrary input cochains;
equivalently the only edge bidegree is (1,1) and (7) obeys its strict tower
law. On a base triangle τ, R(τ) therefore is a degree-three cycle, with
only bidegrees (1,2),(2,1). It is supported on products τ×σ of actual
composite simplex lifts σ. No cross-sheet simplex is fabricated. Each
right-face lift extends uniquely to its whole σ, so support can be grouped
by genuine lift before applying the product-simplex contraction.

Set J=0 on degrees zero and one. On a triangle take its least base vertex
a and set J(τ)=h_{a,b}R(τ), for any corresponding lift vertex b; the right
cone summand is zero because R has positive left degree. The augmentation
term in (1) vanishes, so dJ(τ)=R(τ). Consequently

    R=dJ-J∂.                                         (10)

This is a native integral secondary homotopy, not an assumption that a
choice of primary fillers composes strictly. J has only bidegree (2,2).
For the default 3×4→6×4→6×8 tower, exactly one triangle column is nonzero:

    τ=[0,2,11], σ=[20,26,27], J(τ)=τ⊗σ,
    R(τ)=∂τ⊗σ+τ⊗∂σ.                                (11)

The six nonzero signed entries of (11) are an exact counterexample to full
graded strictness. The old strict canonical edge law remains true. With
S(a,b)=(a⊗b)J, pairing (10) gives the secondary cochain identity

    K_h(a,b)-K_path(a,b)
      =S(δa,b)+(-1)^i S(a,δb)-δS(a,b).               (12)

In the actual default (1,2) fixture this residual is zero on the first
23 base triangles and 8 on the last. It equals S(δa,b); it is not erased
because the (1,1) residual vanishes. Identity stages are strict controls.
This proves the secondary comparison for a single tower; it does not assert
an all-subgroup Mackey/Green package or coherence for arbitrary towers.

## 5. Literal runtime, validation and authority boundaries

`apoly/theory339_overlap.py` exposes fixture, analyze, receive_packet,
execute, certificate, _certificate and sparse local/cover/tower helpers.
The proposed executor is `graded-cover-homotopy`, with literal signature
`NativeGradedCoverInput-v1 -> NativeGradedCoverHomotopy`. Profiles are
graded-projection, closed11-compatibility and secondary-tower. Every profile
checks the same actual signed native maps and graded/secondary equations;
the closed profile additionally requires degree-one closed inputs.

Written geometry permits every M,N>=3 and positive stage sheet count.
Literal execution keeps each base axis in {3,4}, each stage sheet axis in
{1,2}, input degrees in {0,1,2}, and entered cell values in [-64,64].
Inputs must supply the unchanged actual three carrier models and every
guarded convention. Reconstruction rejects altered incidences, winding,
orientation, ordering, coefficients, bool/float lookalikes, unknown fields,
out-of-bound degrees/values and promotion claims. Outputs do not alias the
caller. Maps are rebuilt from sparse code and canonical column hashes;
compact receipts never copy huge dense chain/tensor arrays.

Ten tests independently reconstruct signed transfer from target integer
lifts, ordinary AW products and tensor boundaries. They test all six triangle
and two edge image permutations, every tensor face-pair contraction, all
nine graded input pairs with arbitrary nonclosed cochains, both necessary
differential terms, exact parent filler preservation, the actual nonzero
six-entry R and one-entry J, secondary signs, identity stages, unsigned and
wrong-Koszul hostile formulas, literal mutations, JSON round trips and
certificate size. Exact companion checks are bounded evidence; the proofs
above carry the all-parameter authority. No Lean claim is made for geometry.

The strongest near successor is a native three-stage coherence comparison
for these chosen J maps, retaining its associator rather than extrapolating
the old edge strictness; the all-subgroup/conjugation/double-coset receiver
needs genuinely new carriers. No algebraic cycle, Chow, complex variety,
solid/perfectoid comparison or standing hard gate is produced. Root alone
adjudicates atlas and grammar authority; all old evidence is unchanged.

## 6. Post-native source challenge and final bounded receipt

After the original proof/module/ten-test freeze, the read-only mirrored
challenge inspected Rezchikov2607.05360v1's AW nonsymmetry and complete
coend subdivision proof, and Porta--Shaul--Yekutieli1010.4386v5's explicit
normalized Čech DG multiplication. Source file/archive/metadata and exact
passage hashes, theorem guards and bounded independent pilots are recorded
in `theory339-corpus-overlap.md/json`. Two extra tests reconstruct the
ordinary AW edge symmetry failure, the two-open constant-restriction DG
pilot, and a finite discrete coend Fubini bijection. All twelve tests pass.
The unchanged native canonical certificate SHA-256 is
`db794beaf549f3ebe0fd66f3e9b571ed13c718931414046d91036fc7673e74d1`.
The source challenge changes no mathematical authority and no native maps.
