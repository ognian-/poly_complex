# Work 155 — faithful common-interface reconstruction

Status: complete.

Date: 2026-08-27.

Ninth work of the Composable Adapter Atlas / Second Bridge campaign.

## 1. Outcome

The cross-sector promotion test succeeds.

The same literal theorem applies in three genuinely distinct sectors:

1. local algebraic-root, cover-sheet, and EML-macro records;
2. factored, distributed-shared, and explicit-copy factor graphs; and
3. path words, complete terminal signatures, and unique-path hulls.

The common theorem is:

> Let \(q_A:A\to S\) and \(q_B:B\to S\) be total bijections from two
> representations to the same retained interface.  Then there is a unique
> map \(f:A\to B\) satisfying \(q_Bf=q_A\).  It is a bijection, its inverse is
> the analogous canonical map, canonical maps through any third faithful
> representation compose exactly, and every relation defined on \(S\) is
> preserved and reflected.

Explicitly,

\[
\boxed{
f=q_B^{-1}\circ q_A.
}
\tag{155.1}
\]

This is the first “arrangement + adapter” theorem promoted under the campaign
rule.  It unifies a structural pattern without constructing an arrow or
ontology between the three sectors.

## 2. Literal hypotheses

The promoted statement requires all four conditions:

1. \(A\) and \(B\) have total maps to one literal interface \(S\);
2. both maps are bijections on the declared released fiber;
3. the domains, branch choices, and labels required to state the maps are
   retained; and
4. the arrangement relation is defined on \(S\) and pulled back along the
   interface maps.

The conclusion is correspondingly scoped.  The theorem reconstructs one
released representation from another.  It does not say that the complete
unreleased mathematical objects are globally identical.

## 3. The three positive instances

### Local root/EML branch data

Across the two named logarithm patches, each representation has 18 records:

```text
algebraic relation roots      18
two-sheet cover records       18
local EML macro records       18
common local value records    18
```

The common interface retains the patch name, base sample, root amplitude, and
root phase.  Every fiber has size one.  In particular, the sheet and chart
information needed to follow the lower-overlap deck transition is not erased.

### Factor graphs

For the complete \(\mathbb F_3\) fixture:

```text
factored assignments          27
shared assignments            27
explicit-copy assignments     27
common boundary support       27
```

Every representation has one internal witness per boundary trace.  Projection
to the four-port boundary is therefore bijective.

### Tree paths

For the Work-137 positive tree scope:

```text
path words                      8
terminal signatures             8
unique-path hull words           8
common reconstructed paths       8
```

Complete endpoints are injective and reconstruct every path exactly.

The three interface sizes are \(18,27,8\), for 53 released semantic points in
total.

## 4. Canonical adapter families

Each sector has three faithful representations.  Including identities, it
therefore has nine ordered canonical adapters.  Across all sectors:

```text
canonical adapters              27
identity adapters                 9
alternative commuting choices     0
```

Every adapter is bijective and has the reverse canonical adapter as its
inverse.  On each released fiber, the three representations thus form a
canonical thin groupoid: there is exactly one interface-commuting arrow
between each ordered pair.

“On each released fiber” is load-bearing.  No global representation groupoid
or cross-sector groupoid is claimed.

## 5. Exact composition

For each sector, all \(3^3=27\) ordered triples of representations are tested.
Every source point is checked against the direct adapter:

| Sector | Triples | Point checks | Failures |
|---|---:|---:|---:|
| root | 27 | 486 | 0 |
| factor | 27 | 729 | 0 |
| branching | 27 | 216 | 0 |
| **total** | **81** | **1,431** | **0** |

Thus, for any three faithful representations \(A,B,C\),

\[
f_{BC}\circ f_{AB}=f_{AC}.
\tag{155.2}
\]

The formal theorem proves (155.2) for arbitrary types and bijective interface
maps, not merely for the finite panels.

## 6. Arrangement transport

An arrangement on a representation is reconstructed whenever it factors
through a relation on the common interface.  Work 155 tests thirteen concrete
relations:

- root: same patch, same base sample, same amplitude, and deck partnership;
- factor: equal boundary, same \(x\), same input triple, same output, and
  Hamming-distance-one adjacency; and
- branching: same initial vertex, same terminal vertex, vertex overlap, and
  comparable vertex support.

Every relation is checked for every canonical adapter and every ordered
interface pair:

| Sector | Relations | Checks | Failures |
|---|---:|---:|---:|
| root | 4 | 11,664 | 0 |
| factor | 5 | 32,805 | 0 |
| branching | 4 | 2,304 | 0 |
| **total** | **13** | **46,773** | **0** |

Preservation and reflection follow because both paths expose the same point of
\(S\):

\[
R(q_A(a_1),q_A(a_2))
\iff
R(q_Bf(a_1),q_Bf(a_2)).
\tag{155.3}
\]

The relation vocabularies themselves remain sector-specific.  The theorem
unifies their transport mechanism, not their meanings.

## 7. Six sharp nonfaithful controls

The promoted theorem also separates faithful adapters from useful lossy ones.

| Control | Source | Interface/image | Kernel or collision measure |
|---|---:|---:|---:|
| P4 degree-one fine-to-coarse map | rank 70 | rank 60 | rank 10 |
| erase root chart labels | 18 | 14 | 4 collisions |
| raw fresh factor assignments | 81 | 27 | 54 excess directions |
| Work2 coefficient projection | 16 | 2 | kernel size 8 |
| current residue projection | 8 | 2 | kernel size 4 |
| retain only path sink | 8 | 4 | 4 collisions |

Every control is surjective on its declared target and noninjective.  None is
admitted to the faithful-reconstruction theorem.

This does not demote the controls to failures:

- P4 forgetting transports a nonzero connecting obstruction;
- the coefficient projections preserve composition and guarded reverses;
- raw-fresh factorization exposes the diagonal defect; and
- sinks remain useful terminal summaries.

They answer different questions.  Faithful reconstruction is one adapter
regime, not the definition of adapter.

## 8. Why labels are mathematical data

The root control is especially revealing.  With patch labels retained, all 18
local records map bijectively to the released interface.  Erasing the
\(U_-\)/\(U_+\) labels leaves only 14 distinct records: four overlap values
collide.

Thus domain and branch labels are not bureaucratic metadata.  They are part of
the representation needed for faithfulness.  The lower-overlap deck swap from
Work 150 is exactly the information that a globally flattened table would
lose.

The tree control says the same thing combinatorially: a final vertex is a
useful summary, but complete endpoints are required to reconstruct the path.

## 9. Independent review

The clean reviewer imports no Work-155 production module.  It rebuilds all
three interfaces directly from Works 150, 151, and 153, reconstructs all 27
canonical adapters, and independently checks:

```text
representations / interfaces       9 / 53
canonical adapters                    27
composition triples                   81
composition point checks            1431
composition failures                   0
arrangement relations                 13
arrangement checks                  46773
arrangement failures                   0
```

It also rebuilds the six noninjective controls and their kernel/collision
measures \((10,4,54,8,4,4)\).  Only after sealing the clean result does it
import production and run eighteen public comparisons.  All pass.

## 10. Formal theorem

`env-lean/EnvLean/FaithfulInterfaceReconstruction.lean` proves without proof
escapes:

- the canonical adapter commutes with both interface maps;
- any commuting candidate equals the canonical adapter;
- the canonical adapter is bijective when both interface maps are;
- canonical adapters compose exactly through a third representation;
- self-adapters are identities and reverse adapters are inverses;
- every binary interface relation is preserved and reflected;
- the same result holds for arbitrary-arity interface families;
- representative parity and chart-erasure maps are not injective; and
- equality evidence does not inhabit an independently empty semantic
  higher-cell type.

This formal result is fully generic.  The finite executable instances establish
that the same literal hypotheses actually occur in the three research lanes.

## 11. Frozen artifacts

- `apoly/faithful_interface_reconstruction.py` — three finite instances,
  canonical adapters, composition and relation screens, and controls;
- `apoly/faithful_interface_reconstruction_review.py` — independent
  reconstruction and public comparison;
- `env-lean/EnvLean/FaithfulInterfaceReconstruction.lean` — generic theorem;
- `experiments/exp170_faithful_interface_reconstruction.py` — release gate;
  and
- this report.

The production report is

```text
Coh_poly/work155-faithful-interface-reconstruction/v1
99cbdc33783fc227ce5c2b9812e0f82828ae8cc919559ebd2b7e96da82c7640a
```

with source SHA-256

```text
6b08d39fae5548146a30b7dbf8ab4e2700081d2e1ff5a0474cd3327fe3ec9de9
```

The independent review digests are

```text
clean     68181b58765651cc5ae57527e3c8249450d747453a464106a08955b2e4839a60
public    712f41eb48607df42addccff6d30f563e59f103fb71d67b6b70b0250cc889845
combined  0e476264d8921f4983bb75d245dbbe77a58fcafe0f5a69eaac9a13c9b7f6846e
```

The release gate passes

```text
157 passed, 0 failed; 21 attacks rejected
```

and the Lean module compiles with warnings as errors and no proof escapes.

## 12. Consequence for the unified direction

The shared essence is now sharper than “different representations sometimes
agree.”  It is:

\[
\boxed{
\text{arrangement on a retained interface}
+
\text{faithful representation maps}
\Longrightarrow
\text{canonical composable adapters}.
}
\tag{155.4}

This applies unchanged to analytic branches, algebraic factor graphs, and
topological path arrangements.  The discovery is structural rather than
nominal: each sector keeps its own objects and relations, while the same
interface theorem controls reconstruction and transport.

The next question is not whether everything is faithful.  The controls show
that it is not.  The deeper direction is to combine the faithful theorem with
the lossy kernel/connecting-obstruction regime: what extra defect object
measures precisely how far a useful interface map is from reconstruction?
