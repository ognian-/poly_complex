# Work 215 — independent reconstruction and bounded promotion

Status: complete.

Date: 2026-08-28.

Eleventh work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 215 independently reconstructs the Work-214 theorem and approves its
bounded promotion into Theory 12.  The clean phase does not import the Work
214 module.  It rebuilds the matrices, kernels, cones, indexed incidences,
and controls with separate code, seals a clean report, and only then compares
against the public artifact.

The review confirms the theorem exactly at the advertised scope:

> Strictly commuting finite-free integral fold squares transport kernels and
> mapping cones through vertical chain isomorphisms. Strict forward and
> collapse squares equipped with fold-compatible deformation retracts
> transport kernels and mapping cones through deformation retracts.

Finite incidence-closed observations of the released cyclic indexed factor
family inherit the second result objectwise without ambient enumeration.

## 2. Clean generic derivation

The reviewer separates six hypothesis classes:

1. chain maps;
2. fold squares;
3. vertical equivalence data;
4. homotopy identities;
5. fold-homotopy compatibility;
6. incidence closure.

For strict base change, cone naturality decomposes into three block
obligations:

```text
d_shared S = S d_shared,
G R = S F,
d_rich R = R d_rich.
```

For retract base change, `I`, `P`, and `H` preserve the kernel through three
different equations. None substitutes for another. On cones, the only
off-diagonal obstruction is

```text
H_shared G - G H_rich.
```

The compatible square kills it.

## 3. Independent EML reconstruction

The displayed EML complex, shared interval, unimodular split matrices, and
folds are rebuilt entry by entry. Without calling either Work-207 or
Work-214 constructors, the review recovers:

```text
kernel ranks: (2,3,1) <-> (2,3,1)
cone ranks:   (3,7,5,1) <-> (3,7,5,1)
```

All restricted kernel maps, cone maps, and integral inverse equations pass.
The triangular chain automorphism is also rebuilt independently. It is a
degreewise integral chain isomorphism but has square-defect ranks `(1,1,0)`.
This shows again that a good vertical equivalence does not replace literal
fold-square commutation.

## 4. Independent factor reconstruction

The coarse three-arm star, its subdivided star, the target interval, and all
inclusion, collapse, and homotopy matrices are rebuilt directly. The clean
calculation recovers:

```text
kernel ranks: (2,2) <-> (4,4)
cone ranks:   (2,5,3) <-> (3,9,6)
```

Every kernel and cone deformation-retract equation passes.

The reviewer additionally changes only the sign on the shifted rich-source
homotopy. With `-H_rich`, every cone identity holds. With `+H_rich`, two
degrees fail. Thus the sign is forced by mapping-cone suspension; it is not
an implementation convention inherited from Work 214.

## 5. Independent interaction sample

Two indexed observations are reconstructed from the schema rather than read
from Work 208:

* adjacent blocks `(2,3)` in an ambient 8-cycle;
* wraparound blocks `(0,1,10^12-1)` in an ambient trillion-cycle.

Both observations take endpoint closure, both admit the complete retract
theorem, and the larger materializes only 76 cells with zero ambient scans.
The adjacent source and target each contain a literal common incidence row.
Copying the blocks apart changes both `H_0` ranks from 1 to 2. Omitting the
halo for `(2,3)` loses state 4 and fails subcomplex closure.

This is a targeted reconstruction, not a replay of all ten Work-214
observations.

## 6. Public comparison and disposition

Only after the clean digest is sealed does the reviewer import Work 214. Ten
public comparison rows agree, including both kernel and cone rank profiles,
the forced sign, the generic-constructor count, and semantic restraint. All
fifteen public mutation attacks and thirteen independent-review attacks are
rejected.

The disposition is `promote-bounded-theorem`. Promotion excludes:

* homotopy-commutative squares and derived-category equivalence;
* branch transport and proof constructors;
* factor completeness and canonical cost;
* dimension ontology; and
* a globally materialized indexed complex.

The evidence supports one common transport law. It does not collapse EML,
factor, or indexed carriers into one ontology.

## 7. Verification

The review identifier is

```text
Coh_poly/work215-typed-resolution-base-change-clean-review/v1
```

The clean, public-comparison, and combined digests are respectively

```text
3dbfa8bc2d7462060f8ea0c9f2fe5d57965f9f2397e5b82f96bddc072ce5c2a4
2cc23111980ddcc79e8a3d57bb3f7c79915857c49199b86ec2c2058609f992c2
a2c38b01f84493930674c33b7092cf4d652bf7f7e13f0a514025b9e4dc847549
```

Theory 11 and its ledger remain byte-identical. Work 216 may now publish
the reviewed theorem and the campaign's evidence atlas in new Theory 12
artifacts.
