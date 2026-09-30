# Theory329 — independent actual-patch Green-range review

Fresh cross-assigned review by the Hodge/native-comparison lane after combined
blind freeze `29290e6a6`. Baseline
`57bdceed7c490a302806eb0b39db406251657984`. Advisory receiver-local assessment;
agreement is not authority, and `automatic_promotions=0`. No reviewed file,
source mirror, atlas or grammar is changed by this review.

## Inputs and execution pins

| Input | SHA256 |
|---|---|
| theory329-metric.md | `dd0a6feb3ab3fccae66044e3b0145e0817a6473a528486cb235b1536019cb60a` |
| apoly/theory329_metric.py | `00c3e652db0b522caceca4edfb7b92bd87574763a30a73d0445aac10613a65a1` |
| tests/test_theory329_metric.py | `ed78483a64e34eafeeac522d9b99961f9b1456297057b6d8168aac7994e873ca` |
| theory329-metric-corpus.json | `d1245060da25e5cabd094989b7456e04b3938c9e8e57c55133a93398b09dfff1` |

Read the complete new proof, code and tests, and the necessary native metric
construction in theory328-geometric.md, section3. Reran only the new focused
suite: `PYTHONDONTWRITEBYTECODE=1 python tests/test_theory329_metric.py -v`.
All11 tests passed in1.129 seconds. This is not an inherited trust replay or
proof of smooth cutoff/analytic estimates by sampling.

Read mirrored Fu–Ouyang2609.33632v1 TeX lines614–803 and1775–1849,
raw SHA256 `98cce251be87af03b3107f7a1fb0db6948d2f1d0f6b09e141abdd3fabc98e334`.
The [official pinned-version page](https://arxiv.org/abs/2609.33632v1) confirms
the paper identity. This review does not change the owner's separate source
flags or claim a blanket latest-version audit. The source's Ricci-flat
Green theorem remains source-scoped.

## 1. Native embedding, real metric and density

The chart is the actual A1 resolution embedding
`(X,Y,Z,[xi:eta])=(u,uv²,uv,[1:v])`. Differentiating the three complex
Euclidean coordinates gives `du`, `v²du+2uvdv`, `vdu+udv`; the FS term is
`|dv|²/(1+|v|²)²`. Thus the metric is genuinely the retained ambient
Euclidean-plus-Fubini–Study pullback, not an arbitrary Hermitian matrix.

Writing `u=x+iy`, `v=p+iq`, `r=|v|²`, `e=|u|²`, the complex cross coefficient
for `du dbar(v)` is `bar(u)*v*(1+2r)`. Its real and imaginary parts are
`C=(xp+yq)(1+2r)` and `T=(xq-yp)(1+2r)`. Expanding the real cross term
therefore gives exactly the displayed entries `G_xp=C`, `G_xq=T`,
`G_yp=-T`, `G_yq=C`, including their signs.

The Hermitian determinant is `A d-C²-T²=D`; the corresponding four-real-
coordinate determinant is `D²`, so the actual volume density is D, not
sqrt(D),1, a circle density or an arbitrarily normalized measure.
The block inverse gives `W=D G^-1`, and the exact code independently
checks `G W=D I` after positive denominator clearing. The complete column
divergence identity was also inspected. It is a local A1 cancellation,
not permission to discard derivatives of coefficients in the global shell.

The real formal-adjoint formula
`d_g^*alpha=-D^-1 partial_i(D G^ij alpha_j)` consequently has the stated
nonnegative-Laplacian sign. The actual forcing is
`-D^-1 partial_i(W_ij partial_j psi)`. On the plateau psi=cr its Hessian
contraction is `-4c A/D`; on u=0 it is `-4c(1+r)²`, agreeing with the two
exact values -4 and-289/64. No sign or density correction is required.

## 2. Forcing genuinely meets the modified patch

In the quotient chart, `u=z1²`, `v=z2/z1` implies
`rho⁴=|u|²(1+|v|²)²`. For `a=R⁴/128`, the whole closure of the declared
range domain e<=a,r<=1 satisfies `rho⁴<=4a=R⁴/32<R⁴/16=(R/2)⁴`.
Hence g is exactly the inherited g_A1 there. The emitted potential's
support e<=a/2,r<=1/2 is compactly inside that domain and the chart.
The bump flatness at its boundary makes global zero extension smooth.
The exceptional curve u=0 remains an interior smooth locus, not an imposed
Dirichlet boundary.

The forcing is nonzero and nonconstant for c!=0 precisely on the changed
exceptional patch. This differs from the inherited torus family, whose
derivatives/forcing vanish throughout the patched balls. The scale s controls
the metric outside but must not enter this local forcing as an s^-2 flat
factor. The code correctly keeps local forcing/estimate independent of s
and retains s in the global-volume mean specification.

## 3. Geometric domain, mean and inverse scope

Since X is closed connected and psi is a global smooth function, divergence
and integration by parts give the actual geometric mean-zero forcing and
Dirichlet energy. Subtracting
`(Vol_g X)^-1 integral_X psi dV_g` gives a smooth mean-zero solution on
the same X. Its H²/L² domain statement is supported by smoothness on this
compact smooth metric, not a different circle operator. The angular integral
pi² and determinant D give the exact stated numerator; the denominator is
the actual whole-metric volume. No numerical quadrature is claimed.

Uniqueness uses only the energy identity, connectedness and geometric mean.
The returned solution is generally constant outside the support, not supported
there itself. These distinctions survive both prose and public packet guards.

The inverse is precisely on `F_Omega=Delta_g(C_c^infinity(Omega))`, with
emitted family f=Delta_g psi. It is not an algorithm recognizing and solving
all members of that range from arbitrary forcing, let alone an unrestricted
Green solver. Given a certified compactly supported potential, the inverse
operation is mathematically well-defined: two such potentials with the same
forcing differ by a global constant and are zero on an open complement, so
are identical. Geometric mean projection then supplies the canonical global
mean-zero result.

## 4. Support-derived Poincaré and hostile harmonic moment

The local bounds D>=1/4, D<=1+6a and lambda_max(G)<=4+5a follow directly
from the displayed determinant and Hermitian trace. On each fixed transverse
slice, zero extension in x has support in[-sqrt(a),sqrt(a)], so the fundamental
theorem/Cauchy–Schwarz gives the conservative constant4a. Fubini plus density
and eigenvalue bounds yields
`||phi||²<=16a(4+5a)(1+6a)||dphi||²`.
No global mean-zero spectral constant is smuggled into this support estimate.

Applying the actual energy identity to f=Delta_g phi and using L² projection
contraction gives the advertised inverse and gradient estimates. For the
emitted potential, its range and geometric mean imply the sup bound |c|;
the volume upper bound pi² a(1+6a)<10a(1+6a) yields the stated L² bound.
These inequalities do not require global Kähler closure or Ricci flatness.

The separator `h=x*b(2e/a)*b(2r)` is exact: its D-weighted mean vanishes by
x parity, while its moment against x is strictly positive on an open
plateau. The proved local divergence identity makes x harmonic. Twice local
integration by parts for any compactly supported phi forces the moment of
Delta_g phi against x to vanish. Thus h is not in F_Omega. The argument
does not assert absence of a general global Green solution for h; it rejects
only the attempted enlargement of this support-potential range.

## Disposition

No blocking mathematical or implementation correction was found in the
stated scope. Accept as a native nonconstant actual-patch forcing family,
its certified support-range geometric mean-zero inverse and explicit local
metric-weighted estimates, plus an exact harmonic-moment separator.

Keep unchanged: manufactured-input authority; missing arbitrary-forcing
solver/global inverse bounds; global cutoff metric known only smooth positive
Hermitian; source Ricci-flat normalized measure/Green hypotheses; broad
Kähler/categorical and other benchmark gates. This advisory review does not
promote a source theorem, an atlas edge or a universal Green assertion.
