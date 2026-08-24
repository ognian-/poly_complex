# Work 2-43 — Rootless inverse/unit completion and nonabelian checkpoint

Status: complete.  Forty-second implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-42.md` §8).  All twelve remaining rootless
length-two cycles are exact guarded `2-2/2-2` inverse loops.  Their two edge
defects agree, hence their total `F_2^4` defect vanishes.  Adjoining an
independent basis of eleven loop-to-identity cells lowers finite named-torus
`F_2` homology to `H1=H2=H3=0`.  A signed maximal-tree word presentation is
now constructed for the rooted core and related to the oriented complex by
the inherited inverse/backtrack and leaf Tietze collapses.  Its mod-two
abelianization vanishes, but the group has not been simplified to the
trivial group; simple connectivity and a global theorem are not claimed.

Date: 2026-08-24

Artifacts:

- `apoly/graded_rootless_unit_completion.py` — exact inverse-loop audit,
  local-link/torus canonicalization, guarded inverse/unit lemma, rank-11
  completion and rooted-core group-presentation checkpoint;
- `experiments/exp242_graded_rootless_unit_completion.py` — 81 fail-fast
  regression gates;
- `experiments/review242_probe.py` — independent loop, rank, chain and
  presentation arithmetic;
- `work2-43.md` (this log);
- `theorem-ledger.json` — additive computed row
  `homology.graded-rootless-unit-completion` (148 records total).

The complete certificate digest is
`875a9f94b136dc0355db0ae61a7bc5856c434f160da364bf6aa7af02afdb36d3`.

---

## 0. Executed scope and verdict

This work executes the focused inverse/unit and nonabelian scope proposed in
Work 2-42.

1. The twelve original rootless length-two fundamental cycles are rebuilt
   edge by edge and ordered as directed loops.
2. Each pair is checked for complete endpoint reversal, encoded-action
   reversal, inverse move descriptors, exact dual evaluation and total
   four-bit defect.
3. Every admissible loop is compared with the empty identity path.  A
   deterministic independent basis is selected modulo the exact rank-37
   Work-2-42 star.
4. Exact labelled local-star schemas and all 108 torus images are computed.
5. A constructor-natural guarded inverse lemma is separated from the new
   choice to adjoin identity two-cells.
6. Ordered signed chord words are streamed for the rooted maximal-tree
   presentation.  The rooted and oriented generator counts are kept
   distinct and the Work-2-37 Tietze collapse is recorded explicitly.
7. The proposed generation of the seven Work-2-42 four-edge schemas is
   tested at the literal-boundary level and scoped precisely at the missing
   relative-chain-map level.

The finite chain result is

```text
Work-2-42 finite H1                                         11
new independent guarded unit cells                          11
Work-2-43 finite H1                                          0
new vertices / new edges                                   0 / 0
completed H2 / H3                                          0 / 0

old / new boundary rank                         82,186 / 82,197
old / new C2 count                              199,717 / 199,728
old / new boundary kernel                       117,531 / 117,531
```

This is the first point in the lineage at which the completed finite
named-torus chain complex is acyclic over `F_2`.  It is not yet a proof that
the completed two-complex is simply connected.

## 1. The twelve rootless length-two loops

### 1.1 Structural admissibility, not a hash decision

For a two-edge support `{e,f}`, the audit first finds an ordering satisfying

```text
source(e) = target(f)
target(e) = source(f).
```

It then checks more than endpoint equality.  The encoded action carrier
before `e` must equal the encoded action carrier after `f`, and conversely;
the move descriptors must be inverse-compatible.  A flip is paired with a
flip across the other diagonal, while a stellar move would have to pair its
created vertex with a `3-1` removal.  Only after these guards pass is the
defect compared with the zero-defect empty path.

Every one of the twelve cycles passes:

```text
rootless length-two cycles                                   12
directed two-step loops                                      12
exact encoded inverse-action pairs                           12
move-kind profile                               (2-2,2-2):12
zero-total-defect loops                                      12
admissible loop-to-empty candidates                          12
defect-obstruction subspace rank                              0
```

The exact edge-index inventory is

```text
class   directed edge indices       descriptor diagonals       edge defect
  0       (0,   18)                 (2,3) then (0,5)              0001
  1       (1,  614)                 (1,6) then (0,7)              1011
  2       (3, 1196)                 (1,6) then (0,7)              1011
  3     (601, 1774)                 (2,3) then (0,5)              0001
  4       (5, 2314)                 (1,6) then (0,7)              1011
  5     (603, 2814)                 (2,3) then (0,5)              0001
  6       (7, 3298)                 (1,6) then (0,7)              1011
  7       (9, 3780)                 (1,6) then (0,7)              1011
  8      (11, 4242)                 (1,6) then (0,7)              1011
  9      (13, 4684)                 (1,6) then (0,7)              1011
 10      (15, 5060)                 (1,6) then (0,7)              1011
 11      (17, 5432)                 (1,6) then (0,7)              1011
```

The two edges of each loop have the same defect:

```text
(0001,0001)                                                   3
(1011,1011)                                                   9
```

Consequently every loop has total defect `0000`.  This is not a gauge
choice: the concrete defects are replayed from the structural edge keys.
Each boundary also evaluates to the unit vector of its own rooted-H1 class.

The complete loop-witness stream digest is
`fcf7b0f1bc98b135cb43378e44521a50a9bcf8ce42d4896915b410640afb3aa9`;
the aggregate audit digest is
`5dd2e5724aa651aad6749f329effb411fe7c9574bd7d8a16369cce7ce9d0270b`.

### 1.2 Coarse incidence versus exact labelled local links

The same two resolutions must not be conflated.

```text
descriptor-incidence schemas                                 2
exact labelled local-star schemas                            12
exact local-star multiplicity profile                      1:12
```

The coarse quotient remembers descriptor support incidence, old/birth
roles and defects; it sees exactly the `3/9` split above.  The exact key
retains the complete labelled one-ring carriers at the source,
intermediate and final stages, then canonicalizes under all
provenance/label-preserving local bijections.  At that resolution every
witness is distinct.

All 108 affine torus automorphisms are applied to every complete structural
loop:

```text
abstract images per loop                                    108
total loop/image memberships                              1,296
distinct witnessed orbit keys                                12
deterministic twelve-row inventory automorphism closed     false
```

Nonclosure is expected for a deterministic spanning-tree basis on a fixed
labelled carrier.  It is evidence that these twelve rows are basis data,
not a complete automorphism-closed local presentation.  It is not an
obstruction to the inverse/unit law.

## 2. Guarded inverse/unit lemma

### 2.1 Complete root regression

The exact root move-pair inventory provides a broad constructor regression:

```text
guarded root inverse pairs                                  315
1-3 / 3-1                                                   288
2-2 / 2-2                                                    27
endpoint round trips                                        315
equal forward/reverse defects                               315
zero total inverse-pair defects                             315
rootless Work-2-43 instances / failures                  12 / 0
```

The lemma is conditional on a legal move and its exact guarded constructor
inverse.  If `A -> B` is such a move, its defect is the telescoping
difference

```text
Delta(A -> B) = Phi_M(B) + Phi_M(A).
```

The inverse has the same endpoints in reverse order, hence

```text
Delta(B -> A) = Phi_M(A) + Phi_M(B) = Delta(A -> B),
Delta(A -> B -> A) = 0
```

over every commutative `F_2` algebra in which the guarded constructors are
defined.  Endpoint restoration is constructor-natural, so the statement is
not tied to the root depth.  This promotes **exact guarded inverse-pair
defect cancellation** to arbitrary descendants.

### 2.2 What is new and what is proved

The lemma proves endpoint identity and zero total defect.  It does not say
that the old two-complex already contained a cell comparing the inverse
composite with the empty path.  Work 2-43 explicitly adjoins that
loop-to-identity cell as a new completion law.

This distinction matters: Work 2-37 already contained all immediate
inverse moves, yet their backtracks alone did not remove the old rooted
homology.  The present cells contract twelve different rootless flip
inverse loops in the old structural skeleton.

The lemma digest is
`f2e1c65ca5b85ea3cf4bd84688b2c1c7797c5b157686a61f73632f5b1c5cd21c`.

## 3. Rank-11 guarded unit completion

### 3.1 Selection modulo the Work-2-42 star

The twelve admissible evaluations are the twelve unit vectors on classes
`0,...,11`, hence have rank twelve before old completion rows are imposed.
The Work-2-42 relation star has the 37 vectors

```text
e_0 + e_j,
j in {1,160,211,212,...,226,244,279,...,295,314}.
```

It has rank 37.  Reducing unit candidates in class order against this span
selects

```text
0,2,3,4,5,6,7,8,9,10,11.
```

Class `1` is the unique dependent unit because `e_0+e_1` is already a
Work-2-42 row.  Thus

```text
Work-2-42 relation rank                                     37
guarded unit candidate count / rank                     12 / 12
selected unit count / rank                              11 / 11
completed unresolved relation rank                           48
```

The selected-stream digest is
`42996af41825b34e6dea61e4f78e764d3167724cb4dbde7234f7df9a8ceef31a`.

### 3.2 Exact chain accounting

Every selected boundary uses two old directed edges, so no vertex or edge
is added.  Each cell contributes one new independent boundary row:

```text
oriented V / E                                    61,786 / 143,982
graph-cycle rank                                           82,197

old boundary rank                                          82,186
new independent unit rows                                      11
new boundary rank                                          82,197
finite H1                                                       0

old C2                                                    199,717
new C2                                                    199,728
old/new kernel(partial_2)                         117,531 / 117,531
retained independent C3                                   117,531
completed H2 / H3                                           0 / 0
```

Across Work 2-41, 2-42 and 2-43, the new relation counts are
`267+37+11=315`, and all 315 deterministic rooted-H1 basis directions have
explicit relation coverage.  This is a finite, basis-dependent completion
statement—not yet a basis-independent local presentation.

The completion digest is
`2a179ac1766d59e87c86b29023e848ba45d6c7fcce39a0136bd27a9b780ab6ad`.

## 4. Nonabelian presentation checkpoint

### 4.1 Rooted and oriented ranks must be separated

The deterministic rooted graph has

```text
vertices / edges                                  60,922 / 142,803
maximal-tree edges                                          60,921
rooted chord generators                                     81,882
```

The Work-2-37 oriented enlargement instead has 82,197 graph-cycle
generators.  The difference is exactly the 315 new inverse edges.  Each
comes with a backtrack relation containing that new generator once, so it
is an exact generator/relator Tietze pair.  The other 864 new edges have
864 new leaf endpoints and collapse as edge/vertex pairs.  The 108,252
whiskered cells become redundant after the backtrack substitutions because
their direct other edge is structurally identical to the replayed other
edge.

Therefore the full oriented presentation Tietze-reduces to the rooted-core
presentation.  Work 2-43 streams the latter explicitly.  It does not claim
to have materialized all 199,728 oriented words.

### 4.2 Exact rooted word census

After contracting the rooted spanning tree, every directed chord is a
signed generator.  For an old polygon with rooted branches `p` and `q`, the
relator is the cyclically reduced ordered word

```text
word(p) word(q)^(-1).
```

No commutation or mod-two cancellation is used.  The 90,846 old words have
profile

```text
cyclically reduced length       1       2       3       4       5      6
old polygon words             900  12,732  42,510  19,986  13,463  1,255
```

All are nonempty and the maximum length is six.

The completion words are unexpectedly sparse even nonabelianly:

```text
Work-2-41 relators / word profile                  267 / length 1
Work-2-42 relators / word profile                   37 / length 2
Work-2-43 relators / word profile                   11 / length 1
```

Every Work-2-41 and Work-2-43 singleton is the exact free chord of its
claimed rooted-H1 class.  Every Work-2-42 two-letter word contains exactly
the two claimed free chords.  Their normal relation coverage is all 315
free-H1 generators.

The retained rooted presentation therefore has

```text
generators                                                 81,882
old polygon relators                                       90,846
Work-2-41/42/43 relators                              267 / 37 / 11
total retained rooted relators                              91,161
```

The complete oriented two-cell census remains 199,728 after restoring the
315 backtracks and 108,252 whiskered cells.

The rooted word-stream digest is
`958d07117c28df8c846593ace39e348d1bf4b6e3a6224dd61ef33c423a96829f`;
the 315-direction contraction-coverage digest is
`7c9ff3c25c80c49eb25f1ad133d3c00972fa0cffd6e6eccb11402f300ea53703`;
the complete presentation-audit digest is
`def046360b9b033443502af84fcb121e5a61ecc2cf7ac6b168d41f6a7686f2f3`.

### 4.3 What this does not prove

Killing all 315 free `F_2` homology coordinates does not automatically
eliminate the 81,567 pivot-chord directions nonabelianly.  The old short
relators can retain commutator information or odd-order abelian information
invisible over `F_2`.  Consequently

```text
mod-two abelianization rank                                  0
rooted group presentation constructed                     true
oriented-to-rooted Tietze reduction recorded              true
rooted group simplified to triviality                    false
simple connectivity proved                               false
```

This is the requested nonabelian checkpoint: the remaining problem is now
an explicit finite group-presentation problem rather than an unspecified
warning that `H1` is only an abelianization.

## 5. The seven-schema generation question

The three relevant literal boundary lengths are

```text
inverse/unit bigon                                           2
Work-2-41 join                                               4
symbolic mixed pentagon                                      5
```

Hence neither the unit bigon nor the mixed pentagon is
literally one of the seven four-edge Work-2-42 incidence schemas.  This
confirms and extends the earlier literal-length obstruction.

It does not decide generation modulo old boundaries.  The two symbolic link
families use expanded branch edges that are absent from the rooted
maximal-tree coordinates.  A correct test must construct an exact relative
chain map for those expanded edges, include the old polygon span, and only
then solve for the seven four-edge representatives.  Comparing schema
hashes or only old `H1` evaluations would be insufficient.

```text
literal unit matches                                         0
literal mixed-pentagon matches                               0
relative modulo-old-boundary chain map constructed        false
generation of the seven schemas decided                   false
```

The checkpoint digest is
`336c2268f8d5fb3e3f6c0dc842155981a02bd76ccf827c6a8ba1925ae69180d9`.

## 6. Verification and review findings

### 6.1 Cold certificate

The final fail-closed constructor rebuilt the Work-2-33/34/35 semantic
parents, the complete rooted structural complex and all 315 cycles/duals
before running the new audits.

```text
certificate verifies                                             true
certificate digest
  875a9f94b136dc0355db0ae61a7bc5856c434f160da364bf6aa7af02afdb36d3
cold wall time                                             60m41.462s
```

Two provisional group-presentation guards failed usefully during review.

1. A combined guard initially made sparse word length an assumption.  It
   was split so the final constructor measures every ordered word.  The
   result independently confirms lengths `1/2/1` for the three new
   families.
2. The first presentation census used 82,197 as the rooted chord count.
   That is the **oriented** graph-cycle rank.  The rooted maximal-tree count
   is 81,882; the missing 315 are exactly the inverse/backtrack Tietze
   pairs.  The code, ledger and theorem boundary now preserve this
   distinction.

### 6.2 Regression and independent review

```text
/home/ogi/miniforge3/envs/apoly/bin/python \
  experiments/exp242_graded_rootless_unit_completion.py
PASS: 81 graded rootless-unit-completion gates

/home/ogi/miniforge3/envs/apoly/bin/python experiments/review242_probe.py
PASS: 7 independent Work-2-43 findings

/home/ogi/miniforge3/envs/apoly/bin/python \
  experiments/exp241_graded_local_schema_completion.py
PASS: 61 graded local-schema-completion gates
```

The independent review never imports the Work-2-43 module.  It reconstructs
the twelve edge pairs and `3/9` defect profile; the rank-37 star plus
rank-11 selection; all cumulative chain identities; the rooted/oriented
generator and relator counts; and complete relation coverage of
`0,...,314`.  Its compact inventory seal is
`e1307b2e5e97c510a6a2c78911d8cbcecfa17fed571968ad3fa2260ab83087a4`.

Compilation, JSON parsing, theorem-ledger count/last-row checks and diff
checks are run before commit.

## 7. What this adds toward a proper theory

This work gives three real advances.

1. **The finite abelian obstruction is gone.**  The named-torus completed
   chain complex is acyclic over `F_2`.  Every one of the 315 deterministic
   rooted-H1 directions is covered by an explicit sparse relation word.
2. **The final finite homology step is a genuine local law.**  It is not a
   higher-weight basis accident: every remaining representative is an exact
   flip followed by its guarded inverse, and zero defect follows from a
   constructor-natural telescoping identity valid at arbitrary depth.
3. **The nonabelian problem is concrete.**  There is now a sealed
   81,882-generator, 91,161-relator rooted word presentation with all old
   relators of length at most six and 900 singleton old relations.  The
   question “is the completed finite complex simply connected?” has become
   a finite Tietze/quotient computation.

The work also gives a negative structural lesson.  Coarse incidence sees
two inverse-loop schemas, but exact labelled local stars and torus orbits
see twelve distinct deterministic rows, and their basis inventory is not
automorphism closed.  A global theory must state the unit law by guarded
constructor naturality rather than declare those twelve finite rows to be a
canonical exhaustive schema list.

We are materially closer to a global theorem, but two bridges remain:

```text
finite named-torus F2 acyclicity                         proved
guarded inverse-pair defect cancellation at any depth   proved
finite simple connectivity                               open
seven-schema generation modulo old/link cells            open
finite arbitrary-descendant critical-schema reduction    open
global coherent completion/confluence                    open
```

## 8. Scope limits

This work does **not** prove:

- that the eleven new unit cells were old relations or are
  basis-independent;
- that the twelve exact labelled local rows form a complete
  automorphism-closed local presentation;
- integral, rational or odd-prime acyclicity;
- triviality of the 81,882-generator rooted group, simple connectivity or a
  trivial fundamental group;
- that all 199,728 oriented two-cell words were materialized;
- generation of the seven four-edge schemas modulo old cells;
- exhaustive descendant critical schemas or finite descendant reduction;
- global coherent completion, confluence, termination, a normal form or a
  Church-Rosser theorem;
- results beyond the named torus and `F_2` for the finite homology result;
- invariance or repair of `Phi_M`, merger with the integral lineage, or
  extension to other manifolds, covers, embeddings, dimension three,
  recovery or succinctness.

## 9. Recommended next scope

Execute a **certified Tietze reduction and small-quotient screen**, followed
by the exact relative-schema chain map.

1. Materialize the complete signed oriented presentation, including all
   315 backtrack and 108,252 whiskered words, and machine-check the claimed
   Tietze collapse to the rooted core rather than inheriting it only from
   the Work-2-37 structural argument.
2. Start the rooted reduction with the 900 old singleton words.  Then treat
   all 12,732 length-two words as signed identifications, substitute them
   into the remaining length-`3..6` relators and retain a replayable Tietze
   trace.  Exploit the 267+11 new singleton relations and the 37 two-letter
   relations early.
3. Compute exact abelianizations over `F_3`, `F_5`, `F_7` and, if feasible,
   integral Smith data.  Search certified homomorphisms to a bounded list of
   small nonabelian groups such as `S_3`, `D_8`, `Q_8` and `A_4`.  A
   nontrivial quotient is a decisive obstruction; failure to find one is
   only a screen.
4. If Tietze reduction reaches the empty presentation, retain the complete
   elimination trace as the finite simple-connectivity certificate.  If it
   stops, report the reduced generator/relator census and the shortest
   surviving words without inferring nontriviality.
5. Separately construct the relative edge-coordinate complex containing
   every finite instance of the same-face birth link and mixed pentagon.
   Solve, schema by schema, whether the seven Work-2-42 four-edge rows lie
   in the span of old polygons plus those symbolic cells.
6. Use the inverse/unit constructor lemma, the two existing link lemmas and
   any successful seven-schema derivation to formulate the next finite
   descendant critical-schema reduction.  Keep this local-presentation
   theorem separate from the named-torus group calculation.

The most valuable immediate target is now nonabelian: determine whether the
finite acyclic completion is actually simply connected, with a replayable
Tietze certificate or a concrete finite quotient either way.
