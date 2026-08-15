# Work 70 — bounded adjacent-polygon generalization and falsification

Status: complete and independently reviewed after correction of the initial
adjacent-size conclusion.

This Work exhausts exactly the pentagon, hexagon, and heptagon for the three
evaluation variants allowed by Detour 1.  Two generic variants produce a
canonical saturated constant-relation comparison.  The historical
two-parameter construction remains useful only as a rooted labelled
presentation: its six signed generators are not invariant under cyclically
moving the marked edge.  An independent review rescued the adjacent-size
direction: once the insertion site is included as data, adjoining its ear is
a canonical associahedral facet embedding that preserves all defects up to a
triangulation-independent ear term.

Artifacts:

- `apoly/polygon_gap.py` — exact Sage polygon, face, defect, Smith, graded, and
  specialization certificates;
- `experiments/exp85_polygon_gap.py` — 83 deterministic exact assertions with
  independent reconstruction and malformed controls;
- this Work log.

## 1. Canonical and chosen ingredients

The following data are canonical after fixing a cyclically labelled convex
`n`-gon:

- all triangulations as maximal noncrossing diagonal sets;
- the lex-oriented flip graph and its integral cycle lattice;
- square and pentagon two-face boundaries;
- and telescoping potential differences around oriented graph cycles.

The triangle evaluation, coefficient ring, defect ideal, grading, zero
occurrences, signed deduplication, occurrence representatives, spanning-tree
cycle basis, and marked two-parameter edge are separate choices.  The module
stores this split explicitly and rejects undeclared variants or polygons
outside `n in {5,6,7}`.

## 2. The three exact variants

The bounded panel contains nine rows.

### Direct vertex labels

Vertex `i` has an independent variable `x_i`, and triangle `(i,j,k)`
contributes `x_i*x_j*x_k`.

### Universal triangle variables

Every triangle `(i,j,k)` has its own independent variable `t_i_j_k`.

### Rooted two-parameter specialization

A marked positively oriented boundary edge carries `(a,b)` and every other
vertex carries `1`.  The default edge `(1,2)` gives the exact Work-53 word

```text
[1,a,b,1,...,1].
```

The first two variants are unrooted once the cyclic labels are fixed.  The
third is not.

## 3. Literal comparison maps

Every row constructs, rather than infers from counts,

```text
two-faces -> graph cycles -> flip occurrences -> distinct defects
                                             -> constant relations
                                             -> minimal generators.
```

The implementation verifies:

- `d1*d2=0` for graph incidence and face boundaries;
- saturated integral fundamental-cycle and face-coordinate lattices;
- telescoping of every potential difference around every cycle;
- occurrence-to-defect factorization with both first and last representative
  sections;
- the complete saturated integer kernel of the coefficient matrix;
- equality of the two face-to-defect routes; and
- the literal zero map from graph cycles to the minimal-generator syzygy
  coordinates.

Smith profiles are asserted only for constant integral matrices.  Ranks of
polynomial syzygy targets are computed over the displayed fraction fields and
are not promoted to freeness or torsion claims.

## 4. Generic variants: one tetrahedral-boundary family

For both the direct-label and universal-triangle variants, the coefficient
matrix is the same signed boundary matrix from triangle variables to
four-subset defects.  The exact bounded profiles are:

| `n` | triangulations | flips | graph-cycle rank | defects `D=C(n,4)` | coefficient rank `r=C(n-1,3)` | constant-relation rank `D-r` |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 5 | 5 | 1 | 5 | 4 | 1 |
| 6 | 14 | 21 | 8 | 15 | 10 | 5 |
| 7 | 42 | 84 | 43 | 35 | 20 | 15 |

At each size, graph cycles surject onto the saturated constant-relation
lattice.  They still map to zero on the minimal-generator syzygies.  The
generic cokernel ranks at that final layer are respectively `3,9,19`.

These are exact finite rows, not a theorem for every polygon.  In particular,
the two generic evaluations have more variables and defects than Work 53's
specialized presentation.

## 5. Rooted specialization and the decisive obstruction

After sign normalization, every rooted two-parameter row has

```text
3 distinct defect classes,
coefficient/ideal rank 2,
one constant relation,
one minimal Koszul syzygy missed by graph cycles.
```

The numbers of zero flip occurrences at `n=5,6,7` are `0,2,16`.  At `n=6`,
the default root reproduces Work 53's signed defect set and its two zero
occurrences.

The orientation-sensitive signed presentation is not root invariant.  With
the same lexicographic edge orientation,

```text
marked edge (0,1): 3 signed classes,
marked edge (1,2): 6 signed classes.
```

Both normalize to the same three sign classes and the same gap profile.  The
historical six-generator resolution is therefore an invariant of the named
rooted, lex-oriented Work-53 presentation, not of the unrooted hexagon and not
of an adjacent-`n` polygon family.

Specializing `b=1` collapses the displayed rank-two ideal to `<a-1>`, while
identifying all generic variables annihilates all defects.  These controls
make the dependence on label independence and specialization explicit.

## 6. A chosen insertion site gives an exact facet embedding

The initial implementation correctly observed that a bare compatible label
word does not choose an adjacent-size map, but incorrectly concluded that its
recorded insertion-site datum was insufficient.  Independent review supplied
the missing construction.

For a site `i`, insert the new vertex `w=i+1` and relabel an old vertex by

```text
s_i(j) = j       for j<=i,
         j+1     for j>i.
```

Let `R=s_i(i+1 mod n)`, fix the target diagonal
`delta_i=sort(i,R)`, and add the ear `e_i=sort(i,w,R)`.  On diagonal keys,

```text
F_i(T) = sort(s_i(T) union {delta_i}).
```

This maps the entire associahedron for the `n`-gon onto the facet of the
`(n+1)`-gon associahedron consisting of triangulations that contain
`delta_i`.  Explicit signed coordinate maps `F0,F1,F2` send every
triangulation, flip, and square/pentagon two-face and satisfy

```text
d1_target F1 = F0 d1_source,
d2_target F2 = F1 d2_source.
```

The complete bounded counts at every site are

| step | vertices | flips | two-faces |
|---|---:|---:|---:|
| `5 -> 6` | 5 | 5 | 1 |
| `6 -> 7` | 14 | 21 | 9 |

All image cells occur in the independently enumerated target complex.

The three potential variants are natural up to the one added ear:

```text
direct labels:      Phi(F_i T) = iota_i(Phi(T)) + x_i*x_w*x_R,
triangle variables: Phi(F_i T) = iota_i(Phi(T)) + t_e_i,
rooted/unit:         Phi(F_i T) = Phi(T) + ell_i*ell_(i+1 mod n).
```

The added term is independent of `T`; hence every oriented flip defect is
preserved, with the exact sign forced by the target's lexicographic edge
orientation.  The gate checks all 22 generic variant/site maps and all 50
valid rooted edge/site pairs.  Their rooted delta histograms are

```text
5 -> 6:  1^10, a^5, b^5,
6 -> 7:  1^18, a^6, b^6.
```

Inserting directly between `a` and `b` is rejected because it destroys the
declared adjacent root edge, and the panel stops at `n=7`.  The positive
result depends on the chosen site; it is not a choice-free map selected by
the label word alone and is not promoted to an all-`n` theorem.

## 7. Reproduction and controls

Run in Environment A:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp85-pycache \
  sage -python -u experiments/exp85_polygon_gap.py
```

The gate passes `83 PASS, 0 FAIL`.  It independently reconstructs every
triangulation, flip, induced square/pentagon, graph cycle, and coefficient
matrix.  It changes the spanning-tree root, first/last representative,
cyclicly marked edge, parameter specialization, and variable identifications;
checks the exact graded Betti tables; exhausts 72 chosen-ear embeddings;
rejects a hidden fan restriction and a forged ear delta; and detects one
corrupted edge orientation by failed telescoping.

## 8. Exact nonclaims

Work 70 does not prove:

- a formula or comparison-gap theorem for all `n`;
- a choice-free adjacent-size cellular map selected by a bare label word, or
  any adjacent-size theorem beyond `5 -> 6 -> 7`;
- that the Work-53 six signed generators are unrooted invariants;
- that fraction-field ranks determine integral polynomial syzygy modules;
- a Plücker, cluster, or Gröbner resolution theorem; or
- that the common `n=5,6,7` generic matrix pattern persists beyond the bounded
  panel.

## 9. Independent adversarial review

The first review independently confirmed every polygon, matrix, Smith,
Betti, root, and specialization result, but found the false adjacent-size
negative and supplied the ear construction now implemented in Section 6.
The final read-only replay signs off all 72 corrected maps: 22 generic
variant/site maps and 50 rooted edge/site maps.  It checked 738 vertex-map,
1,032 edge-map, and 408 two-face-map columns, all 144 cellular squares, 738
potential identities, 1,032 signed defect identities, and every ring
injection through an explicit left inverse.  Every nonzero cellular
coefficient is `+1`, and the two rooted delta histograms above were recovered
exactly.

The adversarial panel rejected all eleven forbidden between-`a,b` choices and
the out-of-scope upper-cap insertion, and retained all six bounded nonclaims.
Work-53, Work-55, and Detour regressions pass.  Thus the first review's
counterexample was incorporated as the positive chosen-ear theorem and then
audited by a separate read-only replay before sign-off.
