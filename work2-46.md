# Work 2-46 — Inverse-law Tietze theorem and exact rooted inverse taxonomy

Status: complete.  Forty-fifth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-45.md` §9).  The alternative 315-bigon rooted
presentation is now materialized as signed maximal-tree words and reduced
by a replayable elementary Tietze trace.  It reduces to the empty
presentation, so the generic guarded inverse/unit law supplies a sufficient
finite named-torus completion with trivial fundamental group.  Separately,
all 16,956 rooted inverse pairs are classified by exact local-star
isomorphism and every type is closed under all 108 torus automorphisms.  The
other arbitrary-descendant critical families are not exhausted, so no
global coherence theorem is claimed.

Date: 2026-08-25

Artifacts:

- `apoly/graded_inverse_law_tietze.py` — alternative signed presentation,
  replayable elementary Tietze trace and exact rooted inverse taxonomy;
- `experiments/exp245_graded_inverse_law_tietze.py` — 84 fail-fast cold
  regression gates;
- `experiments/review245_probe.py` — independent word, trace, taxonomy and
  theorem-boundary probe;
- `work2-46.md` (this log);
- `theorem-ledger.json` — additive proved row
  `topology.graded-inverse-law-simple-connectivity` (151 records total).

The complete certificate digest is
`f78ebbf8359d33e1d07754464e5331ebd8bd8634de68145898189950b93fec35`.

---

## 0. Executed scope and verdict

This work executes the first two items of the strict next scope in Work
2-45.

1. Replace all 267 Work-2-41, 37 Work-2-42 and eleven Work-2-43 rooted
   completion relators by the deterministic 315 independent guarded
   inverse bigons selected in Work 2-45.
2. Construct every resulting signed maximal-tree word.
3. Run the Work-2-44 elementary simplifier: only a current singleton or a
   current length-two relator on distinct generators may eliminate a
   generator.
4. Replay every signed equation in a fresh union-find and accept simple
   connectivity only if the reduced presentation is literally empty.
5. Canonicalize all 16,956 exact inverse pairs using complete local carrier,
   label, provenance, descriptor and defect data.
6. Transport one representative of every exact type through all 108 torus
   automorphisms, rechecking both exact reversal and the complete canonical
   local star.

The decisive results are

```text
rooted generators / relators                         81,882 / 91,161
old polygon / inverse-bigon relators                 90,846 / 315
inverse signed-word profile                  length 1:279, length 2:36
old / inverse Tietze pivots                          81,567 / 315
surviving generators / relators                               0 / 0
alternative finite fundamental group                         trivial

exact inverse pairs                                          16,956
exact labelled local-star types                              16,119
type multiplicities                                1:16,092, 32:27
torus representative-image checks                         1,740,852
failed reversal / type checks                                  0 / 0
```

Thus the Work-2-45 nonabelian uncertainty closes positively.  The 315
chosen bigons are basis-dependent witnesses, but every one is an instance
of the same constructor-natural inverse/unit law.  Adjoining every guarded
inverse bigon also gives trivial fundamental group because that presentation
adds relators to the already trivial selected presentation on the same
one-skeleton.

The exact taxonomy gives a second important lesson: retaining concrete
labels and provenance produces 16,119 finite types, not seven.  A global
theorem should therefore quantify the guarded inverse constructor and its
naturality rather than list exact labelled representatives.

## 1. Alternative inverse-law signed presentation

### 1.1 Rooted graph and old words

The Work-2-33/34/35 semantic parents and Work-2-36 rooted complex are rebuilt
from current constructors.  Contracting the deterministic rooted maximal
tree gives

```text
rooted vertices / edges                         60,922 / 142,803
maximal-tree edges                                      60,921
signed chord generators                                 81,882
old polygon relators                                    90,846
```

For an old polygon comparing rooted paths `p` and `q`, the relator remains

```text
word(p) word(q)^(-1).
```

Its freely and cyclically reduced profile exactly reproduces Work 2-44:

```text
length               1       2       3       4       5      6
old words           900  12,732  42,510  19,986  13,463  1,255
```

The old-word stream digest is
`d94ef2478862a0c11b51ce013ffaa4070127be91346af1632f15f5e2fc0f38a1`.

### 1.2 The 315 alternative relators

For a selected exact inverse pair with rooted directed edges

```text
e : A -> B,
f : B -> A,
```

the signed relator is the maximal-tree projection of the ordered loop
`e f`.  Admission requires all of the following literally:

- the directed endpoints compose and return to `A`;
- the complete encoded before/after carrier actions reverse;
- the two move descriptors are guarded inverses;
- the concrete four-bit defects agree;
- their total `F_2` defect is `0000`.

All 315 selected pairs pass.  Their evaluation supports and signed words
have aggregate profiles

```text
evaluation support size             1:279       3:36
cyclically reduced word length       1:279       2:36
evaluation rank                                     315
```

The matching aggregate counts are not used to infer word equality: each
word is constructed from literal ordered edges and each evaluation is
computed independently.

The inverse-word stream digest is
`f39d6463ed2ca2ce457b86078b0377412e3b10a530a259677913b604ad95c125`.

### 1.3 Complete retained profile

The new rooted presentation has exactly the same number of relators as the
Work-2-43 completion but only two provenance categories:

```text
category                         count
old polygons                   90,846
guarded inverse bigons            315
total                          91,161
```

Its complete signed-word profile is

```text
length                 1       2       3       4       5      6
all words          1,179  12,768  42,510  19,986  13,463  1,255
```

The full stream digest is
`5f5d926a346f146e4c201c53ab172477942e5440ebf40a07ef790b58a121c3c2`;
the word-audit digest is
`9d7ad7934a7bdea3e93b01692507c68a0814522995d8494471cfcee031e24521`.

## 2. Replayable alternative Tietze contraction

### 2.1 Permitted elementary steps

The simplifier carries signed equations

```text
g_x = g_parent(x)^(sign).
```

After every accumulated substitution, a relator may pivot only in one of
two cases:

1. a singleton `g` or `g^(-1)`, which kills `g`;
2. a length-two word on distinct generators, which identifies one signed
   generator with the other.

Signed squares, repeated generators and all longer words are retained.  No
abelianization, mod-two cancellation, Knuth--Bendix heuristic or black-box
group solver is used.

The deterministic initial order is old singletons, inverse singletons, old
length-two words and inverse length-two words, followed by fixed-point scans
through the entire relator stream.

### 2.2 Exact trace

The trace closes after three scans:

```text
singleton pivots                                        49,212
two-distinct-generator pivots                           32,670
total generator eliminations                            81,882

old polygon pivots                                      81,567
inverse-bigon pivots                                       315
total pivots                                             81,882

identity generators                                     81,882
surviving generators                                         0
nonpivot old relators reduced to empty                    9,279
surviving relators                                            0
```

A fresh signed union-find replays each recorded current pivot word, killed
generator, retained generator and sign.  It independently reconstructs the
same zero surviving generators and zero surviving relators.

The trace digest is
`5e8a76f2014ee72035d170f324166ad32a019df55d6ff026293a136c237eaaf6`;
the empty reduced-presentation digest is
`4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`;
the Tietze-audit digest is
`109e5c7fdf50a10e689b3bf6eeaa259fea9bdca9d150c1fd9c01f9016b50fff8`.

### 2.3 Finite theorem

Let `X_old` be the finite rooted named-torus one-skeleton with its 90,846
old polygon cells, and let `I_315` be the selected Work-2-45 inverse basis.
The replay proves

```text
pi_1(X_old union I_315) = 1.
```

Since the complex is connected, it is simply connected.  If `I_all` is the
complete 16,956-instance guarded inverse registry, then

```text
X_old union I_315  subset  X_old union I_all
```

with identical one-skeleton.  Adding the remaining two-cells only adds
relators, so `pi_1(X_old union I_all)` is also trivial.

This is a finite named-torus inverse-law presentation theorem.  It is
stronger conceptually than the Work-2-44 calculation because the only new
rooted law family is guarded inverse/unit.  It is not a theorem that these
new bigons were consequences of the old polygons.

## 3. Exact finite rooted inverse taxonomy

### 3.1 Canonical local stars

Every one of the 16,956 Work-2-45 inverse pairs is canonicalized under
local renaming while retaining:

- all faces and labels in the three restricted carriers `A,B,A`;
- old-versus-birth provenance for every surviving local vertex;
- input, output and removed-vertex roles in both descriptors;
- the ordered move descriptors, up to reversal of the whole loop;
- both concrete four-bit edge defects.

The canonicalizer refines vertex colors by incidence with each of the three
carriers until the partition stabilizes, then exhausts permutations only
inside indistinguishable color classes.  Structural tuples decide equality;
digests are seals only.

All 16,956 pairs are `2-2/2-2` flip/inverse loops.  The old rooted skeleton
contains no admitted `1-3/3-1` pair, although the universal guarded inverse
lemma still covers that constructor family where both directed actions are
present.

### 3.2 Exact type profile

The complete classification is

```text
inverse instances                                         16,956
exact local-star types                                    16,119
singleton types                                           16,092
types of multiplicity 32                                      27
instance check                    16,092 + 27 x 32 = 16,956
```

Thus 99.8% of the exact labelled types are singleton types.  The 837 excess
instances over types are exactly `27 x (32-1)`.

The selected 315-cell basis occupies

```text
exact selected types                                         284
types containing one selected instance                       283
types containing 32 selected instances                         1
selected instance check                        283 + 32 = 315
```

The basis is therefore neither one representative per exact type nor a
canonical orbit transversal.  This is expected: it was selected for linear
independence in deterministic H1 coordinates.

### 3.3 Defect census

Every defect value in `F_2^4` occurs, and both edges of every pair have the
same value:

```text
defect   pairs       defect   pairs
0000     3,378       1000       294
0001     3,542       1001       294
0010       846       1010       294
0011       862       1011       554
0100       822       1100       310
0101       798       1101       562
0110     1,074       1110       562
0111     1,918       1111       846
```

These counts sum to 16,956.  Equal defects make every two-edge total defect
zero over `F_2`; defect cancellation is uniform even though exact labelled
stars are numerous.

The inherited evaluation support profile remains

```text
support size       0       1      3
pairs          9,504   6,604    848
```

### 3.4 Torus closure of every type

For the first pair in each deterministically ordered exact type, all 108
unlabelled torus automorphisms transport both complete encoded edges.
Every transported pair is retested for exact action reversal and then
recanonicalized from scratch.

```text
type representatives                                     16,119
automorphisms per representative                            108
representative-image checks                           1,740,852
exact-reverse images                                  1,740,852
same-local-star images                                1,740,852
distinct exact images per representative profile        108:16,119
```

This proves closure of each **type** under torus relabelling.  It does not
claim that all abstract transported edge instances occur in the particular
deterministic rooted registry, or that the 315 selected basis is closed.

The pair-to-type stream digest is
`9a6dbe6164fd2e7ac9dd075fef040dfcb06a5429aab094222fbe6bb3be461293`;
the torus-closure stream digest is
`dd2bac1103d568c9e00ee5cf32e4b6b5fc6d994fe8213ea42dc663200ad0100a`;
the local-star audit digest is
`6f0d6fa7b170c401b2f9cd5af8ad28c49e852bf2c59dc05c41a4d88dd86ce7ea`.

## 4. What changed in the route to a global theory

### 4.1 The nonabelian law question is closed finitely

Work 2-45 proved that inverse bigons span all 315 old H1 directions and
derive all 267 earlier joins relative to old polygons.  That left open the
possibility that nonabelian commutator information survived.  The empty
Tietze trace rules this out for the finite named torus.

The combined finite statement is now:

1. old polygons plus guarded inverse bigons kill H1, H2 and H3 over `F_2`;
2. the same selected inverse instances kill the entire fundamental group;
3. every Work-2-41 completion relation has a literal factorization through
   one old polygon and one inverse bigon;
4. same-face and mixed-pentagon root instances were already old long
   polygons;
5. the inverse identity is constructor-natural wherever exact guards replay.

This is a genuine finite local-presentation theorem for the named torus.
The basis is only a compact proof witness; the law itself is generic.

### 4.2 Exact types show why enumeration is not the theorem

The jump from seven coarse incidence schemas to 16,119 complete labelled
local stars initially looks like a combinatorial explosion.  It is actually
diagnostic.  Almost every exact type differs only in concrete carrier,
provenance or label data, while every one obeys the same inverse constructor
law and every torus image stays in the same type.

Therefore the desired global theorem should be parameterized by guarded
constructor equations.  Exact finite inventories remain regression evidence
and completeness tests, not the statement of the theory.

### 4.3 Remaining global bottleneck

The main remaining gap is no longer whether enough two-cell laws exist or
whether the finite fundamental group vanishes.  It is whether the known
constructor laws exhaust every bounded-support interaction at arbitrary
stellar depth and admit a decreasing induction.

The unresolved interaction families include:

- disjoint old moves and their square interchange;
- overlapping old moves resolved by diamonds and long cells;
- two newest births in one face;
- incident-face `1-3/2-2` mixed pentagons;
- inverse/unit against another move, especially inverse/`3-1`;
- any remaining `2-2/2-2` overlap not factored through the preceding laws.

None of these is refuted.  Several are already proved locally in isolation.
What remains unproved is completeness of the list and a uniform reduction
from arbitrary exterior context.

## 5. Verification

The exploratory current-code cold build reconstructed the complete parent
state and produced the pinned profiles above.  The final fail-fast cold run
completed in `5,833.165 s = 97 min 13.165 s`, rebuilt the semantic parents, rooted
complex, H1 quotient, inverse registry, signed presentation and all
1,740,852 torus images, and verified certificate digest
`f78ebbf8359d33e1d07754464e5331ebd8bd8634de68145898189950b93fec35`.

Verification layers:

- `experiments/exp245_graded_inverse_law_tietze.py`: **PASS 84**;
- `experiments/review245_probe.py`: **PASS 25**, without importing the
  Work-2-46 module; independent seal
  `46932c28c4fa67d6f7b16e93b911ee06e9c6b7cb5e1e3d02b02ccce83442181a`;
- exact predecessor digests for Work 2-45, rooted H1 and the inverse
  registry are pinned;
- every one of the 81,882 Tietze pivots is replayed from scratch;
- Python compilation, JSON parsing, unique-ledger-id checks and
  `git diff --check` are included in the final verification pass.

## 6. Scope limits

This work does **not** prove:

- that inverse bigons were consequences of the old polygon presentation;
- that the deterministic 315-cell basis is canonical, local-schema complete
  or automorphism closed;
- that 16,119 finite rooted exact types exhaust arbitrary descendants;
- that every bounded-support interaction between all constructor families
  is in the current square/diamond/long/same-face/mixed/inverse inventory;
- exterior-context factorization for that complete inventory or a decreasing
  support/depth induction;
- finite descendant reduction, global coherent completion, confluence,
  termination, a normal form or Church--Rosser;
- contractibility or integral higher-homology acyclicity;
- invariance or repair of `Phi_M`, merger with the integral lineage, or a
  theorem for other carriers, manifolds, covers, embeddings or dimension
  three;
- recovery or succinctness.

The simple-connectivity theorem is for the explicitly completed finite
named-torus presentation.  The generic inverse lemma is universal only
where its exact constructors and guards exist.

## 7. Recommended next scope

The next scope should be a **constructor-pair critical registry and
depth-saturation test**, not another fully labelled inverse enumeration.

1. Define a complete carrier-germ representation that retains all guard
   equations and support links but quotients exterior identity context,
   global old names and irrelevant birth names.  Keep labels as parameters
   with equality constraints rather than enumerating 16,119 concrete stars.
2. Build the interaction matrix for every ordered pair of move/law families:
   old square, overlap diamond/long, same-face birth, mixed pentagon and
   guarded inverse/unit.  Include remaining `2-2/2-2`, inverse/`1-3` and
   inverse/`3-1` cases explicitly.
3. Enumerate the matrix at the root, one stellar descendant and two stellar
   descendants.  For every peak, record a literal resolution by known cells
   or a genuinely new constructor schema.  Test whether the schema inventory
   saturates from depth one to depth two.
4. Prove exterior-context factorization for each surviving parameterized
   schema.  Use a lexicographic measure such as active support size, newest
   unresolved birth depth and branch length, and verify that every resolution
   decreases it.
5. If no new constructor type appears at the second depth and every row
   decreases, promote `finite_descendant_reduction` by induction.  Only then
   move to critical triples and higher syzygies for a global coherent
   completion theorem.

The high-value conceptual test is now completeness: can every descendant
peak be mapped to a finite **parameterized constructor interaction**, despite
the enormous number of concrete labelled local stars?
