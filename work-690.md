# Work 690 — What geometric information a distortion form retains

Status: complete. Date: 2026-09-01.

The distortion form has a simple conservative meaning that its scalar
summaries do not.  For a typed metric map (J:(A,G)\to(B,H)),

\[
J^{\mathsf T}HJ=G+\Delta_J.
\tag{690.1}
\]

Consequently (G), (Delta_J), and the declared source frame reconstruct
the complete pulled-back Gram geometry.  In particular,

\[
\begin{aligned}
\|Jx\|_H^2-\|x\|_G^2&=x^{\mathsf T}\Delta_Jx,\\
\langle Jx,Jy\rangle_H-\langle x,y\rangle_G&=x^{\mathsf T}\Delta_Jy,\\
\operatorname{vol}_H(JX)^2
  &=\det\!\left(X^{\mathsf T}(G+\Delta_J)X\right).
\end{aligned}
\tag{690.2}

The last identity applies to every supplied frame (X), not just the full
dimension.  The exact executable panel is
[`apoly/distortion_geometric_observers.py`](apoly/distortion_geometric_observers.py),
archived at
[`evidence/distortion-geometric-observers-v1.json`](evidence/distortion-geometric-observers-v1.json).

## Frozen exact panel

Thirty-six candidate-blind rational chains in dimensions two through four
give:

```text
216 squared-length reconstructions
216 polarized inner-product reconstructions
300 coordinate-frame volume reconstructions
36 multiplicative full-volume composition laws
36 relative-operator reconstructions
36 frame-independent trace/determinant spectral checks
```

For square invertible maps the squared volume Jacobian

\[
\mathcal V(J)^2
=\frac{\det(G+\Delta_J)}{\det G}
\]

is multiplicative under composition.  This is a scalar observer derived from
the additive transported cocycle; it is not itself that cocycle.

The relative distortion operator

\[
L_J=G^{-1}(G+\Delta_J)
\tag{690.3}

is (G)-self-adjoint.  Its generalized eigenvalues give principal squared
stretch factors.  Their ratio gives a declared spectral condition number.
The full operator retains directions; its spectrum alone does not.

## Orthogonal controls

The controls sharply separate familiar metric summaries.

- A square and a rhombus can give both coordinate edges the same unit length
  while differing in diagonal length, angle, and area.  A partial edge list
  is not a metric realization certificate.
- The form (operatorname{diag}(4,1/4)) preserves area but changes lengths and
  angles.
- The conformal form (4I) preserves all angles but changes area.
- Two rationally rotated forms have the same trace, determinant, and spectrum
  but are different fixed-frame defects.
- The diagonal relative form
  (operatorname{diag}(9/4,1/4)) has condition number (9); that number does
  not identify the form.

Thus lengths, angles, volumes, spectra, and conditioning are complementary
releases of one Gram-level residual, not interchangeable definitions of
distortion.

## Curvature boundary

Equation (690.2) reconstructs local angle cosines whenever the local Gram is
Euclidean and nondegenerate.  A curvature claim additionally requires:

- an incident fan or higher-dimensional link;
- orientations and angle branches;
- a declared normalization; and
- a rule aggregating local angles around the attachment.

The module therefore does not rename a local angle change as curvature.  It
retains the exact rational Gram/cosine data from which a separately typed
analytic angle-defect observer may be constructed.

## Reproduction

```bash
python apoly/distortion_geometric_observers.py
```

Frozen report digest:

```text
6c6f723dab6af0a034195fb9abe0b531cb931f4cdb21bf017758ccb222bf7e4e
```
