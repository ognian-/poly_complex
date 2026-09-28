# Work2 integral derived-regulator adapter: bounded source audit

This is an advisory source refinement, not a proof that the native T is
nonzero. Campaign baseline is `d4e7d57b680e3e63533b83b3830dd0bb9b1f069a`.
Primary-source consultation followed the root's frozen blind packet and
explicit clearance. The local corpus mirror was read-only.

## The exact remaining square

Put A_p=z^p_cube(point,2p-*) and S_p=z^p_Delta(point,2p-*). Let alpha_p be
the integral cubical/simplicial quasi-isomorphism in D(Z). The missing
compositional assertion is

    alpha_2 mu_cube
      = mu_Delta (alpha_1 tensor^L alpha_1)               (*)

as morphisms A_1 tensor^L A_1 -> S_2 in D(Z), where mu_cube is the actual
ordered cubical concatenation, and mu_Delta is the external product used
by the integral simplicial current-transform regulator. A sign convention
must be transported with the grading 2p-n; an overall sign in the final
order-two value would not change its nonvanishing. An arbitrary
quasi-isomorphism of underlying complexes does not assert (*).

If (*) is supplied, compose it with the verified simplicial regulator
product square, the affine-stabilization identifications below, and the
point Deligne model K_p=[Z -> C]. With the usual unit normalization
R_1([-1])=1/2 mod Z, this gives precisely the derived square in
`theory296-review-algebra.md`. That theorem then proves R_2(T)=1/2 mod Z.
No further literal branch-cut calculation is necessary. Without (*), the
current campaign proves only that conditional implication.

## What was verified from primary sources

Muxi Li, *Integral Regulators for Higher Chow Complexes*, SIGMA 14 (2018),
118, [published version](https://sigma-journal.com/2018/118/sigma18-118.pdf):
Theorems 2.6, 1.1 and 1.2 give integral cubical normalization and the
perturbed real-position comparison. Sections 5--7 retain integral current
data and establish compatibility of the perturbations by integral homotopy.
This validates the alternative direct route through normalization and
perturbed regulator evaluation. It does not, merely by citing those
theorems, instantiate the product square on the present secondary cycle.
The mirrored source digest is recorded in the JSON.

Paulo Lima-Filho, *Multiplicative properties of the current transform
regulator*, [arXiv:2307.03991v1](https://arxiv.org/pdf/2307.03991v1),
Theorem 3.6, pp.18--19: the exterior product on equidimensional simplicial
cycle complexes commutes with the integral Deligne current regulator up
to a natural chain homotopy. Formula (3.4) uses the signed shuffle pullbacks
under affine simplex-product isomorphisms; formula (3.3) fixes the Tate and
degree signs. The homotopy keeps the integral-current component. This is
stronger than its homology-ring corollaries 3.8--3.9, which alone would not
evaluate C tensor eta+eta tensor C. The parameter-dependent Deligne products
in Section 1.5 have the same homotopy class, allowing the asymmetric point
model used in the local calculation.

Pedro dos Santos, Robert Hardt and Paulo Lima-Filho, *Regulator maps for
Higher Chow groups via current transforms*,
[arXiv:1903.11541](https://arxiv.org/pdf/1903.11541), Theorem 1.4 and
Remark 1.5: the equidimensional inclusion is a quasi-isomorphism in the
codimension range p<=dim(X); higher weights are treated after affine
stabilization. Thus one cannot apply the equidimensional point complex
directly in positive weight: it is zero in the required relative dimension.
This restriction is real but has a specified repair, not a fatal obstruction.

Marc Levine, *Bloch's higher Chow groups revisited*, Astérisque 226 (1994),
235--320, [published paper](https://www.numdam.org/article/AST_1994__226__235_0.pdf),
Theorem 4.7, p.296: the mixed cubical/simplicial complex and its two
augmentations give an integral natural quasi-isomorphism. The exterior
product discussion in Section 5 and the double-cube comparison of Lemma 5.1
were also inspected. They do not supply an immediately verified statement
of (*) for the particular simplicial shuffle product above. In particular,
the rational product comparison in Corollary 5.5 cannot detect the present
two-torsion. No argument from rational agreement is admitted here.

## Affine stabilization closes the codimension issue

Let E_p(X)=z^p_eq,Delta(X,2p-*), and write j:E_p(X)->S_p(X) for inclusion.
For the two weight-one factors use X=A^1; for their weight-two product use
X=A^1 x A^1=A^2. Suslin's comparison in the stated range makes all these
j maps invertible in D(Z). Homotopy invariance makes pullback
S_p(point)->S_p(A^p) invertible. Hence the point simplicial external
product may be compared through the diagram

    E_1(A^1) tensor E_1(A^1)  --shuffle product--> E_2(A^2)
                 | j tensor j                              | j
    S_1(A^1) tensor S_1(A^1)  --exterior product--> S_2(A^2).

The equidimensional external product is admissible: relative dimensions
add, and the affine shuffle maps are isomorphisms. The bottom derived
product is the standard exterior product with this restriction. Flat
pullback from points commutes with external products before inversion.
In the Deligne receiver, affine pullback is likewise a quasi-isomorphism
and commutes with external products. One may therefore invert those
arrows in D(Z) and descend the simplicial regulator product square to a
point. The product-compatible inverses are not new arbitrary choices:
their compatibility follows by multiplying the commuting diagram by the
inverses. There is no need to provide individual moved representatives
for C and eta at this stage.

This closes the dimension guard for the simplicial route. It does not
identify the actual cubical concatenation with that derived simplicial
external product, which is exactly (*).

## Bounded lead and rejected shortcuts

A primary 2018
[Lima-Filho conference abstract](https://enjim.matem.unam.mx/videos/todos-los-videos/2018/marzo-2018/segundo-congreso-nacional-de-geometria-algebraica-marzo-2018/revisiting-the-cubival-vs-simplicial-approaches-to-higher-chow-groups)
announces a natural cubical/simplicial isomorphism of lax monoidal functors
in the derived category, using Suslin equidimensionality. That would be an
exactly matched reopening source. The abstract was found, but its full
proof or a theorem-bearing manuscript was not verified in this bounded
audit. The announcement is a lead, not evidence that (*) has been checked.

The likely elementary construction uses signed simplex triangulations of
cubes and permutation-shuffle decomposition. A raw triangulation pullback
need not preserve all face-admissible cycles: simplex faces introduce
conditions beyond cubical faces. Thus a proof must supply its integral
equidimensional/moving comparison and then the product compatibility; a
formal permutation identity alone is not enough. Likewise, a rational
alternating regulator or rational source-coherence comparison erases the
target half-period and cannot settle this case.

Final classification: the target calculation and derived implication are
proved; the integral simplicial product theorem is source-verified; the
affine-stabilization passage is reconstructed; (*) is a named unverified
integral native-adapter obligation. Actual [T]=0 versus order two, and the
corresponding native W question, remain unresolved in this packet.
