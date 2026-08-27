# Work 154 — finite composed adapter atlas

Status: complete.

Date: 2026-08-27.

Eighth work of the Composable Adapter Atlas / Second Bridge campaign.

## 1. Outcome

The surviving adapters from Works 149–153 now form one finite, explicitly
typed atlas:

```text
sectors                 5
objects                19
arrows                 20
primitive arrows       13
```

The sectors remain distinct:

- colored P4 chain complexes;
- root/relation/EML branch covers;
- factor-graph representations;
- Work2/current coefficient projections; and
- tree terminal reconstruction.

Every ordered pair among the 13 primitive arrows was classified:

```text
ordered primitive pairs                 169
literally composable                       6
ill-typed                                163
cross-sector pairs                       132
cross-sector pairs composable              0
same-sector pairs still ill-typed          31
```

All six composable pairs have an exact declared direct witness.  This is a
small composable atlas.  It is not a claim that the five lanes already form a
global category or share one ontology.

## 2. The six exact composites

The complete primitive-pair list is:

\[
\begin{aligned}
\text{P4 fine}&\to\text{P4 coarse}\to\text{P4 neutral},\\
R|_{U_-}&\to\widetilde U_-\to\operatorname{EML}_{U_-},\\
R|_{U_+}&\to\widetilde U_+\to\operatorname{EML}_{U_+},\\
\text{factored}&\to\text{shared}\to\text{explicit copy},\\
\text{shared}&\to\text{explicit copy}\to\text{boundary support},\\
\text{path word}&\to\text{terminal signature}\to\text{unique-path hull}.
\end{aligned}
\tag{154.1}
\]

For each row, the middle object, coefficient/semantic type, domain, and branch
policy match literally.  The composite agrees with a separately declared
direct arrow on its exact scope.

The coefficient lane is intentionally absent from (154.1).  Its shape is the
cospan

\[
\mathbb F_2^4\to\mathbb F_2\leftarrow\mathbb Z^3,
\]

not a sequential pair.  A cospan is retained as a bridge without being
misclassified as an ordinary composite.

## 3. A longer composition

The factor lane supplies the first three-arrow composition in the atlas:

\[
\text{factored}
\to\text{shared}
\to\text{explicit copy}
\to\text{boundary support}.
\tag{154.2}
\]

Both parenthesizations agree with the direct factored-to-boundary map on all
27 integral basis elements:

```text
basis checks            27
basis failures           0
left equals direct     yes
right equals direct    yes
```

Its coefficient composition remains

\[
\operatorname{id}_{\mathbb Z}
\circ\operatorname{id}_{\mathbb Z}
\circ\operatorname{id}_{\mathbb Z}
=\operatorname{id}_{\mathbb Z}.
\]

This is genuine associativity of the declared maps, not a supplied semantic
associator cell.

## 4. Seven structural squares

The atlas retains seven commuting squares or triangles:

| Lane | Structure | Checks | Failures |
|---|---|---:|---:|
| P4 | connecting-defect naturality | 3 | 0 |
| root | upper chart transition | 1 | 0 |
| root | lower chart/deck transition | 1 | 0 |
| factor | projection to boundary | 27 | 0 |
| Work2 coefficients | projection vs addition/reversal | 272 | 0 |
| current coefficients | projection vs addition/reversal | 15,750 | 0 |
| branching | terminals then hull vs direct path | 8 | 0 |

Six are nontrivial in their typed sense.  The upper root transition has sheet
shift zero; it is retained as the identity-chart control.

## 5. Connecting-class transport survives composition

The P4 square is the only current lane with a declared connecting-class
structure.  Its fine lift maps to the coarse lift, its boundary maps to the
coarse boundary, and its fine kernel defect maps to the coarse defect.  The
restricted \(H_1\) map is surjective and sends the order-two generator
nontrivially.  Thus

\[
\boxed{
\delta_{\mathrm{coarse}}\circ\operatorname{id}
=
H_1(K_{f\to c})\circ\delta_{\mathrm{fine}}
}
\tag{154.3}
\]

on the frozen representative.

Other lanes are not assigned a connecting homomorphism merely to make the
table uniform.  “Not applicable” remains distinct from failure.

## 6. Branch and domain compatibility

The two root composites are valid only on the named patches \(U_-\) and
\(U_+\).  Their overlap transitions commute at the frozen samples:

```text
upper half-plane sheet shift        0
lower half-plane sheet shift        1
transition failures                 0
```

The lower square is nontrivial precisely because it carries the deck swap.
This preserves branch topology while composing relation, cover, and local EML
representations.  It does not select a global square root.

All five lanes pass their own coefficient/semantic-type, domain, and branch
compatibility checks.  No coercion is inserted between unrelated lanes.

## 7. Why cross-sector composition is still absent

Among the 169 primitive pairs, 132 cross sector boundaries.  None has equal
literal middle objects.  This is an exact classification of the declared
corpus, not evidence that cross-sector bridges can never exist.

Work 154 therefore freezes two simultaneous facts:

1. the adapters compose reliably once an interface has actually been built;
2. semantic adjacency is not itself a typed interface.

The next campaign step should search for a theorem whose literal hypotheses
hold in distinct sectors, not manufacture cross-sector arrows by renaming
their objects.

## 8. Retained absences

Six absences remain first-class atlas records:

- all 132 cross-sector primitive pairs are ill-typed;
- the relation/cover/EML root composites remain patch-local;
- the raw five-port fresh factor view has no common-boundary map before the
  diagonal pullback;
- a nonzero direct additive map \(\mathbb F_2^4\to\mathbb Z^3\) is impossible;
- terminal signatures do not reconstruct arbitrary DAG arrangements; and
- verified equations supply no semantic comparison or filler cells.

The last distinction is deliberate.  A commuting square is an equation with
evidence; it is not automatically a new cell of the mathematical complex.

## 9. Independent review

The clean reviewer imports no Work-154 production module.  It rebuilds the
20-arrow endpoint table directly from Works 149–153, enumerates the 169
primitive pairs, finds the same six composites, recomputes the factor
three-step map on 27 basis elements, and reconstructs all seven squares.

Its exact counts are:

```text
arrows / primitive arrows             20 / 13
ordered / composable pairs           169 / 6
cross-sector / composable             132 / 0
long-path checks / failures            27 / 0
square check vector       3,1,1,27,272,15750,8
square failure vector                  all 0
root overlap shifts                    0,1
```

Only after sealing the clean report does it import the production atlas and
perform sixteen public comparisons.  All pass.

## 10. Formal result

`env-lean/EnvLean/ComposedAdapterAtlas.lean` proves without proof escapes:

- typed arrows compose only when their middle objects agree;
- sector preservation survives typed composition;
- a representative P4/root cross-sector pair is not composable;
- semantic function composition is associative;
- pointwise composite equality gives function equality;
- both parenthesizations of the 27-element factor identity fixture equal the
  direct map;
- the nonzero order-two P4 class remains nonzero under transport;
- the root deck shift is nontrivial and involutive; and
- equality evidence does not inhabit an independently empty semantic
  comparison-cell type.

The formal layer captures the composition mechanism and sharp controls.  It
does not formalize a universal adapter category.

## 11. Frozen artifacts

- `apoly/composed_adapter_atlas.py` — typed objects/arrows, complete pair
  census, composites, squares, compatibility lanes, and absences;
- `apoly/composed_adapter_atlas_review.py` — independent reconstruction and
  public comparison;
- `env-lean/EnvLean/ComposedAdapterAtlas.lean` — typed-composition core;
- `experiments/exp169_composed_adapter_atlas.py` — release gate; and
- this report.

The production report is

```text
Coh_poly/work154-composed-adapter-atlas/v1
99db8cce85583467ce68a8791b61a68b8265c7219085448cad8273f9f6f1df36
```

with source SHA-256

```text
51b332b6a194cf9933411538908c0e29cf496dceabfeb706e7ffda0d216db8eb
```

The independent review digests are

```text
clean     a536a94947c6061bc3c1c62491538be4d86a62e86684cce9eda068bdaa8cce5d
public    1ccc15729c4efc0841b8697f7aa235c9645430a69df2f480201b818b41dad643
combined  79d6e0fbad2ed595a19cda071ca2190056a7fc2df1bd5c3cdd227318e4a011cb
```

The release gate passes

```text
143 passed, 0 failed; 21 attacks rejected
```

and the Lean module compiles with warnings as errors and no proof escapes.

## 12. Promoted claim and retained boundary

The promoted result is:

> In the declared finite corpus, every literally composable primitive-arrow
> pair has an exact direct witness; one three-arrow factor path associates;
> and seven coefficient-, domain-, branch-, projection-, reconstruction-, or
> connecting-compatible squares commute.

The result is strong enough to justify studying arrangements plus adapters.
It is not strong enough to merge the lanes.  The exact noncomposability census
is part of the result, not an inconvenience to hide.
