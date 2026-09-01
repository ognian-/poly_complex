# Work 685 — Adversarial and clean-room validation

Status: complete. Date: 2026-09-01.

The effective–residual metric campaign has survived two independent forms of
validation.  The first attacks the mathematical boundary of every major
claim.  The second reconstructs the mechanisms from their defining formulas
using only the Python standard library.  Neither pass replays historical
Works.

## Adversarial boundary matrix

Twenty-four claims from Works 673–684 were each mutated in six ways:

1. delete a necessary hypothesis;
2. erase the residual object;
3. reverse a one-way implication;
4. erase covariance or variance information;
5. substitute an adjacent but differently typed object; and
6. universalize a bounded or scoped statement.

All (24\times6=144) attacks are rejected by concrete controls.  The most
informative defenses are mathematical rather than administrative:

- raw fibre minima violate the triangle inequality and create the exact
  length-six phantom switch;
- singular Schur elimination fails without its range condition, while valid
  elimination retains a coupling class modulo the harmonic kernel;
- a valid Morse collapse and a valid subdivision both fail with freshly
  imposed unit metrics;
- the fixed-Gram factor witness has a genuine second marking outside the
  bounded coordinate window;
- 3,584 two-face transport assignments have flat outer holonomy but nonflat
  constituent faces;
- equal degreewise metrics do not determine adjacent-dimensional incidence;
- ETP torsion, EML branch, and path provenance remain mutually typed
  residuals; and
- orbital Schur elimination requires both an invariant splitting and the
  singular range gate.

The attacks therefore support the exact shape of the theory: the effective
observer is compositional, but the residual is what makes a declared source
layer conservative.

## Independent reconstruction

The clean-room module imports no `apoly` module, calls no predecessor builder,
uses no subprocess or network, and performs no historical replay.  It rebuilds
the following directly:

- the labelled finite kernel and the Work-673 phantom values
  ((8,2,8,6));
- provenance semiring laws and charged switching;
- completed squares, Schur response, determinant/inverse blocks, nested
  coupling, and affine section gauge;
- the cycle-Laplacian pseudoinverse, harmonic quotient class, and hostile
  range failure;
- six path-network boundary responses and the four-edge transferred
  conductance (1/4);
- five orthoscheme Gram/Cayley–Menger panels, attachment-defect congruence,
  and cone-incidence signs;
- the hidden integral factor partner and its homogeneous fibre of index two;
- all (8^3=512) triangle and (8^5=32,768) two-face (D_4) transport
  assignments;
- the 480-to-275 invariant-metric census and its
  (21,011\to1,416) orbital coordinate reduction;
- all 324 metric polygon-chain panels;
- all 324 positive and 48 singular orbital Schur panels, reproducing the
  (49,352\to8,184) coordinate reduction; and
- one explicit obstruction control for each unified lineage.

This is 34,467 independently generated mathematical panels with 43 compound
checks and zero failure.  In particular, orbital compression commutes with
both ordinary and harmonic Schur elimination in an implementation that knows
nothing about the campaign modules.

## What the validation establishes

The evidence supports one recurring calculus:

\[
\boxed{
S\ \longleftrightarrow\
(E_q(S),R_q(S))
\ \longrightarrow\ E_q(S),}
\tag{685.1}
\]

where the left comparison is conservative in a declared category, the right
map is a controlled forgetting, and composition acts on both effective and
residual data.  The residual is not required to be a number or matrix: it may
be provenance, a harmonic quotient class, an arithmetic homogeneous fibre,
face holonomy, signed incidence, a branch, or an external certificate.

What has *not* been established is equally stable under the independent
passes.  There is no action-free orbital table, canonical pseudoinverse
coupling, intrinsic unit metric under presentation change, Gram classifier of
integral factors, scalar curvature without incidence, common residual type,
or proof authority for reflection.

The adversarial implementation is
[`apoly/effective_residual_metric_attacks.py`](apoly/effective_residual_metric_attacks.py),
with
[`evidence/effective-residual-metric-attacks-v1.json`](evidence/effective-residual-metric-attacks-v1.json).
The independent reconstruction is
[`apoly/effective_residual_metric_cleanroom.py`](apoly/effective_residual_metric_cleanroom.py),
with
[`evidence/effective-residual-metric-cleanroom-v1.json`](evidence/effective-residual-metric-cleanroom-v1.json).

> **Freeze evidence, not ontology.**
