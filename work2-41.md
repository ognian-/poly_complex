# Work 2-41 — Existing-skeleton inverse completion and the symbolic mixed pentagon

Status: complete.  Fortieth implementation chunk of the lineage-2 charter
(`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-40.md` §8).  A backward search through all 315
explicit rooted basis cycles found 267 literal directed joins already lying
in the oriented one-skeleton.  Attaching one completion two-cell to each
accepted join adds no vertices or edges and strictly lowers finite `H1` from
315 to 48.  In the post-240 quotient it resolves 42 of 75 coordinates and 25
of 44 root-signature orbits, leaving 33 coordinates.  Separately, the
incident-face `1-3/2-2` pentagon is now a symbolic arbitrary-generation
local lemma.  This is substantial progress toward a finite local theory,
but not a global theorem: the inverse cells remain deterministic and
basis-derived, 48 finite `H1` classes remain, and descendant critical
schemas are not exhausted.

Date: 2026-08-24

Artifacts:

- `apoly/graded_residual_orbit_completion.py` — inverse-join search,
  zero-cost chain calculation, symbolic mixed pentagon and complete audits;
- `experiments/exp240_graded_residual_orbit_completion.py` — 51 fail-fast
  regression gates;
- `experiments/review240_probe.py` — independent chain, polynomial,
  immediate-descendant and ancestor-replay audit;
- `work2-41.md` (this log);
- `theorem-ledger.json` — additive computed row
  `homology.graded-residual-orbit-completion` (146 records total).

The complete certificate digest is
`fcf260812231846f8db54fb402e2ea71e4492e2c2cf4ced33b65f792322b2003`.

---

## 0. Executed scope and verdict

Work 2-40 showed why forward generic-birth bundles did not lower total
`H1`: their boundary-rank gain exactly matched the new graph-cycle cost.
This work changes direction.  It starts with each literal old basis cycle
and asks whether that cycle already decomposes into two valid directed paths
in the existing oriented graph.

For every one of the 315 deterministic rooted basis cycles, the search:

1. enumerates nonempty directed simple paths using only the cycle's own
   structural edges;
2. retains pairs with common source and endpoint, disjoint branches whose
   union is the complete cycle, and distinct initial moves;
3. requires equal accumulated `Phi_M` defect along both branches;
4. verifies that the boundary is literally the selected basis cycle and
   evaluates to its unit coordinate under the 315 explicit dual cocycles;
5. attaches a completion two-cell only after all guards pass.

This accepts 267 cycles.  Every accepted row is a four-edge cycle with
branch depths `(3,1)`.  It rejects all twelve length-two and all 36
length-six basis cycles.  The acceptance is therefore structural and
profiled, not an unrestricted declaration that every homology class may be
filled.

In parallel, the next symbolic descendant schema was discharged.  On two
triangles sharing a flippable edge, the branches

```text
stellar on one incident face ; flip the old edge

flip the old edge ; stellar on the transported face ; flip the new edge
```

have literally identical labelled endpoints and equal universal defect.
This proves arbitrary-generation closure for this named incident-face
`1-3/2-2` mixed pentagon only.

The finite result is a strict success:

```text
old finite oriented H1                                      315
accepted existing-skeleton completion cells                 267
new finite oriented H1                                       48
strict H1 gain                                               267
new vertices / new edges                                    0 / 0
completed H2 / H3                                           0 / 0
```

It is not a full completion because the new finite `H1` is 48, not zero.

## 1. Inverse synthesis from the rooted basis

### 1.1 Admissibility is stronger than cycle membership

If a selected cycle has edge support `C`, an accepted witness consists of
paths `P` and `Q` satisfying

```text
P and Q are nonempty directed simple paths
source(P) = source(Q), target(P) = target(Q)
first_edge(P) != first_edge(Q)
edges(P) intersect edges(Q) = empty
edges(P) union edges(Q) = C
Phi(P) = Phi(Q)
```

Every edge is already a replayed member of the old oriented skeleton.  The
new object is a completion two-cell between the paths; no relation is
claimed to have existed in the old two-complex.  Thus this constructs an
admissible homological completion rather than discovering that the old
presentation was already complete.

The branch choice deterministically minimizes maximum depth, total depth,
the ordered depth pair, edge indices and structural endpoints.  Each witness
stores complete branch indices, endpoint seals, common defect, provenance,
sector, evaluation support and a digest.

### 1.2 Exact full-basis census

The 315 old basis cycles have inherited profiles

```text
cycle length                                      2:12, 4:267, 6:36
root sector                 rootless:12, stellar/flip:288, flip/flip:15
```

The directed-join search gives

```text
accepted / unresolved basis cycles                           267 / 48
accepted cycle length                                           4:267
accepted branch depths                                       (3,1):267
accepted peak kinds                         1-3/2-2:256, 2-2/2-2:11
accepted root sectors                  stellar/flip:256, flip/flip:11
witness evaluation rank                                      267
```

The unresolved full-basis complement is exactly

```text
cycle lengths                                      2:12, 6:36
root sectors                  rootless:12, stellar/flip:32, flip/flip:4
rank                                                          48
```

The perfect coincidence between acceptance and length four is a measured
fact of this deterministic fundamental-cycle basis.  It suggests a local
four-edge mechanism, but is not asserted to survive a different spanning
tree or homology basis.

Exact inverse seals are

```text
basis-boundary stream
  90fe9ff4eeb12978a2355b7fcce49cf15dcbb2d7f649ef92e5593dbd06fb8ebe
witness stream
  df6a72ab7ef881fd50506f70269a6b020ae68f1c03306149ba1991c293cc8991
complete inverse audit
  9411ef95b7e70ae5eb6c6a259a647051331e0c834f7acfa4d9afeefad111268e
```

### 1.3 Exact post-240 residual effect

Intersecting the 267 accepted classes with Work 2-40's 75 deterministic
nonpivot coordinates gives

```text
post-240 residual rank                                         75
accepted / unresolved residual coordinates                 42 / 33
accepted residual cycle length                                4:42
accepted residual branch depths                            (3,1):42
accepted residual peaks                    1-3/2-2:31, 2-2/2-2:11
accepted residual sectors               stellar/flip:31, flip/flip:11
residual evaluation rank                                      42
```

The unresolved residual is exactly

```text
cycle lengths                                      2:12, 6:21
root sectors                  rootless:12, stellar/flip:17, flip/flip:4
rank                                                          33
```

Under the Work-2-40 stratification, 25 of 44 residual root-signature orbits
contain accepted witnesses and nineteen remain uncovered.  These are search
strata, not a quotient complex or a canonical homology decomposition.

## 2. Zero-cost finite chain completion

### 2.1 Strict H1 reduction

Earlier forward families added paths, creating as many graph cycles as
independent two-boundaries.  Here both branches already exist, so there is no
one-skeleton cost:

```text
old oriented vertices / edges                       61,786 / 143,982
old graph-cycle rank                                      82,197
new vertices / edges                                         0 / 0
graph-cycle increment                                           0
old / new boundary rank                           81,882 / 82,149
completed H1 rank                                              48
strict H1 gain                                                267
```

Every boundary is the unit vector of a distinct basis class, so the 267 rows
are independent modulo the old boundary image.  This is the first strict
reduction of the assembled finite oriented `H1` in Works 2-37–41.

### 2.2 Higher-chain accounting

```text
old / completed C2 count                         199,413 / 199,680
old / completed boundary kernel                  117,531 / 117,531
retained independent old three-cells                      117,531
completed H2 / H3                                           0 / 0
```

Both `dim C2` and `rank(partial_2)` increase by 267, so the kernel is
unchanged and the old independent three-cells still fill it.  This says
nothing about homotopy `pi_1`: even a future `H1=0` would kill only the
abelianization unless nonabelian loop contraction were proved separately.

## 3. Symbolic incident-face 1-3/2-2 pentagon

### 3.1 Constructor and defect identities

Let the source contain `xyz` and `xyw` sharing flippable edge `xy`; let the
stellar move on `xyz` create `n` with label `A`.  The branches are

```text
branch A: stellar_A(xyz) ; flip(xy)
branch B: flip(xy) ; stellar_A(xzw) ; flip(zw)
```

Both yield literally identical final faces and labels.  No birth
transposition is needed: the endpoint map is the identity.  All 120
bijections of the five formal vertices preserve the identity.

Their defects are

```text
Theta(A,X,Y,Z) + Theta(X,Y,A,W)

Theta(X,Y,Z,W) + Theta(A,X,Z,W) + Theta(Z,W,A,Y)
```

and both reduce over every commutative `F_2` algebra to

```text
AWX + AWY + AXZ + AYZ + WXY + XYZ.
```

This formal polynomial identity and constructor locality prove the declared
mixed pentagon at arbitrary descendant generation whenever its local guards
hold.  The symbolic digest is
`575a2b8436e5fcc8b01f00e87ec91d73d6f6b931042b697c49272bb0b31ccc8a`.

### 3.2 Complete finite regressions

```text
source-label quadruples / fresh labels              65,536 / 16
complete torus Phi assignments                           1,048,576
failed equalities                                                0
assignment digest
  06a414d58d26bc566338b2e0695d76c69c765163a288666ab9b27ee35c502624

immediate descendants                              288 + 27 = 315
flippable-edge profile                             27:288, 21:27
flippable-edge occurrences                                    8,343
incident-face x label schemas                                266,976
two-orientation presentations                               533,952
inventory digest
  0dc00d828664cef12a77707a3140613e45c36abbbd5d9ef4ffb860e9e4c428b0

ancestor-label pairs / distinct sources                    256 / 256
materialized presentations / identity closures             512 / 512
failures                                                          0
occurrences of each label in each ancestor position              32
ancestor digest
  baf6551f062a96e894cdca2cf7f8d7bfee5457d0d9402232c84bd41da2ea2767
```

The 533,952 global products are factorized from the exact finite inventory
and symbolic local lemma; they were not individually materialized.

## 4. Findings toward a proper global theory

This work supplies three useful findings.

First, the earlier cycle-cost obstruction was not intrinsic to the old
homology.  It arose from adding new paths.  Searching backward exposes a
large zero-cost completion: 267 independent boundaries can be added without
changing the graph.

Second, the basis separates perfectly by cycle length under the current
admissibility rule.  Every length-four cycle is an equal-defect fork/join,
while no length-two or length-six cycle is.  The peak split—256 mixed
`1-3/2-2` and eleven `2-2/2-2`—suggests that the 267 basis rows should
compress to a small set of local schema generators.

Third, a second descendant critical kind now has an arbitrary-generation
proof.  Work 2-40's same-face `1-3/1-3` link and this mixed pentagon share a
reusable pattern:

```text
local constructor endpoint identity
        + universal formal Theta identity
        + guarded implementation regression.
```

This is a plausible architecture for a global local-coherence theorem.  The
missing pieces remain decisive:

- 48 finite `H1` classes remain, including all twelve rootless length-two
  and all 36 length-six cycles;
- the 267 cells come from a deterministic spanning-tree basis, not yet from
  a basis-independent finite local presentation;
- `H1` measures abelianized loops, not `pi_1` or full coherence;
- `2-2/2-2`, inverse/`3-1`, disjoint and other descendant overlaps remain;
- reversible primitives still supply no termination or normal-form theorem.

We are closer to a global theory because there is now both a strict finite
homological reduction and a reusable symbolic local-lemma method.  We do not
yet have a global theorem.

## 5. Verification

### 5.1 Cold certificate

The fail-closed constructor rebuilt all semantic parents, the rooted
complex, 315 duals, oriented skeleton, Work-2-38 evaluation audit,
Work-2-39 candidate span and Work-2-40 quotient before the new work.

```text
certificate verifies                                             true
certificate digest
  fcf260812231846f8db54fb402e2ea71e4492e2c2cf4ced33b65f792322b2003
cold wall time                                              84m55.806s
```

### 5.2 Regression and independent review

```text
/home/ogi/miniforge3/envs/apoly/bin/python \
  experiments/exp240_graded_residual_orbit_completion.py
PASS: 51 graded residual-orbit-completion gates

/home/ogi/miniforge3/envs/apoly/bin/python experiments/review240_probe.py
PASS: 10 independent Work-2-41 findings
wall time: 11m38.004s
```

The review never imports the Work-2-41 module.  It independently reproduces
the chain arithmetic, symbolic endpoints and defects, all 120 renamings, all
1,048,576 assignments and digest, all 315 descendant inventories and digest,
and all 512 ancestor replays and digest.  The Work-2-40 predecessor remains
green.  Compilation, diff checks, placeholder scans and ledger validation
also pass.

## 6. Exact theorem boundary

Work 2-41 proves exactly:

- 267 explicit equal-defect directed fork/join witnesses using only old
  oriented edges;
- exact cycle boundary and unit dual evaluation for every accepted row;
- finite oriented `H1` reduction from 315 to 48 with no new graph cells and
  `H2=H3=0` after retaining the old three-cells;
- resolution of 42 of 75 post-240 coordinates and coverage of 25 of 44
  residual root-signature orbits;
- the stated accepted and unresolved profiles;
- a symbolic arbitrary-generation local lemma for the incident-face
  `1-3/2-2` mixed pentagon;
- complete torus-label, immediate-descendant and ancestor-label regressions.

It does **not** prove:

- that the new cells were relations in the old complex;
- basis-independence of the cycles, sectors or orbit coverage;
- zero finite `H1`, simple connectivity or trivial `pi_1`;
- a finite local presentation generating all 267 basis cells;
- descendant closure beyond the two named symbolic link schemas;
- that all 533,952 factorized mixed presentations were replayed;
- finite descendant reduction, confluence, termination, normal forms,
  Church-Rosser or a global coherent completion;
- results beyond `F_2` and the named torus for finite homology;
- invariance or repair of `Phi_M`, merger with the integral lineage, or
  extension to other manifolds, covers, embeddings, dimension three,
  recovery or succinctness.

## 7. Recommended next scope

Execute a **local-schema compression of the 267 joins and targeted
length-two/length-six completion**.

1. Canonicalize all 267 witnesses under local link isomorphism, torus
   automorphisms and exterior context.  Determine whether the 256 mixed and
   eleven flip/flip rows collapse to a small basis-independent list of local
   four-edge generators.
2. Relate the 256 mixed rows to the symbolic pentagon proved here.  Attempt a
   derivation showing its transports, with existing square/diamond/long
   cells, generate their boundaries.  This would replace a basis-derived
   list with a local presentation.
3. Attack the unresolved residual by topology: twelve rootless length-two
   cycles likely need inverse/parallel-edge identifications; four flip/flip
   and seventeen stellar/flip length-six residual cycles suggest hexagons,
   paired pentagons or one-intermediate-vertex contractions.  Require zero
   new-edge cost and strict rank gain.
4. Symbolically discharge the next independent critical kind, prioritizing
   `2-2/2-2` and then inverse/`3-1`, with constructor naturality, universal
   defect equality and guarded replay.
5. If finite `H1` reaches zero, next test nonabelian loop contraction and
   prove that a finite local schema set—not the chosen basis—generates the
   completion across arbitrary descendants.

The most promising bridge to a global theory is now clear: compress the
large successful finite attachment into a small symbolic local schema set,
then show that set generates all descendant critical loops.
