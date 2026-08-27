# Work 149 — composable colored (P_4) tower

Status: complete.

Date: 2026-08-27.

Third work of the Composable Adapter Atlas / Second Bridge campaign.

## 1. Outcome

The Work-148 fine and coarse refinements now form a literal tower

\[
C^{\rm fine}_\bullet
\xrightarrow{A_\bullet}
C^{\rm coarse}_\bullet
\xrightarrow{G_\bullet}
P_4,
\]

and the composite is exactly the previously frozen direct forgetting map

\[
G_qA_q=F_q
\qquad(q=0,1,2,3).
\tag{149.1}
\]

The duplicate fine lineage (01b) maps to the coarse (01) lineage.  The
map is not a bare relabeling: pending-axis order is transported with its
integral permutation sign.  With those signs, (A_\bullet) is a
degreewise-surjective chain map.

The tower restricts to the Work-148 neutral kernels:

\[
0\longrightarrow J_\bullet
\longrightarrow K^{\rm fine}_\bullet
\longrightarrow K^{\rm coarse}_\bullet
\longrightarrow0,
\tag{149.2}
\]

where (J_\bullet=\ker A_\bullet).  This second sequence is degreewise short
exact.  Most importantly, the fine connecting representative maps literally
to the coarse representative.  Thus the square

\[
\begin{array}{ccc}
H_2(P_4) & \xrightarrow{\delta_{\rm fine}} & H_1(K^{\rm fine})\\
\big\Vert && \downarrow\\
H_2(P_4) & \xrightarrow{\delta_{\rm coarse}} & H_1(K^{\rm coarse})
\end{array}
\]

commutes on the named order-two generator.

This completes the campaign's required nontrivial composition/naturality
test.  It supplies equation evidence, not a comparison (2)-cell and not a
global adapter category.

## 2. Artifacts

- `apoly/colored_p4_tower.py` — production maps, kernel extension,
  representative naturality, and controls;
- `apoly/colored_p4_tower_review.py` — independent reconstruction of the
  Work-149 changed cone;
- `env-lean/EnvLean/ColoredP4Tower.lean` — generic chain-square, kernel-map,
  and connecting-naturality theorems;
- `experiments/exp164_colored_p4_tower.py` — release gate; and
- this report.

The production report is

```text
Coh_poly/work149-colored-p4-tower/v1
0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3
```

with source SHA-256

```text
a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3
```

## 3. The fine-to-coarse map

The lineage map is

\[
(01a,02,03,12,13,23,01b)
\longmapsto
(01,02,03,12,13,23,01).
\tag{149.3}
\]

No admitted fine cell contains both (01a) and (01b), because those two
axes have identical quotient outcomes.  Hence every admitted basis cell has
a well-typed coarse image.  Reordering the mapped pending axes to canonical
order contributes the determinant-line sign.

The exact degree data are

| degree | fine rank | coarse rank | map rank |
|---:|---:|---:|---:|
| 0 | 15 | 15 | 15 |
| 1 | 70 | 60 | 60 |
| 2 | 84 | 63 | 63 |
| 3 | 24 | 16 | 16 |

All source basis columns have one signed image.  Direct multiplication gives

\[
D_q^{\rm coarse}A_q=A_{q-1}D_q^{\rm fine}
\]

with zero residual in all three positive degrees.

## 4. Composition with neutral forgetting

The coarse and direct Work-148 maps are not rebuilt under new names.  Their
frozen matrices are compared with the new map.  Equation (149.1) holds
entrywise in all four degrees, with residual nonzero census

```text
(0, 0, 0, 0).
```

The coefficient equation is likewise literal:

\[
\operatorname{id}_{\mathbb Z}\circ
\operatorname{id}_{\mathbb Z}
=\operatorname{id}_{\mathbb Z}.
\]

This is the first completed composition triangle in the Work-147 atlas.

## 5. The relative duplicate-lineage kernel

The kernel (J_\bullet=\ker A_\bullet) has

\[
\operatorname{rank}J_\bullet=(0,10,21,8),
\]

boundary ranks

\[
(0,9,8),
\]

and homology

\[
H_*(J_\bullet)
=
(0,\mathbb Z,\mathbb Z^4,0).
\tag{149.4}
\]

All of this relative homology is free.  In particular, the duplicate lineage
adds free comparison structure; it does not create the common order-two
connecting class by itself.

## 6. Exact extension of neutral kernels

Because (F=G\circ A), (A) sends (K^{\rm fine}=\ker F) into
(K^{\rm coarse}=\ker G).  Expressing that restriction in the saturated
Work-148 bases gives map ranks

\[
(0,29,30,0)
\]

on maps with shapes

\[
(0\times0),
(29\times39),
(30\times51),
(0\times8).
\]

Thus the restriction is onto in every degree.  The inclusion of (J) into
(K^{\rm fine}) has ranks

\[
(0,10,21,8),
\]

is injective in every degree, is killed by the restriction, and fills its
entire degreewise kernel by exact rank.  Both the restriction and inclusion
commute with their integral boundaries.  Their chain cokernels vanish.

This proves (149.2) for the named matrices without identifying its three
object types.

## 7. Connecting naturality

Let (z=e_{30}-e_{31}+e_{32}) be the Work-138 neutral generator.  The signed
sections from Work 148 satisfy three literal equations:

\[
A_2\widetilde z_{\rm fine}
=\widetilde z_{\rm coarse},
\tag{149.5}
\]

\[
A_1d\widetilde z_{\rm fine}
=d\widetilde z_{\rm coarse},
\tag{149.6}
\]

and, in the saturated kernel bases,

\[
A^K_1\delta_{\rm fine}(z)
=\delta_{\rm coarse}(z).
\tag{149.7}
\]

Both representatives have exact order two.  The restricted degree-one map
has rank (29), is onto, and sends the nonzero fine torsion generator to the
nonzero coarse generator.  Equation (149.7) is therefore a nontrivial
naturality square, not equality of zero classes.

## 8. Sharp controls

### Unsigned map

If every fine cell is mapped with coefficient (+1), degree one happens to
commute.  The higher chain squares fail with residual nonzero counts

```text
(0, 84, 32).
```

Orientation is therefore load-bearing exactly where axis (01b), whose
fine index is last, moves to the first coarse axis.

### Wrong endpoint

If (01b) is incorrectly sent to coarse axis (02), there are no target
cells for

```text
(0, 3, 9, 4)
```

source basis cells by degree.  Even forcing those columns to zero leaves
chain-square residual counts

```text
(14, 34, 15).
```

This control is ill-typed and is not registered as an arrow.

## 9. Formal surface

`ColoredP4Tower.lean` imports the Work-146 ladder and proves, without proof
escapes:

- `composite_chain_square` — supplied chain squares compose;
- `kernelTwoMap` and `kernelOneMap` — a ladder morphism restricts to literal
  kernels;
- `kernelTwoMap_surjective` and `kernelOneMap_surjective` — surjectivity
  transports over a fixed neutral target;
- `kernelBoundary_natural` — the induced kernel boundary commutes;
- `boundaryDefect_natural` — connecting representatives are natural under a
  supplied ladder morphism; and
- `kernelOneMap_nsmul_zero` — finite-order annihilation transports along the
  induced map.

The finite Smith claims remain executable evidence.  The formal file neither
constructs a long exact homology sequence nor supplies a geometric square
cell.

## 10. Independent reconstruction

The reviewer imports frozen Work 148 but not Work-149 production before
sealing.  It independently rebuilds the lineage map, signs, three chain
squares, four composition equations, relative kernel, kernel restriction and
inclusion, naturality representatives, and both controls.

Its frozen seals are

```text
review source  516879961f6e364c54cfe7851af6e84d5ef508553869134286d2d802d21d68bf
clean          4d0034ea4b2542203ba68e176f68bcb32405115fa2ae3daa541ce2867293e587
public         f9c0f4dea28b525912f52e0f35997aaf04dc10f9458304b7b27faede32ea48b6
combined       68d1385789f82710fe7650e32d98a2248ae5417801c44cb485e5ec574e623983
```

Ten production mutations and eight clean mutations reject false
composition, erased naturality, invented higher cells, globalization,
unsigned and endpoint-wrong maps, changed kernel homology, and invented
cokernels.

The release gate adds one equation-to-cell promotion attack and passes in
full:

```text
102 passed, 0 failed; 19 attacks rejected
```

## 11. Promotion boundary

Promoted for this finite tower:

- the signed fine-to-coarse chain map;
- literal composition with neutral forgetting;
- the relative kernel and short exact kernel extension; and
- representative naturality of the nonzero order-two connecting class.

Retained as nonclaims:

- no supplied comparison or naturality (2)-cell;
- no global category of adapters;
- no unsigned or endpoint-wrong arrow;
- no assertion that every colored refinement admits such a tower; and
- no formal long exact homology sequence.

The next campaign move can now leave the (P_4) laboratory with a calibrated
composition pattern in hand.
