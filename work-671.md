# Work 671 — Theory 46 publication and campaign seal

Status: complete. Date: 2026-09-01.

Works 657–670 have reached a coherent publication boundary. The campaign's
central result is the finite orbital representation theorem:

\[
\boxed{
\operatorname{Hom}_H(R[X],R[Y])
\cong R^{H\backslash(Y\times X)}.}
\]

Every symmetry-compatible linear map between finite permutation modules is
a unique kernel on the diagonal orbitals. Regular convolution is its
free-transitive specialization, not the whole theorem.

## Published synthesis

[`theory-46.md`](theory-46.md) develops four exact lifts of the orbital core:

1. equivariant weighted correspondences present it after quotient by
   fibrewise total weights;
2. finite folds, cartesian base change, path composition, and trace are its
   push-pull operations;
3. compatible regular kernels give the profinite cylinder commutant; and
4. cross-degree orbitals give the equivariant endomorphism dg algebra, whose
   $H^0$ is chain transfer modulo homotopy.

The fourth is the strongest new object-per-dimension result:

\[
\operatorname{End}_H^r(C)
\cong\prod_nR^{H\backslash(X_{n+r}\times X_n)},
\qquad
\delta\phi=d\phi-(-1)^r\phi d.
\]

Objects in each dimension carry their own residual module; incidence is a
degree-shifted transfer; valid operations are cycles; and higher-degree
kernels witness homotopy and coherence.

The publication also records the lineage consequences:

- the $X_A$ relative observer is the complete orbital algebra
  $\mathbb C[Q]^U$ for the declared affine envelope;
- root-cover monodromy is an intrinsic regular transfer, while logarithmic
  EML retains an infinite-deck completion problem;
- the quadratic lattice transfer, Fourier spectrum, and phase operator form
  one projective finite Weil package;
- that package factors through Gram/discriminant data and cannot resolve
  fixed-Gram embedding collisions;
- finite path folds yield exact transfer powers, closed traces, and formal
  dynamical zeta after a transition is supplied;
- ETP gains coefficient-natural orbital chain transfer but not an automatic
  perfect pairing or quadratic refinement;
- groupoid equivalence retains convolution at the Morita level, distinct
  from literal orbital coordinates.

The conceptual correction is

\[
\boxed{
\text{representation universality}
\ne
\text{source selection of a preferred transfer}.}
\]

The orbital theorem solves the first problem in its declared linear
category. Geometry, arithmetic, branching, metrics, measures, or dynamics
must solve the second.

[`theorem-ledger-46.json`](theorem-ledger-46.json) contains 38
dependency-linked records. [`residual-transfer-representation-atlas.md`](residual-transfer-representation-atlas.md)
is the compact theorem, lineage, evidence, and reopening map. The living
synthesis is integrated into [`typed-complex.md`](typed-complex.md) and
[`operation-fold-geometry.md`](operation-fold-geometry.md).

## Evidence boundary

| stage | sealed result |
|---|---:|
| universality levels | 9 |
| candidate-free typed families | 23 |
| literal panels | 2,531 |
| property-query routes | 13 |
| representation-complete routes | 9 |
| proved reflective constructors | 35 |
| candidate-only constructors | 8 |
| promoted typed routes | 19 |
| theorem parts / explicit boundaries | 32 / 32 |
| adversarial attacks | 192 / 192 |
| independent clean-room checks | 79 / 79 |
| historical Work replays | 0 |

The campaign evidence includes 613,743 finite regular equivariance checks,
614,983 torsor coordinate comparisons, 118,595 Fourier spectral checks,
118,595 convolution matrix coefficients, 192 cartesian and 192 hostile
noncartesian base-change squares, 546 action groupoids, complete matrix blocks
for $S_3,D_8,Q_8$, 210 profinite kernel bonds, 7,713 derived kernel triples,
337,983 $X_A$ matrix entries, 92,266 Weil Fourier entries, 165 root winding
records, and 121 exact finite-zeta coefficients.

The read-only capstone
[`apoly/residual_transfer_representation_campaign_capstone.py`](apoly/residual_transfer_representation_campaign_capstone.py)
checks the exact Work, evidence, predecessor, publication, atlas, ledger, and
living-document hashes. It imports no campaign implementation, executes no
subprocess, accesses no network, and replays no historical Work. Its report
is
[`evidence/residual-transfer-representation-campaign-capstone-v1.json`](evidence/residual-transfer-representation-campaign-capstone-v1.json).

## Frontier retained as mathematics

Reflective r9 keeps eight routes visible and unpromoted:

1. compute the actual topological $X_A$ action and orbital commutant;
2. derive an ETP pairing/quadratic refinement or prove its obstruction;
3. construct inter-object arithmetic correspondences and test for a genuine
   Hecke algebra;
4. choose and analyze an operator completion for the logarithm deck torsor;
5. construct an analytic or oscillatory path measure;
6. supply a natural hyperbolic/Ruelle/Lorenz system and prove its operator
   hypotheses;
7. retain witness provenance in a categorified transfer target; and
8. classify a declared family of nonlinear natural equivariant operators.

The campaign has moved residual transfer from a promising analogy to a
stratified representation theory. Its common carrier is now known, its
derived and limit forms are explicit, and the remaining frontiers ask for
new source mathematics rather than another reformulation of convolution.

> **Freeze evidence, not ontology.**
