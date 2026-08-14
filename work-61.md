# Work 61 — total `S3`/`B3` recognition on the advertised class

Status: independently reviewed and accepted after provenance hardening.

This stage exposes total Boolean recognition on the complete finite
abstract-simplicial class frozen by Work 60.  Every input first passes Work
46's exact local combinatorial-manifold gate.  Closed inputs are reduced to
the pinned Regina `isSphere()` theorem; real-boundary inputs are recognized as
balls by an exact single-`S2` boundary certificate, a replayable simplicial
cone cap, and the PL Schoenflies equivalence.  Bounded Pachner search is a
separate three-valued API and never supplies the total answer.

Artifacts:

- `apoly/certification.py` — public wrapper around the existing exact
  triangulated-surface certificate;
- `apoly/global_recognition.py` — boundary components, capping certificate,
  total decisions, and separate bounded search;
- `experiments/exp76_global_recognition.py` — 71 deterministic fail-fast
  integration checks;
- this work record.

Work 60 remains the independently reviewed external-trust layer in
`apoly/recognition.py`.  Splitting the total integration into
`apoly/global_recognition.py` keeps the opaque backend boundary separate from
the mathematical capping reduction.

## 1. Exact public domain and failure convention

The public domain is exactly:

> Nonempty finite connected abstract simplicial tetrahedral complexes whose
> triangle incidences and every vertex/edge link pass the Work-46
> combinatorial 3-manifold gate.

This includes every finite valid closed or real-boundary triangulation in that
advertised abstract-simplicial class.  It has no size, runtime, Pachner-depth,
or coefficient bound.  Integer vertex names are presentation data.  Ideal
triangulations and generalized triangulations with self-identifications lie
outside the advertised class, as frozen in Work 60.

The API is total **on that domain**:

```text
recognize_s3(K) -> bool
recognize_b3(K) -> bool
```

Malformed, empty, disconnected, singular, or wrong-type inputs are rejected
instead of being assigned a false topology answer.  Experiment 76 tests a
triangle of incidence three, two disconnected tetrahedra, the empty complex,
and wrong public types.

## 2. Work-46 local manifold gate

`AbstractSimplicial3.advertised_input_certificate()` calls
`certify_simplicial_3complex()` before either total recognizer can use Regina.
That exact certificate checks:

```text
triangle incidence in {1,2},
connectedness,
every vertex link as combinatorial S2 or D2,
every edge link as combinatorial S1 or interval,
closed-versus-real-boundary local compatibility.
```

Work 61 exposes `certify_triangulated_surface()` as a public wrapper around the
same Work-46 two-dimensional calculation already used for vertex links.  No
classification logic changed: connectivity, Euler characteristic, boundary
components, and every local vertex link are computed exactly.  The public
wrapper additionally rejects wrong arity, repeated vertices, duplicate
triangles, Booleans, floats, and implicit integer coercions before entering
the historical internal calculation.

## 3. Exact boundary-component certificates

For a valid real-boundary 3-manifold, the triangles of incidence one form its
boundary.  `boundary_surface_components()` joins boundary triangles exactly
when they share a boundary edge, computes every connected component, and runs
the surface certificate on each component.

The deterministic fixture panel gives:

| carrier | boundary components | exact surface data |
|---|---:|---|
| one tetrahedron | 1 | `S2`, `chi=2`, 4 triangles |
| punctured Poincare sphere | 1 | `S2`, `chi=2`, 4 triangles |
| cyclic 7-tetrahedron solid torus | 1 | connected closed surface, `chi=0`, not `S2` |
| `S2 x I` | 2 | two `S2`, each with 4 triangles |

Each positive `S2` certificate additionally replays every surface vertex link
as `S1`.  Thus the ball reduction never substitutes ordinary homology, an
Euler characteristic alone, or a fixture name for the boundary topology.

## 4. Deterministic simplicial cap

Suppose `M` has exactly one certified boundary component

```text
B = boundary(M) ~= S2.
```

Choose the fresh integer vertex

```text
v = 1 + max(vertices(M))
```

and add one tetrahedron `v * tau` for every boundary triangle `tau`.  This is
the simplicial cone `C(B)`.  `BallCappingCertificate` records:

- the exact original serialization;
- the complete boundary component and surface certificate;
- the fresh cone vertex;
- every added tetrahedron;
- the exact capped serialization;
- original kind `3_manifold_with_boundary` and capped kind
  `closed_3_manifold`;
- the capping-reduction theorem used below.

Its verifier reconstructs all of this from the original bytes.  It checks that
there is exactly one `S2`, binds that freshly rebuilt component exactly to the
stored component, regenerates the cone tetrahedra, requires the deterministic
choice `1+max(vertices(M))`, confirms exact nested integer types, rebuilds the
capped complex, reruns both local manifold gates, and verifies that no boundary
triangle remains.

For a single tetrahedron the cone vertex is `4`, the four added tetrahedra are
literal, and the result is exactly boundary `Delta^4`.  An independently
constructed but self-consistent cap at fresh vertex `99` is a valid topological
cone but is not the recorded deterministic construction and therefore fails
certificate replay.  For the
89-tetrahedron punctured Poincare fixture, four cone tetrahedra give a closed
93-tetrahedron subdivision of the Poincare sphere.  Deleting one cone
tetrahedron or changing the cone vertex makes the certificate fail.

## 5. PL ball-to-sphere equivalence

The mathematical reduction is:

```text
Let M be a finite connected combinatorial 3-manifold with boundary one
combinatorial S2, and let C be the simplicial cone on that boundary.

M is a PL B3  iff  M union_boundary C is a PL S3.
```

Both directions are load-bearing.

- If `M` is a PL ball, then `C` is also a PL ball and gluing their complete
  `S2` boundaries by the identity produces a PL `S3`.
- Conversely, suppose the capped manifold is PL `S3`.  The cone `C` is an
  embedded combinatorial 3-ball.  Its boundary is the locally flat
  combinatorial `S2` certified above.  The PL Schoenflies theorem says that
  the closure of the other component of its complement in `S3` is a PL
  3-ball.  That closure is exactly `M`.

Thus `recognize_b3()` is implemented by calling the trusted complete **sphere**
decision on the explicit cap.  It does not call Regina `isBall()` internally.
Experiment 76 separately calls `isBall()` on four boundary fixtures only as an
independent cross-check; all answers agree.

## 6. Total sphere decision

`recognize_s3_decision(K)` has two exhaustive branches on a valid advertised
input:

1. If `K` has real boundary, return `false` from the exact local obstruction;
   no external backend call occurs.
2. If `K` is closed, build the independently reviewed Work-60
   `SimplicialBridgeCertificate`, call pinned Regina 7.4.1 `isSphere()`, and
   return its trusted total Boolean.

The detailed `GlobalRecognitionDecision` binds the backend isoSig to the
rebuilt bridge certificate and retains the opaque metadata

```text
trusted_external_boolean, trace=None.
```

Its `reduction_verifies()` method replays the input serialization, Work-46
local gate, boundary components, bridge, isoSig binding, exact backend identity,
and identity between the returned literal Boolean and the stored backend
Boolean.  Exact recursive comparison prevents Python's `True == 1` coercion in
nested certificate data.  A result flip, malformed nested gluing, foreign
backend identity, or removal of the required backend evidence fails
verification.

## 7. Total ball decision

`recognize_b3_decision(K)` has three exhaustive branches on a valid advertised
input:

1. A closed input is locally `false` because `B3` has nonempty boundary.
2. A real-boundary input whose boundary is not exactly one certified `S2` is
   locally `false`.
3. Otherwise, construct and replay the cone cap, bridge that exact capped
   serialization to Regina, call trusted `isSphere()`, and return the same
   Boolean by the PL equivalence in Section 5.

The detailed verifier requires the backend problem to be literal `S3`, the
cap's original serialization and boundary component to equal the decision's
input and rebuilt boundary, the bridge serialization to equal the cap
serialization, the backend isoSig to equal the bridge isoSig, and the capping
certificate to replay.  Hence neither an answer for an unrelated same-size
triangulation nor a complete input/local/boundary replacement retaining a
foreign cap can be spliced into the decision.

These branches terminate for every finite input in the domain, modulo the
trusted termination/correctness theorem of Regina's complete normal-surface
recognizer documented in Work 60.  No finite fixture enumeration is used as a
completeness argument.

## 8. Independent fixture and negative panel

Experiment 76 constructs rather than names its project-facing fixtures:

| fixture | source/counts | total result |
|---|---|---|
| boundary `Delta^4` | 5 vertices, 5 tetrahedra | `S3=true` |
| stellar subdivision | 6 vertices, 8 tetrahedra | `S3=true` |
| arbitrary integer relabeling | 5 vertices, 5 tetrahedra | `S3=true` |
| Sage Poincare sphere | 16 vertices, 90 tetrahedra | `S3=false` |
| one tetrahedron | 4 vertices, 1 tetrahedron | `B3=true` |
| punctured Sage Poincare | 16 vertices, 89 tetrahedra | `B3=false` |
| cyclic solid torus | 7 vertices, 7 tetrahedra | `B3=false` locally |
| Sage `S2 x I` product | 8 vertices, 12 tetrahedra | `B3=false` locally |
| Sage `S2 x S1` product | 12 vertices, 36 tetrahedra | `S3=false` |
| Sage `T2 x S1` product | 21 vertices, 126 tetrahedra | `S3=false` |

The Poincare fixture is Sage's independent 90-tetrahedron abstract simplicial
complex, not Regina's five-tetrahedron backend example.  Both it and boundary
`Delta^4` have the integral homology of `S3`, but only the latter is
recognized as `S3`.

Removing one Poincare tetrahedron produces exactly the same ordinary integral
homology signature as the standard tetrahedral ball:

```text
H_*(punctured Poincare; Z) = H_*(B3; Z).
```

It also has one certified `S2` boundary.  Nevertheless its cap is a Poincare
subdivision, the trusted sphere answer is false, and therefore the input is
correctly rejected as `B3`.  This is the required non-ball homology-carrier
control.

All tested relabelings and subdivisions retain their topology decisions and
all project serializations round-trip byte-stably.

## 9. Separate three-valued bounded Pachner API

`bounded_pachner_recognition_search()` deliberately imports no recognition
decision and records `backend_calls=0`.  It searches the guarded Work-30
Pachner move family inside explicit bounds

```text
(max_vertices, max_tetrahedra, max_states, max_depth)
```

against frozen standard abstract models: boundary `Delta^4` for `S3` and one
tetrahedron for `B3`.  Its values are exactly:

| value | meaning |
|---|---|
| `yes` | a stored guarded Pachner path reaches the standard model |
| `no` | an exact local boundary obstruction already rules out the topology |
| `unknown` | the input is outside the box or no path was found inside it |

An exhausted bounded graph is still `unknown`, never `no`.  The experiment
checks zero-step standard paths, one-step `4->1` witnesses for subdivided
sphere and ball, malformed path replay, a false local-no provenance, an
insufficient depth box, and the large Poincare input outside a tiny box.  That
last input is known false by the total API but remains literal `unknown` to
the bounded search, proving the two interfaces are not being conflated.

Positive paths replay every stored before/after serialization and move site.
`scope_verifies()` also reruns the deterministic search at the exact stored
bounds, so explored-state counts, exhaustion flags, enum values, backend-call
metadata, and reasons cannot be forged.  Making all total-backend and bridge
functions fatal does not affect bounded search.  A deliberately exhausted
finite move graph still returns literal `unknown`.
No claim of Pachner-search termination, completeness, polynomial intermediate
size, or unrestricted path bound follows.

## 10. Verification record

Run in the pinned `apoly` environment:

```text
python experiments/exp76_global_recognition.py
exp76 summary: 71/71 checks passed

python experiments/exp75_recognition_backend.py
exp75 summary: 57/57 checks passed

python experiments/exp61_cat_carrier.py
exp61 summary: 62 PASS, 0 FAIL (62 checks, fail-fast)

python experiments/exp54_definition_ledger.py
exp54 summary: 56 PASS, 0 FAIL (56 checks)

python -m regina.test
All 68 bundled tests passed for Regina 7.4.1

python -m py_compile apoly/certification.py \
  apoly/global_recognition.py \
  experiments/exp76_global_recognition.py
exit 0 (with PYTHONPYCACHEPREFIX outside the repository)
```

All Python compilation artifacts were redirected to
`/tmp/work61-review-cache`; no review bytecode was written into the repository.

## 11. Proposed ledger disposition and nonclaims

After independent fixture/relabeling/capping review, the exact proposed
disposition is:

```text
carrier.global-recognition: open -> proved
```

with hypotheses and quantifiers restricted to the complete advertised class
in Section 1, and with correctness explicitly relative to:

1. locally replayed Work-46 combinatorial-manifold and surface certificates;
2. the PL ball-capping/Schoenflies equivalence;
3. the independently reviewed Work-60 bridge and pinned Regina 7.4.1 trusted
   complete `S3` theorem.

This does not claim a project-verified normal-surface proof trace, support for
ideal or self-identified generalized triangulations, a finite-target detector
theorem, a homology recognition theorem, bounded Pachner completeness,
ball-preserving move generation, or any polynomial complexity bound.

## 12. Independent adversarial review disposition

The 2026-08-14 review independently reconstructed boundary triangles by raw
tetrahedral-face incidence and partitioned them by a separate edge-sharing
BFS.  It agreed with the implementation on the tetrahedral ball, punctured
Poincare sphere, solid torus, and `S2 x I`.  For both positive caps it then
checked the simplex/link calculation itself: the added facets are exactly the
boundary cone, every capped triangle has incidence two, the cone-vertex link
is the original `S2`, each old boundary-vertex link changes `D2 -> S2`, each
old boundary-edge link changes interval `-> S1`, and every new cone-edge link
is `S1`.

The PL argument was reviewed in both directions.  The forward direction glues
the original ball to the cone ball along their complete boundary.  In the
reverse direction the cone is a combinatorial 3-ball whose boundary is a
locally flat combinatorial `S2` in the capped combinatorial `S3`; PL
Schoenflies identifies the closure of the complementary component, exactly
the original manifold, as a PL ball.  This is the full `B3 iff capped S3`
equivalence, not only its easy direction.

Two material certificate defects and one bounded-scope defect were found and
repaired:

1. A `B3` decision accepted replacement of its input serialization, local
   certificate, and boundary component by the punctured-Poincare data while
   retaining the standard-ball cap, bridge, and backend decision (and the
   reverse splice also verified).  The decision now binds the cap's original
   bytes and exact boundary certificate to its own rebuilt input.
2. A fully self-consistent cone at an arbitrary fresh vertex verified even
   though the producer advertises the deterministic vertex `max+1`; nested
   certificate fields also admitted Python Boolean/integer equality.  Exact
   type-sensitive replay and the deterministic cone choice now reject both.
3. Bounded result records accepted forged depth/vertex bounds,
   explored-state counts, exhaustion/backend flags, plain strings in place of
   enum values, and arbitrary unknown metadata.  Positive paths now obey the
   stored box, while complete scope verification repeats the exact bounded
   run.  Exhaustion remains `unknown` and the bounded module has no hidden
   Regina path.

The strengthened experiment additionally records at runtime that `B3` makes
one opaque call with problem literal `S3`; Regina `isBall()` appears only in
the independent comparison panel.  Standard, subdivided, and relabelled
spheres; the Sage 90-tetrahedron Poincare sphere and puncture; the seven-
tetrahedron solid torus; `S2 x I`; `S2 x S1`; `T3`; and malformed,
disconnected, and singular inputs all have the expected disposition.

Disposition: Work 61 is accepted after repair.  Relative to the independently
accepted Work-60 bridge and pinned Regina 7.4.1 complete `S3` theorem, and the
standard PL Schoenflies theorem used above, the exact proposed ledger change
is approved:

```text
carrier.global-recognition: open -> proved
```
