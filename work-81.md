# Work 81 — Locally replayable carrier certificates

Status: complete and independently reviewed.

Work 81 separates three claims that the preceding carrier code deliberately
kept apart.  A `RecognizedBall` records the pinned Work-61 trusted backend
decision.  A `CertifiedBall` carries locally replayable finite evidence plus
the exact named topological implication that turns those checked premises
into a PL 3-ball.  A `RejectedCarrier` carries a replayable local or finite-
group obstruction.  These types are disjoint and there is no coercion from a
Boolean recognition result to a proof certificate.

The honest exit is a certificate-bearing subtype, not a total certified
recognizer.  Every Work-80 canonical cone has a direct construction
certificate.  Other carriers may enter through an exact construction history
or a checked simply-connected-boundary package.  The existing total trusted
adapter remains available under its own name, while extensional certificate
coverage and unbounded search termination remain open.

Artifacts:

- `apoly/proof_recognition.py` — immutable carrier snapshots, positive and
  negative certificate grammars, trusted-recognition wrapper, construction
  replay, and bounded search dispositions;
- `env-lean/EnvLean/CarrierProofCertificates.lean` — certificate types and
  adapter-relative soundness surface;
- `experiments/exp96_proof_recognition.py` — deterministic fail-closed gate
  with independent carrier, chain, group-word, and search replays; and
- this Work log.

Live outcomes appear only in Section 8.

## 1. Exact trust partition

All public certificate payloads snapshot primitive immutable tuples.  A
certificate is bound to the complete carrier serialization and digest, not
merely its number of tetrahedra, homology, or backend `isoSig`.  Rebuilding a
certificate recomputes its local links, boundary components, chain data, and
presentation data from that snapshot.

The three result wrappers are exact non-inheriting types:

```text
RecognizedBall   pinned total backend decision, no local proof transcript
CertifiedBall    replayed finite certificate + named implication adapter
RejectedCarrier  replayed local/boundary/fundamental-group obstruction
```

No wrapper accepts another wrapper as its carrier payload.  A raw Boolean,
an opaque Regina decision, a homology screen, or an old bounded Pachner result
cannot inhabit `CertifiedBall`.  Conversely, a false backend Boolean is not a
negative local certificate.

## 2. Canonical-cone and construction-history certificates

The canonical-cone route binds the Work-80 semantic sphere, tagged refinement
`tau(S)`, and exact cone carrier to one integer-coded abstract simplicial
complex.  The binding records the semantic, mesh-centre, and interior sorts,
the oriented tetrahedral boundary chain, the literal refined boundary, and
both semantic and carrier digests.  Verification rebuilds the Work-80 cone;
changing a tag, face centre, apex, tetrahedron orientation, or source object
invalidates the certificate.  The named implication is only the standard
construction fact that the cone on a combinatorial `S^2` is a PL `B^3`.

A construction history begins at the literal one-tetrahedron ball.  Its step
grammar consists of elementary shell additions/removals and guarded interior
`1<->4` and `2<->3` bistellar moves.  Each record stores a forward site, the
inverse site or retained deleted data, and the exact before/after snapshots.
The verifier checks the move locally, reconstructs the inverse, recomputes
all vertex and edge links, and requires exactly one connected combinatorial
`S^2` boundary after every step.  A terminal isomorphism is an explicit total
simplicial bijection; matching tetrahedron counts or relabelled hashes is not
an endpoint certificate.

For a shelling step, the changed tetrahedron meets the retained complex in a
nonempty proper pure union of one, two, or three of its triangular facets.
Stray lower-dimensional intersections, a whole-boundary attachment, and a
reversed move lacking the stored inverse data fail closed.  The imported
elementary-shelling/bistellar preservation implication stays named rather
than being inferred from endpoint homology.

## 3. Integral chains and deterministic fundamental groups

The algebraic route rebuilds every simplex basis and integral boundary
matrix.  Its homology certificate replays exact integer normal-form data and
checks the chain equations and the quotient of each kernel by the preceding
image.  For a ball it must obtain one free `H_0` generator and trivial reduced
homology.  Homology is a necessary premise, never a ball recognizer.

The fundamental-group presentation is deterministic.  It uses the
lexicographically minimal-frontier spanning-tree rule on the one-skeleton,
one generator for each oriented non-tree edge, and one fixed oriented boundary
word for every triangle.  It is recomputed from the carrier rather than
accepted as free metadata.  The certificate also carries the exact named
edge-tree/van Kampen
presentation implication; the finite word replay checks its data, while that
topological interpretation remains an explicit source seam.

A positive triviality certificate writes every presentation generator as a
finite product of conjugates of signed relators.  Expansion followed by free
reduction must equal that generator literally.  A negative certificate gives
exact generator permutations in one fixed composition convention, checks
every relator at the permutation identity, and requires a named generator to
have nonidentity image.  A finite group assignment that violates one relator,
or satisfies all relators but separates no generator, proves nothing.

The simply-connected-boundary route combines the exact local-manifold
certificate, one connected `S^2` boundary, ball homology, the deterministic
presentation, positive normal-closure witnesses, and an oriented cone-cap
chain check.  Its final PL-ball conclusion remains relative to the visibly
named van Kampen, Poincare/Moise, and PL Schoenflies adapter.  Work 81 does not
add that implication as an axiom or silently enlarge the Work-79 source
manifest.

## 4. Positive and negative witness panels

The positive panel includes the one-tetrahedron ball, canonical Work-80
cones, shelling and inverse-shelling histories, and all four guarded interior
bistellar directions.  The independent gate reconstructs each intermediate
local link and boundary, replays the inverse data, and checks the terminal
isomorphism without asking the trusted recognizer.

The punctured Poincare homology sphere is the principal negative control.  It
passes the old integral-homology and local-link screens and has one certified
`S^2` boundary, but a finite permutation representation of its deterministic
raw presentation satisfies every relator while separating a generator.  The
stored assignment is verified directly; a Sage simplification morphism may
help discover it but is not part of the final certificate or verifier.

Other negative records may cite only one of the implemented replayed failures:
an invalid local manifold, a boundary not equal to one connected `S^2`, or a
valid separating finite representation.  Integral homology is retained as a
necessary positive premise and adversarial screen, not as a standalone
`RejectedCarrier` reason.  A classifier label without its witness is rejected.

## 5. Bounded dovetail and exact totality boundary

`SearchBudget` bounds supplied-candidate counts, admitted construction-history
depth, permutation degree and assignment count, and whether to try the direct
one-relator simply-connected shortcut.  The implementation alternates over
supplied positive and negative transcripts, knows the frozen tetrahedron, and
performs a bounded finite-permutation enumeration.  It deliberately does not
enumerate histories or conjugate-factor words.

A call returns one immutable `UnknownCertificateSearch` transcript with a
three-valued decision and typed optional evidence:

```text
YES     + CertifiedBall
NO      + RejectedCarrier
UNKNOWN + no evidence
```

The effort transcript records the inspected bounds and candidates, so every
exact finite-budget call terminates and replays deterministically.  `unknown`
is not a negative result.
Work 81 does not prove that every ball has one of the implemented positive
certificates, that every non-ball has one of the implemented negative
certificates, or that an unbounded fair dovetail terminates.  In particular,
no residual-finiteness or global history-coverage theorem is smuggled into
the search API.

## 6. Lean boundary

The Lean file mirrors the result partition and finite certificate grammar.
Imported topological consequences are fields of named adapter structures;
they are not project axioms.  Central soundness statements therefore consume
the appropriate adapter explicitly.  The canonical-cone route is tied to
Work 80's exact `ConstructedMacroball.constructionContract`.

The formal coverage surface is deliberately proposition-valued:

```text
CertificateCoverage
DovetailTerminates
CertifiedRecognizerTotal := CertificateCoverage /\ DovetailTerminates.
```

Work 81 constructs no inhabitant of the global conjunction and proves no
theorem asserting its negation.  A named open branch is not a proof of either
outcome.

## 7. Adversarial and independent replay surface

The final gate must attack at least:

- a raw or monkeypatched Regina Boolean relabelled as local proof;
- cross-wrapper coercion and subclass/type confusion;
- mutation or same-size carrier substitution after certificate issuance;
- a forged stored surface-link result, disconnected carrier, non-`S^2`
  boundary, and orientation mismatch in the Work-80 cone or simply-connected
  cap;
- a shell step with an impure attachment, a reversed history without retained
  inverse data, and a stale endpoint isomorphism;
- altered boundary matrices or normal-form data;
- a malformed conjugate-of-relator derivation;
- a permutation assignment that violates one relator or separates no
  generator;
- the punctured-Poincare carrier against the old homology/local-link screen;
- a finite search advertised as complete, and `unknown` advertised as
  rejection; and
- any Lean coercion, unconditional topology theorem, coverage inhabitant,
  `sorry`, `admit`, custom axiom, or opaque proof constant.

Positive expectations are independently reconstructed from primitive
carrier data.  The independent review must replay positive and negative
certificates with the trusted recognizer disabled.

## 8. Reproduction and live review

The required final commands are:

```text
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-work81-exp96 \
  python experiments/exp96_proof_recognition.py
./lean-env.sh lake env lean EnvLean/CarrierProofCertificates.lean
./lean-env.sh lake build EnvLean
```

Live results:

```text
exp96:                              162 PASS, 0 FAIL
focused CarrierProofCertificates:  PASS
aggregate EnvLean build:            PASS, 8,732 jobs
independent adversarial review:     PASS; all 12 acceptance boundaries
post-integration replay:             162 PASS, 0 FAIL
```

The exact Poincare control has 16 vertices, 89 tetrahedra, 91 raw edge-tree
generators, and 180 raw triangle relators.  A discovery-only simplification
finds a two-generator group of order 120.  The frozen degree-120 action is
stored as two base permutations plus 91 short words; pure replay expands 53
nonidentity raw images, satisfies all 180 raw relators, and separates raw
generator 1 with Sage fundamental-group discovery disabled.  Replacing that
image by the identity violates exactly five relators.

The final implementation SHA-256 values are:

```text
apoly/proof_recognition.py
  ed2cea91978e187b258da242b67594e722b4f947d611eb92488b8a868b5c42d2
env-lean/EnvLean/CarrierProofCertificates.lean
  d41c36de4de416b9129f4768fb045fcd742cf3ead2d2564609167809e1eb59fc
experiments/exp96_proof_recognition.py
  1b31bc9ffde9d0b7667dc6cb5647aa39a26a9b30eb8a083093068982e05a8d6d
```

The focused Lean file reports only the inherited standard dependencies
`propext`, `Classical.choice`, and `Quot.sound`; it declares no `sorry`,
`admit`, custom axiom, opaque proof, coercion between wrappers, or inhabitant
of certificate coverage/totality.  Historical regression replays also pass:
`exp61` 62/62, `exp75` 57/57, `exp76` 71/71, `exp94` 97/97, and `exp95`
145/145.

The Work was marked complete only after enhanced independent review of the
exact carrier binding, all certificate grammars, trust partition, imported
implications, bounded-search totality statement, and cumulative ledger parity.

## 9. Exact nonclaims

Work 81 does not prove:

- a total locally certified recognizer on every Work-61 advertised input;
- extensional coverage of the positive or negative certificate languages;
- termination of an unbounded certificate dovetail;
- that homology, local links, or a connected `S^2` boundary recognize a ball;
- that a finite quotient is negative without satisfying every relator and
  separating a required generator;
- that the opaque Regina decision contains a replayable proof transcript;
- relative Pachner connectivity between arbitrary fixed-boundary carriers;
- a horizontal semantic move, a geometric-kernel generator, or kernel
  completeness; or
- path-length, intermediate-size, coherence, FDT, or UAPoly conclusions.

<!-- audit4-review-v1
{"accepted_disposition":"conditional","accepted_scope":"local certificates replay but no extensionally complete proof recognizer is established","accepted_statuses":[{"id":"carrier.local-proof-recognition","status":"conditional"}],"artifacts":[{"path":"apoly/proof_recognition.py","sha256":"ed2cea91978e187b258da242b67594e722b4f947d611eb92488b8a868b5c42d2"},{"path":"env-lean/EnvLean/CarrierProofCertificates.lean","sha256":"d41c36de4de416b9129f4768fb045fcd742cf3ead2d2564609167809e1eb59fc"},{"path":"experiments/exp96_proof_recognition.py","sha256":"1b31bc9ffde9d0b7667dc6cb5647aa39a26a9b30eb8a083093068982e05a8d6d"},{"path":"work-81.md","sha256":"9c8fec520435b2cd5f844351db1ccdc2b4a9521da0c22f67870859431561ccbb"}],"attacks":[{"control":"forge a local link","description":"Reconstructed replay positive and negative certificates without the recognizer; the registered mathematical control 'forge a local link' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true},{"control":"relabel an opaque Boolean","description":"Reconstructed replay positive and negative certificates without the recognizer; the registered implementation control 'relabel an opaque Boolean' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"d0b0f63fe87c12be8903337bbb2f01d98215747212a97ff65108812014a46a55","findings":["The exact conditional disposition, ordered stable-ID statuses, and Work-81 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"9c8fec520435b2cd5f844351db1ccdc2b4a9521da0c22f67870859431561ccbb","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":162,"gate":"audit4.exp96","passed":true,"stdout":"Experiment 96 complete: 162 PASS, 0 FAIL\n","stdout_sha256":"6244bce9336cde46f44e58216fab1dd93a0c0012671e8a9f8a0ac3dce40cf3bc"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:02Z","reviewer":"/root","schema":"audit4-review-v1","work":81}
-->
