# Work 159 — structured defect coordinates

Status: complete.

Date: 2026-08-27.

Third work of the Faithful Core / Typed Defect Fiber campaign.

## 1. Outcome

Work 159 constructs three genuine product coordinates:

\[
R_{\mathrm{fresh}}
  \cong S_{\mathrm{named}}\times\mathbb F_3,
\qquad
\mathbb F_2^4\cong\mathbb F_2\times\mathbb F_2^3,
\qquad
\mathbb F_2^3\cong\mathbb F_2\times\mathbb F_2^2.
\tag{159.1}
\]

The first is an affine occurrence-defect split.  The other two are additive
head/kernel splits of the exact coefficient maps selected in Work 152.

The work also corrects one claim inherited from the Work-157 charter.  That
correction is a scientific result, not an audit ritual: the obvious raw-fresh
projection fails, while its failure exposes the correction term that makes
the successful coordinate possible.

## 2. Evidence correction

Work 151 explicitly recorded that it supplied no raw-fresh-to-common total
adapter.  Work 157 nevertheless described an already literal map from the 81
raw-fresh assignments to the 27 named traces.  The apparent map

\[
(x_L,y,x_R,z,xy,x_Rz,o)\longmapsto(x_L,y,z,o)
\tag{159.2}
\]

does not have the stated codomain:

```text
raw rows checked                         81
rows in named support                    45
rows outside named support               36
```

Thus the Work-157 initial boundary contained five, not six, previously
literal noninjective release legs.  Work 159 constructs the missing sixth
leg rather than retroactively attributing it to Work 151.

## 3. Affine factor split

Put

\[
\delta=x_R-x_L\in\mathbb F_3.
\]

The raw output satisfies

\[
o=x_Ly+x_Rz=x_L(y+z)+\delta z.
\]

Therefore the corrected release is

\[
q(x_L,y,x_R,z,xy,x_Rz,o)
  =(x_L,y,z,o-\delta z),
\tag{159.3}
\]

and its final coordinate is always the named output (x_L(y+z)).  The map

\[
r\longmapsto(q(r),\delta(r))
\tag{159.4}
\]

has the explicit inverse

\[
((x,y,z,x(y+z)),d)
\longmapsto
(x,y,x+d,z,xy,(x+d)z,xy+(x+d)z).
\tag{159.5}
\]

Both composites were checked on all 81 points.  Translation by (c\in
\mathbb F_3) changes (x_R) to (x_R+c), changes the raw output by (cz),
preserves the corrected base, and sends (\delta) to (\delta+c).  All 243
row/translation pairs pass.  The fibers are consequently affine
(\mathbb F_3)-torsors, not merely three-element sets.

The zero fiber is exactly

\[
\delta=0\iff x_L=x_R,
\]

so it is the 27-point COPY/diagonal carrier.  There are three constant-defect
sections and (3^{27}=7,625,597,484,987) arbitrary set sections.  The COPY
section is distinguished only relative to the declared occurrence ordering
and left anchor.

## 4. Factor controls

Two nearby coordinates separate bijectivity from semantic fitness.

- Replacing (\delta) by (\delta^2) leaves only 54 coordinate values and is
  noninjective.
- The alternative (x_R+x_L) can also be made into a bijective coordinate,
  but its zero fiber has 27 points and only nine diagonal points.  Its zero
  locus is not COPY.

Thus equal cardinality is too weak, and even a valid product coordinate need
not carry the desired zero-defect semantics.

## 5. Coefficient product splits

The selected Work-152 functionals are first-coordinate maps.  They admit the
literal additive coordinates

\[
(v_0,v_1,\ldots,v_{n-1})
\longleftrightarrow
(v_0,(v_1,\ldots,v_{n-1})).
\tag{159.6}
\]

The complete finite census is:

| leg | source | kernel | linear sections | shear checks | fixed sections |
|---|---:|---:|---:|---:|---:|
| Work2 | (\mathbb F_2^4) (16) | (\mathbb F_2^3) (8) | 8 | 64 | 0 |
| current | (\mathbb F_2^3) (8) | (\mathbb F_2^2) (4) | 4 | 16 | 0 |

Forward and inverse addition were checked on every ordered pair: 512 checks
for the Work2 coordinate and 128 for the current coordinate.  All pass.
Every linear section is determined by the image of (1); the possible images
are precisely the vectors whose first coordinate is one.

Kernel shears act transitively on the eight and four section sets.  No
section is fixed by the full shear group.  The zero-tail section is a useful
coordinate choice, not a basis-free canonical one.

The frozen Work2 defect (1011) and the two current operation columns both map
to one, so the Work-152 cospan and its addition/reverse guards survive these
coordinates.  The two source types and their differently sized kernels stay
distinct.

## 6. Failed coefficient controls

Dropping one tail coordinate gives images of sizes eight and four, producing
collision excesses eight and four.  The zero functionals preserve addition
but send all three distinguished operations to zero and do not split the
selected nonzero releases.

These controls show why a dimension count or an additive zero map is not a
substitute for the explicit inverse.

## 7. Formal theorem

`env-lean/EnvLean/StructuredDefectSplits.lean` proves without proof escapes:

- a supplied product coordinate gives a right-inverse section at every
  defect value;
- every such section is injective;
- every release fiber is equivalent to the declared defect type;
- the ordered fresh-input factor coordinate is an equivalence;
- the corrected-output identity (159.3); and
- explicit head/tail equivalences for four and three binary coordinates.

The generic theorem requires a supplied equivalence.  It does not infer a
product coordinate from surjectivity or equal fiber sizes.

## 8. Independent reconstruction

The reviewer reconstructs all 81 raw rows, 27 named traces, both coefficient
spaces, every inverse check, every linear section, both shear actions, and
all failed controls without importing Work-159 production.  It then compares
25 public projections and replays eleven production mutations.

```text
clean     77538d8d69b25d36ae263c6c7f29a52e806d0ed6c06b75e232b3db2ede6fe70f
public    40f80e1cead749368fc06d87869a4d512ae36906e072656f8541d9dd4a0aafcb
combined  68202af90ac778c5fe31c8c003ebadb45558fa258a0ab087886291d148095881
```

Frozen sources:

```text
production  f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494
review      9210be8dc515a5e445a010620d019190aaa390e0f08f0a4710ee2fe283bbb89b
Lean        1348055168865bdb167c57da2334e03517608d0f0f26fd06f69685eef22904cf
release     1ae8dab911ecdd72af5c999d249c6d4dbec7ea29f7e3b6639c56426f453b0c24
```

The production identifier and digest are:

```text
Coh_poly/work159-structured-defect-splits/v1
3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f
```

The release gate passes:

```text
129 passed, 0 failed; 20 attacks rejected
```

## 9. Retained nonclaims

Work 159 does not claim:

- that the corrected factor release existed before this work;
- an occurrence-order-independent factor coordinate;
- that every bijective defect coordinate selects COPY at zero;
- a basis-free canonical coefficient section;
- an identification of the Work2 and current coefficient kernels;
- an identification of factor and coefficient defects;
- a global defect group or factorization ontology; or
- a chain-compatible split for the colored (P_4) tower.

Work 160 now tests the last distinction: degreewise splitting versus splitting
in the chain category.
