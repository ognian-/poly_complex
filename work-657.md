# Work 657 — Residual-transfer representation charter

Status: complete. Date: 2026-09-01.

The successor to Theory 45 asks a deliberately narrower question than
"is residual transfer universal?":

> In which declared categories is every symmetry-equivariant linear operator
> uniquely represented by convolution or by a weighted residual
> correspondence?

The target begins with the regular representation identity

\[
\operatorname{End}_G(k[G])\cong k[G]^{\mathrm{op}},
\]

then tests whether it survives removal of a basepoint, passage to action
groupoids, inverse limits, chain complexes, and the project's separate
lineages.  Fourier diagonalization, self-duality, a distinguished quadratic
kernel, and measure are four further structures—not synonyms for the
commutant theorem.

## Universality ladder

The campaign freezes nine independently falsifiable levels:

1. **U0 typed:** the category and observables are declared;
2. **U1 representation:** equivariant operators are unique kernels;
3. **U2 spectral:** abelian kernels diagonalize on the separate dual;
4. **U3 internal:** a source pairing identifies the dual with the residual;
5. **U4 correspondence:** weighted spans linearize and compose;
6. **U5 groupoid:** inertia-aware transfer respects the declared equivalence;
7. **U6 limit:** compatible finite transfers act on cylinder observables;
8. **U7 derived:** degreewise transfers form coefficient-natural chain maps;
9. **U8 lineage:** a typed adapter or an explicit obstruction is supplied.

Failure at one level does not erase the lower levels. In particular,
nonabelian block spectra may replace scalar characters, and an incomplete
analytic limit does not invalidate an exact finite transfer.

## Frozen search surface

Works 657–671 use cyclic orders 2 through 16, all generated finite abelian
controls of order at most 32, span objects of size at most 5, coefficients in
\(\{-2,-1,0,1,2\}\), the nonabelian controls \(S_3,D_8,Q_8\), cyclic
2- and 3-power towers through depth 6, and rank-at-most-two derived controls.
The literal grammar contains no candidate, score, target property, or
universality label.

The principal hostile controls are non-equivariant matrices, degenerate
pairings, arbitrary kernels masquerading as source-selected ones, missing
span multiplicities, orbit-set collapse, non-cartesian base-change squares,
incompatible inverse systems, and degreewise operators that do not commute
with a differential.

## External boundary

The finite theorem will be reconstructed directly. The larger comparison is
grounded by existing results that classify equivariant maps using convolution
kernels, linearize spans of groupoids, and compare groupoid representations
with convolution-algebra modules:

- [equivariant kernels on homogeneous spaces](https://arxiv.org/abs/1811.02017);
- [groupoids and spans as linear operators](https://arxiv.org/abs/0908.4305);
- [groupoid representations and convolution algebras](https://arxiv.org/abs/0806.1832);
- [Morita equivalence for groupoid algebras](https://arxiv.org/abs/1311.3701).

These sources motivate gates; they do not automatically prove the project's
typed adapters.

The executable charter is
[`apoly/residual_transfer_representation_charter.py`](apoly/residual_transfer_representation_charter.py).
Its frozen evidence is
[`evidence/residual-transfer-representation-charter-v1.json`](evidence/residual-transfer-representation-charter-v1.json).

> **Freeze evidence, not ontology.**
