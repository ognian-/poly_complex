# Work 82 — Boundary fibration and relative Pachner reduction

Status: complete and independently reviewed.

Work 82 isolates the vertical carrier problem over one fixed Work-80 semantic
sphere.  Its target is a conditional but exact reduction: every admitted
carrier has literal oriented boundary `tau(S)`, every displayed vertical move
is an interior dimension-three bistellar occurrence, and the Casali conclusion
is used only after its PL-manifold, equal-boundary, move-translation, and
decoration obligations have been checked.  A theorem asserting existence of a
finite path remains distinct from a path transcript returned by search.

Artifacts:

- `apoly/boundary_fibration.py` — immutable fibre, move, path, source-adapter,
  automorphism, terminal-isomorphism, and bounded-search records;
- `env-lean/EnvLean/BoundaryFibration.lean` — adapter-relative vertical
  connectivity and path-preservation surface;
- `experiments/exp97_boundary_fibration.py` — independent exact and
  adversarial replay gate; and
- this Work log.

## 1. Literal oriented carrier fibre

For an exact Work-80 semantic sphere `S`, the base record rebuilds `tau(S)`,
its semantic/mesh vertex sorts, original semantic labels, oriented triangular
chain, and canonical integer coding.  The fibre `Carrier(S)` contains only
finite Work-81 locally certified ball carriers whose boundary is literally
that coded chain.  Equality of triangle counts, abstract surface isomorphism,
an unoriented support match, or a trusted `RecognizedBall` is insufficient.

Semantic boundary vertices retain their frozen Work-80 labels.  Face-centre
mesh vertices and every interior vertex have only the declared inert policy;
they are never additional factors of semantic `Phi`.  The canonical element

```text
C(S) = cone(tau(S))
```

is built by the generic Work-81 canonical-cone certificate.

## 2. Frozen vertical move family

`M_v` has exactly the four oriented dimension-three bistellar schemata
`1->4`, `4->1`, `2->3`, and `3->2`.  Each ground occurrence stores the source
and target snapshots, changed star, inverse occurrence, exact effective link
guard, oriented boundary before and after, inert-decoration transport, and
the frozen schema digest.  A `1->4` occurrence uses one deterministic fresh
interior name.  All four guards require the named simplex to be interior and
reject boundary Pachner moves.

Because `S` and its semantic labels do not change, semantic `Phi` preservation
is literal.  This is not the old fine-triangle diagnostic and does not create
a horizontal generator.

## 3. Certified paths and terminal isomorphism

A vertical path begins at a Work-81 `CertifiedBall` fibre element.  Every step
is locally replayed, has a literal inverse, preserves the oriented boundary,
and invokes only the named bistellar PL-preservation implication.  The Work-82
path wrapper retains the original local certificate and the complete move
transcript, so intermediate ball certification is not synthesized from
homology or from the Casali existence theorem.

The terminal may differ by interior vertex names.  Acceptance therefore uses
an explicit total simplicial bijection that fixes every literal boundary
vertex, preserves tetrahedra and orientation, and maps the final carrier to
the declared target.  Tetrahedron counts, canonical hashes, or an unrecorded
graph-isomorphism Boolean are not terminal evidence.

## 4. Exact Casali/Pachner adapter

The source-local statement retained from Work 79 is the 1995 Casali main
theorem: simplicial triangulations of PL-homeomorphic PL manifolds that
coincide on their boundary are related by finitely many interior bistellar
operations.  The Work-82 adapter records separately:

1. both inputs are finite locally certified PL `B^3` carriers;
2. PL balls are PL-homeomorphic, through an explicitly named ball-uniqueness
   implication rather than a computed classifier;
3. their complete oriented boundaries literally equal the same `tau(S)`;
4. Casali's dimension-three bistellar operations translate exactly to the
   four guarded `M_v` schemata;
5. all nonsemantic vertices and newly created vertices remain inert; and
6. the external Casali/Pachner theorem pins are the exact Work-79 pins.

Failure to construct any local bridge returns a typed adapter-debt record.
Even when all local obligations pass, the connectivity result remains
relative to the named imported theorem.  It supplies existence of some finite
path, not the path itself and not a numerical bound.

## 5. Boundary automorphisms and explicit reindexing

Literal fibre membership is never weakened to boundary isomorphism.  An
oriented semantic automorphism or sparse reindexing is a separate certificate
with a total sort-preserving vertex map, transported face-centre ownership,
label preservation, and equality of signed boundary chains.  Only after that
certificate replays may an isomorphic presentation be transported to a new
literal fibre base.  Orientation reversal is not an automorphism of the
oriented fibre.

## 6. Bounded breadth-first enumeration

The executable search uses deterministic neighbour order, canonical fresh
interior names, and exact boundary-fixed canonicalization of interior vertex
names.  Every finite call records depth, state, and queue limits and returns
either a replayable path plus terminal isomorphism or `UNKNOWN`.  Queue or
depth exhaustion is never `DISCONNECTED`.

Local finite branching is replayed directly, but universal path-enumeration
and interior-reindexing equivariance remain a separate explicit completeness
premise.  Combining that premise with the imported Casali existence conclusion
yields a conditional eventual-discovery implication.  Neither Python nor Lean
manufactures the completeness premise from the four-row schema manifest, and
Work 82 does not turn it into a practical runtime or path-length bound.

## 7. Lean and adversarial boundary

The Lean file mirrors literal fibres, finite move kinds, path replay,
boundary-fixed isomorphisms, source obligations, and bounded-search outcomes.
Its Work-82 snapshot uses genuine four-vertex oriented tetrahedra, so
`1<->4` and `2<->3` intermediates with several interior vertices are not
collapsed into Work 81's canonical-cone record.  The Work-81 cone lift is
explicit and one-way.  Literal inverse naming and canonical enumerator naming
are distinct, and fresh-name data are tied to the actual move replay.  PL
conclusions consume explicit preservation and Casali adapters.  No coverage,
eventual-discovery, or bound proposition receives an unconditional inhabitant
merely from a finite schema list.

The independent gate must attack at least:

- an abstractly isomorphic but literally different boundary;
- reversed boundary orientation or a forged automorphism;
- a boundary stellar/Pachner occurrence passed as interior;
- an active decoration assigned to a fresh or mesh-only vertex;
- a raw non-PL carrier or opaque `RecognizedBall` used as local certification;
- a stale inverse site, changed-star splice, or non-boundary-fixed terminal
  map;
- a removed Casali PL, literal-boundary, or move-translation hypothesis; and
- a truncated breadth-first queue advertised as disconnection.

## 8. Reproduction and live review

Required final commands:

```text
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-work82-exp97 \
  python experiments/exp97_boundary_fibration.py
./lean-env.sh lake env lean EnvLean/BoundaryFibration.lean
./lean-env.sh lake build EnvLean
```

Live results:

```text
exp97:                      146 PASS, 0 FAIL
focused BoundaryFibration: clean; standard axioms only
aggregate EnvLean build:    clean; 8,733 jobs
independent review:         APPROVED; no blockers
post-review replay:         146 PASS, 0 FAIL
```

The implementation freezes `M_v` at four schemata and independently finds 22
ground neighbours of the asymmetric tetrahedral cone: twelve `1->4`, six
`2->3`, and four `3->2`; the fourth direction appears as the exact inverse of
`2->3`.  The gate checks all four directions and literal inverses, an actual
fresh-name hole, nonidentity terminal reindexing backed by an independently
shell-certified Work-81 ball, all nine Work-79 adapter predicates, typed debts
for every removed hypothesis, and depth/state/queue truncation as `UNKNOWN`.
It also forces every canonical-state metadata digest to collide while two
distinct full signed keys remain separate, and rejects forged reindex targets,
Boolean vertex aliases, and malformed map pairs.

Final implementation artifact SHA-256 values are:

```text
apoly/boundary_fibration.py:                 d87399f546b97ddcbf5763616ad3fadb23104e9cea67fb8298f44a3449451942
env-lean/EnvLean/BoundaryFibration.lean:     acd718a965a012bf83071750489b51644eb768f1432d80412a0b0640da7e8dd4
experiments/exp97_boundary_fibration.py:     540673111e84539107c18f17de1d0ec9f7a44f9502bca87e89cf76fa008e9846
```

The final predecessor replay is also clean: `exp94`, `exp95`, and
`exp96` completed **97/97**, **145/145**, and **162/162** respectively.

The independent reviewer audited all twelve acceptance boundaries, forced all
canonical-state metadata digests to collide while retaining two distinct full
signed keys, and attacked reindex targets with stale digests, active
decorations, Boolean aliases, and malformed map pairs.  The reviewer reran
`exp97`, `exp94`, `exp95`, `exp96`, focused Lean, and the 8,733-job aggregate;
checked exact 103-record ledger/artifact order, predicate identifiers, JSON,
imports, forbidden proof declarations, and diff hygiene; and issued hash-bound
approval with no remaining blocker.  Connectivity remains conditional on the
named Work-79 PL/Casali/Pachner imports, and eventual discovery remains
conditional on universal enumeration/reindexing completeness.

## 9. Exact nonclaims

Work 82 does not prove horizontal connectivity between distinct semantic
macroface complexes, equality-`Phi` geometric-kernel generation, a finite
path-length or intermediate-size bound, or an efficient path algorithm.  It
does not replace locally replayable ball certification by the pinned Regina
Boolean, infer a ball from homology/local links, weaken literal oriented
boundary equality to an unrecorded isomorphism, treat search exhaustion as a
counterexample, infer universal enumeration completeness from finite
branching, or prove coherence/FDT from endpoint connectivity.

<!-- audit4-review-v1
{"accepted_disposition":"conditional","accepted_scope":"vertical fixed-boundary connectivity retains named PL imports and enumeration debt","accepted_statuses":[{"id":"geometry.boundary-fibration","status":"conditional"}],"artifacts":[{"path":"apoly/boundary_fibration.py","sha256":"d87399f546b97ddcbf5763616ad3fadb23104e9cea67fb8298f44a3449451942"},{"path":"env-lean/EnvLean/BoundaryFibration.lean","sha256":"acd718a965a012bf83071750489b51644eb768f1432d80412a0b0640da7e8dd4"},{"path":"experiments/exp97_boundary_fibration.py","sha256":"540673111e84539107c18f17de1d0ec9f7a44f9502bca87e89cf76fa008e9846"},{"path":"work-82.md","sha256":"b922023585d2d3715ebbaa91e1cc442f1c8af0aa0495ebf651ac21c7d62b5bc6"}],"attacks":[{"control":"change literal boundary","description":"Reconstructed audit every fixed-boundary theorem hypothesis; the registered mathematical control 'change literal boundary' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true},{"control":"report truncated BFS as disconnected","description":"Reconstructed audit every fixed-boundary theorem hypothesis; the registered implementation control 'report truncated BFS as disconnected' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"a4770a3c5e5275cd1b31556c84a96360d13deaef1e43b4e6314d3f8976c57aad","findings":["The exact conditional disposition, ordered stable-ID statuses, and Work-82 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"b922023585d2d3715ebbaa91e1cc442f1c8af0aa0495ebf651ac21c7d62b5bc6","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":146,"gate":"audit4.exp97","passed":true,"stdout":"Experiment 97 complete: 146 PASS, 0 FAIL\n","stdout_sha256":"dd0d9da2a47f4397c239deff6aea745f3108ecc91ecdd3a290223bafc67237bf"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:03Z","reviewer":"/root","schema":"audit4-review-v1","work":82}
-->
