# Work 2-45 — Exact relative schema derivation and the guarded-inverse registry

Status: complete.  Forty-fourth implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-44.md` §9).  The relative edge calculation left
open in Works 2-42--44 is now exact.  Every one of the 267 Work-2-41 joins,
hence every representative of its seven descriptor-incidence schemas, is
the literal symmetric difference of one existing square or diamond and one
guarded inverse/unit bigon.  The complete old-edge inverse registry has rank
315 and supplies an alternative zero-cost finite rooted homology completion.
The guarded factorization is constructor-local at arbitrary descendants,
but the seven coarse hashes are still not a complete local-link taxonomy;
no global theorem is claimed.

Date: 2026-08-25

Artifacts:

- `apoly/graded_relative_schema_derivation.py` — exact root-link quotient,
  complete inverse registry, 267 literal coefficient witnesses and guarded
  locality boundary;
- `experiments/exp244_graded_relative_schema_derivation.py` — fail-fast cold
  regression gates;
- `experiments/review244_probe.py` — independent rank, chain and scope probe;
- `work2-45.md` (this log);
- `theorem-ledger.json` — additive proved row
  `coherence.graded-relative-inverse-generation` (150 records total).

The complete certificate digest is
`dfe37a054fe81be7e4c62431e69815926590119fbb3aa92990dcb688fa323425`.

---

## 0. Executed scope and verdict

This work executes the strict ordering proposed after Work 2-44.

1. Rebuild the complete rooted old polygon span and its 315 dual quotient.
2. Replay every same-face birth link and mixed pentagon based at the common
   nine-vertex source of the seven Work-2-42 schema representatives.
3. Enumerate every literal old-edge guarded inverse pair, retaining exact
   endpoints, encoded actions and four-bit defects.
4. Solve for a structural coefficient witness for each of the seven schema
   representatives, then exhaust the same solve over all 267 joins.
5. Lift the successful coefficient pattern only as a guarded local pasting.
   Do not treat the seven coarse incidence hashes as a complete local-link
   classification or declare the descendant taxonomy exhausted.

The decisive identities are

```text
root-local same-face / mixed rows                 12,960 / 864
rows equal to exactly one old long polygon        12,960 / 864
their old-quotient ranks                                0 / 0

exact old-edge inverse pairs                           16,956
inverse evaluation rank                                    315
selected independent inverse cells                           315
alternative rooted H1 / H2 / H3                       0 / 0 / 0

Work-2-41 joins with literal two-cell derivation             267
seven schema representatives derived                         7 / 7
coefficient pattern                       one old polygon + one bigon
```

Thus the seven-schema question is answered positively, and more strongly
than requested: all 267 basis-selected rows have the same basis-free local
factorization.  The same-face and mixed-pentagon laws are not needed in
these coefficient witnesses because, at the root source, each is already
one of the old long polygons.

## 1. Exact relative coordinate complex

### 1.1 Old quotient and literal edges

The current Work-2-33/34/35 constructors are rebuilt and the Work-2-36
rooted complex is assembled afresh:

```text
rooted vertices / edges                         60,922 / 142,803
rooted graph-cycle rank                                  81,882
old polygons / boundary rank                    90,846 / 81,567
old rooted H1                                               315
old boundary kernel                                         9,279
```

Every old polygon is annihilated by all 315 dual cocycles, and the duals
pair with the 315 fundamental cycles as the identity.  Consequently an old
cycle has zero 315-bit evaluation exactly when it lies in the old polygon
span.  This quotient is used as a compression only after every proposed
boundary has been checked edge by edge in the literal rooted skeleton.

Hashes seal streams but never decide membership.

### 1.2 The seven targets really share the root source

The representatives obtained by deterministic incidence-key ordering are

```text
schema  class  multiplicity  peak         branch depths
  0       28       64        1-3/2-2          (3,1)
  1       12       64        1-3/2-2          (3,1)
  2       61       96        1-3/2-2          (3,1)
  3       77       32        1-3/2-2          (3,1)
  4       44        3        2-2/2-2          (3,1)
  5       93        5        2-2/2-2          (3,1)
  6      127        3        2-2/2-2          (3,1)
```

Every source is the common nine-vertex root.  Each row compares a direct
move with a three-step `flip ; move ; flip` path.  In particular, none of
the four mixed rows is literally the incident-face mixed pentagon: the
short stellar face contains at most one endpoint of the first flip edge,
whereas the mixed pentagon requires an incident face containing the whole
edge.  This explains why boundary length alone did not reveal the actual
factorization.

## 2. Complete root-local link-law quotient

### 2.1 Same-face links

The root has eighteen faces.  The complete local inventory is

```text
18 faces x 3 edges x 2 orientations x C(16,2) labels = 12,960
```

All five branch edges of every presentation lie in the rooted skeleton.
The 12,960 boundaries are distinct, and each equals exactly one existing
old **long** polygon boundary.  Hence

```text
rooted-edge boundaries                                      12,960
exact unique old-polygon matches                            12,960
old-quotient rank                                                0
```

The boundary stream digest is
`61937f310df11a79b858a7085a02a7428e5f3b311c5c850bf805a361d5bf144d`.

### 2.2 Mixed pentagons

There are 27 guarded root flips, two incident faces for each, and sixteen
fresh labels:

```text
27 flips x 2 incident faces x 16 labels = 864
```

Again every five-edge boundary is rooted, all 864 boundaries are distinct,
and each equals exactly one old long polygon:

```text
rooted-edge boundaries                                         864
exact unique old-polygon matches                                864
old-quotient rank                                                 0
```

The boundary stream digest is
`60893ed84492c342313a6748fafd1c48e414cffb163bcba880068d76c9ac1917`;
the combined link audit digest is
`3442e76e2e847e90994d8e537ab8e297257a4158ea37e90f327f44d462515125`.

This is not a no-go statement for all descendant instances.  It says the
complete root-local instances relevant to the seven root-source targets
contribute no new relative class because their cells were already present
as old long polygons.

## 3. Complete guarded inverse/unit registry

### 3.1 Literal reverse-action enumeration

Every pair of rooted structural edges with reversed endpoints is tested for
complete encoded-action reversal.  Flip/flip descriptors must be guarded
inverses; endpoint digests or descriptor kinds alone are insufficient.

```text
exact reverse-action pairs                                  16,956
equal edge defects                                           16,956
zero total four-bit defect                                   16,956
```

The quotient-evaluation support profile is

```text
support size             0        1       3
pair count            9,504    6,604     848
```

No other support size occurs.  There are 316 distinct evaluations: zero,
279 singleton vectors and 36 triple vectors.

### 3.2 The unexpected `279 + 36` structure

The singleton evaluations cover exactly

```text
267 Work-2-41 join classes + 12 rootless loop classes = 279 classes.
```

Their multiplicities are

```text
inverse pairs per class      20     24
class count                   23    256
```

The other 36 coordinates are exactly the Work-2-42 length-six partners

```text
160, 211..226, 244, 279..295, 314.
```

For each such `j`, the only three-support pattern is

```text
e_0 + e_1 + e_j.
```

The 36 patterns have multiplicity profile `20:4, 24:32`.  Since singleton
rows include `e_0` and `e_1`, selecting one singleton for every covered
class and one triple for every `j` gives

```text
selected singleton / triple cells                         279 / 36
selected cells / evaluation rank                          315 / 315
```

The complete pair stream digest is
`f7b607e37e3a6725b0852f2eb0a86e37f41a0046a97dc1c514d641592bfdd733`;
the selected stream digest is
`f3eee6c5dcc79cd6f5e515591d4da3de299e22ceb820175aa2c66d7a56e77cc6`;
the registry audit digest is
`571856d575071177868086ebd9d7ce31302207385118ba25aa8ff6de284a7785`.

### 3.3 Alternative zero-cost finite completion

Every selected inverse bigon uses two old rooted edges.  No vertex or edge
is added.  The 315 evaluation rows are independent, so

```text
old / completed boundary rank                    81,567 / 81,882
old / completed H1                                     315 / 0
old / completed C2                              90,846 / 91,161
old / completed boundary kernel                    9,279 / 9,279
retained independent C3 cells                              9,279
completed H2 / H3                                           0 / 0
```

This is an alternative **finite rooted homology** completion generated by
one basis-free guarded law.  Its nonabelian presentation has not been
Tietze-reduced, so simple connectivity is not inferred.

## 4. Exact seven-schema coefficient witnesses

### 4.1 Literal identity

For a Work-2-41 target boundary `J`, the solve searches all singleton
inverse bigons `U` with the same unit dual evaluation and all old polygons
`P`.  A coefficient is accepted only when the literal rooted edge masks
satisfy

```text
J + U + P = 0.
```

Every one of the 267 targets has exactly one matching `(U,P)` pair in this
registry.  There are no coefficient choices hidden by the quotient:

```text
targets searched                                               267
unique literal derivations                                     267
underived / multiply-derived targets                           0 / 0
coefficient size                                                2
```

All 267 bigons are flip/flip inverse pairs.  Both edges have concrete
defect `1011`, so the bigon defect is `1011 + 1011 = 0000`.  The polygon
has zero quotient evaluation and the bigon evaluation is the target unit
vector.

### 4.2 Polygon profile and seven representatives

```text
old polygon sector       diamond     square
derivation count             235         32
```

The representative witnesses are

```text
schema  class  inverse edges  old polygon  sector
  0       28    (342,14471)      15964     diamond
  1       12    (326, 7527)      15862     diamond
  2       61    (376,28811)      16126     diamond
  3       77    (392,35803)      11649     square
  4       44    (359,19975)      46520     diamond
  5       93    (409,41405)      46724     diamond
  6      127    (445,56367)      46638     diamond
```

The representative edge numbers are certificate data, not canonical
mathematical names.  The mathematical content is the structural
square/diamond-plus-inverse factorization.

The complete witness-stream digest is
`1db25375944d2d7f949d9694463b3810238278fd89f8d4dc7af41fc0e7a0c63f`;
the seven-schema audit digest is
`b97d253b56eb43960f8f4b53792507d625ece330e992536932a209e7f3e7df1a`.

## 5. Guarded arbitrary-descendant locality

The finite coefficient identity has a basis-free guarded reading.

1. The old square and diamond constructors change only the displayed local
   support; exterior faces and labels are identity-whiskered.
2. Work 2-43 proved that an exact constructor inverse pair restores the
   endpoint and has cancelling telescoping defect at arbitrary descendants.
3. Pasting one such bigon to the matching square or diamond therefore gives
   the displayed direct-versus-three-step rerouting at any descendant where
   the same local guards replay.

Thus the coefficient pattern

```text
one old square/diamond + one guarded inverse bigon
```

is constructor-local and generation-independent.  The 267 deterministic
basis rows have a basis-free factorization; they no longer need to be
treated as 267 unrelated completion laws.

The locality digest is
`1b7b5b405b6b7fb1800e2e2e5be17fb419cd609e54bd604d8b9de8274c9928c9`.

The quantifier must remain guarded.  Work 2-42's seven incidence keys forget
complete carrier links and exterior context.  This work does not prove that
those hashes classify every possible descendant instance, nor that every
descendant critical pair belongs to the current families.  Accordingly

```text
guarded factorization applies at arbitrary descendants              true
seven coarse keys are complete local-link types                     false
full descendant critical taxonomy exhausted                        false
finite arbitrary-descendant reduction                              false
global theorem                                                     false
```

## 6. What this teaches about a global theory

This is strongly encouraging.

1. The largest basis-dependent family has disappeared as a primitive input.
   All 267 rows are consequences of one constructor-natural inverse law and
   old local polygons.
2. The previously separate `267 + 37 + 11 = 315` completion arithmetic now
   has a direct local explanation.  Exact inverse evaluations split as
   `279 = 267 + 12` singleton directions and 36 triple directions with the
   common prefix `e_0+e_1`.
3. The inverse registry itself has rank 315, so finite acyclicity does not
   require selecting joins from a spanning-tree H1 basis.  A generic guarded
   local law suffices at the homological level.
4. The same-face and mixed-pentagon theorems remain useful descendant
   critical-pair laws, but they were not the missing relative generators at
   the root.  Their complete root instances were already old long polygons.

The remaining gap is now more sharply nonabelian and taxonomic: prove that
the alternative inverse-law presentation has trivial fundamental group,
and prove that the guarded local families exhaust critical pairs at every
finite support.  Neither follows from the rank-315 result.

## 7. Verification

The final current-code cold run completed in
`4,582.03 s = 76 min 22.03 s`.  It rebuilt the full semantic parents,
rooted complex, H1 quotient and oriented edge values before executing every
new audit.  The certificate verified with digest
`dfe37a054fe81be7e4c62431e69815926590119fbb3aa92990dcb688fa323425`.

Verification layers:

- `experiments/exp244_graded_relative_schema_derivation.py`: **PASS 102**;
- `experiments/review244_probe.py`: **PASS 18**, without importing the
  Work-2-45 module; independent seal
  `2d2de15b076cb7f1d2e011e600d6d0f6cafb86757fa2c3ae9840f0061faa8930`;
- predecessor structural digests for Work 2-44 and rooted H1 are pinned;
- Python compilation, JSON parsing, unique-ledger-id checks and
  `git diff --check` are included in the final verification pass.

## 8. Scope limits

This work does **not** prove:

- that the seven descriptor-incidence hashes are complete local-link
  isomorphism classes;
- that every arbitrary-descendant critical pair reduces to old polygons,
  same-face links, mixed pentagons and guarded inverse cells;
- simple connectivity or group triviality for the alternative 315-bigon
  finite presentation;
- that all Work-2-42 relations have literal two-cell coefficient witnesses
  in the inverse registry, although their homology evaluations lie in its
  full rank-315 span;
- contractibility, integral higher-homology acyclicity, global coherent
  completion, confluence, termination, a normal form or Church--Rosser;
- invariance or repair of `Phi_M`, merger with the integral lineage, or a
  theorem for other carriers, manifolds, covers, embeddings or dimension
  three;
- recovery or succinctness.

The alternative homology result remains over `F_2` on the finite named
torus.  The guarded inverse defect lemma is universal only where exact
constructor inverses exist.

## 9. Recommended next scope

The next scope should be an **alternative inverse-law Tietze contraction and
exact descendant local-star taxonomy**.

1. Replace the Work-2-41/42/43 rooted relators by the deterministic 315-cell
   independent inverse basis selected here.  Construct every signed
   maximal-tree word and run the same replayable singleton/two-generator
   Tietze simplifier as Work 2-44.  Prove simple connectivity if and only if
   the alternative presentation reduces to empty.
2. Canonicalize all 16,956 inverse pairs by exact provenance-, label- and
   local-star-preserving isomorphism, then close those types under the 108
   torus automorphisms.  Keep the generic inverse law separate from the
   finite deterministic basis used only for rank accounting.
3. Build the bounded-support descendant critical-pair registry with complete
   carrier links, not the seven coarse incidence hashes: disjoint squares,
   overlap diamonds/long cells, same-face birth links, mixed pentagons,
   guarded inverse pairs and any remaining `2-2/2-2` or inverse/`3-1`
   interactions.
4. Prove exterior-context factorization and a decreasing support/depth
   measure.  Only after the registry is exact and no new type appears with
   generation should `finite_descendant_reduction` become true.
5. If both the alternative Tietze contraction and exact taxonomy close,
   state a finite local-presentation theorem.  Keep confluence, termination
   and a global coherent-completion theorem as subsequent obligations.

The immediate high-value test is nonabelian: determine whether the single
generic inverse/unit law reproduces Work 2-44's empty presentation without
the 267+37+11 basis-selected completion cells.
