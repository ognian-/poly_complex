# Work 2-40 — Post-240 survivors, path-reuse bounds and a symbolic birth-link lemma

Status: complete.  Thirty-ninth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-39.md` §8).  The remaining 75 old-coordinate
directions now have an explicit paired annihilator basis and automorphism
stratification; complete representative path-reusing bundles with every
distinguished edge and fresh-label pair were replayed; and the repeated
birth formula was promoted from three-generation evidence to a symbolic
arbitrary-generation lemma for one precisely named local critical-schema
kind.  No global theorem is claimed: the path bundles still lower no total
`H1`, and other descendant critical-schema kinds are not exhausted.

Date: 2026-08-24

Artifacts:

- `apoly/graded_path_reuse_completion.py` — exact post-240 quotient,
  radial-evaluation factor screen, literal representative bundle ranks,
  symbolic link identity and all-ancestor-label certificate;
- `experiments/exp239_graded_path_reuse_completion.py` — 44 deterministic
  fail-fast regression gates;
- `experiments/review239_probe.py` — independent residual arithmetic,
  polynomial, path-bundle and ancestor-label replay audit;
- `work2-40.md` (this log);
- `theorem-ledger.json` — one additive computed row,
  `homology.graded-path-reuse-completion` (145 records total).

The complete certificate digest is
`c3bf1d8a5f4bc0b24e8065ada188d7c59a7199cddaafd8b0173460351de47cc7`.

---

## 0. Executed scope and verdict

This work executes the four parts of Work 2-39's recommendation.

1. The exact rank-16 Work-2-38 and rank-224 Work-2-39 gains were rebuilt in
   the sealed 315-coordinate rooted basis.  Highest-bit elimination produced
   the full rank-240 pivot system.  Each of its 75 nonpivot classes was paired
   with an explicit combination of old dual cocycles annihilating the entire
   selected span.  Root signatures were transported under all 108 affine
   simplicial automorphisms of the labelled torus fixture.
2. The generic birth cell was enlarged from Work 2-39's one distinguished
   edge per face to all three undirected face edges and both orientations.
   Because the residual path changes but the two initial source edges do not,
   all 440,640 additional radial presentations have the same old evaluation
   as a Work-2-38/39 presentation and add no rank after the post-240 quotient.
3. Four complete representative bundles were materially replayed: stellar
   inherited-edge, stellar all-edge, flip-diagonal and flip all-edge, each
   with all 120 unordered distinct fresh-label pairs.  Both actual augmented
   old-`H1`/new-edge rank and a stronger raw-old-edge upper bound were
   computed.  Every bundle contains literal edge/vertex reuse, but every
   boundary rank equals its graph-cycle cost exactly.
4. The generic newest-birth link was reduced symbolically.  Constructor face
   and label data agree after transposing the two new births, and the two
   branch defects are the same polynomial over every commutative `F_2`
   algebra.  This is a genuine arbitrary-generation local lemma for the
   same-face `1-3/1-3` newest-birth schema, not another finite-generation
   extrapolation.  A separate replay covers all `16^2` pairs of labels on the
   two preceding births.

The finite/combinatorial boundary is:

```text
one named labelled 3x3 torus over F_2
the exact Work-2-39 rank-240 old-coordinate span in the sealed H1 basis
all 75 deterministic nonpivot quotient coordinates and paired duals
all 108 unlabelled torus automorphisms acting on root signatures
radial presentation counts factorized over all named stellar/flip roots
four complete bundles on one deterministic stellar and one flip source
all three distinguished edges, both orientations and all 120 fresh pairs
raw-old-edge rank used only as an upper bound on exact relative rank
symbolic local face replacement and universal Theta arithmetic
all 16^3 source-face label triples x 120 fresh pairs in the torus algebra
all 16^2 preceding-birth label pairs on 256 distinct nested sources
only the same-face 1-3/1-3 newest-birth critical-schema kind promoted
```

## 1. Exact post-240 survivor system

### 1.1 Pivot and quotient coordinates

Reconstructing Work 2-38 and Work 2-39 gives

```text
full rooted H1 rank                                             315
Work-2-38 evaluation rank                                       16
alternative-label gain                                         224
union evaluation rank                                           240
nonpivot quotient rank                                           75
annihilator basis rank                                           75
quotient/annihilator pairing                                  I_75
annihilates all 1,728 Work-2-38 rows and 224 selected span rows true
```

The 75 free class indices are

```text
0,1,2,3,4,5,6,7,8,9,10,11,12,28,44,45,61,77,93,94,95,111,
127,128,144,160,161,177,193,194,210,211,227,228,244,245,246,
262,278,279,280,281,282,283,284,285,286,287,288,289,290,291,
292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,
307,308,309,310,311,312,313,314.
```

The complement of this list in `0,...,314` is the complete 240-pivot
inventory.  As before, these are coordinates in the deterministic sorted
structural-edge/spanning-tree basis; the list and its sectors are not
asserted to be basis-independent.

### 1.2 Support and root sectors

The new annihilator and representative-cycle profiles are

```text
annihilator support size                           1:59, 16:16
representative cycle length                      2:12, 4:42, 6:21
root incidence count                                  0:12, 2:63
rootless sector                                               12
flip/flip sector                                              15
stellar/flip sector                                           48
stellar/stellar sector                                         0
```

Thus the alternative-label family removes 224 of the 272 mixed coordinates
present after Work 2-38, but it removes none of the fifteen flip/flip or
twelve rootless coordinates in this deterministic basis.  The remaining
search target is now sharply localized: 48 mixed, 15 flip/flip and 12
rootless coordinates.

### 1.3 Automorphism stratification and seals

All 108 affine torus automorphisms act on each residual root signature:

```text
distinct literal residual root signatures                         64
canonical root-signature orbits                                    44
coordinate orbit-size profile              1:12, 27:3, 54:29, 108:31
```

The twelve rootless coordinates are fixed under this signature action.  The
other 63 coordinates have nontrivial orbit sizes, while the set of 64 literal
signatures reduces to 44 canonical keys.  These numbers are search strata,
not a decomposition of homology into canonical representations.

Exact seals are

```text
survivor-class digest
  271fadd4f5644be3ec09d9d78c96094f5709c142ba2f5e82f50760ce5d821577
annihilator-basis digest
  66d4e5ea79a7dc4b35eec482f918ae96a98be9d9da76aa266085f644a8c40f0c
root-orbit digest
  812c5a7d579472daaecbf50c04601667983dd600e76ce589f0e0e560dc776f34
complete post-240 survivor digest
  c949432c5c36120ff996230e23cda3b257abc1b660677cde9a8376876ea958da
```

## 2. Radial evaluation screen

### 2.1 New path shapes

Work 2-39 used one distinguished undirected edge on each source face: the
inherited edge on a stellar child face or the new diagonal on a flip-rooted
face.  A triangle has two other undirected edges.  Retaining all labels and
orientations produces the additional radial inventory

```text
288 stellar roots x 3 faces x 2 radial edges x 2 orientations x 120 pairs
                                                               414,720
27 flip roots x 2 faces x 2 radial edges x 2 orientations x 120 pairs
                                                                25,920
total radial presentations / unoriented schemas       440,640 / 220,320
```

These totals are factorized from the exact root/face inventories and the
symbolic local constructor; the 440,640 global products are not individually
materialized in this work.

### 2.2 Why radial variants cannot see the residual 75

For fixed source, face and labels `a,b`, every edge choice begins with the
same two divergent moves

```text
source --stellar(face,a)--> V_a
source --stellar(face,b)--> V_b.
```

Only later residual moves depend on the distinguished edge, and those later
edges receive the same zero extension as Work 2-38/39.  Therefore every
radial cell has exactly the old dual evaluation of its inherited-edge or
diagonal counterpart.  Since the complete Work-2-38/39 family already has
rank 240, the radial extension has

```text
nonzero evaluations on the 75 annihilator coordinates                   0
post-240 rank gain                                                        0
remaining old-coordinate rank                                           75
```

The radial-screen digest is
`e03065d74dd2bbc8e66ad8968cef401ec9838b9dbcd6f80a4b9aa06a08044cd6`.

This rules out radial variants as an **old-coordinate** completion family.
It does not by itself rule out their ability to kill new graph cycles in a
larger shared skeleton, which is why the exact bundle audit follows.

## 3. Complete representative path-reuse bundles

### 3.1 Rank convention and upper bound

Each cell is replayed with all branch edges and carrier vertices.  Its exact
relative boundary coordinate is

```text
315-bit old H1 evaluation direct-sum literal new boundary-edge incidence.
```

In addition, every literal old boundary edge is temporarily treated as an
independent coordinate.  This gives a raw-old-edge boundary rank at least as
large as the exact rank after quotienting old edges by the existing
two-boundaries.  Consequently

```text
raw boundary rank <= graph-cycle increment
```

is a no-go certificate for strict total-`H1` reduction even before the exact
old quotient is consulted.

### 3.2 Exact measurements

All 120 unordered distinct label pairs and both orientations are materialized
on one deterministic stellar-root source and one deterministic flip-root
source.  The inherited/diagonal modes are subsets replayed separately from
the all-edge modes, so there are 4,800 mode-memberships but 3,600 distinct
all-edge presentations.

```text
mode                         cells   new V   new E  Delta cycle  raw rank  exact rank
stellar inherited edge        720    1,080   1,800       720       720        720
stellar all three edges      2,160    2,160   4,320     2,160     2,160      2,160
flip diagonal                  480      720   1,200       480       480        480
flip all three edges         1,440    1,440   2,880     1,440     1,440      1,440
```

All boundaries are distinct inside their mode.  The chosen deterministic
representatives have old evaluation rank zero, but each new-edge boundary
family is fully independent, giving exact rank equal to its cell count.

Literal reuse is substantial:

```text
mode                         reused new edges  reused new vertices
stellar inherited edge                    360                  360
stellar all edges                        2,160                2,160
flip diagonal                              240                  240
flip all edges                           1,440                1,440
```

For the all-edge modes every new vertex occurs in two path presentations;
half of the new path edges occur once and half twice.  Nevertheless the
Euler cost and boundary rank remain equal.  Thus path sharing is real, but
it supplies no homological leverage for this local family:

```text
positive raw-upper-bound modes                                  0 / 4
positive exact-gain modes                                       0 / 4
strict completion found                                         false
```

Exact mode digests are

```text
stellar inherited  d86a4d4df11c31f5e68edea95bf5f0fa434900be5aa9a673789e2cde80208655
stellar all-edge   fe27085f04055799743da85e6603ac2ae3f66208c533608817f6953d2fdec5f0
flip diagonal      fffe19448b9ac41c0af0dc37f6fed43badfe83816202ca6a7fc68c8731bc06e1
flip all-edge      0daf81a01dcf45dee2a6475f7fab01db0f7b8a65fa961eab84124781008acb87
```

The complete path-reuse verdict digest is
`b0fc18b89e0d7e0876c79ed61073aa2f39795fca7ca15dcfb65ed2869f67f09e`.

The negative conclusion is deliberately bounded to these generic-cell
bundles.  A different two-cell topology whose boundary already lies in a
shared skeleton, or whose raw boundary rank exceeds its Euler cost, remains
possible.

## 4. Symbolic newest-birth link lemma

### 4.1 Structural endpoint identity

Let `(x,y,z)` be any legal triangular source face, let `a,b` be the two fresh
labels and let `n,m` be the two successive births.  The branches are

```text
A: 1-3(a) on xyz; 1-3(b) on xyn
B: 1-3(b) on xyz; 1-3(a) on xzn; 2-2 on zn.
```

Outside the displayed face, the source context is untouched.  Locally the
final face sets are

```text
A: xym, xnm, ynm, xzn, yzn
B: xzm, xnm, xyn, zmy, nmy.
```

Swapping `n <-> m` in branch B gives branch A exactly, including the label
assignment: `n` is the `a`-birth and `m` the `b`-birth on A, while their
creation order is reversed on B.  The constructor identity was checked
under all `5! = 120` bijections of the five formal vertices.  This is
naturality of the local face replacement, not a torus-automorphism argument.

### 4.2 Universal `Phi_M` identity

Write `X,Y,Z,A,B` for the five labels and

```text
Theta(w,x,y,z) = wxy + wxz + wyz + xyz.
```

The two total branch defects are

```text
D_A = Theta(A,X,Y,Z) + Theta(B,X,Y,A)
D_B = Theta(B,X,Y,Z) + Theta(A,X,Z,B) + Theta(Z,B,Y,A).
```

Expansion in the free commutative `F_2` polynomial algebra reduces both to

```text
ABX + ABY + AXZ + AYZ + BXY + XYZ.
```

Therefore `D_A = D_B` in every commutative `F_2` algebra, independently of
the source context or generation.  As a finite regression, both unreduced
expressions were also evaluated on

```text
16^3 source-face label triples x C(16,2) fresh pairs = 491,520
```

torus-algebra assignments, with zero failures.  The exact assignment digest
is `2715c280ae88313871c933c5b9bd194f0ecdf46839ce7281bbc5c6339624774d`.

Together, locality of the constructors, endpoint transposition and the
universal defect identity prove:

> On any legal newest-birth triangular link, at any birth generation, the
> displayed same-face `1-3/1-3` peak closes by the displayed `(1,2)` residual
> template for any two distinct fresh labels.

This is the first result in this sequence whose arbitrary-generation content
comes from a symbolic local proof rather than replaying another finite depth.

The symbolic-identity digest is
`4bb8ba7e0dc182d715e5d719c7ef0dad7a8967bea81eb7a4268aa71ea3300618`.

### 4.3 All ancestor labels and local schema coverage

The symbolic theorem permits arbitrary pre-existing labels.  A separate
constructor regression makes that quantifier concrete on nested sources:

```text
labels available in each preceding birth position                    16
preceding-birth label pairs                                          256
distinct three-birth sources                                         256
newest child faces x orientations per source                           6
presentations / closed / failed                        1,536 / 1,536 / 0
identity / birth-transposition endpoints                    0 / 1,536
occurrences of each label in each ancestor position                    96
```

The ancestor replay digest is
`4affd0bbc64713ec5663dffa8b74be74ccd556fd153b0711f13178ed253318e1`.

The generic theorem permits every ordered edge of a triangular face.  On the
representative stellar and flip links this covers

```text
stellar: 3 faces x 3 undirected edges x 2 orientations       18 per pair
flip:    2 faces x 3 undirected edges x 2 orientations       12 per pair
all fresh pairs                                           3,600 total
```

This exhausts the local shapes of the **declared same-face `1-3/1-3`
newest-birth link schema**.  It does not enumerate, let alone prove closure
for, descendant `1-3/2-2`, `2-2/2-2`, inverse/`3-1`, disjoint-support or
other overlap schema kinds.

The complete lemma digest is
`11b7c30f43ac4b3afd4fa5e840f17e41d7ef34c1c0b8ece622798aeea3b79576`.

## 5. Findings toward a proper global theory

This work gives one genuine theorem-level advance and one strong design
constraint.

1. **Local recursive coherence is now real for one schema.**  Work 2-37/38/39
   observed the same template through one, two and three births.  Work 2-40
   identifies the invariant mechanism: a local face identity, a birth
   transposition and a universal six-monomial defect equality.  Generation
   depth and ancestor labels are no longer open parameters for this schema.
2. **The remaining homology is structurally focused.**  The residual basis
   contains no stellar/stellar coordinate.  All 63 rooted coordinates involve
   a flip, and the other twelve are rootless.  A next search should therefore
   start with genuine flip/mixed boundary topologies and rootless cycles,
   preferably one representative per one of the 44 root-signature orbits.
3. **Labels and radial path choices have reached diminishing returns.**  The
   440,640 radial variants cannot see a new old-coordinate direction.  On
   complete representative bundles, even the raw-old-edge rank upper bound
   merely equals graph-cycle cost.  More label pairs or another edge of the
   same generic cell will not create the needed strict inequality.
4. **The two global obligations are now cleaner and more independent.**  The
   homological obligation is to construct cells with

   ```text
   Delta rank(partial_2) > Delta graph-cycle rank.
   ```

   The recursive obligation is to classify all descendant critical-schema
   kinds and prove a local naturality/defect lemma for each.  One row of that
   future classification is now complete.

This is meaningful progress toward a proper theory, but not a global theorem:
total measured `H1` is still 315 for every attached mode tested so far, and
the descendant critical-schema inventory is not yet exhaustive.

## 6. Verification

### 6.1 Cold certificate

The full fail-closed constructor rebuilt the semantic parents, root-forward
complex, 315 dual coordinates, oriented skeleton, Work-2-38 evaluation audit
and Work-2-39 candidate span before running the new calculations.

```text
certificate verifies                                             true
certificate digest
  c3bf1d8a5f4bc0b24e8065ada188d7c59a7199cddaafd8b0173460351de47cc7
cold wall time                                              84m17.893s
```

### 6.2 Fail-fast gates

```text
/home/ogi/miniforge3/envs/apoly/bin/python \
  experiments/exp239_graded_path_reuse_completion.py
PASS: 44 graded path-reuse-completion gates
```

### 6.3 Independent review

The review never imports `apoly.graded_path_reuse_completion`.  From older
guarded constructors it independently reconstructs:

- the 240-pivot/75-free arithmetic and published profile totals;
- the 440,640 radial count;
- both symbolic endpoints, the six-monomial identity and all 120 formal
  renamings;
- all 491,520 torus assignments and the exact stream digest;
- all 4,800 representative bundle mode-memberships, raw boundary ranks,
  reuse profiles, boundary digests and path digests;
- all 256 ancestor-labelled sources, all 1,536 endpoint replays and their
  exact digest.

```text
/home/ogi/miniforge3/envs/apoly/bin/python experiments/review239_probe.py
PASS: 12 independent Work-2-40 findings
wall time: 9m54.121s
```

Python compilation, `git diff --check`, placeholder scans and theorem-ledger
JSON/identifier checks also pass.  The Work-2-39 predecessor regression
remains green.

## 7. Exact theorem boundary

Work 2-40 proves exactly:

- an explicit 75-dimensional deterministic quotient after the complete
  Work-2-38/39 rank-240 evaluation span;
- 75 explicit annihilating dual combinations paired as `I_75` with those
  quotient representatives;
- the stated support, root-sector and 108-automorphism profiles;
- zero post-240 evaluation gain for the factorized 440,640 radial variants;
- exact cycle-neutrality of four complete representative generic-cell
  bundles, strengthened by raw-old-edge upper bounds;
- a symbolic, constructor-natural, label-parametric arbitrary-generation
  closure lemma for the same-face `1-3/1-3` newest-birth link;
- complete finite regression over all torus source/fresh label assignments
  and all `16^2` labels in two preceding birth positions.

It does **not** prove:

- basis-independence of the 75 coordinates, their sectors or 44 orbits;
- that the representative bundle counts transport unchanged to every root
  and source context;
- that every path-reusing or flip-supported family is cycle-neutral;
- any strict reduction of total `H1`, whose measured rank remains 315 for
  every attachment mode actually tested;
- that the radial 440,640 global products were individually replayed;
- closure of descendant critical-schema kinds other than the named
  same-face `1-3/1-3` newest-birth link;
- finite descendant reduction, confluence, termination, a normal form,
  Church-Rosser or a global coherent completion;
- any result beyond `F_2` and the named labelled 3x3 torus for the finite
  homology computations;
- invariance or repair of `Phi_M`;
- merger with the separate integral lineage, or extension to other
  manifolds, covers, embeddings, dimension three, recovery or succinctness.

## 8. Recommended next scope

Execute a **residual-orbit flip/mixed completion and descendant-schema
inventory**.

1. Use the 75 paired residual duals as a direct evaluation oracle.  Search
   one canonical representative of each of the 44 root-signature orbits,
   prioritizing the 48 stellar/flip and fifteen flip/flip coordinates, then
   the twelve rootless cycles.
2. Exclude mere label or distinguished-edge variants of the generic birth
   cell.  Enumerate genuinely different `1-3/2-2`, `2-2/2-2` and inverse/
   `3-1` boundary topologies whose old edges can meet the residual sectors.
3. Apply the raw-old-edge rank/Euler prefilter before any global transport.
   Promote only a cell bundle with positive upper-bound margin; then replay
   it in exact old-`H1`/new-edge coordinates and require strict total-`H1`
   gain.
4. In parallel with the finite search, construct an explicit inventory of
   descendant critical-schema kinds modulo local link isomorphism.  Mark the
   same-face `1-3/1-3` row discharged by this work and attempt the next
   `1-3/2-2` row with the same three-part proof pattern: constructor
   naturality, endpoint permutation and universal defect equality.

A global theorem remains conditional on both strict total-`H1` reduction to
zero and an exhaustive symbolic treatment of every descendant critical
schema.
