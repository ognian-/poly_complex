# Work 2-39 — Survivor-directed screening and third-generation recursion

Status: complete.  Thirty-eighth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-38.md` §8).  The 299 Work-2-38 quotient survivors
were given explicit dual coordinates and root-incidence orbits; 218,592
alternative-label and flip-rooted birth cells were screened; their literal
path cost and opposite-orientation companions were measured; and the birth
template was checked at generation three and for every unordered distinct
fresh-label pair.  No global theorem is claimed: the new cells raise the old
coordinate span from 16 to 240 but leave 75 old directions, and every
screened attachment raises graph-cycle rank exactly as much as boundary
rank, so total finite-cut `H1` remains 315.

Date: 2026-08-23

Artifacts:

- `apoly/graded_survivor_completion.py` — explicit survivor-dual basis,
  automorphism stratification, complete candidate evaluation, relative
  new-edge rank calculation and third-birth factorization certificate;
- `experiments/exp238_graded_survivor_completion.py` — deterministic
  fail-fast regression gates;
- `experiments/review238_probe.py` — independent rank, generic-link and
  third-generation replay audit;
- `work2-39.md` (this log);
- `theorem-ledger.json` — one additive computed row,
  `homology.graded-survivor-completion` (144 records total).

The complete certificate digest is
`ce36b17aafb41a7033ddd440808d7d4346974ddb5e0041d6115fbde3c41ccd8f`.

---

## 0. Executed scope and verdict

This work executes the four-part Work-2-38 recommendation as one bounded
calculation.

1. The rank-16 Work-2-38 evaluation space was row-reduced in the sealed 315
   rooted coordinates.  Every one of the 299 nonpivot quotient classes was
   paired with an explicit combination of old dual cocycles annihilating the
   whole rank-16 family.  Root signatures were transported under all 108
   affine simplicial torus automorphisms.
2. Two structurally new candidate families were evaluated directly in those
   survivor coordinates: all 119 alternative unordered label pairs on every
   stellar child face, and all 120 pairs on both new faces after every root
   flip.  Both local orientations were retained.
3. A deterministic basis of every measured old-coordinate gain was replayed
   with its actual path edges.  Relative boundary rank was computed in the
   direct coordinates

   ```text
   old oriented H1 coordinates direct-sum newly introduced edge coordinates.
   ```

   The unused opposite orientation of every selected schema was then added
   as the smallest replay-backed companion bundle.  A bundle was acceptable
   only if it strictly lowered total expanded `H1`.
4. A fresh generation-three search was performed.  The generic local formula
   was replayed for all 120 unordered distinct label pairs at generations
   one, two and three and on a flip-rooted link.  The fixed 0000/0001 formula
   was also transported through the complete declared third-generation
   geometric orbit.

The finite boundary is:

```text
one named labelled 3x3 torus over F_2
the exact Work-2-38 rooted/oriented complex and 315 dual coordinates
all 299 deterministic Work-2-38 quotient survivor coordinates
all 108 unlabelled torus automorphisms acting on root descriptors
288 stellar roots x three child faces x 119 new label pairs x two orientations
27 flip roots x two new faces x 120 label pairs x two orientations
only deterministic old-coordinate pivots replayed as attachment paths
the unused local orientation tested as a companion for every selected schema
third generation: two ancestor labels 0000/0001, all three child faces,
    all three generations and both orientations
all 120 unordered distinct divergent labels checked on representative links
residual depth at most two; source returns/backtracks excluded in fresh search
old ids and all pre-existing births fixed by endpoint maps
```

## 1. The explicit 299-dimensional survivor system

### 1.1 Quotient and dual pairing

Highest-bit elimination of the Work-2-38 evaluation rows gives pivot class
indices

```text
13, 29, 46, 62, 78, 96, 112, 129,
145, 162, 178, 195, 212, 229, 247, 263.
```

The other 299 original rooted classes form the deterministic quotient basis.
For every nonpivot coordinate, triangular solving sets that free coordinate
to one and constructs a combination of the 315 old cocycles annihilating all
sixteen Work-2-38 rows.  The resulting pairing with the 299 quotient classes
is literally `I_299`.

```text
old rooted H1 rank                                           315
Work-2-38 evaluation rank                                     16
quotient class / annihilator basis rank                299 / 299
annihilator pairing                                      I_299
annihilator support profile                    1:283, 2:16
```

The survivor-class digest is
`e90c8072052f958fff6c6a2bef6357ff888c85042cf8a6eed020b49ddc533ecd`;
the annihilator-basis digest is
`db8b3d9e7bf808c614e67aa41bded77f4fa9d7f628576fd2735545aabed2a6b2`;
and the complete survivor certificate digest is
`b809b66e2ed53d052da4f3b96b9375a1642e931b124fdbd9db46b2835dca2ff0`.

### 1.2 Root-incidence sectors

In this deterministic basis the survivors have:

```text
cycle support profile                              2:12, 4:252, 6:35
root-incidence count profile                              0:12, 2:287
rootless sector                                                  12
flip/flip sector                                                  15
stellar/flip sector                                              272
stellar/stellar sector                                             0
```

These are basis-coordinate profiles, not an invariant direct-sum
decomposition of global homology.  Their main use is search guidance: after
the first fixed label pair, every retained root-supported coordinate is
mixed stellar/flip or flip/flip, while twelve coordinates have no root edge.

### 1.3 Quotient by torus automorphisms

Each root signature is transported through the complete 108-element affine
simplicial automorphism group, with move kind and stellar label retained.
Canonical orbit keys give:

```text
survivor coordinates                                           299
distinct literal root signatures                               288
canonical root-signature orbits                                100
orbit-size profile over survivor coordinates
    size 1:12, size 27:3, size 54:99, size 108:185
```

The twelve singleton rows are precisely rootless signatures.  The root-orbit
digest is
`7ac04d2bc95b3929e4cbd5478b23a3260cb830a9a076bfb111c774a25fba463c`.
The automorphism quotient acts only on root descriptors; it does not declare
the distinct old semantic labels symmetric.

## 2. Survivor-directed candidate evaluation

### 2.1 Generic local cell

Let a source face be `(x,y,z)` and let the two divergent stellar moves carry
distinct labels `a,b`, creating birth `n`.  The tested cell is

```text
A: stellar(a) on (x,y,z); stellar(b) on (x,y,n)
B: stellar(b) on (x,y,z); stellar(a) on (x,z,n); flip(z,n).
```

The endpoint map fixes the source and swaps the two later births.  Reversing
the ordered edge `(x,y)` supplies the other local orientation.  The formula
specializes to the Work-2-37/38 template and is replayed generically in §4.

Only the two initial source edges can have nonzero old dual values; later
path edges receive the same declared zero gauge as Work 2-38.  Candidate
evaluation is therefore the XOR of those two exact oriented-edge values.

### 2.2 Alternative-label stellar family

The already-sealed pair `0000/0001` is excluded.  The other 119 unordered
pairs give

```text
288 stellar roots x 3 child faces x 119 pairs            102,816 schemas
x 2 local orientations                               205,632 candidates
zero / nonzero reduced-survivor evaluations          89,376 / 116,256
distinct reduced vectors                                        1,905
reduced support profile                              0:89,376, 2:116,256
old-coordinate rank                                                240
new rank beyond Work-2-38                                          224
remaining old quotient rank                                         75
orientation-equal / orientation-different schemas       102,816 / 0
```

The zero vector occurs 89,376 times.  The 1,904 nonzero vectors have the
complete multiplicity profile

```text
multiplicity     6  18  30  42  54  66  78  90  102 114 126 138 150 162
vector count   240 224 208 192 176 160 144 128  112  96  80  64  48  32
```

The family digest is
`2deadd981b90577d6f3d2ed92bebd9e26843e54ec34c1fd4c9fc2772047aef8d`;
its evaluation-stream digest is
`4f2470fb0e5e902f3f3f657b6414762d4d536fc67c71f9909589f643f9c4ad62`.

### 2.3 Flip-rooted birth family

Every root flip replaces two faces by two faces sharing a new diagonal.  On
each new face that diagonal is used as the distinguished ordered edge:

```text
27 flip roots x 2 new faces x 120 pairs              6,480 schemas
x 2 local orientations                              12,960 candidates
zero / nonzero reduced-survivor evaluations          12,960 / 0
distinct reduced vectors                                      1
old-coordinate / new-survivor rank                          0 / 0
```

Thus this natural flip-supported family is structurally valid but invisible
to every old rooted dual, including all 299 Work-2-38 survivor duals.  Its
family digest is
`916269e457a2c7b3e46fa7dbacc4ffccb05920a43cbc507603b2c74ba445dfd7`;
its stream digest is
`9012a943f0f10b01c07fb7fd5027dce6b43415008a9c904a61a1686c98309dc1`.

### 2.4 Union and selected basis

The family order does not change marginal rank:

```text
alternative then flip gains                              224, 0
flip then alternative gains                                0, 224
union candidates / schemas                       218,592 / 109,296
union old-coordinate rank                                  240
union gain beyond Work-2-38                                224
old-coordinate survivors after union                        75
selected cells                                             224
selected family profile              stellar-alternative-label:224
```

The selected-evaluation digest is
`70059cb4f6cf354020e1ebcfb602386e9b9054654bb024c84ad4b7fadcf35f30`;
the union evaluation-stream digest is
`03e4d9c0c2c3cb91b9b83bced2c82dca84cb086aece78a26754cf9d7fa893453`;
and the union audit digest is
`3131685b1cd37db09a5a774b214f8f12cd57265a4f428742ba377cbff53db15d`.

This is substantial coverage of the old quotient, but it is not yet a
homological gain in the expanded complex.

## 3. Exact cycle-neutrality screen

### 3.1 Relative-rank convention

Every selected branch is replayed and all of its vertices and directed edges
are adjoined to the Work-2-37 oriented skeleton.  For each cell, the old part
of its boundary is represented by its exact 315-bit dual evaluation and each
new boundary edge receives its own coordinate.  Elimination of these
augmented rows computes the boundary-rank increment modulo the entire old
boundary image.  This retains the relocated Work-2-38 directions and avoids
mistaking old-quotient rank for total homology.

### 3.2 Independent old-coordinate basis

Attach the sixteen Work-2-38 cells and the 224 newly selected cells:

```text
cells / distinct boundaries                              240 / 240
old evaluation rank                                            240
new vertices / edges                                     480 / 720
graph-cycle increment                                         240
relative boundary-rank increment                              240
relative boundary kernel                                        0
expanded graph-cycle / boundary rank                82,437 / 82,122
expanded H1 rank / strict gain                            315 / 0
necessary new 3-cells                                            0
```

The attachment digest is
`123b59af69096bbb676b27d9dde7b4deb7b55b41cce65f85dee9a623237f1c78`.

### 3.3 Opposite-orientation companion bundle

Add the unused orientation of all 240 selected geometric schemas as the
smallest structural companion attempt:

```text
base / companion / total cells                     240 / 240 / 480
distinct boundaries                                            480
old evaluation rank                                            240
new vertices / edges                                   720 / 1,200
graph-cycle increment                                         480
relative boundary-rank increment                              480
relative boundary kernel                                        0
expanded graph-cycle / boundary rank                82,677 / 82,362
expanded H1 rank / strict gain                            315 / 0
necessary new 3-cells                                            0
```

The companion digest is
`74ebb71068a9025a4691f373eda007a689f850dacf88936addb6bd0eb109eb3a`.

Neither screened mode meets the acceptance criterion.  No additional cell
family is promoted as a cycle-neutral completion.  The complete verdict
digest is
`e968f90473296b54ca35bbf31945e19fd16afc5ed594ca49cdaba278d5a05d8b`.

The exact equality

```text
Delta rank(partial_2) = Delta graph-cycle rank
```

holds once for every selected cell in both modes.  These cells relocate old
directions to their new path cycles one-for-one.  Even a dependent old
evaluation supplied by the other orientation has an independent new-edge
boundary and therefore kills only the additional cycle that it creates.

## 4. Third-generation and all-label birth recursion

### 4.1 Fresh generation-three search

The representative source has twelve vertices and three births, 9, 10 and
11.  On child face `(0,1,11)`, a fresh provenance-only search gives:

```text
branch path counts by residual depth                 1, 48, 3,936 each
first (sum depth,max depth) score                              (3,2)
minimal depth-pair strata                           (1,2):3, (2,1):3
minimal endpoint strata / raw path pairs                       6 / 12
```

The selected formula is Work 2-37 shifted by two birth generations:

```text
A residuals: 1-3 on (0,1,12), label 0001
B residuals: 1-3 on (0,11,12), label 0000; 2-2 on (11,12)
```

The search digest is
`e4ef3f1c4e7c6f46babacd1b5c66ecbc9d212fbf9460909ab57a78a7fb1978d8`.

### 4.2 All unordered distinct label pairs on representative links

There are `C(16,2)=120` unordered distinct fresh-label pairs.  The generic
formula in §2.1 was replayed on all three child faces and both orientations:

```text
generation 1 local presentations / closed                 720 / 720
generation 2 local presentations / closed                 720 / 720
generation 3 local presentations / closed                 720 / 720
flip-rooted local presentations / closed                   480 / 480
total local all-pair closed / failed                     2,640 / 0
identity / birth-permuting endpoint maps                  0 / 2,640
```

The complete local-label digest is
`5d6639fa00f75e2b9466e5b8e0ab01d15347b0d6bb8a3d9d1d19f6294f034b8e`.

### 4.3 Complete fixed-pair third-generation orbit

The materialized orbit contains:

```text
stellar roots                                                   288
first child faces x first ancestor labels                     3 x 2
second child faces x second ancestor labels                   3 x 2
distinct three-birth sources                                 10,368
third child faces per source                                      3
geometric schemas                                            31,104
local orientations per schema                                     2
fixed-pair presentations                                     62,208
closed / failed presentations                            62,208 / 0
identity / birth-permuting endpoint maps                 0 / 62,208
root-label profile                             all 16 labels x 3,888
ancestor-label-pair profile                      all 4 pairs x 15,552
```

The complete orbit digest is
`80f32bd4cbc1f710f8356515211222319158b4186214004e23bea2b4754b1ee3`.

### 4.4 Factorized all-pair statement

The local all-label check and complete fixed-pair geometry check have the
same label-parametric guarded constructors and endpoint swap.  Their
Cartesian product therefore certifies

```text
62,208 fixed-pair geometric presentations x 120 label pairs
    = 7,464,960 factorized all-pair presentations.
```

Those 7,464,960 products were **not materialized individually**.  The result
is a finite link-relative factorization, not yet a proof by induction over
arbitrary birth generation.  The complete third-birth audit digest is
`2bba8aafe25eb458889cae4c6813674c7ecbc1cd4c81273b9daaa9faddfbbe9c`.

## 5. What this says about a global theorem

This work gives three useful advances and one sharp negative screen.

First, the 299 Work-2-38 survivors are no longer an undifferentiated rank.
They have an explicit dual basis, `I_299` pairing, and 100 root-signature
orbits.  In the deterministic basis, the root-supported part is dominated by
272 stellar/flip coordinates, with fifteen flip/flip and twelve rootless
coordinates.  This identifies the sectors future cells must actually see.

Second, changing the divergent stellar labels is powerful in old
coordinates: it contributes 224 new independent directions and raises the
measured span to 240.  The most obvious flip-rooted birth family contributes
none.  Raw cell count and apparent flip support therefore do not predict
dual coverage.

Third, the local birth identity is now stable through three generations and
all unordered distinct labels on the declared links.  Its formula is
genuinely birth-relative: replace the current newest birth by `n`, create the
next birth and apply the same stellar/stellar/flip pattern.  This is strong
evidence for a uniform link lemma.

The negative screen is equally important: neither the independent basis nor
its opposite-orientation companions lower total `H1`.  Across 240 and 480
replayed cells respectively, every boundary-rank gain is paid for by one new
graph cycle.  A global completion cannot be obtained merely by repeating
these path-creating diamonds, even when their old dual span is large.

There is no global coherent-groupoid, confluence, termination, normal-form,
finite descendant-reduction or Church-Rosser theorem.

## 6. Verification

### 6.1 Cold certificate

The full constructor was run cold.  It reconstructed all semantic parents,
the complete root-forward complex, the 315 rooted duals, the immediate
oriented skeleton and the sealed Work-2-38 family; constructed all 299
survivor duals; screened 218,592 candidates; replayed both attachment modes;
and reran all local-label and third-generation presentations.  Runtime was
`5,684.049` seconds.

The certificate digest is
`ce36b17aafb41a7033ddd440808d7d4346974ddb5e0041d6115fbde3c41ccd8f`.

### 6.2 Fail-fast experiment

```text
$ python experiments/exp238_graded_survivor_completion.py
PASS: 41 graded survivor-completion gates
```

### 6.3 Independent review

`experiments/review238_probe.py` does not import the Work-2-39 module.  It
independently checks the published quotient/rank identities, rebuilds the
generic all-label local cells and replays the complete fixed-pair
third-generation orbit.

```text
$ python experiments/review238_probe.py
PASS: 12 independent findings
```

## 7. Scope boundary

This certificate does not claim:

- that the 100 root-signature orbits are a basis-independent decomposition;
- that the 75 old-coordinate survivors have yet been explicitly
  restratified after adjoining the rank-224 alternative-label span;
- that zero evaluation of the flip-rooted family obstructs all possible
  flip-supported or mixed cells;
- that killing 240 old coordinates lowers total expanded `H1`;
- that opposite orientation exhausts possible replay-backed companion or
  path-contraction cells;
- that the 7,464,960 factorized label/geometry products were materialized;
- an inductive theorem from three checked generations;
- coverage of all ancestor labels, arbitrary supports, arbitrary residual
  depths or every descendant critical-schema kind;
- confluence, termination, a normal form, Church-Rosser or global coherent
  completion;
- any result beyond `F_2` and the named labelled 3x3 torus;
- invariance or repair of `Phi_M`;
- merger with the separate integral lineage, or extension to other
  manifolds, covers, embeddings, dimension three, recovery or succinctness.

## 8. Recommended next scope

Execute a **post-240 survivor and path-reuse completion audit**.

1. Construct the exact 75-dimensional quotient and its annihilating dual
   basis after the full rank-240 label family, then repeat the root-incidence
   and 108-automorphism stratification.  The current 299-sector profile is a
   guide, not a substitute for this new quotient.
2. Search first in the remaining mixed stellar/flip and rootless orbit
   sectors.  De-prioritize the tested flip-rooted birth template, whose entire
   12,960-row evaluation is zero, but retain other flip/stellar and
   flip/flip path shapes with genuinely different old edges.
3. Impose a path-reuse constraint before expensive replay: candidates should
   have boundaries in the existing expanded skeleton or share new path
   edges/vertices so that a bundle can satisfy

   ```text
   Delta rank(partial_2) > Delta graph-cycle rank.
   ```

   Evaluate complete local bundles in augmented old-H1/new-edge coordinates,
   not one old-evaluation pivot at a time.
4. Turn the three-generation formula into a symbolic link-relative lemma.
   Verify constructor naturality, label-parametric `Phi_M` equality and the
   endpoint birth transposition once for a generic newest-birth link; then
   audit coverage of descendant critical schemas and all sixteen ancestor
   labels.  Only that coverage can promote the current factorization to an
   induction.

A global theorem remains conditional on strict total-`H1` reduction to zero
and an inductive exhaustion of descendant critical schemas.
