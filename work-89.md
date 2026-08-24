# Work 89 — Proof-producing paths and obstruction certificates

Status: complete and independently reviewed.

Work 89 turns the selected Work-88 `negative_for_M_total` verdict into an
endpoint-level API.  Every admitted equal-`Phi` request is bound to replayable
Work-87 `CertifiedGBallObject` endpoints, the exact final Work-85
presentation, and the frozen Work-87/88 source bytes.  Its result belongs to
the exact disjoint union

```text
Path | Obstruction | ScopedUnknown.
```

For the decisive `K0, G(empty)` pair and every member of the cancellation
family, the result is an `Obstruction`: the complete Work-87 invariant
derivation and the endpoint discrepancy, with no search trace.  For endpoints
in a named Work-87 finite induced universe, an exhaustive BFS returns a typed
ground `Path` when one exists and certifies its shortest length inside that
exact universe.  Equal-detector requests without such a finite-universe
binding return `ScopedUnknown`, not false.  A literal identity request has the
exact empty `Path` globally.

Artifacts:

- `apoly/kernel_paths.py` — source and endpoint bindings, the three answer
  types, invariant obstructions, induced BFS transcripts, complete ground
  move payloads, proof DAGs, deterministic unrolling, literal-target matching,
  scoped unknowns, and the all-degree obstruction compiler;
- `experiments/exp104_kernel_paths.py` — independent arithmetic, detector,
  BFS, and move replay plus freshly resealed attacks; and
- this Work log.

No Lean file is added: Audit 4 did not prescribe one for Work 89, and the
formal all-path invariant used by the obstruction is already exposed at the
Work-88 boundary.  This Work adds executable endpoint certificates rather
than a second formalization of the same invariant.

## 1. Frozen dependency and request type

`Work89SourceBinding` reads and pins the final source bytes of
`apoly/kernel_falsifier.py` and
`apoly/geometric_kernel_classification.py`.  It also requires the exact public
exports consumed from each module, the final Work-85 `M_total` digest, the
Work-87 invariant digest, the complete Work-88 classification digest, and the
selected `negative_for_M_total` branch.  A stale source file or removed export
therefore invalidates every Work-89 request rather than leaving an old
certificate live.

Each endpoint is a `CertifiedEndpointBinding`.  It contains the actual
`CertifiedGBallObject`, semantic and carrier digests, the full canonical key,
and every occurrence digest in its replayable certification history.  The
admission predicate calls the local certificate verifier.  It records

```text
locally_replayable_certificate = true
trusted_recognition_used_as_certificate = false.
```

A backend `RecognizedBall` is consequently not an endpoint of this API.
`EqualPhiEvidence` reconstructs both semantic spheres and recomputes their
expanded integral polynomial `srepr`; equality is not represented by an
unchecked Boolean.  `KernelPathRequest` then binds those endpoints and that
evidence to the final presentation and source certificate.

An optional pair of `InducedEndpointBinding` records names one exact Work-87
finite universe and one state record on each side.  These bindings reconstruct
the canonical cone and, for a depth-one state, its unique retained `M_v`
construction occurrence.  The resulting endpoint is locally certified; the
trusted recognition record stored in the Work-87 census is not substituted
for that construction certificate.

## 2. Exact answer union

The public `AnswerKind` enumeration contains exactly

```text
Path, Obstruction, ScopedUnknown.
```

`KernelAnswer` is the corresponding Python union, and `validate_answer`
accepts exact instances of those three frozen dataclasses only.  It rejects a
wrapper, subclass, relabelled branch, or payload whose kind disagrees with its
type.  Each branch has a separate verifier and a domain-specific payload.

The answer compiler follows this order.

1. If the conserved detector pair differs, return an `Obstruction` without
   invoking BFS.
2. If literal endpoint keys agree, return the zero-step `Path`; its global
   shortest length is exactly zero.
3. If a named induced universe is supplied, exhaust its complete graph.  A
   reachable target yields `Path`; an unreachable target would yield
   `ScopedUnknown` with an exact induced no-path fact and no global no-path
   claim.
4. Otherwise return `ScopedUnknown` and serialize the two missing global
   obligations.

This is a total answer discipline for admitted requests, not a claim that the
selected negative branch contains a universal nontrivial path compiler.

## 3. Search-free obstruction certificates

`InvariantDerivation` restates the actual Work-87 proof boundary at the point
where it is used:

- all four frozen `M_v` schema identifiers and the digest of each schema
  proof;
- the literally empty `M_h` family;
- both whole-sphere `E_geom` directions and the digest of each structural
  proof;
- identity whiskering and no context generators;
- the total step-coverage digest; and
- the arbitrary-finite-path induction, with arbitrary intermediate size.

The derivation has `search_invoked = false`.  An `Obstruction` independently
reconstructs the source and target values of

```text
(raw signed occurrence bag U, full label/face-incidence profile).
```

Exact `Phi` equality is part of the request; detector inequality plus the
all-path derivation gives `no_frozen_mtotal_path = true`.  There is no failed
search transcript and no finite radius.  Its conclusion string is restricted
to the exact frozen Work-85 `M_total` on the Work-79 certified macroball
class.  The fields

```text
negative_for_all_finite_locality = false
inherited_connectivity_settled = false
```

are mandatory.

The decisive `K0/G(empty)` obstruction carries no family dependency.  A
separate `ParametricObstructionCompiler` consumes the Work-87 affine
constructor theorem and accepts every exact nonnegative integer `n`.  It
returns an obstruction for

```text
G([+x0^n, -x0^n])  and  G(empty).
```

The member digest and degree are retained.  The compiler rejects Booleans and
negative integers.  This all-degree family supports infinitely many
components for this one presentation; it is not promoted to a theorem about
all finite local presentations.

## 4. Complete ground paths in named universes

The finite path lane consumes a complete immutable Work-87 universe rather
than calling a radius-limited search.  Work 89 replays each named universe
once per process and shares that verified object among nested validators.  In
the `ONE_FOUR` universe used by Experiment 104 there are exactly 468 states
and 432 undirected retained edges.  Each of the 36 semantic seeds is the
centre of a 13-state star.

Every undirected edge is expanded into two `GroundMoveOccurrence` values.  A
ground value retains all of the following:

- source and target `StateKey` values;
- forward or reverse direction;
- schema and inverse-schema identifiers;
- site and inverse site;
- guard and inverse-guard digests;
- occurrence and inverse-occurrence payload digests;
- the empty substitution;
- the identity whole-carrier context and identity whisker;
- the empty context-generator tuple; and
- universe, source certificate, target certificate, edge, and invariant
  dependency digests.

The verifier finds the exact originating `UniverseEdge` and checks the full
direction-dependent tuple.  Reverse paths therefore retain the real inverse
payload rather than inferring invertibility from endpoint adjacency.

`InducedBFSReplay` derives a deterministic full adjacency, visits the entire
source component, and stores its visit order, complete distance rows,
predecessor rows, selected occurrence digests, and adjacency digest.  Both
`all_universe_states_loaded` and `all_universe_edges_loaded` are true and
`pruning_reasons` is empty.  Its shortest-distance claim is only for that
named induced graph.  It says nothing about a shorter route whose
intermediates leave the universe.

## 5. Proof DAG and deterministic unrolling

`GroundProofDAG` has three node sorts: identity, one ground step, and typed
concatenation.  The verifier resolves every dependency by identifier, checks
source/target composability, uses a grey/black traversal to reject cycles,
and deterministically unrolls the root to an ordinary ground occurrence
list.  Missing nodes, cyclic references, and endpoint-incompatible
concatenations fail closed.

Repeated dependency references express sharing.  The checked fixture stores
two unique step leaves but unrolls the composite

```text
forward ; reverse ; forward
```

to three ordinary steps by referencing the forward leaf twice.  Direct replay
ends at the requested child.  This establishes the syntax and semantics of
proof sharing; the fixture explicitly makes no shortest-path,
arithmetic-circuit, or extension-complexity claim.

Every finite `Path` unrolls its DAG, locates each live
`VerticalMoveOccurrence`, dispatches it through the Work-87 total-step
coverage theorem, and constructs a `FrozenTotalPath`.  The response stores
all intermediate canonical keys and the resulting frozen step/path digests.
Experiment 104 also replays the move through `boundary_fibration` directly,
without calling the Work-89 path compiler.

## 6. Literal requested endpoints

A reverse edge illustrates why equality of Python certificate histories is
too strict.  Starting from a depth-one construction and applying its inverse
reaches the literal canonical carrier state, but its replay history contains
the forward construction followed by the inverse.  The originally requested
root has an empty history.

`LiteralEndpointMatch` accepts exactly the Work-79 proof-irrelevance seam:

```text
literal semantic snapshot and literal oriented carrier state;
only the replayable certification history may differ.
```

It compares the full semantic snapshot and full current fibre state, not only
their hashes, while retaining the requested endpoint binding.  A path ending
at a preferred normal form, a different current state, or a substituted
target therefore fails.  For the forward edge the histories agree; for the
reverse edge only their proof histories differ.

## 7. Scoped unknowns

The selected negative branch separates many pairs but does not decide pairs
whose detector values agree.  Without a named induced-universe binding,
Work 89 records exactly these missing obligations:

1. a universal path compiler for equal detector values; and
2. effective termination and carrier-size bounds outside named induced
   universes.

Such a result has `global_no_path_claim = false`,
`serialized_as_false = false`, and `all_finite_locality_claim = false`.
Likewise, exact disconnection inside a finite induced universe would record
only that finite no-path fact and the missing coverage of paths that leave
the universe.  `unknown` is never treated as a negative theorem.

## 8. Adversarial gate

Experiment 104 independently rebuilds endpoint `Phi`, the occurrence bag,
label counts, incidence counts, and boundary shape for the decisive
obstruction.  It independently builds the full directed adjacency of the
`ONE_FOUR` universe, proves both directions of a selected edge have distance
one, and replays each live move directly through Work 82.

Freshly resealed attacks must still fail when they:

- change either frozen source hash or delete a required dependency export;
- splice a stale carrier certificate or forge exact `Phi` equality;
- delete an inverse payload, add a target-oracle substitution, change the
  context, or drop a certificate dependency;
- introduce a proof-DAG cycle, hide a cycle or unused leaf outside the root
  subgraph, or remove a referenced leaf;
- end at a preferred representative rather than the requested endpoint;
- retain a shortest-path claim after pruning exits;
- serialize `ScopedUnknown` as false, global no-path, or `Obstruction`;
- attach a valid but foreign BFS transcript, use the global-unknown branch on
  an induced request, or overlap `ScopedUnknown` with a detector obstruction;
- attach a failed BFS trace to an invariant obstruction;
- promote the conclusion to all finite locality; or
- delete one vertical schema case or mark the derivation as search-based.

All records are frozen and the experiment is deterministic, no-argument,
exact, and fail-fast.

## 9. Reproduction and live status

The final command is

```text
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-work89-exp104 \
  python experiments/exp104_kernel_paths.py
```

Final implementation checkpoint:

```text
Python compile:                         PASS
focused K0/G(empty) obstruction:       PASS
focused ONE_FOUR forward/reverse path: PASS, exact induced distance 1 each
focused proof-DAG sharing fixture:     PASS, 2 stored leaves / 3 unrolled steps
full exp104 before final hardening:     68 PASS, 0 FAIL
final exp104 after DAG/domain attacks:  72 PASS, 0 FAIL
independent review:                    PASS (hash-bound; no blocker)
```

The independently reviewed pre-status run, whose Work-log SHA-256 was
`36fdff49855e6a609998879e5b3aa0fa9611e5a1ca587d9cbbefd5728a7e7511`,
completed **72 PASS, 0 FAIL** with manifest SHA-256
`d71506b785564654f8f0a670cee67b9ab86b2baf9dff90d76ec8988a1c328f33`.
The independent audit reconstructed all 468 vertices and 432 undirected
edges, replayed all 864 directed occurrences, ran BFS from every vertex, and
attacked the source, request, branch-union, occurrence, DAG, endpoint, and
scope bindings with freshly resealed mutations.  It also confirmed the exact
domain nuance: every one of the 59 equal-`Phi` cross-seed pairs in the frozen
named universes is detector-separated, so those requests return a search-free
`Obstruction`; the inhabited nonidentity `ScopedUnknown` branch is the global
equal-detector domain.  The hypothetical finite-unreachable validator remains
scope-safe without asserting that such an admitted fixture exists.

The gate emits the current manifest and three artifact hashes for the
independent reviewer.  Final artifact hashes are kept external to avoid
self-reference; the post-review coverage row is the single promotion record.

## 10. Exact conclusion and nonclaims

Work 89 supplies human- and machine-replayable endpoint answers for the
selected Work-88 branch.  It turns every detector discrepancy into a
search-free obstruction for the exact frozen `M_total`, supplies exact
shortest paths in named finite induced universes, retains literal endpoints
and inverse data, and preserves genuinely unresolved cases as typed unknowns.

It does not prove a universal nontrivial path compiler, a global shortest or
finite path bound, failure of all finite local presentations, or closure of
the inherited unrestricted-connectivity record.  Proof-DAG compression is
not an arithmetic-circuit or extension-complexity theorem, and endpoint paths
alone contain no coherence or finite-derivation-type conclusion.  These
boundaries are machine fields, not prose qualifications added after the fact.

<!-- audit4-review-v1
{"accepted_disposition":"computed-scoped-answers","accepted_scope":"obstructions replay for detector-separated pairs while other requests return ScopedUnknown","accepted_statuses":[{"id":"geometry.kernel-paths","status":"computed"}],"artifacts":[{"path":"apoly/kernel_paths.py","sha256":"e9c02e4b8656f9c902b47be40a1b8771b8a5f82006cadba4124a0e07c0e5951b"},{"path":"experiments/exp104_kernel_paths.py","sha256":"53cd57e9b34d2f961409e5b047f8d1d26c88c9d191978995cccd208b9bb70ee6"},{"path":"work-89.md","sha256":"5cddc15b654f9320e067a68bb43ad10ccaeca2ba49838002cff7d42495a1caba"}],"attacks":[{"control":"mutate one occurrence","description":"Reconstructed replay a proof DAG after topological reordering; the registered implementation control 'mutate one occurrence' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"b8667d6193a71860c06f282a6fb856ab7393f0f35e201d97e9f0e60fe79d0e66","findings":["The exact computed-scoped-answers disposition, ordered stable-ID statuses, and Work-89 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"5cddc15b654f9320e067a68bb43ad10ccaeca2ba49838002cff7d42495a1caba","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":72,"gate":"audit4.exp104","passed":true,"stdout":"Experiment 104 complete: 72 PASS, 0 FAIL\n","stdout_sha256":"a22a924d856d61a21fcdedc34d495a538ea516b0cd179684d31e0a6a12d52465"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:10Z","reviewer":"/root","schema":"audit4-review-v1","work":89}
-->
