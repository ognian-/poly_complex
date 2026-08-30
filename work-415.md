# Work 415 — Representation Jets Attach to the Rank-Six Spine

Status: complete. Date: 2026-08-30.

The Work-404 polynomial, constraint, and safe-real EML charts now meet the
Work-414 E6 spine through an exact presentation-jet cospan.  Through order
three in `t`, the selected fourth-root section is

```text
S = 1 - (x/3)t^2 - (y^2/27)t^3,
z = 1 - (x/12)t^2 - (y^2/108)t^3,
X = x + (y^2/3)t,
Y = y z.
```

Exact truncated arithmetic proves both

```text
z^4 = S,
X^3+Y^4 = x^3+y^4+t*x^2*y^2             (mod t^4).
```

Expanding the guarded macro `exp(log(S)/4)` gives the identical `z` jets.
Thus polynomial substitution, the selected constraint section, and EML
evaluation commute on value and presentation jets without materializing an
EML tree.

The first coordinate tangent is

```text
V_0=(y^2/3) partial_x,
V_0(f_0)=x^2*y^2=partial_t f_t|_(t=0).
```

This class vanishes in `Jac(f_0)=Q[x,y]/(x^2,y^3)`, exactly as the rank-six
spine predicts.  But the vanishing first class does not determine the
presentation: three higher coefficients (`z_2`, `z_3`, and `Y_2`) remain
nonzero in the same Jacobian quotient.  Presentation jets therefore carry
strictly more information than the scalar first deformation class.

Five typed arms now share the guarded germ: polynomial DAG, constraint cell,
safe-real EML macro, the inherited localized rank-four MF intertwiner, and
the Jacobian/Fourier/rectangle rank-six spine.  They remain charts with
different data.  In particular, the MF arm is not promoted to a categorical
rank-six equivalence, the safe-real macro is not a complex branch object, and
the polynomial DAG still lacks a literal occurrence/face map.

```text
report  Coh_poly/work415-e6-representation-jet-cospan/v1
digest  2da06c8876692db17ec08a5c7563b3324e942019f61b4cbac5ac9d1f0bdfe79f
```

> **Freeze evidence, not ontology.**
