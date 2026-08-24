# Work 2-42 — Move-schema compression and low-weight zero-cost completion

Status: complete.  Forty-first implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-41.md` §7).  The 267 Work-2-41 joins compress to
two move-kind words and seven deterministic descriptor-incidence schemas.
The symbolic mixed pentagon is not literally one of those cells because its
boundary has five edges rather than four.  All 48 individual Work-2-41
survivors are orientation/topology obstructed: none admits a two-nonempty-
path directed split, even before defect equality is tested.  Exhausting all
1,128 pairs and 17,296 triples finds 37 independent pairwise zero-cost
joins and no triple joins.  Attaching those 37 cells lowers finite `H1` from
48 to 11 and the post-240 residual from 33 to 11, with no new vertices or
edges and with `H2=H3=0`.  The remaining quotient has representatives
entirely in the rootless length-two sector.  No global theorem is claimed.

Date: 2026-08-24

Artifacts:

- `apoly/graded_local_schema_completion.py` — schema compression,
  unresolved-topology diagnosis and exhaustive weight-two/three completion;
- `experiments/exp241_graded_local_schema_completion.py` — 61 fail-fast
  regression gates;
- `experiments/review241_probe.py` — independent schema arithmetic, pair
  graph, quotient and chain-rank audit;
- `work2-42.md` (this log);
- `theorem-ledger.json` — additive computed row
  `homology.graded-local-schema-completion` (147 records total).

The complete certificate digest is
`20160de7b81606e9ccbec6dcb5c403f1c7c69b400e77f58cfa07e971519366b6`.

---

## 0. Executed scope and verdict

This work executes three tightly related parts of Work 2-41's recommended
scope.

1. Every one of the 267 accepted `(3,1)` joins is compressed at four
   resolutions: complete branch move-kind words, abstract descriptor-support
   incidence, incidence with old/birth provenance, and provenance with
   concrete edge-defect sequences.
2. The proposed relationship with Work 2-41's symbolic mixed pentagon is
   tested at the literal-boundary level.  The test gives a precise negative:
   the 256 mixed joins have four boundary edges `(3,1)`, whereas the mixed
   pentagon has five `(3,2)`.  Generation modulo old two-boundaries remains a
   stronger untested question.
3. The 48 rejected individual cycles are diagnosed and then combined.  All
   symmetric differences of two and three cycles are searched afresh for a
   literal equal-defect directed join using only old edges.  An independent
   rank basis is attached.

The new finite chain result is

```text
Work-2-41 finite H1                                         48
new independent zero-cost cells                             37
Work-2-42 finite H1                                         11
new vertices / new edges                                   0 / 0
completed H2 / H3                                          0 / 0

Work-2-41 post-240 residual                                 33
new residual intersection rank                              22
Work-2-42 post-240 residual                                 11
```

This removes every length-six direction.  A basis of the remaining quotient
is given by rootless length-two classes `0,2,3,...,11`.

## 1. Compression of the 267 Work-2-41 joins

### 1.1 Four deliberately different resolutions

The compression does not use certificate hashes as incidence data.  For
each branch it reads the replayed move descriptor on every structural edge.
The following levels are retained separately.

```text
kind word
  the complete ordered move-kind sequence on both branches

descriptor incidence
  kind, unordered support incidence, stellar output slot and equality
  pattern among stellar labels, modulo first-appearance vertex renaming

provenance refinement
  descriptor incidence plus old-versus-birth roles

defect refinement
  provenance refinement plus every concrete four-bit edge defect
```

Both branch orders and every ordering of an unordered face/edge support are
enumerated before choosing the canonical key.  A separate smoke test checks
branch exchange and input-support reordering.

The descriptor-incidence key deliberately forgets complete carrier links
and exterior face context.  It is a deterministic **search quotient**, not
a theorem that two members are locally link-isomorphic.

### 1.2 Exact compression counts

```text
accepted joins                                               267
mixed 1-3/2-2 / flip 2-2/2-2                         256 / 11

move-kind-word schemas                                         2
multiplicity profile                                    11:1, 256:1

descriptor-incidence schemas                                   7
mixed / flip incidence schemas                              4 / 3
multiplicity profile                     3:2, 5:1, 32:1, 64:2, 96:1

old/birth provenance schemas                                   7
multiplicity profile                     3:2, 5:1, 32:1, 64:2, 96:1

defect-refined schemas                                         60
multiplicity profile
  1:15, 2:15, 3:12, 4:3, 5:4, 7:4, 10:2, 17:2, 20:1, 26:2
```

Thus the 267 rows have very low move-word complexity and low abstract
support-incidence complexity.  Old-versus-birth provenance does not split
the seven incidence multiplicities.  Concrete defect sequences do split
them sharply into sixty keys, so a symbolic generator theorem will have to
explain defect parametrization rather than discard it.

Exact seals are

```text
kind-word stream
  b07344b9d5a5db50e25ed2735f0f7be66c514d02c88db1ea90c4ce6d4ae582b2
incidence stream
  e3b0fd3e63a1b779a46b36bf40ae549095e10eae2ce31d60f9e07e2446d71852
provenance stream
  918d09bc1ec109670a40ce773eda4de66141cc04042be97961824b25dfb55140
defect-refined stream
  fe68e6f8b4010a266b8dee6574ec07e6627fc306a914441c49ee1d32a505e5e2
complete compression audit
  94c287b13445aa0beee7b7bf14e209d2273aa63125b182a80441ace2862f0003
```

### 1.3 Exact relationship to the symbolic mixed pentagon

Every one of the 256 mixed Work-2-41 joins has branch depths `(3,1)` and
four boundary edges.  The incident-face mixed pentagon proved symbolically
in Work 2-41 has branch depths `(3,2)` and five boundary edges.  Therefore

```text
literal mixed-pentagon boundary matches                         0
mixed joins ruled out by boundary length                      256
```

This refutes literal identification, not generation modulo old relations.
A derivation could still combine a mixed pentagon with old square, diamond
or long-polygon boundaries to obtain a four-edge class.  Work 2-42 does not
assemble that modulo-boundary calculation and does not claim it.

## 2. Why no individual survivor is admissible

### 2.1 Topology test before defect equality

For each unresolved cycle, every nonempty directed simple path supported on
its edges is enumerated.  Pairs are tested for

```text
common structural source and endpoint
distinct initial edges
disjoint supports
union equal to the complete cycle.
```

Defect equality is intentionally tested only after such a split exists.
The result is stronger than an unequal-defect obstruction:

```text
full unresolved cycles                                      48
cycles with any directed split                               0
defect-obstructed / topology-obstructed                  0 / 48

post-240 unresolved cycles                                  33
cycles with any directed split                               0
defect-obstructed / topology-obstructed                  0 / 33
```

The exact inherited profiles remain

```text
full lengths                                      2:12, 6:36
full sectors                 rootless:12, stellar/flip:32, flip/flip:4

residual lengths                                  2:12, 6:21
residual sectors             rootless:12, stellar/flip:17, flip/flip:4
```

There is no defect-difference profile because no candidate split reaches
the defect comparison.  In particular, the twelve length-two cycles behave
as directed two-step loops, not two parallel source-to-endpoint paths.

The diagnosis digest is
`c73c6fc58976742eaae424510eb6e2661c619962ab11b39a22b5d9b1b7b08375`;
the complete topology-audit digest is
`c9bf46e578f449f8c5c5062ac768f60fc1510a35ea937f1fb68a81b4a2560484`.

## 3. Exhaustive pair/triple zero-cost search

### 3.1 Guarded combination rule

For a pair or triple of unresolved basis cycles, their literal edge supports
are combined by symmetric difference.  The combined support is admitted
only if the Work-2-41 guards now succeed:

- two nonempty directed simple paths;
- common source and endpoint;
- distinct initial edges and disjoint branches;
- branches exhaust the combined support;
- equal accumulated defect;
- literal edge-by-edge evaluation equals the XOR of the source unit dual
  coordinates.

The search covers exactly

```text
weight-two combinations                            C(48,2) = 1,128
weight-three combinations                         C(48,3) = 17,296
```

This is exhaustive only at weights two and three.

### 3.2 Candidate census and rank

```text
accepted pairs / triples                                    37 / 0
distinct evaluation vectors                                     37
candidate evaluation rank                                       37
residual-only candidates / rank                            22 / 22
selected independent cells                                      37

selected combination weights                                  2:37
selected boundary sizes                                  4:1, 6:36
selected branch depths                            (2,2):1, (5,1):36
selected peak kinds                          1-3/2-2:32, 2-2/2-2:5
```

Every accepted candidate is independent, so all 37 are retained.  There is
no redundancy hidden behind the candidate count.

The candidate stream digest is
`e67d36bc0fd999b2933b8760ba2ba51e2c104ccf0119b09b0379c7ddca7ae322`;
the selected stream digest is
`5d51d6628b2f083441014b30900c2df38eb8bceceb06e2f52ebdc129b15331bc`;
the complete low-weight audit digest is
`018b3e247a808f6b07799f5e4ac42ed881ff4560ae4ea3d292e4a829ac81259b`.

### 3.3 The accepted-pair graph

The 48 unresolved class indices are

```text
length two
  0,1,2,3,4,5,6,7,8,9,10,11

length six
  160,211,...,226,244,279,...,295,314.
```

All 37 accepted pairs form a star centered at class `0`:

```text
(0,j), where
j in {1,160,211,...,226,244,279,...,295,314}.
```

The star has 38 vertices and 37 independent edges.  Its partners are class
`1` and **every one of the 36 length-six classes**.  The other ten
length-two classes `2,...,11` are isolated.

Consequently the quotient has the exact representatives

```text
0,2,3,4,5,6,7,8,9,10,11.
```

Every length-six direction becomes homologous to class `0`, and class `1`
does too.  Hence every remaining direction can be represented by a rootless
length-two loop.  The post-240 residual has the same eleven-dimensional
remaining quotient: its 22 accepted star edges connect class `0`, class `1`
and all 21 residual length-six classes.

## 4. Cumulative finite chain calculation

All selected branches use literal existing oriented edges.  Therefore

```text
new vertices / new edges                                      0 / 0
graph-cycle increment                                             0
```

Starting after Work 2-41:

```text
graph-cycle rank                                             82,197
old / new boundary rank                          82,149 / 82,186
old / new H1 rank                                      48 / 11
strict Work-2-42 H1 gain                                         37

old / new C2 count                              199,680 / 199,717
old / new boundary kernel                       117,531 / 117,531
retained independent three-cells                         117,531
completed H2 / H3                                          0 / 0
```

The cell count and boundary-rank increment are both 37, so the boundary
kernel is unchanged.  The old three-cells still fill it and remain
independent.

Finite oriented `H1` is **not** killed: eleven rootless length-two
directions remain.

## 5. Findings toward a global theory

This work gives useful theoretical compression.

First, the 267 successful four-edge joins are not 267 unrelated phenomena.
They have only two move-kind words and seven support-incidence schemas.  A
small local presentation is plausible, although the sixty defect-refined
keys show that its algebraic parametrization must be proved rather than
ignored.

Second, the mixed pentagon is not the literal missing generator for the 256
mixed joins.  Any relationship must be a derived one modulo existing
two-boundaries.  This turns a vague compression goal into a concrete linear
and symbolic derivation problem.

Third, the length-six obstruction is eliminated completely by pairing every
length-six cycle with one rootless length-two cycle.  The remaining finite
abelianized obstruction is concentrated entirely in eleven rootless
two-step loops.  The next missing coherence is therefore likely an
**inverse/unit or loop-to-identity law**, not another large overlap polygon.

This is closer to a global theory in a meaningful sense: the finite `H1`
obstruction has fallen from 315 to 48 to 11, all higher finite homology still
vanishes, and the remainder has one sharply named topology.  It is still
not a global theorem because:

- the attached cells are selected from a deterministic basis;
- the seven incidence schemas are not a complete local-link quotient;
- the eleven loops have not been contracted;
- `H1` is only the abelianization of `pi_1`;
- arbitrary descendant schemas and nonabelian coherence are not exhausted;
- the reversible rewrite system has no termination or normal-form theorem.

## 6. Verification

### 6.1 Cold certificate

The fail-closed constructor rebuilt all semantic parents, the rooted
complex, 315 duals, oriented skeleton, Work-2-38/39 spans, Work-2-40
quotient and Work-2-41 inverse partition before running the new audits.

```text
certificate verifies                                             true
certificate digest
  20160de7b81606e9ccbec6dcb5c403f1c7c69b400e77f58cfa07e971519366b6
cold wall time                                              73m00.383s
```

### 6.2 Regression and independent review

```text
/home/ogi/miniforge3/envs/apoly/bin/python \
  experiments/exp241_graded_local_schema_completion.py
PASS: 61 graded local-schema-completion gates

/home/ogi/miniforge3/envs/apoly/bin/python experiments/review241_probe.py
PASS: 8 independent Work-2-42 findings
wall time: 0m00.020s
```

The review never imports the Work-2-42 module.  It independently reproduces
all schema multiplicity arithmetic; the exact 48-class inventory and
37-edge pair star; F2 ranks 37 and 22; the eleven quotient representatives;
all cumulative chain identities; and an independent compact inventory seal
`a699a1d69ed7b808ffd3441a4790ae76c84f9330310f5c81361fd6d4d66d977b`.

The Work-2-41 predecessor regression remains green.  Compilation, diff
checks, placeholder scans and theorem-ledger validation also pass.

## 7. Exact theorem boundary

Work 2-42 proves exactly:

- the stated two-word, seven-incidence, seven-provenance and sixty-defect
  deterministic compression profiles for all 267 Work-2-41 witnesses;
- zero literal identification between the 256 mixed four-edge joins and the
  five-edge symbolic mixed pentagon;
- absence of any two-nonempty-path directed split for each of the 48
  individual survivors;
- exhaustive pair and triple search over those 48 cycles;
- 37 explicit, independent, equal-defect existing-skeleton pair joins and no
  triple joins;
- strict finite `H1` reduction from 48 to 11, and post-240 residual reduction
  from 33 to 11, with no graph growth and `H2=H3=0`;
- elimination of every length-six direction and an eleven-class quotient
  represented entirely by rootless length-two loops.

It does **not** prove:

- that the schema abstraction is a complete local-link isomorphism quotient;
- generation of the four-edge joins by the mixed pentagon modulo old cells;
- absence of admissible combinations of weight four or higher;
- that the new completion cells were old relations;
- basis-independence of the attached cells or remaining representatives;
- zero finite `H1`, simple connectivity or trivial `pi_1`;
- a loop-to-identity or inverse/unit coherence law;
- finite descendant reduction or exhaustion of critical schemas;
- confluence, termination, normal forms, Church-Rosser or a global coherent
  completion;
- results beyond `F_2` and the named torus for finite homology;
- invariance or repair of `Phi_M`, merger with the integral lineage, or
  extension to other manifolds, covers, embeddings, dimension three,
  recovery or succinctness.

## 8. Recommended next scope

Execute a **rootless length-two inverse/unit completion and nonabelian
checkpoint**.

1. Reconstruct the twelve original rootless length-two cycles as oriented
   two-step loops.  Compute each loop's total defect and exact local
   move/inverse provenance.  Determine whether it can be compared with an
   empty identity path without changing `Phi_M`.
2. If the loop defect is zero, add guarded loop-to-identity two-cells.  The
   Work-2-42 pair relations already identify classes `0` and `1`, so at most
   eleven independent unit cells should be needed.  Require zero graph cost,
   rank 11 and unchanged higher kernel.
3. If a loop defect is nonzero, do not attach it.  Compute the obstruction
   subspace in `F_2^4` and decide whether it records genuine failure of a
   defect-respecting unit law or a missing gauge convention.
4. Canonicalize these loops under exact local link isomorphism and the 108
   torus automorphisms.  Attempt a symbolic inverse/`3-1` triangle or bigon
   lemma with constructor naturality and universal defect arithmetic.
5. If finite `H1` reaches zero, immediately compute a nonabelian presentation
   of the remaining fundamental group or explicit loop contractions.  Do
   not infer simple connectivity from abelianized vanishing.
6. Separately, test whether the seven four-edge incidence schemas are
   generated by the two symbolic link lemmas modulo the old polygon boundary
   span.  This is the missing bridge from basis attachments to a local
   presentation.

The global-theory target is now unusually focused: a defect-respecting
inverse/unit law for eleven rootless directed loops, followed by a genuine
nonabelian coherence test.
