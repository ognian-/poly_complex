# Work 689 — Schur folds transport three distortion residuals

Status: complete. Date: 2026-09-01.

Work 688's cocycle admits a stronger fold-adapted decomposition.  A positive
fold metric is written in completed-square coordinates as

\[
\|(h,v)\|_G^2
=\|h\|_S^2+\|v+Ah\|_V^2.
\]

Let a fold-compatible map have the triangular form

\[
J(h,v)=(Ph,Rh+Qv).
\]

For a target package ((T,W,B)), define

\[
\Delta_{\rm eff}=P^{\mathsf T}TP-S,
\qquad
\Delta_{\rm vert}=Q^{\mathsf T}WQ-V,
\]

and the **optimal-section mismatch**

\[
\boxed{C=R+BP-QA.}
\tag{689.1}
\]

Writing (w=v+Ah), the full distortion has the exact decomposition

\[
\boxed{
\langle(h,v),\Delta_J(h,v)\rangle
=langle h,\Delta_{\rm eff}h\rangle
\|Qw+Ch\|_W^2-\|w\|_V^2.}
\tag{689.2}
\]

Thus a fold map carries three different residuals: effective distortion,
vertical distortion, and failure to carry the source optimal section into the
target optimal section.  The executable derivation and exact bounded panel
are in
[`apoly/schur_distortion_transport.py`](apoly/schur_distortion_transport.py),
with archive
[`evidence/schur-distortion-transport-v1.json`](evidence/schur-distortion-transport-v1.json).

## Composition law

For consecutive fold maps (J_1,J_2), all three pieces compose:

\[
\begin{aligned}
\Delta_{{\rm eff},21}
  &=\Delta_{{\rm eff},1}+P_1^{\mathsf T}\Delta_{{\rm eff},2}P_1,\\
\Delta_{{\rm vert},21}
  &=\Delta_{{\rm vert},1}+Q_1^{\mathsf T}\Delta_{{\rm vert},2}Q_1,\\
C_{21}&=Q_2C_1+C_2P_1.
\end{aligned}
\tag{689.3}
\]

The last equation is the new structural result.  Optimal-section mismatch is
a bimodule-valued adapter cocycle.  When (C=0), the map preserves optimal
lifts even when its effective and vertical metrics are distorted.

The candidate-blind panel freezes 40 composable pairs and verifies:

```text
120 full-defect reconstructions
40 effective cocycles
40 vertical cocycles
40 mismatch composition laws
40 literal full-map compositions
```

Every generic fixture needs the mismatch term; erasing it changes the full
defect.  A separately constructed (C=0) control proves that the
residual-compatible sector is nonempty.

## Singular and orbital sectors

For positive-semidefinite vertical forms, changing a coupling representative
by a map into the harmonic kernel does not change the full metric.  Equation
(689.2) remains representative-independent provided

\[
Q(\ker V)\subseteq\ker W.
\tag{689.4}
\]

The exact singular panel changes both source and target coupling
representatives and obtains the same full defect.  A hostile (Q) that sends
a harmonic vector into an energetic target direction is detected and
rejected.  No unchecked pseudoinverse is used.

For a declared (C_2) action preserving the retained/vertical splitting, the
full, effective, vertical, and mismatch packages remain equivariant.  Hence
the distortion calculus can be performed inside the orbital relation algebra
under the same stability hypotheses as Theory 47's orbital Schur theorem.

## Sharp nonclaims

- An effective isometry can still have nonzero full distortion through its
  vertical metric or section mismatch.
- Taking the Schur complement of the full defect generally does **not** give
  the effective defect: Schur complementation does not commute with matrix
  subtraction.
- A map with a nonzero upper-right block, sending source vertical directions
  into target retained directions, does not induce the declared fold map and
  lies outside this theorem.
- Full, effective, and vertical distortion are not identified.

## Reproduction

```bash
python apoly/schur_distortion_transport.py
```

Frozen report digest:

```text
b04b14625083afede934af1e22a360f46f41903edd1ef7bf037ec36f5e32148d
```
