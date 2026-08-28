# Intrinsic Higher Descent Atlas

## Purpose

This atlas is the operational map for Works 243–256.  It separates the common
algebraic spine, literal cellular realization, admitted semantic meanings,
obstructions, geometry, and extraction choices.  It records where each
lineage is stronger and what evidence would reopen each present boundary.

## The common spine

```text
typed presentation carriers C0,C1,C2
    │
    ├── pair corrections Q01,Q12,Q02
    │       ├── square defects: GR-SF = dQ+Qd
    │       └── paste: Q12 R01 + S12 Q01
    │
    ├── difference of routes
    │       └── Q02-Qpaste = dH-Hd
    │               ├── cone homotopy block -H
    │               └── fiber homotopy block +H
    │
    ├── cellular realization
    │       ├── vertices p0,p1,p2
    │       ├── edges q01,q12,q02
    │       └── face df = q01+q12-q02, hence H=-f
    │
    ├── obstruction and coefficients
    │       ├── [z] in ker(d1)/im(d2)
    │       └── rectangular preservation, conditional reflection
    │
    ├── virtual family
    │       └── restriction / intersection / compatible union
    │
    └── admitted semantic lift
            └── factor / ETP / EML / HDAG / geometry / extraction
```

The equations recur across carriers.  Native meaning does not transfer
without an admitted lift.

## Intrinsic cellular carrier

| degree | generator | boundary | computational duty |
|---:|---|---|---|
| 0 | `p0,p1,p2` | zero | presentations or local states |
| 1 | `q01,q12,q02` | `pj-pi` | route corrections / pair transitions |
| 2 | `f012` | `q01+q12-q02` | comparison of direct and pasted routes |

Under the direct-minus-pasted convention:

```text
Qdirect-Qpaste = q02-q01-q12 = d(-f012)
H = -f012
```

The sign belongs to the incidence/convention package.  Reversing only `H`
leaves residual `(-2,-2,2)`.  Removing the face retains all pairwise data but
removes the admitted filler.

## Triple-overlap atlas

| panel | pairwise corrections | triple region | face | conclusion |
|---|---:|---:|---:|---|
| genuine cellular | 3 | present | admitted | bounded triple descent |
| unfilled cellular | 3 | present | absent | nonzero obstruction possible |
| missing-overlap control | 2 | absent | absent | not a triple panel |
| factor Work-233 | composable | not supplied | thickening | algebraic `H`, not genuine triple |
| EML Work-234 | composable | not supplied | rank skip | branch `H`, not genuine triple |
| HDAG Work-251 | 3 restrictions | joint record | history cell | history-native after admission |

Pairwise compatibility is therefore strictly weaker than a supplied
triple-overlap filler.

## Obstruction and coefficient atlas

Let `z=q01+q12-q02` and attach one face by `m z`.

| attachment | `H1` | class of `z` | requested filler |
|---|---|---|---|
| no face (`m=0`) | `Z` | free generator | absent |
| primitive (`m=1`) | `0` | zero | `H=1` |
| reversed (`m=-1`) | `0` | zero | `H=-1` |
| doubled (`m=2`) | `Z/2` | nonzero | no integral filler for `z` |
| doubled, request `2z` | `Z/2` | zero | `H=1` |

For every rectangular integral map `u:A→B`,

```text
(I_edges tensor u) (d2 tensor I_A) H
  = (d2 tensor I_B) (uH).
```

| coefficient map | preserves | reflects zero? | reason |
|---|---:|---:|---|
| split injection | yes | yes | integral retraction |
| injective scaling by 2 | yes | yes on free modules | injectivity |
| projection `(a,b)→a` | yes | no | kills `(0,1)` and its obstruction |
| arbitrary rectangular map | yes | not in general | preservation is functorial; reflection is faithful |

Torsion coefficient objects and derived `Tor` remain open.

## Three-carrier atlas

| feature | factor | EML/branch | oriented cellular |
|---|---|---|---|
| fold/fiber comparison | yes | yes | yes |
| nonzero `Q` | yes | yes | yes |
| forced paste law | yes | yes | yes |
| nonzero `H` | yes | yes | yes |
| rectangular coefficient preservation | yes | yes | yes |
| closed lazy observation at `N=10^12` | yes | yes | yes |
| origin of `H` | contractible thickening | rank-skipped filler | supplied oriented face |
| native cell of original carrier | no | no | **yes** |
| all three pairwise overlaps recorded | not yet | not yet | **yes** |
| admitted semantics | factor proof | log domain/branch | orientation/Stokes |

The common nine-operation spine is strong recurrence evidence.  The last
three rows prevent an ontological identification.

## Factorization and ETP atlas

```text
factor occurrences
    → fold and resolution
    → Q and pasted Q
    → contractible H realization
    → ETP proof adapter
    → COPY diagonal / anti-normal boundary
```

New target exposed by the cellular result:

```text
native factor or ETP 2-cell J
    with dJ = Q01 + Q12 - Q02.
```

The current ETP macro/expansion proof constructor is genuinely meaningful but
does not yet bind three correction routes.  A dg associator, syzygy, or
three-path proof boundary could reopen this line.

## EML and branch atlas

```text
uniform EML refinement
    → guarded logarithm charts
    → two-sheet corrections
    → simultaneous deck transport
    → rank-skipped H
```

New target exposed by the cellular result:

```text
branch-aware face B012
    with dB012 = Q01 + Q12 - Q02
    and monodromy retained as admitted data.
```

EML remains the strongest uniform elementary-function syntax and a useful
microscopic refinement.  Its rank skip is positive evidence for the common
coherence degree, not evidence that literal EML geometry already supplies the
face.

## HDAG history atlas

```text
three occurrence-rich presentations
    → three pair-history restrictions Qij
    → one supplied joint record J012
    → dJ012 = Q01+Q12-Q02
    → cellular face f012
```

| datum | survives forgetful cellular map | reflected by formal cell? |
|---|---:|---:|
| oriented boundary | yes | yes |
| secondary homotopy | yes | yes |
| source history identity | only as provenance | no |
| fact that a joint event occurred | only when supplied | no |

This provides a theorem-transfer pattern for the external HDAG project:
joint histories can be cellular fillers, while missing joint histories remain
homological obstructions.

## Dynamic geometry atlas

| stage | cells `(V,E,F)` | `H1` rank | new geometric fact |
|---|---:|---:|---|
| pasted path | `(3,2,0)` | 0 | two unit edges and a turn |
| add direct edge | `(3,3,0)` | 1 | shortcut and triangular cycle |
| attach face | `(3,3,1)` | 0 | same one-skeleton metric, filled area |
| collapse pair | `(3,2,0)` | 0 | changed support, preserved homotopy |

Useful measurements include edge lengths, path distortion, triangle angles,
turning, area, face-normal angle, and dual-face distance.  Controls retained:

- filled and unfilled triangles are one-skeleton isometric;
- sign reversal preserves unsigned geometry;
- disjoint renaming preserves per-face shape but destroys adjacency;
- metrics discriminate events but do not classify semantics.

## Extraction atlas

| candidate | endpoint | recomposition | formal triple | admitted face | typical use |
|---|---:|---:|---:|---:|---|
| collapsed | yes | no | no | no | weakest endpoint query |
| direct lazy | yes | no | no | no | compact execution |
| pasted lazy | yes | yes | no | no | child provenance |
| formal triple | yes | yes | yes | no | algebraic diagnosis |
| admitted intrinsic triple | yes | yes | yes | yes | proof/history/Stokes query |

Typing filters before cost.  Compact storage selects `direct-lazy` for a weak
endpoint request; a diagnostic policy can select the full admitted carrier.
There is no globally cheapest semantic representation.

## Reopening atlas

| tempting statement | frozen obstruction | reopening datum |
|---|---|---|
| pairwise compatibility automatically fills | unfilled cycle generates `Z` | admitted face or vanishing-class proof |
| doubled face fills primitive cycle | class survives in `Z/2` | request `2z`, invert 2, or change attachment |
| all coefficients reflect | projection kills nonzero class | injectivity/faithfulness hypothesis |
| factor `H` is native | coherence summand was added | native factor syzygy |
| EML `H` is native | filler uses rank skip | branch-aware face |
| existing ETP proves triple coherence | no three-route boundary | dg associator or triple proof constructor |
| formal face proves joint history | forgetful map is not reflective | supplied joint-history record |
| metric determines semantics | isometric and sign controls | proven semantic invariant using typed incidence |
| object-per-dimension is universal | three realizations place duties differently | comparison/universality theorem |
| one cost chooses the representation | cost winners change by query | declared target and interface |

## Creative frontier

The next wide frontier should test, rather than assume, one dimension higher:

1. a tetrahedral boundary of four face fillers and its obstruction class;
2. one native factor/ETP syzygy and one native EML branch face;
3. torsion and derived coefficient transport;
4. a joint-history 3-event in the HDAG carrier;
5. an indexed triple family under affine tiling or reduction reassociation;
6. higher cells that compress commuting optimization sequences;
7. one bounded comparison with e-graph equality saturation.

Success in any one route should enrich the common spine.  Failure should
freeze the missing datum, not close the lineage.
