# Work 60 — pinned recognition backend and explicit trust/certificate gate

Status: implementation and independent adversarial review complete.

This stage installs and pins a complete external 3-sphere/3-ball recognizer,
defines a stable project serialization, replays every project-to-backend face
gluing and backend reconstruction, and labels the final recognition answers
honestly as opaque trusted computations.  It does **not** close
`carrier.global-recognition`; that disposition is reserved for Work 61 after
the total project-facing API, boundary capping reduction, and independent
fixture review exist.

Artifacts:

- `environment-apoly.yml` and `SETUP.md` — exact backend pin and setup record;
- `apoly/recognition.py` — stable serialization, bridge certificates, trust
  inventory, backend fixtures, and opaque probe;
- `experiments/exp75_recognition_backend.py` — 57 deterministic fail-fast
  checks;
- this work record.

## 1. Reproducible backend identity

The selected backend is the self-contained CPython Regina wheel, pinned as

```text
regina==7.4.1
```

inside `environment-apoly.yml`.  Work 60 installed that exact wheel into the
`apoly` Conda environment and captures both levels of version information at
runtime:

```text
Python distribution metadata: regina 7.4.1
Regina versionString():        7.4
Regina buildInfo():            Self-contained Python wheel
```

The distribution version is the authoritative patch-level identity.  The
installed Regina 7.4.1 wheel reports the shorter engine string `7.4`; Work 60
records and checks both values.  A distribution/engine pair other than
`7.4.1`/`7.4` raises `RecognitionBackendVersionMismatch` before the project
accepts a backend bridge or topology decision.  `require_pin=False` exists
only to report a mismatched installation diagnostically.

The upstream project identifies 7.4.1 as the November 2025 release and notes
that it fixes inconsistent lower-face labellings when triangulating real
boundary components:

- <https://regina-normal.github.io/>
- <https://regina-normal.github.io/bugs.html>
- <https://regina-normal.github.io/engine-docs/pythonapi.html>

The complete bundled Python test driver was run in the pinned environment:

```text
python -m regina.test
...
All tests passed for Regina 7.4.1
```

All 68 named upstream binding suites printed `ok`, including construction,
faces, skeleton, surfaces, enumeration, census, and tight encoding.  This is
an installation validation, not a proof of the topology algorithms.

## 2. Trusted external correctness theorem

Regina's 7.4.1 API contract states:

```text
Triangulation3.isSphere() returns true iff the triangulation is S3.
Triangulation3.isBall()   returns true iff the triangulation is B3.
```

The upstream documentation says that `isSphere()` combines Rubinstein
3-sphere recognition with Jaco--Rubinstein 0-efficiency/prime-decomposition
machinery, and that `isBall()` is based on `isSphere()`:

- <https://regina-normal.github.io/engine-docs/classregina_1_1Triangulation_3_013_01_4.html>

Work 60 imports this documented correctness theorem as an **external trusted
input**.  It neither re-proves the normal-surface algorithms nor interprets a
finite fixture panel as evidence of completeness.

The Python calls return Booleans and cache them internally.  They do not return
a normal/almost-normal surface list, crushing sequence, prime-decomposition
trace, or another proof object that this repository can replay.  Regina's
`recogniser()` export is a textual triangulation gluing description, not the
proof trace for `isSphere()`.  Therefore every result is stored as

```text
trust_kind = trusted_external_boolean
locally_replayable_trace = false
trace = None
```

and `OpaqueBackendDecision` deliberately has no `verifies()` method.  Its trust
label, replayability flag, and absent trace are constructor-fixed metadata, so
callers cannot initialize the record with certificate-like claims.

## 3. Advertised project input class

Work 61's project-facing class is frozen exactly as follows:

> Nonempty finite connected abstract simplicial tetrahedral complexes whose
> triangle incidences and every vertex/edge link pass the Work-46
> combinatorial 3-manifold gate.  Integer vertex names are presentation data;
> ideal or self-identified generalized triangulations lie outside this
> advertised project class.

This class includes arbitrary finite closed abstract simplicial 3-manifolds
and arbitrary finite abstract simplicial 3-manifolds with real boundary that
pass the gate.  It has no tetrahedron-count, vertex-count, coefficient,
runtime, or Pachner-distance bound.

Regina's generalized triangulations, including self-identifications, remain
useful backend-native fixtures.  Work 60 does not silently expand the
project-facing quantifier to them, because Work 46's local-link certificates
are formulated for abstract simplicial facets.  Work 61 must state this same
scope in the theorem ledger.

## 4. Stable simplicial serialization

`AbstractSimplicial3` canonicalizes an input by sorting the four exact integer
vertices in each tetrahedron and sorting the tetrahedron list.  It rejects:

- nonintegral vertices and booleans;
- wrong facet arity or a repeated vertex;
- duplicate tetrahedral facets;
- nonfinite/malformed input containers.

Its versioned canonical JSON is

```json
{"format":"apoly.abstract-simplicial-3","tetrahedra":[[0,1,2,3]],"version":1}
```

The decoder rejects duplicate object keys, extra or missing keys, unknown
formats/versions, `NaN`/infinite constants, floats, and malformed JSON.  Valid
whitespace and presentation reorderings decode to the same byte-for-byte
canonical re-encoding.  Vertex relabeling intentionally changes the project
serialization because vertex names are honest presentation data.

## 5. Locally replayed abstract-face bridge

For a canonical tetrahedron `T_i=(v_0,v_1,v_2,v_3)`, facet `j` is the triangle
opposite `v_j`.  Every triangle incidence is enumerated independently.  A
triangle with two incident tetrahedra creates exactly one stored `FaceGluing`
record:

```text
(global triangle,
 source tetrahedron and opposite facet,
 target tetrahedron and opposite facet,
 source-local -> target-local Perm4)
```

The permutation fixes each shared global vertex by name and maps the source
opposite vertex position to the target opposite position.  The code checks
that this is a permutation of `(0,1,2,3)` before asking Regina to join the
facets.  Incidence greater than two fails before backend recognition.

`SimplicialBridgeCertificate.verifies()` then replays and cross-checks:

1. strict JSON decoding and canonical re-encoding;
2. the Work-46 local combinatorial-manifold certificate;
3. every stored global triangle, facet pair, and reciprocal `Perm4`;
4. tetrahedron, vertex, boundary-triangle, and paired-face counts;
5. a freshly rebuilt Regina triangulation and its exact canonical isoSig;
6. Regina validity and the canonical isomorphism-signature reconstruction below.

The verifier does not accept the abstract and backend halves independently:
it rebuilds the backend from the stored project JSON and requires the complete
round-trip record to equal a fresh one.  In particular, a same-size closed
foreign isoSig cannot be spliced onto a valid abstract certificate.

Experiment 75 contains a second literal gluing implementation that does not
call `face_gluings()` or `simplicial_to_regina()`.  It independently reproduces
the isoSigs of a tetrahedral ball, boundary `Delta^4`, a stellar subdivision,
and an arbitrary integer relabeling.

## 6. Backend serialization and round trip

The backend-native stable code is Regina's default canonical `isoSig`.
`regina_from_canonical_isosig()` accepts only nonempty, unpadded canonical
default encodings whose reconstruction is nonempty, valid, connected, and
compact/nonideal.  It rejects a code if reconstruction and re-encoding change
the string.

`IsoSigRoundTrip` records:

```text
original isoSig = reconstructed isoSig,
tetrahedron and boundary-triangle counts,
validity, connectedness, compactness,
a direct Regina isIsomorphicTo witness check.
```

Its verifier reparses the canonical signature and recomputes all recorded
reconstruction fields with exact type checks.  The Boolean `isomorphic` field
records the producer's finite combinatorial check; the project bridge binds it
to a freshly rebuilt original and reruns that check.  It is not a stored
normal-surface proof trace.  These facts are locally replayable
serialization/isomorphism evidence and say nothing by themselves about whether
the underlying manifold is `S3` or `B3`.

## 7. Frozen backend fixture panel

The version-pinned panel is:

| fixture | tetrahedra | `isSphere` | `isBall` | role |
|---|---:|---:|---:|---|
| one-tetrahedron generalized `S3` | 1 | true | false | small positive |
| two-tetrahedron `S3` | 2 | true | false | second positive presentation |
| boundary `Delta^4` | 5 | true | false | abstract-simplicial bridge |
| Poincare homology sphere | 5 | false | false | homology false-positive control |
| `S2 x S1` | 2 | false | false | closed negative control |
| three-torus | 6 | false | false | larger closed control |
| single tetrahedral `B3` | 1 | false | true | real-boundary positive |
| one-tetrahedron solid torus | 1 | false | false | boundary negative control |

All eight canonical codes reconstruct with the recorded tetrahedron counts and
explicit isomorphisms.  Their 16 topology decisions match the table.  In
particular, the Poincare homology sphere is rejected as `S3` and the solid
torus is rejected as `B3`.

The Work-61 fixture requirements are separately frozen so backend-native
examples do not replace project-facing tests.  They require boundary
`Delta^4`, a deterministic stellar subdivision and relabeling, Sage's
independent 90-tetrahedron Poincare complex and its puncture, a single
tetrahedral ball, a solid torus, `S2 x S1`, `T3`, a triangle of incidence
three, and a disconnected complex.

## 8. Exact negative controls

Experiment 75 verifies fail-closed behavior for:

- wrong JSON formats, versions, keys, duplicate keys, constants, and types;
- wrong facet arity, repeated vertices, booleans, floats, and duplicate facets;
- triangle incidence three, disconnected complexes, and the empty complex;
- malformed, padded, non-ASCII, and nontext isoSigs;
- redundant and nondefault valid isoSig encodings;
- empty, disconnected, invalid, ideal, wrong-boundary-kind, and wrong-type
  Regina inputs;
- Boolean/integer type confusion in certificate counts, fixture counts, and
  public control flags;
- a same-tetrahedron-count foreign isoSig splice into a bridge certificate;
- a predicate name other than literal `S3` or `B3`.

The nonstandard stellar subdivision has eight tetrahedra and six vertices; its
bridge certificate verifies and the trusted backend returns `S3=true`.
Arbitrary integer relabeling changes canonical JSON but leaves the Regina
isoSig unchanged.

## 9. Verification record

Run in the pinned `apoly` environment:

```text
python -m regina.test
All tests passed for Regina 7.4.1

python experiments/exp75_recognition_backend.py
exp75 summary: 57/57 checks passed

python -m py_compile apoly/recognition.py \
  experiments/exp75_recognition_backend.py
exit 0 (with PYTHONPYCACHEPREFIX outside the repository)
```

## 10. Exit disposition and nonclaims

The Work-60 exit condition is satisfied:

- the backend is repository-pinned and runtime-checked;
- its official bundled tests pass;
- the trusted correctness theorem and opacity boundary are explicit;
- project JSON, face gluings, and default isoSig reconstruction are replayed;
- recognition decisions remain visibly distinct from local certificates;
- the complete Work-61 advertised class and fixture panel are frozen.

Ledger disposition at this stage:

```text
carrier.global-recognition: open -> open
```

Work 60 does not claim that fixtures establish completeness, that an isoSig is
a topology certificate, that local links/homology recognize `S3` or `B3`, that
bounded Pachner search is total, or that this repository has verified Regina's
normal-surface/crushing implementation.  Only Work 61 may close the record,
after implementing its project input gate, total sphere decision, exact ball
capping reduction, three-valued bounded-search separation, and independent
review.

## 11. Independent adversarial review disposition

The 2026-08-14 review independently checked the installed wheel identity,
official Regina API documentation, the official release/bug record, and the
complete bundled test driver.  It reconstructed the abstract-facet-to-`Perm4`
map separately, inspected every forward and reciprocal Regina facet adjacency,
and repeated canonical isoSig round trips on abstract and generalized fixtures.

One material defect was found and corrected.  The original bridge verifier
checked project counts and a stored Regina round trip separately, so the
Poincare-sphere isoSig could be spliced onto the boundary-of-`Delta^4`
certificate: both have five tetrahedra and no boundary triangles, while the
unbound stored Regina vertex count could simply retain the claimed value five
(the Poincare fixture actually has one).  The strengthened certificate now
stores every gluing, rebuilds Regina from the canonical project JSON, compares
all backend counts and the isoSig to that reconstruction, and requires the
entire freshly recomputed round-trip record.  The splice and malformed-record
controls now fail closed.

The review also corrected the upstream suite count from 69 to 68, made the
`7.4.1` distribution/`7.4` engine-version distinction explicit in setup, and
added strict controls for duplicate/nested JSON keys, floats and Booleans,
canonical versus merely accepted isoSigs, invalid/ideal/disconnected/backend
boundary cases, and abstract-versus-generalized one-tetrahedron scope.

Disposition: Work 60 is accepted after repair.  Its serialization and finite
isomorphism evidence is replayable; `isSphere()` and `isBall()` remain opaque
trusted Booleans under the pinned Regina correctness theorem.  Therefore the
ledger disposition remains exactly:

```text
carrier.global-recognition: open -> open
```
