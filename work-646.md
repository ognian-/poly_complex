# Work 646 — Discriminant duality and intrinsic characters

The finite residual groups now split into two sharply different classes:
those that merely have an abstract Pontryagin dual, and those whose source
mathematics canonically identifies the group with that dual.

For a nondegenerate even integral lattice \(L\) with Gram matrix \(G\),

\[
A_L=L^\vee/L\cong\operatorname{coker}G,
\qquad |A_L|=|\det G|.
\]

The lattice pairing descends to

\[
\boxed{
b_L(x,y)=x^{\mathsf T}G^{-1}y\pmod{\mathbb Z},}
\]

and the bounded panel verifies that it is perfect.  Hence

\[
A_L\xrightarrow{\sim}\widehat{A_L},
\qquad
x\longmapsto\bigl(y\mapsto e^{2\pi i b_L(x,y)}\bigr)
\]

is source-derived, not chosen after observing a Fourier coefficient.

Evenness supplies the quadratic refinement

\[
q_L(x)=x^{\mathsf T}G^{-1}x\pmod{2\mathbb Z},
\qquad
q_L(x+y)-q_L(x)-q_L(y)=2b_L(x,y).
\]

Every well-definedness, nondegeneracy, and polarization identity is checked
exactly for all positive-definite binary even Gram matrices with diagonal
entries in \(\{2,4,6,8\}\) and off-diagonal entry in \([-4,4]\).

The abstract finite group is not enough.  The archive finds two lattices
with identical Smith torsion groups but different quadratic-value
histograms, proving that the quadratic refinement is additional structure.

This establishes a precise boundary across the unified lineages:

| source | finite residual | intrinsic self-pairing? |
|---|---|---|
| even lattice | \(L^\vee/L\) | yes, from the lattice form |
| integral ETP | torsion \(H_2\) or \(H_1[N]\) | not for a generic chain complex |
| rank-one \(X_A\) | cyclic pinch-difference group | only a presentation pairing until topology supplies naturality |

Thus group isomorphism cannot transport a natural weight by itself.  It can
transport one only after a pairing-preserving adapter has been proved.

The construction follows the discriminant-form framework introduced by
[Nikulin](https://doi.org/10.1070/IM1980v014n01ABEH001060), while the finite
panel is computed directly in
[`apoly/discriminant_duality.py`](apoly/discriminant_duality.py).  Its frozen
archive is
[`evidence/discriminant-duality-v1.json`](evidence/discriminant-duality-v1.json).

> **Freeze evidence, not ontology.**
