# Work log — corrected record of the exp53 raw-table comparison

This file preserves the useful computational content of the original work-38
while retracting its interpretation as a spherical-`6j` projection theorem.
The executable record is
`experiments/exp53_spherical_6j_projection.py`; its historical filename is
retained, but its corrected scope is narrower.

## 1. What went wrong historically

The original experiment attempted to compare the geometric tetrahedral action
with the classical tetrahedral symmetry of a `6j` array.  It placed
`(a,b,c,d,e,f)` into the wrong column pairs,

`(a,d), (b,e), (c,f)`,

and from those pairs generated an irrelevant order-12 subgroup.  That led to
claims about two incompatible edge-symmetry groups and a one-element
intersection.

For the convention compatible with the project's edge reading, the displayed
array is

```text
{ a  b  e }
{ c  d  f }
```

so the opposite-edge columns are `(a,c)`, `(b,d)`, and `(e,f)`.  Column
permutations together with top/bottom interchange in any two columns generate
an order-24 group.  Transported to the project's six edge coordinates, this
group is exactly the geometric action induced by the 24 vertex permutations
of a tetrahedron.

There is therefore no order-12-versus-order-24 incompatibility and no
intersection-one phenomenon.  The convention error is covered by the shared
helpers in `apoly/sixj.py` and by exp53 checks A1–A3.

## 2. Correct scope of exp53

Exp53 re-derives four selected rank-2 associator tables:

- trivial pointed `Z/2`;
- nontrivial pointed `Z/2`;
- Fibonacci; and
- Yang–Lee.

These are raw, fixed-gauge `F` entries read as functions of six edge labels.
They are not convention-fixed pivotal/spherically normalized tetrahedral
symbols.  Exp53 also rebuilds the 20 reduced support points of exp51's binary,
unweighted, geometric-`S4`-constant ansatz.

The only comparison made between those two finite lists is literal coordinate
equality.  Exactly one of the four raw tables—the trivial pointed table—is an
orbit-constant rational tuple equal to an exp51 support point.  This is a
fact about the chosen coordinates.  It does not define a map between moduli
spaces, and it says nothing about categorical realizability of the other 19
support points.

In particular, no conclusion about spherical data can be drawn until one has
specified at least:

- pivotal/spherical normalization and quantum dimensions;
- branching and orientation conventions;
- admissibility and bubble/unit equations; and
- the relevant gauge equivalence.

## 3. Surviving exact diagnostics

The following exp53 results remain valid after the convention correction.

### 3.1 Tetrahedral action

- the geometric edge action has order 24;
- the convention-correct standard `6j` edge action has order 24; and
- the two sets of edge permutations are equal.

A raw fixed-gauge `F` reading distinguishes path, total, and channel edge
roles.  The stabilizer of those roles inside the geometric action has order
two.  This explains why a raw table need not itself be constant on geometric
edge-colouring orbits, without implying anything about its normalized
tetrahedral symbol.

### 3.2 Raw orbit splitting

| raw table | geometric orbit splits |
|---|---|
| trivial pointed `Z/2` | none |
| nontrivial pointed `Z/2` | orbit 8 |
| Fibonacci | orbits 8 and 9 |
| Yang–Lee | orbits 8 and 9 |

These are fixed-gauge raw-table diagnostics.  They are not categorical
symmetry obstructions.

### 3.3 Literal overlap with exp51 support

The trivial pointed table gives the tuple

`(1,0,0,0,0,1,0,0,1,0,0)`,

supported on orbits `{0,5,8}`.  That tuple is one of exp51's 20 reduced
support points.  Among the four selected raw tables it is the only literal
coordinate match.

The statement stops there.  It neither classifies the other 19 support points
nor tests whether they admit associator, pivotal, or spherical data.

### 3.4 Channel pentagon and plain edge sum

The Fibonacci raw `F` data pass the channel-form associator identity for all
47 admissible index tuples tested.  When the same raw entries are inserted
instead into exp51's unweighted plain edge contraction, exp53 records:

| raw table | nonzero plain-sum residuals among 512 boundary labels |
|---|---:|
| trivial pointed `Z/2` | 0 |
| nontrivial pointed `Z/2` | 0 |
| Fibonacci | 23 |
| Yang–Lee | 23 |

This demonstrates that the two contractions are not interchangeable on these
raw nonpointed tables.  It does not evaluate a dimension-weighted,
convention-correct Turaev–Viro contraction.

### 3.5 Coefficient fields

The raw Fibonacci and Yang–Lee tables contain irrational entries, whereas
the 20 reduced exp51 support tuples are rational.  Hence those raw tuples are
not literally equal to exp51 support tuples.  Rescaling or normalizing
spherical data has not been computed, so rationality is not being used as a
categorical exclusion.

## 4. Withdrawn claims

The following table is retained solely as an audit trail.

| historical claim | corrected status |
|---|---|
| the relevant `6j` edge group has order 12 | false; the compatible action has order 24 |
| recoupling and geometric tetrahedral actions meet only at the identity | false; the convention-correct edge actions are equal |
| exp53 constructs a spherical-`6j` projection | false; it compares four raw coordinate tables with one reduced support set |
| the image of that projection is one point | unsupported; only one literal raw-coordinate overlap is established |
| the other 19 points have no `F`-symbol lift and are artifacts | unsupported; their categorical realizability is not tested |
| raw Fibonacci/Yang–Lee failure of the plain sum excludes their state sums | false inference; normalized dimension-weighted data are absent |

No active result in this log relies on any withdrawn claim.

## 5. Check inventory

The corrected exp53 inventory has 32 checks:

```text
§A  convention-correct tetrahedral action                          4 checks
§B  raw-table orbit splitting                                      8 checks
§C  literal trivial-table coordinate overlap                       3 checks
§D  raw coefficient-field and orbit diagnostics                    3 checks
§E  channel identity versus raw unweighted plain sum               7 checks
§F  exact overlap with the restricted exp51 support                4 checks
§G  scope guards                                                   3 checks
```

The four informational checks in §B print each table's split list; B1–B4
then assert the expected lists.

## 6. Reproduction

Use Environment A from any working directory; exp53 now installs the
repository root on `sys.path` before importing `apoly.sixj`.

```bash
conda run -n apoly python experiments/exp51_pentagon_variety.py
conda run -n apoly python experiments/exp53_spherical_6j_projection.py
```

The reproduced summaries are `28 PASS, 0 FAIL` for exp51 and
`32 PASS, 0 FAIL` for exp53.  Exp53 was also run by absolute path from
outside the repository, confirming the `sys.path` bootstrap.  Wall-clock
timings are informational and machine-dependent.

## 7. Corrected conclusion

Exp53 supplies two useful regressions: a convention-safe identification of
the standard tetrahedral `6j` edge action with geometric tetrahedral symmetry,
and an exact raw-coordinate comparison between four selected `F` tables and
the reduced support of a restricted unweighted tensor scheme.  The literal
overlap has size one.

That finite overlap is not a classification invariant of fusion categories.
A genuine comparison requires normalized spherical tetrahedral data and the
full weighted local identities before any realizability or classification
claim can be made.
