# Work 148 — two colored (P_4) refinements and the torsion obstruction

Status: complete.

Date: 2026-08-27.

Second work of the Composable Adapter Atlas / Second Bridge campaign.

## 1. Outcome

Work 148 constructs two genuinely nonisomorphic colored refinements of the
neutral Work-138 occurrence complex (P_4):

1. a **coarse edge-lineage complex** with one retained color for each of the
   six edges of (K_4); and
2. a **fine duplicate-lineage complex** with a second proof-distinct color
   over edge (01).

Both have all fifteen neutral partition states, but color retention creates
parallel cells after contraction.  Each source has a literal signed,
degreewise-surjective chain map to neutral (P_4).

The central result is the same in both nonisomorphic fixtures:

\[
\boxed{
H_2(P_4;\mathbb Z)=\mathbb Z/2
\xrightarrow{\ \delta\ }
\operatorname{Tor}H_1(K_\bullet)=\mathbb Z/2
\text{ is an isomorphism on the displayed generator.}
}
\]

Here (K_\bullet) is the literal degreewise kernel of the relevant forgetting
map.  Every colored two-cycle maps to zero in neutral (H_2).  Thus the
Work-138 torsion class is **not lifted** to colored homology; it is detected by
a nonzero order-two connecting obstruction.

This is a second bridge in the precise sense sought after Work 146.  It is not
yet a composable tower—that arrow is deliberately left for Work 149.

## 2. Artifacts

- `apoly/colored_p4_refinements.py` — production enumerator, signed maps,
  saturated kernels, Smith calculations, and lift defects;
- `apoly/colored_p4_refinements_review.py` — independent colored-cell
  enumerator and public comparison;
- `experiments/exp163_colored_p4_refinements.py` — release gate; and
- this report.

The production report is

```text
Coh_poly/work148-colored-p4-refinements/v1
fbd481e5ebed514409d9cfc24c4d7e5901b4158ef77f51e9a9ffda9331ad2b02
```

with source SHA-256

```text
5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205
```

## 3. Exact source census

The two sources are already distinguished before homology:

| source | lineages | candidates | admitted | rejected | chain ranks |
|---|---:|---:|---:|---:|---|
| one lineage per (K_4) edge | 6 | 337 | 154 | 183 | ((15,60,63,16)) |
| duplicated (01) lineage | 7 | 609 | 193 | 416 | ((15,70,84,24)) |

Their boundary ranks and homology are

\[
\begin{array}{c|c|c}
& \operatorname{rank}\partial & H_*\\
\hline
C^{\rm coarse}_\bullet &(14,41,16)&
(\mathbb Z,\mathbb Z^5,\mathbb Z^6,0)\\
C^{\rm fine}_\bullet &(14,50,24)&
(\mathbb Z,\mathbb Z^6,\mathbb Z^{10},0).
\end{array}
\]

Every nonzero boundary Smith factor in both colored sources is one.  Their
homology is torsion-free; the order-two phenomenon appears only in the
comparison kernel and neutral quotient.

## 4. Literal forgetting maps

For the coarse source the degree data are

```text
degree       0          1          2          3
source      15         60         63         16
target      15         31         33         16
map rank    15         31         33         16
```

For the fine source they are

```text
degree       0          1          2          3
source      15         70         84         24
target      15         31         33         16
map rank    15         31         33         16
```

Each source basis cell maps to exactly one neutral basis cell with its
orientation sign.  Direct matrix multiplication verifies every square

\[
D_q^{P_4}F_q=F_{q-1}D_q^{\rm color}.
\]

All four maps in each fixture are surjective.  Neither total chain map is
degreewise injective.

## 5. Saturated kernel complexes

For every neutral basis row, the implementation selects one signed pivot
preimage.  Differences from the remaining preimages give an integral kernel
basis.  Because every free source coordinate appears with coefficient one,
these bases are visibly saturated rather than merely rational kernels.

The exact kernel data are

| kernel | chain ranks | boundary ranks | homology |
|---|---|---|---|
| (K^{\rm coarse}_\bullet) | ((0,29,30,0)) | ((0,24,0)) | ((0,\mathbb Z^5\oplus\mathbb Z/2,\mathbb Z^6,0)) |
| (K^{\rm fine}_\bullet) | ((0,39,51,8)) | ((0,33,8)) | ((0,\mathbb Z^6\oplus\mathbb Z/2,\mathbb Z^{10},0)) |

The chain cokernel ranks are zero in every degree.  Kernel inclusion commutes
with every boundary, so both displayed sequences are degreewise short exact.

## 6. The transparent Work-138 class

In the operational neutral degree-two basis, Work 138's transparent class is

\[
z=e_{30}-e_{31}+e_{32}.
\]

The frozen degree-three filler (y) directly satisfies

\[
d_2z=0,
\qquad d_3y=2z,
\qquad [z]\ne0.
\]

The signed basis sections select the lifts

\[
\widetilde z_{\rm coarse}=e_{60}-e_{61}+e_{62},
\]

and

\[
\widetilde z_{\rm fine}=e_{78}-e_{79}+e_{81}.
\]

Neither is closed.  Their boundaries are killed by forgetting and have
kernel-basis coordinates

\[
(-e_{22}+e_{26}-e_{28})
\quad\text{and}\quad
(-e_{28}+e_{34}-e_{37}),
\]

respectively.  Smith reduction places an odd residue in the unique diagonal
(2) position in each (H_1(K)).  Therefore both connecting classes have
exact order two and exhaust the full torsion subgroup.

The calculation also retains a literal kernel two-chain (a) in each case
with

\[
d_Ka=2\,d\widetilde z.
\]

It is built as (2\widetilde z-d\widetilde y), where
(widetilde y) is the signed section lift of the Work-138 filler.  This
checks the order-two statement at chain level, not just from a homology label.

## 7. No colored homology lift

The independent Smith screen evaluates the image of every element of a
saturated basis for colored (2)-cycles.  Every image is an integral neutral
boundary.  Hence

\[
H_2(C^{\rm coarse})\longrightarrow H_2(P_4)
\quad\text{and}\quad
H_2(C^{\rm fine})\longrightarrow H_2(P_4)
\]

are both zero maps.  In particular, no alternative choice of representative
or addition of a neutral boundary turns (z) into a colored homology lift.

This distinguishes the Work-148 result from a free colored class becoming
torsion under forgetting.  The neutral class is instead the source of the
kernel connecting torsion.

## 8. Independent reconstruction

The clean reviewer imports neither the Work-148 production module nor the
Work-144 colored builder before sealing its result.  It independently:

- performs the state BFS;
- tests every colored proposal family for Boolean independence;
- constructs all integral boundaries;
- reconstructs the signed forgetting maps;
- builds the saturated kernel bases;
- recomputes both source and kernel Smith forms; and
- re-evaluates the connecting residues and all colored two-cycles.

Its frozen seals are

```text
review source  1befb7f05dc61af4afbbe1cd1051772de2043648f340064f6bc6e72096601c9e
clean          57e6ee884fed000304520c9b82350be65f806f172c540b1f2614eefd3de20845
public         4cad483d8666c87123a8ddbbbf548165c257dd5f33be72067cd31ab2a029be82
combined       e972a3714de178faedc44591a1c243ec4cd1f0db51f2c3c8cac5faa37bed32e8
```

Ten production mutations and eight clean mutations reject erased defects,
invented lifts, changed torsion, false injectivity, nonzero cokernels,
source identification, an invented fine-to-coarse arrow, and global
promotion.

The release gate adds one tower-resealing control and passes in full:

```text
106 passed, 0 failed; 19 attacks rejected
```

## 9. Promotion boundary

Promoted for the two named finite sources only:

- both exact integral colored complexes;
- both signed degreewise-surjective forgetting chain maps;
- their saturated kernels and zero chain cokernels;
- the exact order-two connecting defects;
- the zero induced maps on (H_2); and
- nonisomorphism of the two sources.

Retained as explicit nonclaims:

- no fine-to-coarse map yet;
- no all-color or all-arity statement;
- no universal meaning for duplicate edge lineage;
- no supplied higher comparison cell; and
- no claim that this is the only possible origin of (P_4) torsion.

The composability question is now exact and cheap: can the duplicate lineage
be forgotten first, producing a literal fine (	o) coarse (	o P_4) tower
whose connecting defects are natural?
