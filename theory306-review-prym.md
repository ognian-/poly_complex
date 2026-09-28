# Theory306 — independent skeptical review of the five-boundary Prym claim

Advisory receiver-local and source-applicability review. Baseline
`7167b0488ef73250facf822c724368dd04055ffe`; automatic promotions are zero.
The reviewer did not author the Prym construction, edit its files, modify
the corpus mirror, or change the atlas. Main-agent adjudication is separate.

## Verdict and authority

No blocking mathematical counterexample or missing good-fibration clause
was found. The all-A1 conclusion is supported by the local deformation,
normalization, character, and monodromy arguments, provided the fixed-family
local-to-global deformation step is read in the precise sense explained
below. This is a substantive receiver-local proof using standard deformation
theory, Picard–Lefschetz, and the decomposition theorem. It is not a consequence
of the eight arithmetic tests alone.

The ensuing Chow projector and multiplicative perverse-filtration conclusions
remain applications of the pinned source theorem, not independently proved
Fourier statements. Complex coefficients, the whole norm kernel, and the
stack quotient at the boundary must stay in the admitted claim.

## 1. Source clauses actually inspected

Read-only inspection of the pinned `2609.31604v1/source/main.tex` verified
the compactified norm-kernel definition, norm-product finite-etale cover,
Gamma action and Weil labeling, good-fibration definition, parabolic
normalization construction, and the main relative-Chow theorem. The source
requires smooth total M and IB, flat inertia over IB, characterwise full
support on the corresponding B_gamma with delta/codimension inequality,
and generic nodality. The generic Hitchin criterion has stronger twisting
degree hypotheses and is correctly not used.

I separately reopened the primary
[Casalaina-Martin–Kass–Viviani paper](https://arxiv.org/pdf/1107.4166v3),
checking Section3.2.1, Definition3.11, Lemma3.14, Corollary3.17, and the
scalar-automorphism discussion. They supply the local module-pair model and
global deformation framework cited by the packet. No PDF was saved and no
mirror file was written. The universal coarse-moduli result with an
automorphism-free-curve hypothesis is not the result used here.

## 2. The fixed-family deformation adapter

This was the highest-risk step. Separate formal smoothness of the two maps
from global pair deformations to local pair deformations, and from global
curve deformations to local curve deformations, would not by itself prove
smoothness after fixing this particular curve family. One must use the
relative local-to-global problem: the curve deformation is prescribed, and
compatible local sheaf deformations are to be glued on that curve.

Here that problem has the required formal smoothness. Away from the one
node the sheaf is locally free. Its positive local Ext sheaves are therefore
supported at that node, so their H1 groups vanish; H2(End F) also vanishes on
the curve. The local-to-global obstruction sequence leaves no global gluing
obstruction once the local module and fixed curve lift are supplied. The
remaining locally trivial tangent directions are H1(End F)=H1(O_Y), of
dimension3. Rank-one torsion-free sheaves on this integral curve have only
scalar global automorphisms; scalar multiplication extends to every
deformation and does not quotient these parameters by a nontrivial action.
Curve involutions are not divided out in the relative compactified Jacobian
of the specified family.

Consequently the relevant completed local model is indeed

    C[[t,u,v,w1,w2,w3]]/(uv-t),

after the permitted unramified change of smoothing coordinate. The derivative
-5*zeta^4 is a unit, so eliminating t proves total compactified-Jacobian
smoothness. The locally free relative Picard locus is smooth because its
curve-sheaf obstruction H2 is zero. The finite-etale norm-product cover then
transports smoothness to the three-dimensional total M.

The author was asked to make this relative gluing step explicit in the main
proof; it is a clarification of a valid argument, not a discovered singular
counterexample. Ramified replacement t=s^m would genuinely destroy the
conclusion: uv=s^m is singular for m>1.

## 3. Central normalization, norm, and nontrivial gluing

The inherited cover is global, finite-flat, projective over A1, and has
exactly one node at each of the five specified parameters. The normalized
cover is the connected etale double cover associated to eta=O(P_zeta-infty).
Its whole norm kernel has two elliptic components. Omitting one would not
produce the actual compactified norm kernel.

The determinant normalization is consistent: for A of degree-1 on Y,
Nm_X(nu_*A)=Nm_Y(A) tensor O(P_zeta). Taking the length-one quotient defining
the parabolic module removes precisely this O(P_zeta) factor. Thus the
normalization really consists of two P1-bundles over the two components of
ker Nm_Y, with the two stated elliptic double curves.

The component claim for O(p-q) is correct, including its integral issue.
The image of H1(Y,Z) in H1(C,Z) is the index-two subgroup of even cover
monodromy. A path between the two lifts p,q projects to an odd-monodromy
loop; its Abel–Jacobi norm period therefore records the nonzero component.
The two ruled components are glued into the two-edge cycle, not self-glued
separately.

The same period calculation correctly labels Gamma's component permutation
by the Weil character chi_eta. Tensoring does not interchange the branch
labels p and q. Hence a component switch rotates the oriented two-edge
cycle, rather than reflecting it; its graph-H1 action is trivial. This
distinction is necessary for the later support calculation.

## 4. Fixed loci and flat inertia

The original cover algebra still proves c*alpha nontrivial on the nodal
curve for every nonzero alpha in Gamma. Thus there are no locally free
fixed points. A non-locally-free sheaf nu_*A is fixed precisely when q_C*alpha
is trivial, giving alpha in {1,eta}. For eta the entire double locus is
fixed pointwise, and no other points are fixed. Smoothness of the total M
in characteristic zero makes its finite-order fixed scheme smooth, so the
set-theoretic description introduces no unaccounted nilpotent thickening.

The five eta classes are distinct. IB is A1 disjoint-union five reduced
points; the other sectors are empty and vacuous. Every fibre of M has pure
dimension2. Smooth total M over a regular curve then gives flatness: no
component can be vertical, and the base parameter is a nonzerodivisor. This
descends to [M/Gamma]. Each other inertia sector [D/Gamma] is flat over its
point. Its order-two stabilizer is retained; the action there is not free.

## 5. Character cohomology and full supports

The normalization exact sequence is valid here because every double curve
has two globally labeled branches. Each Poincare restriction on an elliptic
component has degree zero, so the projective-bundle fibre class restricts
to zero in cohomology on both distinguished sections. There is no omitted
degree-two correction to the branch-difference map. All translations on
the elliptic bases act trivially on their cohomology.

I independently reconstructed the equivariant kernel/cokernel calculation.
The difference matrix is I-swap: its trivial-character part vanishes and
its sign-character part is invertible. The fibre-class summands have zero
restriction. The resulting central dimensions are exactly

    trivial: (1,3,4,3,1),   chi_eta: (0,0,1,2,1).

The total top cohomology has dimension2, as the two irreducible surface
components require; H0 has dimension1, as the cyclic gluing requires.
These are useful independent topology checks. The extra character has the
degree-two shift and fibre Tate twist, not unshifted elliptic cohomology.

The node's vanishing cycle is nonzero because the node is nonseparating.
The deck involution exchanges its branches and negates that cycle. Hence it
lies in the Prym summand. The restricted symplectic pairing on that summand
is nondegenerate over Q, so its Picard–Lefschetz operator remains nonzero of
rank1; it cannot disappear upon passing from Jacobian to Prym. Exterior
monodromy invariants have dimensions (1,3,4,3,1).

On a smooth complex curve, the stated convention IC(L)=j_*L[1] gives these
invariants, not generic ranks, as the relevant stalks. The degree shifts
IC(L_k)[-k-1] in the unshifted pushforward are correct. The decomposition
theorem applies to the projective map from smooth total M, even though A1
is not proper. Finite-character decomposition can be made compatible with
the splitting. Matching every trivial-character stalk dimension rules out
all trivial-character point summands, because direct summands add
nonnegative dimensions degree by degree. The remaining chi_eta complex
has only its corresponding point support; its shifted elliptic cohomology
is exactly the claimed one. This is not circular use of the desired Prym
support theorem.

The delta equalities and generic nodality are then verified on every
nonempty sector. Thus all three good-fibration clauses are paid. The
source-scoped projector consequence follows with its existing coefficient
and Todd/inertia conventions; no rational descent or multiplicative Chow
splitting follows.

## 6. Execution, pins, and limits

All8 provided tests passed in0.017s under the audited `apoly-audit4` Python
through `glibc-local-run`, with bytecode disabled and absolute PYTHONPATH.
Separate exact SymPy checks verified the branch-difference character
kernel/cokernel dimensions, the derivative inverse modulo zeta^5-1, and
smooth versus ramified uv=t^m charts. These validate finite shadows only;
none constructs a compactified Jacobian or proves the decomposition theorem.

Initial reviewed SHA256 values:

| Target | SHA256 |
|---|---|
| theory306-prym.md | 932f320f071536202b75ef97d604543a78618e016fde7b247c56a69efc4a3947 |
| theory306-prym.json | 9a254b2df56ec2431f0648d3bd6ac58614f828dd68ef3012f3f1e4121b505291 |
| apoly/theory306_prym.py | 059478f9715bd637b469a855948358e93cf5f3e0163791bd026eeae91add4cfd |
| apoly/test_theory306_prym.py | 87e46c6371a551d35055b21b8dd04dfe0ad8ac28dc69b942b780cf092fd4bc5a |
| 2609.31604v1/source/main.tex | 24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8 |

The primary CMKV PDF was inspected online rather than redownloaded for a
digest replay. Its versioned URL and the author's recorded digest remain
the provenance; this review independently checked its relevant statements.
The inherited Theory305 cover construction and review were also read as
necessary dependencies, not replayed as an unrelated trust ritual.

No unresolved fatal gap remains in the stated characteristic-zero all-A1
receiver. Full source-theorem reconstruction, formal kernel verification,
rational Chow descent, other Prym families, and any octic or standing-Hodge
comparison remain outside this approval.

## Post-review clarification

The author added the requested fixed-curve fibre-product deformation argument
to Section1, explicitly distinguishing it from separate smoothness of the
unrestricted maps and naming both obstruction groups and the three tangent
directions. I reread that addition; it resolves the presentation concern
without changing the theorem or finite calculations. The revised proof
SHA256 is `293674d0c7e392d3e33fdbe3f7f85e85705e9705885077bd3f2cd0a68b1cd6bf`.
The initial hashes above are preserved as the historical review targets.
