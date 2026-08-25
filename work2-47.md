# Work 2-47 — Constructor-pair registry and the failed depth-saturation test

Status: complete.  Forty-fifth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6**, **P11** and **P12(v)**; execution
of the recommendation in `work2-46.md` §7).  Every unordered guarded move
pair at the named-torus root and along one canonical two-step stellar chain
is now classified through a guard-complete carrier germ and a smaller
parameterized constructor-law germ.  The five expected law families cover
the complete 182,604-pair census.  Literal and inherited cells close 182,458
instances; 146 descendant overlaps, compressed to 52 law signatures, remain
explicit depth-two search obligations.  More decisively, the parameterized
inventory does **not** saturate from stellar depth one to two.  Therefore
finite descendant reduction and the global theorem are not promoted.

Date: 2026-08-25

Artifacts:

- `apoly/graded_constructor_pair_registry.py` — guard-complete germ
  canonicalization, three-generation interaction matrix, literal law replay,
  shallow descendant-overlap probe and fail-closed theorem boundary;
- `experiments/exp246_graded_constructor_pair_registry.py` — cold exhaustive
  regression gates;
- `experiments/review246_probe.py` — independent arithmetic, source-contract
  and scope review without importing the Work-2-47 module;
- `work2-47.md` (this log);
- `theorem-ledger.json` — additive computed row
  `coherence.graded-constructor-pair-depth-probe`.

The complete certificate digest is
`3c4f7b2019b85878931135d54ae5ccd1a3b021ce22b82642b3b2472bc2a8e9ed`.

---

## 0. Executed scope and verdict

Work 2-46 recommended testing whether the known local laws form a finite
constructor calculus rather than carrying out another concrete labelled
enumeration.  This work executes the bounded part of that proposal.

1. Construct two quotients of every critical pair.  The exact germ retains
   the complete local guard neighborhood, old/birth provenance, descriptor
   roles and the equality pattern of source/requested labels.  The smaller
   law germ treats stellar labels as formal parameter slots because none of
   the five constructors branches on their concrete values.
2. Enumerate every unordered pair at the root, after one canonical stellar
   move, and after a second stellar move in the first new star.
3. Classify every pair as a disjoint square, same-face birth, mixed
   pentagon, inverse/unit whisker, or residual overlap diamond/long case.
4. Replay one literal representative per parameterized law germ in each
   generation.  Root overlaps inherit the complete Work-2-33--35 theorem;
   direct laws are rebuilt; descendant overlaps receive exact-support and
   one-ring shallow residual searches.
5. Compare the complete depth-one and depth-two inventories.  Stop before
   the proposed lexicographic induction if a new type or unresolved row
   survives.

The decisive summary is

```text
source generation                         root       one       two
vertices / faces                          9/18      10/20     11/22
guarded menu                               315        348       382
unordered move pairs                    49,455     60,378    72,771
exact equality-sensitive germs             258     12,738    28,961
parameterized law germs                      19        225       656

all raw pairs                                           182,604
closed by inherited/direct/shallow laws                 182,458
retained depth-two overlap obligations                      146
unresolved law signatures                                    52

depth-one law types                                         225
depth-two law types                                         656
intersection                                                 63
new at depth two                                             593
depth-one -> depth-two saturation                          false
```

This is a useful negative result.  The five broad constructor families do
cover the bounded census, and 99.920% of raw pairs already close, but exact
or geometry-aware law types continue to proliferate.  A simple “enumerate
until stable, then induct” route is not available at this quotient.

## 1. Two levels of carrier-germ quotient

### 1.1 Guard-complete exact germ

For a pair `(a,b)` with closed supports `S(a),S(b)`, the exact germ retains

```text
S = S(a) union S(b)
every source face meeting S
every vertex and source label on those faces
old versus birth provenance
membership in S and ordered descriptor roles
both guarded descriptors
the equality pattern of all retained and requested labels.
```

It forgets exterior faces, concrete old names, concrete birth names and
concrete `F_2^4` label values.  Vertex colors are refined by their complete
local face incidences; the remaining color-class permutations are exhausted
and the lexicographically least structural tuple decides equality.  The
largest exact permutation budget is only 216 in every generation.  Hashes
seal the resulting streams and never decide isomorphism.

All 182,604 pairs retain every face needed by the stellar, flip or removal
guard.  Thus the germ restriction itself is a valid local guard
factorization.  This is weaker than a complete exterior-context theorem for
the resolution cells: the latter remains false while 52 law representatives
are unresolved.

### 1.2 Parameterized constructor-law germ

The exact quotient is still much too fine:

```text
per-generation exact types             258 / 12,738 / 28,961
union across all generations                              39,106
generation multiplicity profile               1:36,445, 2:2,471, 3:190
```

The smaller law quotient retains the same face/guard/provenance structure
but replaces concrete label equality colors by ordered symbolic parameter
slots.  This is justified only because the guarded constructors do not test
the payload values.  It is checked, rather than assumed: cyclically renaming
all sixteen payloads leaves every one of the 900 generation-law
representatives unchanged.  A simultaneous provenance-preserving reversal
of all old names and all birth names also leaves every representative
unchanged:

```text
label-parameter renaming checks / failures             900 / 0
old/birth provenance renaming checks / failures         900 / 0

per-generation law types                         19 / 225 / 656
union across all generations                               828
generation multiplicity profile                     1:765, 2:54, 3:9
```

The reduction from 39,106 exact types to 828 law types is substantial, but
828 is still a diagnostic inventory rather than a plausible theorem
statement.

## 2. Complete interaction matrix

The canonical chain uses the first guarded root stellar descriptor and then
the first stellar descriptor whose face contains that birth.  The three
menus have kind profiles

```text
root:       1-3:288, 2-2:27
one birth:  1-3:320, 2-2:27, 3-1:1
two births: 1-3:352, 2-2:29, 3-1:1
```

The only `3-1` move in each descendant menu is the inverse of the newest
stellar step.  Every pair containing it is put in the inverse/unit row
before any support-incidence classification.

### 2.1 Family totals

| family | root | one birth | two births | total |
|---|---:|---:|---:|---:|
| disjoint square | 12,384 | 17,737 | 24,633 | 54,754 |
| inverse/unit whisker | 0 | 347 | 381 | 728 |
| mixed pentagon | 864 | 864 | 928 | 2,656 |
| overlap diamond/long | 34,047 | 39,030 | 44,189 | 117,266 |
| same-face birth | 2,160 | 2,400 | 2,640 | 7,200 |
| **total** | **49,455** | **60,378** | **72,771** | **182,604** |

The same-face arithmetic is exactly `F * C(16,2)`.  Mixed counts are
`(# guarded flips) * 2 incident faces * 16 labels`.  The inverse rows are
`1 * (menu_size - 1)`.

### 2.2 Move-kind by family matrix

The nonzero rows are:

```text
root
  1-3/1-3  square 11,520  overlap 27,648  same-face 2,160
  1-3/2-2  square    864  mixed      864  overlap   6,048
  2-2/2-2                                      overlap     351

one birth
  1-3/1-3  square 16,384  overlap 32,256  same-face 2,400
  1-3/2-2  square  1,344  mixed      864  overlap   6,432
  1-3/3-1                                      inverse     320
  2-2/2-2  square      9  overlap     342
  2-2/3-1                                      inverse      27

two births
  1-3/1-3  square 22,528  overlap 36,608  same-face 2,640
  1-3/2-2  square  2,080  mixed      928  overlap   7,200
  1-3/3-1                                      inverse     352
  2-2/2-2  square     25  overlap     381
  2-2/3-1                                      inverse      29
```

This explicitly covers the cases highlighted in Work 2-46: descendant
`2-2/2-2`, inverse/`1-3`, and inverse/`3-1`-kind competition.  There cannot
be a `3-1/3-1` pair on this particular chain because only the newest birth
is removable after the next stellar subdivision.

## 3. Literal resolution census

One representative of every law germ in every generation is replayed.  Its
raw multiplicity records how many concrete peaks the parameterized law
represents.

### 3.1 Direct constructor laws

The following rows close without search:

```text
disjoint squares:       54,754 raw peaks, literal two-order replay
same-face births:        7,200 raw peaks, generic birth cell
mixed pentagons:         2,656 raw peaks, generic incident pentagon
inverse/unit whiskers:     728 raw peaks, inverse ; redo ; other backtrack
```

The inverse row includes all 672 inverse/`1-3` presentations and all 56
inverse/`2-2` presentations.  Every long branch restores the parent,
replays the creating stellar move, and then reconstructs the other endpoint;
the full four-bit defect telescopes to the direct branch.

### 3.2 Root overlaps

All 34,047 residual root overlaps inherit the exact Work-2-33--35 root
exhaustion, pinned by Work-2-35 digest
`f3dc7d27b2a34979216c41041c2844ee7d7e16a2ef5385b4bef58478e3af1c01`.
Together with the root same-face and mixed rows, this is the complete 37,071
overlapping-root-pair theorem already established there.

### 3.3 Descendant overlaps and the honest stopping line

There are 83,219 descendant overlap peaks across 621 generation-law
representatives.  An exact-support shallow search closes 83,073 raw peaks.
Every accepted meeting replays both endpoints with old source vertices fixed,
compares the complete labels and oriented faces, and checks equality of the
telescoped four-bit defect.  The one-ring escalation adds no further closure.

The misses are small in raw number but structurally real:

```text
generation-one unresolved law signatures                    16
generation-two unresolved law signatures                    36
total unresolved law signatures                             52
raw peaks represented by them                               146
move kind / classification          2-2/2-2 overlap diamond/long only
next required search                       residual depth two or more
```

Their law-type profiles are especially informative:

```text
active births in support                0:47, 1:4, 2:1
closed support size                       5:36, 6:16
raw multiplicity per type          1:7, 2:24, 3:9, 4:4, 6:8
```

Thus every stellar/stellar, stellar/flip and inverse interaction is already
closed in this probe.  The hard residue is precisely the `2-2/2-2` sector,
and 47 of its 52 law types do not contain a birth in their active support.
The obstruction is surrounding link refinement, not direct competition over
the new vertices.

The compact Work-2-35 provenance key forgets face orientation.  During this
work an apparent meeting exposed that distinction; the registry now treats
the key only as a bucket and requires the explicit old-fixed labelled
endpoint map before accepting a join.  This was a useful correctness finding
independent of the final counts.

The 146 rows are not counterexamples to joinability.  Root Work 2-35 needed
the same depth-two escalation for its hard sector.  They are retained as the
next bounded search target because the saturation test has already failed,
so independently materializing the full quadratic depth-two menu for all 621
descendant law representatives would not justify the proposed induction.

## 4. Saturation result

### 4.1 Exact germs do not saturate

```text
depth-one exact types                                      12,738
depth-two exact types                                      28,961
intersection                                                2,661
new depth-two exact types                                  26,300
```

The new exact types split as

```text
square 9,497; inverse 249; mixed 374; overlap 15,626; same-face 554
active birth count 0:13,822; 1:6,743; 2:5,735
```

The large active-birth-zero sector shows that the growth is not explained
only by pairs directly touching both named births.  Stellar subdivision
changes surrounding guard links and creates new local contexts even when a
particular pair's closed support contains no birth.

### 4.2 Parameterized laws also do not saturate

The more important comparison is

```text
depth-one law types                                           225
depth-two law types                                           656
intersection                                                   63
new depth-two law types                                       593
```

The 593 new types split as

```text
square 124; inverse 30; mixed 18; overlap 414; same-face 7.
```

Therefore the proposed criterion “no new constructor type appears at the
second depth” fails strongly.  It would be incorrect to use these data to
set `finite_descendant_reduction=true`, even though almost every raw peak is
already joined.

### 4.3 What this says about a global theory

The result is mixed but constructive.

- Encouraging: every one of 182,604 peaks belongs to the same five broad law
  families; no sixth move-family interaction appears.  Direct square,
  same-face, mixed and inverse laws transport cleanly through descendant
  context, and shallow overlap resolution covers 83,073 of 83,219 descendant
  overlaps.
- Discouraging for finite-type saturation: a carrier-germ taxonomy retaining
  the surrounding triangulated link grows rapidly from depth one to two.
  Even the symbolic-label quotient grows from 225 to 656 types.
- Theoretical lesson: the global theorem should not induct on equality of
  complete local germs.  It needs a **relative carrier decomposition** that
  peels stellar history or contracts irrelevant link refinements, proving
  that the growing germ contexts are whiskerings/composites of a small set of
  law constructors.

Thus Work 2-47 narrows the global bottleneck.  The missing object is no
longer a critical-pair family list; it is a quotient/reduction functor from
arbitrarily refined carrier germs to the five constructor laws.

## 5. Candidate measure and exterior context

For each of the 848 closed generation-law witnesses the certificate records
the terminal decrease from one unresolved representative to a supplied
direct, inherited or shallow cell.  This checks the bounded candidate
measure on those witnesses only.  It does **not** verify the proposed global
lexicographic measure

```text
(active support size, newest unresolved birth depth, branch length)
```

under recursive decomposition, because 52 representatives have no supplied
cell and 593 new law types appear at depth two.  Accordingly:

```text
complete local guard neighborhood retained                  true
complete exterior-context resolution factorization         false
finite descendant critical taxonomy exhausted              false
finite descendant reduction                                false
global theorem                                             false
```

This distinction matters.  Guard locality is proved syntactically for the
complete bounded pair census; resolution locality is not yet proved for the
52 hard signatures, and arbitrary-depth decomposition is not proved for any
growing family.

## 6. Verification

Verification layers:

- `experiments/exp246_graded_constructor_pair_registry.py`: **PASS 68** in
  `8m10.424s`; cold exhaustive reconstruction of all 182,604 pairs, 39,106
  exact germs, 828 union law types, 900 generation-law witnesses and every
  literal resolver;
- `experiments/review246_probe.py`: **PASS 46**; independent arithmetic and
  source audit, without importing the Work-2-47 module; independent seal
  `127ed15a6ff267ddbe80ed8827dba4dc82057e910be67e56a9af26ec77e7bf6f`;
- exact Work-2-35 root-overlap parent digest is pinned;
- canonical tuples, not hashes, decide both germ quotients;
- all 900 representatives pass both payload-renaming and provenance-renaming
  invariance tests;
- Python compilation, JSON parsing, unique-ledger-id checks and
  `git diff --check` are included in the final verification pass.

## 7. Scope limits

This work does **not** prove:

- that the 828 union law types or the 900 generation-law witnesses exhaust
  any descendant other than the declared canonical root/one/two chain;
- joinability of the 146 retained hard peaks or closure of their 52 law
  signatures at residual depth two;
- depth-one-to-depth-two saturation—indeed both exact and parameterized
  saturation fail;
- that the five broad family names alone retain enough data to choose a
  resolution uniformly at arbitrary depth;
- complete exterior-context factorization or a decreasing recursive measure;
- finite descendant reduction, global coherent completion, confluence,
  termination, a normal form or Church--Rosser;
- contractibility or integral higher-homology acyclicity;
- that inverse or completion cells are old polygon consequences;
- invariance or repair of `Phi_M`, merger with the integral lineage, or a
  theorem for other carriers, manifolds, covers, embeddings or dimension
  three;
- recovery or succinctness.

All finite arithmetic remains on the named labelled torus.  The generic
constructor replays are universal only where their exact guards exist.

## 8. Recommended next scope

The next scope should be **hard-overlap completion plus stellar-history
contraction**, not a third full generation census.

1. Run the Work-2-35 residual-depth-two search on exactly the 52 retained
   `2-2/2-2` law representatives, replaying all 146 raw members.  Separate
   genuine misses from cases closed by the known long constructor.
2. For every closed representative, record its dependence on the two stellar
   history edges.  Search for a local contraction that deletes the oldest
   irrelevant birth/link refinement and maps the resolution to a root or
   depth-one law.
3. Define a **history-reduced germ** whose equivalence is generated by those
   contractions, rather than by full local-star isomorphism.  Recompute the
   225/656 comparison in that quotient.
4. Only if the history-reduced inventory saturates and all 52 hard rows close,
   prove exterior whiskering and the lexicographic decrease.  Then test a
   third stellar depth as a falsification audit, not as the basis of the
   theorem.

The creative target is a relative stellar-collapse lemma: context growth
should be absorbed by functorial contraction of inactive birth history.  The
present data say that merely renaming vertices and labels is far too weak a
quotient, while the stability of the five broad law families suggests that
such a stronger quotient may exist.
