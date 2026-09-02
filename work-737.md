# Work 737 — Theory 50 and the higher-corank observer atlas

Status: complete. Date: 2026-09-02.

The higher-corank campaign is published as
[theory-50.md](theory-50.md), with machine-readable ledger
[theorem-ledger-50.json](theorem-ledger-50.json) and compact operational map
[higher-corank-observer-atlas.md](higher-corank-observer-atlas.md).  The
publication checker is
[apoly/higher_corank_campaign_theorem.py](apoly/higher_corank_campaign_theorem.py),
with frozen archive
[evidence/higher-corank-campaign-theorem-v1.json](evidence/higher-corank-campaign-theorem-v1.json).

## Promoted relation-space theorem

For a full-rank wall matrix \(W\), the organizer is no longer one selected
circuit but the packet

\[
\mathfrak R(W)=
(R_W,L_W,A_W,P_W,S_W,B_W,K_W,M_W),
\qquad R_W=\ker W^{\mathsf T}.
\]

If \(G\) is a Gale basis and \(r=\dim R_W\), then complementary minors obey

\[
\det W_I=\kappa\varepsilon(I,I^c)\det G_{I^c}.
\]

The top exterior line \(\Lambda^rR_W\), together with this complement map,
constructs the degree-\(r\) dual-cone adjoint.  The determinant-line scale
also connects to the metric observer through

\[
\kappa^2\det(G^{\mathsf T}G)=\det(W^{\mathsf T}W),
\]

while retaining the orientation that the Gram determinant loses.

## Local proof geometry and positive folds

Higher global corank does not force higher-arity local polygon flips.  Every
flip difference is a four-wall cofactor cycle multiplied by the spectator
wall product.  All 446 tested flips satisfy this contextual law, and all
3,408 facet-restriction squares commute.  Square and pentagon shells supply
the bounded proof-relevant coherence.

The positive presentations form

\[
P_W=\{\alpha\ge0:B\alpha=\operatorname{coeff}(A_W)\}.
\]

Their normalized GKZ image is the secondary associahedron on the tested
polygon panel, but an exact pentagon collision proves that
\(P_W\to S_W\) has nontrivial interior fibers.  Factorization alternatives
are therefore retained as residual geometry rather than discarded as
redundant syntax.

## Newly connected lineages

The campaign supplies two broadly reusable bridges.

First, full-rank affine walls generate the unit ideal.  If \(d_Ka=1\), every
Koszul cycle \(z\) has the explicit filler

\[
d_K(a\wedge z)=z.
\]

This resolves the bounded ETP syzygy adapter and explains why the current
wall complexes evade the older nonregular-sequence obstruction.  Relative
attachment degree and internal exterior degree remain a genuine bigrading.

Second, composable linear adapters satisfy

\[
0\to\ker f\to\ker(gf)\xrightarrow f
\ker g\cap\operatorname{im}f\to0.
\]

Only the downstream residual reached by the upstream map transfers.  This
law applies to coefficient, tangent, Plücker, wall, and secondary
linearizations, but not automatically to positive, nonlinear, or
branch-sensitive fibers.

The guarded EML release is now exact for the polynomial/rational sector and
all finite jets.  Its source proof and domain remain attached; raw EML
reassociation remains a negative control.

## Publication boundary

The ledger contains 42 records:

- 36 proved, scoped, externally bounded, rejected-by-counterexample, or
  promoted synthesis records; and
- six precise open adapters with cheap reopening tests.

The publication consumes 14 frozen campaign archives and all 234 passing
checks.  Independent reflection produced eleven visible candidates; external
reconstruction promoted four, deferred three, split three, and rejected one.
The final gate caught 21 mutations, preserved six legal metamorphic changes,
and compiled 18 Lean theorems with warnings as errors and no proof escape.

The principal frozen obstruction is constructive: a target-corank-two lift
has genuinely quadratic Plücker divisors.  It cannot be represented by
silently reusing the affine wall matrix.  The leading nonlinear
divisor/Gale object is open, as is the relative/Koszul chain map needed for a
true double complex.

The living syntheses now contain dedicated Theory 50 sections:

- [typed-complex.md](typed-complex.md) records the relation packet, ETP/EML
  adapters, object bigrading, and residual sequence;
- [operation-fold-geometry.md](operation-fold-geometry.md) records the
  relation-space, positive-secondary, residue, and guarded analytic folds;
- [distortion-associahedral-atlas.md](distortion-associahedral-atlas.md)
  records the canonical/metric determinant-line gate and higher-corank
  associahedral observer row.

## Reproduction

    PYTHONPATH="$PWD/apoly" python3 -c \
      'import higher_corank_campaign_theorem as m; print(m.self_check())'

Frozen report digest:

    f2757cbf7544975f6b4a5759bb72c6744af97b2f311ac1a17019c5edc9b86f69

> **Freeze evidence, not ontology.**
