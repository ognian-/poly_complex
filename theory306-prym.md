# Theory306 — the five nodal Prym boundaries

Advisory receiver-local reconstruction, pending independent/main review.
Baseline `7167b0488ef73250facf822c724368dd04055ffe`.
`automatic_promotions = 0`. The frozen blind packet is unchanged.

## Claim and scope

Over the **actual base** `B=A1_C`, take the finite-flat double cover of the
fixed smooth projective genus-two curve `C: y²=x⁵-1` defined by

    O_(C×B) ⊕ O_C(-∞),   multiplication by x-a,
    X_a: y²=(z²+a)⁵-1,   x=z²+a.

Let `M=Nm^(-1)(O_C) ⊂ Jbar^0(X/B)` be the **whole** degree-zero norm kernel,
not just its identity component, and `Gamma=J(C)[2]`. The reconstruction
below verifies all clauses of the good-fibration definition of the pinned
2609.31604v1 source for this all-A1 receiver. It uses source-verified local
deformation theory and standard Picard–Lefschetz and decomposition theorems;
it does not prove those foundations anew.

The new content is the boundary certificate: smooth total M, flat inertia
over its correctly stratified base, and characterwise full supports. The
source's Fourier/Chow-projector theorem can then be applied, **as a separate
source-scoped consequence**. This is not a generic-family argument, rational
Chow descent, multiplicative splitting, octic/Prym map, general Hodge result,
or formally verified moduli theorem.

## 1. Sources, and the local prerequisite that was actually checked

The mirrored 2609.31604v1 `main.tex` has SHA256
`24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8`.
Its definition is at lines 1096–1167; norm-product finite étale cover at
1114–1117; parabolic-module normalization at 1725–1758; Chow theorem at
1351–1362. The generic Hitchin criterion at 1185–1186 is **not** used:
our cover line bundle is `O_C(∞)`, of degree one, neither `K_C` nor of
degree at least `2g=4`.

The missing local theorem was absent from the mirror. At the main agent's
direction, the primary [Casalaina-Martin–Kass–Viviani paper,
arXiv:1107.4166v3](https://arxiv.org/pdf/1107.4166v3) was inspected online;
no mirror file was written. PDF SHA256:
`5caa0457f0ffc369b10e0c18342901c5840782e310284ec7b75e93704ac9e2f2`.
Definition 3.11 and Lemma 3.14 give the node/sheaf miniversal ring
`k[[t,u,v]]/(uv-t)`; Section 3.2.1 and Corollary 3.17 give the smooth
global-to-local factors. These are on PDF pages 16–17 (one-based).
The local module has generators e,f and relations `y e=-u f`, `x f=-v e`
over `xy=t`. We use deformation functors of a **fixed family**, not their
universal coarse-moduli theorem requiring an automorphism-free curve.
Our curves have involutions. Rank-one torsion-free sheaves on an integral
curve are simple, with only scalar automorphisms; scalars act trivially on
their deformation parameters. Smooth global directions in the fixed-curve
problem have tangent `H1(End F)=H1(O_Y)` and dimension three at the node.
The relative local-to-global map is from deformations of F on the
**prescribed deformation of X** to deformations of its node module on that
same prescribed local curve. Its remaining gluing obstruction groups are
`H2(End F)` and `H1(sheaf-Ext1(F,F))`. The first vanishes on a curve; the
second vanishes because the Ext1 sheaf is supported at the node. The
remaining global tangent space is `H1(End F)`, of dimension three.
Thus this relative map is formally smooth and base change to the prescribed
smoothing gives `C[[t,u,v,w1,w2,w3]]/(uv-t)` at a non-locally-free sheaf.
Separate smoothness of the two unrestricted deformation maps alone would
not justify this base change; the relative gluing argument is essential.

## 2. Transverse smoothing and total smoothness

Prior Theory305 proved the global finite-flat construction, projectivity,
integral fibres, two infinity sections and exactly five singular parameters
`a=ζ`, `ζ⁵=1`. We use those as inherited inputs, not repeated trust checks.
At such a parameter put `t=a-ζ`. For

    F(y,z,a)=y²-(z²+a)⁵+1,

the node has nondegenerate quadratic part `y²-5ζ⁴z²`, and

    ∂F/∂a (0,0,ζ) = -5ζ⁴ != 0.

The smoothing parameter is consequently a uniformizer: analytically or
formally the family is `xy=t'` with `t'=t·unit`. No ramified base change
`t=s^m`, `m>1`, is being hidden. In `C[ζ]/(ζ⁵-1)`, the displayed derivative
has inverse `-ζ/5`.

The local chart in Section 1 eliminates `t'`, proving smoothness of the
five-dimensional total relative compactified Jacobian at every boundary
sheaf. The locally free locus is the relative Picard locus and is smooth
over B. Hence the total compactified Jacobian is smooth everywhere.

For completeness, norm equivariance gives an explicit pullback square:
after base change of `Nm:Jbar -> J(C)×B` by `[2]:J(C)->J(C)`, the resulting
space is `J(C)×M`, via `(lambda,F) -> (lambda,F⊗c*lambda)`.
This is finite étale in characteristic zero, so `J(C)×M` is smooth and
therefore M is smooth, of dimension three. Equivalently this is the source
norm-product cover at lines 1114–1117. This proves **total** smoothness, not
smoothness of `M->B`; its nodal fibres are singular.

## 3. The actual nodal compactified Prym, not only a fixed sheaf

Fix ζ. Write `Y -> X_ζ` for normalization, with the node preimages p,q,
and `q_C:Y->C` for the connected étale double cover determined by
`eta=O_C(P_ζ-∞)`. The normalization Y has genus three. Put

    K = ker(Nm_Y:J(Y)->J(C)) = E0 ⊔ E1,

where each component is a torsor for the elliptic curve `E=K^0`. Two
components follow from duality with `ker(q_C*)={1,eta}`. This is the whole
kernel; replacing it with E would lose the very boundary character at issue.

The source parabolic-module construction, specialized to one node over a
point, gives a finite normalization map

    R = P(P_p ⊕ P_q)|_K = R0 ⊔ R1  -> M_ζ.

Here P is a normalized Poincare line bundle on `Y×J(Y)`; each Ri is a
P1-bundle over Ei. A point `(L, L_p⊕L_q -> V)` is sent to
`ker(ν_*L -> V_node)`. If the quotient is evaluation at p or q, the images
are respectively `ν_*(L(-p))` or `ν_*(L(-q))`.

The norm guard can be checked without notation conventions. Since
`det(q_C*O_Y)=eta` and `det(c_*O_X)=O_C(-∞)`,

    Nm_X(ν_*A) = Nm_Y(A) ⊗ O_C(P_ζ)

for `deg A=-1`. Subtracting the one-dimensional quotient at the node gives
`Nm_X(ker(ν_*L -> V))=Nm_Y(L)` for `deg L=0`. Thus the normalization base
is exactly K, and the double locus is the two-component elliptic torsor

    D = {A in Pic^(-1)(Y): Nm_Y(A)=O_C(-P_ζ)}.

The section identifications are translations by `O_Y(p-q)` (or its
inverse). That class is in the **other** component of K. One direct proof
uses the period description: choose a path from q to p. Its projection is
a closed loop on C with odd monodromy in the étale double cover. The norm
of its Abel–Jacobi integral is the period of that loop, which is nonzero
in `H1(C,Z)/q_C*H1(Y,Z)=Z/2`. Hence its norm-kernel component is nonzero.
The two ruled surfaces are therefore joined along two elliptic double
curves in a cycle, not two disjoint self-glued surfaces.

## 4. Gamma action and the Weil character

Let χ_eta(α)=e2(eta,α) for `α in Gamma`. In the Jacobian period lattice,
represent α by `lambda/2`. The norm of a lift of `q_C*α` is the integral
period lambda. Its component in K is therefore lambda modulo
`q_C*H1(Y,Z)`. That latter subgroup consists exactly of the classes with
even cover monodromy: a loop lifts closed precisely when its eta-value is
zero. Consequently the permutation of the two components by α is exactly
χ_eta, under the standard principal-polarization identification defining
the Weil pairing. This is not a guessed character label.

Gamma acts on Ri by translation on its elliptic base and a fibrewise
projective-linear map. It preserves the labels p,q of the two distinguished
sections. On the oriented two-edge dual graph, a component switch is a
rotation, not a reflection; its action on the graph's H1 is trivial.
Translations act trivially on elliptic cohomology. The two Poincare
restrictions have degree zero on E, so after tensoring their ratio lies
in Pic0(E). The P1-bundle has a rational fibre class whose restriction to
both sections is zero. Therefore all the maps below preserve these stated
cohomological decompositions; no unknown Chern-class correction remains.

This also identifies the fixed loci. On the locally free part, the old
projection-formula proof shows `c*alpha` is nontrivial for nonzero α, so
translation has no fixed point. On D, `ν_*A` is fixed iff `q_C*alpha` is
trivial, hence iff `alpha in {1,eta}`. The nonidentity eta-fixed locus is
exactly D, pointwise. It is smooth. Alternatively, fixed loci of finite
groups acting on a smooth characteristic-zero variety are smooth, so this
description has no hidden nilpotent thickening. Its image is the reduced
point ζ. The five eta classes are distinct.

Thus

    B_1=A1,   B_etaζ={ζ} for ζ⁵=1,
    B_gamma=empty for the other ten nonidentity gamma.

`IB=A1 ⊔ (five points)` is smooth. Every fibre of M/B is pure dimension
two (the smooth fibres and the two ruled components above); smooth total
M and regular one-dimensional B give flatness. It descends to `[M/Gamma]`.
Each nonidentity inertia sector `[D/Gamma]` is flat over its point. These
are stack quotients with stabilizer `{1,eta}`, **not** free-action scheme
quotients. This pays the entire first good-fibration clause.

## 5. Normalization cohomology, with its equivariant differential

Use complex coefficients. The normalization and double locus give

    0 -> C_(Mζ) -> n_* C_R -> C_D -> 0.

The last arrow is the difference of the two branches. Identify the
cohomology of each elliptic torsor with `V^k=H^k(E,C)`. On the base
summands of the two ruled components the induced map is

    D = [[1,-1],[-1,1]] : V^k⊗C² -> V^k⊗C².

On fibre-class summands `V^(k-2)⊗C²` it is zero. Tensoring by Gamma swaps
the two copies according to χ_eta. D commutes with that swap. Its kernel
and cokernel are both the trivial diagonal representation; on the sign
representation it is multiplication by two. The long exact sequence then
gives, as Gamma representations (a noncanonical splitting is enough),

    H^k(Mζ,C) = V^k ⊕ V^(k-1) ⊕ V^(k-2)⊗(1 ⊕ χ_eta).

Finite-group representations over C are semisimple, so extension choices
cannot alter this identity. In degrees `k=0,1,2,3,4` this reads:

| Sector | Dimensions |
|---|---|
| Total central fibre | 1, 3, 5, 5, 2 |
| Trivial Gamma character | 1, 3, 4, 3, 1 |
| χ_eta | 0, 0, 1, 2, 1 |
| Every other character | 0, 0, 0, 0, 0 |

The extra summand is `H^(k-2)(E)`; in Hodge notation it carries the fibre
Tate twist `(-1)`. Its cohomological shift must not be suppressed.

## 6. Nearby monodromy and full supports: no circular use of the Prym theorem

Let `j:B°=A1\{ζ:ζ⁵=1}->B` and `L_k=R^k pi_*C|_(B°)`. Smooth fibres
are abelian surfaces, so `L_k=exterior^k L_1`, with `rank L_1=4`.
The one node is nonseparating on X_ζ. Its vanishing cycle is anti-invariant
under the covering involution: locally that involution interchanges the
two node branches and reverses the vanishing circle. It therefore lies in
the Prym summand, not in the constant `H1(C)` summand. Picard–Lefschetz
gives a nonzero rank-one nilpotent N on the four-dimensional Prym H1,
with `N²=0`. In a rational basis the monodromy is a transvection; the
possible integral polarization coefficient does not change its invariant
dimensions. On the exterior powers these are

    dim ker(T_k-1) = (1,3,4,3,1).

This computation is checked independently by exterior-power matrices in
`apoly/theory306_prym.py`. Gamma acts trivially on every L_k because its
action on smooth Pryms is by translations.

Now use the decomposition theorem for the projective map from the smooth
threefold M. With the convention `IC_B(L)=j_*L[1]` on this smooth complex
curve, the full-support contribution to the **unshifted** complex
`Rpi_*C_M` is

    direct-sum_(k=0)^4 IC_B(L_k)[-k-1].

At ζ its degree-k stalk has dimension `dim ker(T_k-1)`, not the rank of
L_k. All remaining simple summands are shifted skyscrapers at the five
points. The decomposition can be made Gamma-equivariant by semisimplicity
and averaging; equivalently apply the character idempotents to the
semisimple perverse cohomology and choose equivariant splittings.

The trivial-character central stalk dimensions in Section 5 equal the
full-support contribution in **every degree**. A direct-sum skyscraper
would add a nonnegative dimension in some degree. None is possible.
This proves trivial-character full support B without assuming the desired
Prym good-fibration theorem or a generic Hitchin support theorem.

Every nontrivial-character complex vanishes on B°. Section 5 identifies
its only possible nonzero stalk: χ_etaζ is supported at its own ζ, with
dimensions 1,2,1 in degrees 2,3,4. At other boundary points that character
does not occur. A complex with finite support is a direct sum of shifted
point vector spaces; all its nonzero perverse constituents have full
support on that point. More precisely, noncanonically as constructible
complexes,

    (Rpi_*C_M)_χ_etaζ = i_ζ* RΓ(E_ζ,C)[-2],

with Tate twist `(-1)` if Hodge structures are retained. The ten remaining
nontrivial sectors vanish, consistently with their empty B_gamma. This
proves the **exact source-required character matching**, not merely that
some unspecified characters have finite support.

Finally `delta(B)=0=codim(B)` and `delta({ζ})=1=codim({ζ})`. Curves over
the open sector are smooth, and over each point sector have one node.
Clauses (2) and (3) of good compactified Prym fibration are paid.

## 7. Application, hostile controls and remaining debt

Receiver-local conclusion: the stated all-A1 compactified norm-kernel
family is a good compactified Prym fibration. The proof is advisory until
main adjudication and independent review; computations only check its
finite linear and coefficient shadows.

Subject to the pinned source theorem at lines 1351–1362, its
Todd/inertia-corrected correspondences are complex relative Chow
projectors realizing characterwise perverse truncations; the perverse
filtration is multiplicative. The identity sector has `(b,h)=(1,2)`;
the five point sectors have `(b_gamma,h_gamma,d_gamma)=(0,1,1)`.
The primary theorem, not this calculation, supplies the algebraic
correspondences and Fourier vanishing. The source's complex-valued
correspondence convention is at 1040–1042. No rational descent is inferred
from a Q symbol in its realization statement.

Hostile controls retained or added:

- Replace the smoothing by `t=s^m`, `m>1`: the local module chart becomes
  `uv=s^m`, singular at the origin. A smooth generic curve family alone
  does not pay total-M smoothness.
- Omit E1 or pretend the gluing shift preserves components: the dual graph
  and character cohomology change, invalidating the support proof.
- Forget χ_eta and use total Betti numbers: central excess 1,2,1 in
  degrees 2,3,4 is real, but is nontrivial-character, not a failure of
  identity full support.
- Replace Picard–Lefschetz monodromy by the identity: invariant dimensions
  become 1,4,6,4,1 and the equality test fails.
- Take characteristic two or integral coefficients in the representation
  splitting: division by two and finite-character projectors need new
  arguments. They are not part of this certificate.

Still unpaid: rational Chow descent, canonical splitting beyond the stated
projectors, general compactified-Prym families, positive characteristic,
an octic correspondence, standing Hodge full span and all fifteen standing
benchmark outputs. None is discharged here.
