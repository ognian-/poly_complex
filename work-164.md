# Work 164 — metric fibers and comparison-cell path excess

Status: complete.

Date: 2026-08-27.

Eighth work of the Faithful Core / Typed Defect Fiber campaign.

## 1. Outcome

Work 164 places six explicit coordinate metrics on the five finite release
lanes, derives target metrics from their fibers, and measures all declared
section families, Work-163 comparison cells, and Work-162 finite transports.

```text
release lanes                              5
declared metric schemas                    6
section candidates                        42
section-pair evaluations                3622
comparison-cell metric evaluations      2726
transport pair evaluations             13450
release nonexpansion failures               0
fiberwise transport distance changes        0
```

The result is deliberately relative rather than universal.  Metric geometry
does select unique sections in several schemas, but the factor lane shows
that two equally natural coordinate metrics make different selections.

## 2. Derived quotient metric

For a finite metric source `(R,d)` and release `q:R→S`, first form the minimum
inter-fiber separation

\[
w(s,t)=\min\{d(x,y):q(x)=s,\ q(y)=t\}.
\tag{164.1}
\]

Minimum set separation is symmetric and positive, but it need not satisfy the
triangle inequality.  Work 164 therefore uses its shortest-path closure

\[
d_q(s,t)=\inf_{s=s_0,\ldots,s_n=t}
          \sum_i w(s_i,s_{i+1}).
\tag{164.2}
\]

All spaces here are finite, so this is an exact all-pairs shortest-path
calculation.  Every release is then nonexpanding:

\[
d_q(qx,qy)\le d(x,y).
\tag{164.3}
\]

In the six repository schemas, (w) already obeys the triangle inequality;
the closure shortens zero pairs.  A four-point line control shows why this
cannot be assumed generally:

```text
positions             0, 1, 9, 10
release labels        A, B, B, C
w(A,B), w(B,C)        1, 1
w(A,C)                10
triangle failures     2 ordered triples
closure d_q(A,C)      2
maximum shortening    8
```

Thus the path closure is a construction, not bureaucracy around a theorem
that minimum fiber distance does not satisfy.

## 3. Six metric schemas

The metrics come from already frozen record coordinates:

| schema | source metric | fiber-diameter profile | target distances |
|---|---|---|---|
| root | Hamming on `(chart,sample,amplitude,phase,sheet)` | 10 × 0, 2 × 1, 2 × 2 | 0–5 |
| path | edit distance on ordered vertex words | 2 × 0, 1 × 1, 1 × 2 | 0–1 |
| factor generators | Hamming on free `(xL,y,xR,z)` | 27 × 1 | 0–3 |
| factor record | Hamming on all seven raw fields | 9 × 1, 18 × 3 | 0–5 |
| Work2 coefficient | Hamming on the pinned `F2^4` basis | 2 × 3 | 0–1 |
| current coefficient | Hamming on the pinned `F2^3` basis | 2 × 2 | 0–1 |

The two factor metrics are both retained because one counts only generator
inputs while the other also counts the three derived computation fields.
Choosing between them would itself be mathematical data.

All six quotient matrices satisfy reflexivity, symmetry, positive separation,
and every triangle inequality.  All 13,830 ordered source pairs satisfy
(164.3).

## 4. Section distortion

For a right-inverse section `(sigma:S→R)`, nonexpansion of `q` forces

\[
d_q(s,t)\le d(\sigma s,\sigma t).
\tag{164.4}
\]

Work 164 measures maximum multiplicative dilation and total additive excess
over every unordered target pair.  It does not merge those two statistics.

| schema | candidates | minimum dilation (number attaining) | minimum total excess (number attaining) | isometric |
|---|---:|---:|---:|---:|
| root record | 16 all sections | 2 (16) | 18 (1) | 0 |
| path word | 8 all sections | 1 (1) | 0 (1) | 1 |
| factor generators | 3 constant-defect | 2 (3) | 243 (3) | 0 |
| factor full record | 3 constant-defect | 4 (3) | 459 (1) | 0 |
| Work2 coefficient | 8 linear | 1 (1) | 0 (1) | 1 |
| current coefficient | 4 linear | 1 (1) | 0 (1) | 1 |

The unique path optimum selects the four length-zero vertex words.  The
coefficient optima are exactly the zero-tail linear sections.  These three
sections are isometric embeddings.

The root dilation statistic ties all sixteen sections, while total excess
selects the section staying in the dominant frozen chart where a choice
exists.  That does not overturn Work 158: the section is still moved by the
full fiber symmetry and is unique only relative to this record metric and
cost statistic.

## 5. The factor metric fork

The factor result is the sharpest boundary.

With generator Hamming, all three constant-defect sections have exactly the
same dilation and total excess:

\[
\delta=0,1,2\quad\text{tie}. 
\]

With full-record Hamming, maximum dilation still ties, but total additive
excess is

```text
delta = 0 (COPY)   459
delta = 1          486
delta = 2          486
```

Counting derived multiplication/output fields therefore favors COPY; counting
only free generators does not.  This is positive evidence that geometry can
recover a meaningful algebraic core, and equally important evidence that the
selection is not coordinate-free.

## 6. Geometry on supplied comparison cells

For every Work-163 cell `(a0,a1,a2)`, Work 164 measures the broken-path
excess

\[
\epsilon(a_0,a_1,a_2)
=d(a_0,a_1)+d(a_1,a_2)-d(a_0,a_2)\ge0.
\tag{164.5}

| schema | cells | geodesic (`epsilon=0`) | bent (`epsilon>0`) | total excess | maximum |
|---|---:|---:|---:|---:|---:|
| root record | 42 | 34 | 8 | 24 | 4 |
| path word | 74 | 40 | 34 | 68 | 4 |
| factor generators | 729 | 405 | 324 | 486 | 2 |
| factor full record | 729 | 405 | 324 | 1134 | 6 |
| Work2 coefficient | 1024 | 432 | 592 | 1536 | 6 |
| current coefficient | 128 | 72 | 56 | 128 | 4 |
| **total** | **2726** | **1388** | **1338** | **3376** | |

Every evaluated triple is matched to an actually supplied Work-163 cell and
every triangle check passes.  The statistic detects whether the middle
realization lies on a metric geodesic between the outer realizations.

It is not yet called an angle or curvature.  Those notions require additional
metric-complex structure; (164.5) is the exact precursor available now.

## 7. Metric transport

The six finite Work-162 transports preserve every within-fiber distance:

| transport/schema | global pair changes | fiber pair changes | global isometry? |
|---|---:|---:|---:|
| factor translation, generators | 0 / 6561 | 0 / 243 | yes |
| factor translation, full record | 2916 / 6561 | 0 / 243 | no |
| Work2 shear | 128 / 256 | 0 / 128 | no |
| current shear | 32 / 64 | 0 / 32 | no |
| upper root transition | 0 / 4 | 0 / 4 | yes |
| lower root deck transition | 0 / 4 | 0 / 4 | yes |

This separates two claims that would otherwise be easy to conflate:

\[
\boxed{\text{defect transport is fiberwise isometric}}
\quad\not\Rightarrow\quad
\boxed{\text{the total-space map is globally isometric}.}
\tag{164.6}

The coefficient shears translate only one base fiber, so cross-fiber
distances change even though each fiber metric is preserved.  The factor
translation is globally isometric for generator Hamming but not when derived
record fields are counted.

## 8. Formal theorem and independent reconstruction

[MetricFiberGeometry.lean](env-lean/EnvLean/MetricFiberGeometry.lean) proves
without proof escapes:

- the typed predicate `Nonexpanding`;
- inequality (164.4) for every right-inverse section; and
- that a section is an isometry when both the release and section are
  nonexpanding.

The clean reviewer reconstructs all six distance matrices, quotient closures,
42 section measurements, 2,726 supplied-cell slacks, six transport screens,
and the failed four-point control before importing Work-164 production.

```text
clean     07ba761ec9bb5ba082d79525652ff4babe635ee438053a25473a060759a1b2df
public    92290dd4bb8c0e56b70a076761c7aa59c3318a773767e11d827f11798d928d81
combined  9ca1227445d69647613504f1ac5b3c3319c19b5c71103a529ea74974842f7aed
```

Frozen artifacts:

```text
production  ac903c512f03d8db70e2d4585e8ddfa3045690cf64ff9bf77434489dca201a4c
review      74cffca2cd25dfcb20118c09c51bff9c595a60dc6dacc8850e2c340f609e7cb7
Lean        4170f4c2a335e3ee7d404717b37c3c1a4932e3615c788231b7a137c1252ddd7a
release     a96faab2b5ab7dfc9092446cc92984ed92d12fa71e969325d3828df2e60a1d28
```

The production identifier and digest are:

```text
Coh_poly/work164-metric-fiber-geometry/v1
defd72359cfc17b7712e3a975009e8585269c74f56e637d98535f4a47b91aa00
```

The release gate passes:

```text
166 passed, 0 failed; 17 attacks rejected
```

## 9. Consequence for the unified direction

The complex now carries a measurable geometry at three related levels:

```text
release fibers       diameters and section distortion
comparison 2-cells   direct-versus-composite path excess
transport squares    fiberwise versus global isometry
```

This is stronger than attaching a number to an expression.  The arrangement
of retained realizations determines distances, geodesic comparison cells,
and transport behavior.  The factor fork also supplies the right warning for
future angles and curvature: geometry must declare which cells and coordinates
carry length before an invariant can be promoted.

## 10. Retained nonclaims

Work 164 does not claim:

- one canonical metric across root, path, factor, coefficient, or chain
  representations;
- that a metric-relative unique optimum is basis-free or symmetry-invariant;
- that generator and full-record Hamming encode the same factor geometry;
- that minimum inter-fiber separation is always a metric;
- that broken-path excess is already an angle, curvature, or CAT(k) invariant;
- a metric for the P4 chain tower;
- invariance under arbitrary adapters or refinements; or
- a global metric defect ontology.
