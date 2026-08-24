# Work 87 — Independent escalating falsifier and invariant discovery

Status: complete and independently reviewed.

Work 87 attacks the exact final Work-85 presentation without calling the
Work-86 occurrence normalizer and without treating bounded disconnection as a
global theorem.  The bounded campaign ends `UNKNOWN`, as required.  Its useful
output is instead a symbolic invariant of every frozen total step and an
all-parameter equal-`Phi` family separated by that invariant.  Work 88 receives
these certificates as input; Work 87 does not issue the classification verdict.

Artifacts:

- `apoly/kernel_falsifier.py` — frozen-input guard, independent finite
  representation, carrier/move audits, bounded search, universal invariant,
  exact witnesses, all-`n` recurrence, final gap tower, detector campaign, and
  factorization certificate;
- `experiments/exp102_kernel_falsifier.py` — no-argument independent and
  adversarial replay gate; and
- this Work log.

## 1. Exact frozen input

The only admitted presentation is the final Work-85 `M_total` digest

```text
9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8.
```

The Work-84 candidate digest is explicitly rejected.  The guard dynamically
rebuilds the Work-85 probe and checks the full census

```text
(candidates, obstructed, conditional, syntactic reindexes,
 orientation-refuted reindexes, horizontal generators, vertical schemas)
= (18, 16, 2, 4, 2, 0, 4).
```

It pins the empty horizontal presentation, all four vertical identifiers, both
structural identifiers, and their exact order.  Thus the presentation used by
this Work is

```text
M_h = empty,
M_total = M_v,
E_geom = {forward reindex, reverse reindex}.
```

A newly suggested generator is only a proposal for a later presentation.  It
cannot enter this run without changing the frozen digest and reopening its
dependencies.

## 2. Independent finite falsifier

The finite alphabet is exactly `{0,1,-1,x0}`.  Orientation-preserving
tetrahedral relabellings are derived from permutation parity, giving all 12
elements of `A4`; no stored orbit table is trusted.  The 256 labelings split
into 36 disjoint orbits, with the orbit-stabilizer identity checked for every
representative.

Each state key stores the literal seed key and oriented tetrahedron tuple.  An
independent SHA-256 of that full key is distinct from the production state
digest, and both digest families are checked for collisions.  A state also
stores:

- an independent signed-boundary reconstruction;
- dual connectivity, face ownership, interior vertices, and vertex-link
  census;
- a pinned trusted-recognition adapter result; and
- a separate canonical-cone or one-move construction certificate.

`RecognizedBall` is never coerced into `CertifiedFibreCarrier`: recognition and
local construction history remain distinct evidence fields.

Every retained edge independently reconstructs removed and added tetrahedral
supports, the forward and inverse sites, the unchanged support count, and the
common signed boundary.  It stores both directed occurrences and checks their
literal inverse relationship.  Universe verification regenerates roots,
neighbours, recognizer results, carrier audits, moves, and inverses without
consulting the universe cache.

The three preregistered stages have exact state/edge counts

```text
canonical cones             36 /   0
canonical 1->4 successors  468 / 432
all canonical one-Mv       828 / 792.
```

The bounds were fixed before component data were inspected.  They record the
outer interface, semantic/fine cell counts, valence, carrier and intermediate
tetrahedron bounds, alphabet, sign convention, allowed move directions,
recognition trust class, and certificate-history depth.  All 36 seeds are
searched simultaneously.  The declared underlying-complex universes are
exhausted, but the certificate explicitly says that no history saturation and
no exhaustion of all certified balls has been proved.

Every exhaustive bounded run returns `UNKNOWN`.  It reports a concrete
outgoing move crossing both the depth and carrier box, rather than hiding the
frontier behind a timeout.  Separate queue, state, depth, and boundary budgets
produce typed exit witnesses.  Across the 36 roots there are 59 equal-`Phi`
pairs in distinct induced components; all 59 happen to be separated by the
independent boundary profile.  This is a finite-panel fact only.

## 3. Universal frozen-step invariant

The promoted detector is the pair

```text
(independent U occurrence bag, independent boundary profile).
```

The profile is generic in `(LabelKind, atom_code)`, not limited to the finite
falsifier alphabet.  It records the vertex-label multiset, face-label incidence
multiset, oriented face-label cycles, face valences, and exact `V/E/F` counts.
The implementation exercises labels beyond `x0` and derives `Phi` separately
from the semantic labels.

All path constructors use one typed `CertifiedGBallObject`.  For each of the
four vertical schemas, the symbolic proof is that a verified occurrence fixes
the semantic fibre base literally, hence fixes both `U` and the profile.  For
each of the two structural equations, a `WholeSphereStructuralOccurrence`
contains:

- total ground-patch embeddings;
- a total oriented cellular isomorphism of the enclosing spheres;
- a boundary reindex certificate; and
- a fibre reindex certificate covering every interior vertex.

Admission checks only this typed geometry.  Preservation is then derived
separately by transporting every label, oriented face, and incidence through
the total map; invariant equality is not an admission premise.

The public structural constructor transports arbitrary finite certified
vertical histories whose root has the literal canonical-cone proof.  The two
stored structural fixtures merely prove nonvacuity.  An arbitrary compatible
whole-sphere occurrence is admitted when it supplies all certificates.  This
constructor does not claim to reconstruct a reindex from an arbitrary Work-81
root; such a root must supply its own complete occurrence certificate.

The final-step coverage certificate is exact: four `M_v` schemas, no `M_h`, two
`E_geom` rows, identity whiskering only, and no contexts.  `FrozenTotalStep`
and `FrozenTotalPath` enforce literal typed endpoints and composition.  Empty
path and snoc induction then prove preservation for every arbitrary finite path
in this frozen grammar.

## 4. Smallest exact separation and the all-parameter family

The first endpoint pair is the Work-86 base obstruction:

```text
K0 = canonical cone over the all-zero tetrahedral sphere,
G0 = G(empty).
```

Both are independently recognized, carry genuine canonical-cone/fibre
certificates, have empty `U`, and evaluate to `Phi = 0`.  Their profiles differ,
so the universal theorem rules out a frozen-total path.  This certificate is a
specific separation, not a bounded-search inference.

The parametric theorem uses typed blueprints for the positive and negative
monomial spheres, oriented zero-port gluing, and the canonical zero target.  It
binds the complete Work-80 constructor source and the canonical ASTs of every
constructor on which the proof relies.  Independent base and step certificates
derive, for every `n >= 0`,

```text
source U = {(+1,0^n), (-1,0^n)},
target U = empty,
common Phi = 0,

source shape = (2n+7, 4n+13, 2n+8, 8n+26, 8n+26),
target shape = (4, 6, 4, 12, 12).
```

The source gains two `x0` vertices, six `x0` face incidences, two faces, four
edges, and eight `tau`/cone tetrahedra at each induction step.  The compiler
instantiates arbitrary natural degrees, not a stored sample list.  Distinct
degrees have distinct `x0` counts, every source differs from `G(empty)`, and
the frozen-path invariant therefore yields infinitely many separated
zero-`Phi` components.

## 5. Final Work-83 gap replay

Work 87 reruns the typed Work-83 API under Sage exact integer arithmetic.  It
pins the complete Work-83 source, API entry points, backend statement, and all
nine seed/final/AllExact structural digests.  An independent gcd-of-minors
calculation checks the same lattice quotients.

For each of the three retained interface bounds,

```text
dPhi = (-1,-1,0,0),
ker_Z(dPhi) has basis
  (1,-1,0,0), (0,0,1,0), (0,0,0,1).
```

The exact comparison is

```text
final M_h = empty:     Z^3,
Work-83 algebraic seed: Z + Z/2,
13-column AllExact:     0.
```

Vertical generators are excluded from `dM_h` columns by type; they are not
silently reused as algebraic occurrence relations.  `AllExact` is an exhaustive
coefficient ceiling for its finite panel, not a geometric presentation and not
a global finite-generation theorem.

## 6. Detector dispositions

Seven candidate families receive typed evidence:

- integral linear counts are useful supporting projections but lose oriented
  cycles and the occurrence bag;
- coordinatewise mod-2 counts are an executable coarser shadow of the exact
  integral profile; no claim about every finite modulus is made;
- the generic incidence/occurrence pair is promoted by the all-schema proof;
- raw combinatorial vertex-link census changes under a retained `1->4` edge;
- raw normal-coordinate ambient rank changes from
  `84 = 7*12` to `105 = 7*15` under that edge;
- the exact gap module is supporting but presentation- and panel-relative; and
- ordered generator history is rejected as an endpoint invariant by a
  forward/inverse loop versus the empty path.

The link and normal tests reject only their raw triangulation-coordinate
versions.  Transported or topological link invariants and transported normal-
surface invariants remain untested and open.

## 7. Typed factorization and strictness

The earned factorization is

```text
pi0(frozen M_total)
  -> semantic boundary modulo E_geom
  -> (independent U, independent profile)
  -> Phi.
```

Each arrow is a typed certificate.  The first is bound to the exact final-step
coverage; the second to total cellular transport; the third to a pinned AST of
the independent signed-monomial evaluator.

No injectivity or surjectivity is inferred from the existence of these arrows.
The property audit records:

```text
path component -> semantic/Egeom: injectivity OPEN, surjectivity NOT CLAIMED;
semantic/Egeom -> (U,profile):    injectivity REFUTED, surjectivity NOT CLAIMED;
(U,profile) -> Phi:               injectivity REFUTED, surjectivity NOT CLAIMED.
```

For the middle strictness, two certified all-zero six-vertex spheres have the
same empty `U`, same profile, and `Phi = 0`, but degree sequences

```text
octahedral sphere: (4,4,4,4,4,4),
stacked sphere:    (3,3,4,4,5,5).
```

Hence no cellular isomorphism, and therefore no `E_geom` reindex, identifies
them.  For the last strictness, `K0/G0` already share `U` but differ in profile,
while every cancellation-family source and target share `Phi` and have
different `U`.

## 8. Reproduction and adversarial controls

Run the gate in the exact Sage environment required by the Work-83 replay:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
python experiments/exp102_kernel_falsifier.py
```

The activated final replay completed **135 PASS, 0 FAIL** in 470.655 seconds.
Its deterministic manifest SHA-256 is
`f3bcc614a01105d5b5db5b2a7e97acb71457aa4440c3cc7b13c02a09858d24a9`.
The frozen production and experiment SHA-256 values are respectively
`fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9`
and
`59b35ecf90e9d9a8ab7e8b519a2fbe5f53c2c90a5b8cf5ded5ca47a9a98837b9`.

Independent review reconstructed the raw-label `Phi` and complete profile
census, checked the exact 59-pair identity rather than trusting stored
counts, exercised all four vertical and both structural directions on a
nonfixture path, rebuilt all three Work-83 gap layers and their integral
minors, and attacked source, path, coverage, constructor, detector, and
factorization bindings.  The final hash-bound review found no remaining
blocker.

The gate independently reconstructs the `A4` partition, universe counts,
carrier and move facts, equal-`Phi` census, generic-label structural transport,
affine family instances, Smith/minor signatures, detector evidence, and both
strictness witnesses.  It attacks candidate-digest substitution, seed order,
state-digest aliasing, omitted inverses, cache-dependent neighbour replay,
foreign structural occurrences, noncomposable typed paths, constructor-source
mutation, stale Work-83 bindings, reducer mutation, evaluator mutation, stale
factorization statuses, and frozen payload mutation.

## 9. Exact nonclaims and Work-88 handoff

Work 87 proves no unrestricted connectivity classification.  In particular:

- exhaustion of a declared induced universe is not exhaustion of all
  certified balls;
- all finite searches remain `UNKNOWN` globally;
- the invariant applies only to the exact frozen Work-85 digest and its typed
  total-step grammar;
- the public canonical-root transport constructor does not manufacture
  certificates for arbitrary Work-81 roots;
- the Work-83 gap is presentation- and finite-panel-relative;
- `AllExact` is not a geometric move presentation;
- raw link/normal coordinate failures do not decide transported topological
  invariants; and
- no path length, injectivity, surjectivity, finite-generation, or coherence
  theorem is claimed beyond the explicitly typed statuses above.

The recommended next scope is Work 88 exactly as specified in Audit 4:
combine the Work-86 occurrence classification, Work-87 universal obstruction
and all-`n` family, the Work-82 conditional carrier theorem, and the frozen
Work-85 presentation to issue one branch-accurate finite-generation/`pi0`
classification verdict.  Work 88 must either prove the required composite,
prove the quantified negative branch, or serialize the smallest remaining
lemma with exact hypotheses.  It must not treat the bounded `UNKNOWN` search as
that verdict and must not mutate `M_total` during the decision.

<!-- audit4-review-v1
{"accepted_disposition":"computed-frozen-invariant","accepted_scope":"the all-schema profile invariant separates K0/G(empty) only for frozen M_total","accepted_statuses":[{"id":"geometry.kernel-falsifier","status":"computed"}],"artifacts":[{"path":"apoly/kernel_falsifier.py","sha256":"fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9"},{"path":"experiments/exp102_kernel_falsifier.py","sha256":"59b35ecf90e9d9a8ab7e8b519a2fbe5f53c2c90a5b8cf5ded5ca47a9a98837b9"},{"path":"work-87.md","sha256":"bb051e03a8162a2713ede4b8822b15a77cc988335fb1f94daf187d5c35b2c801"}],"attacks":[{"control":"delete one schema proof","description":"Reconstructed reproduce K0/G(empty) with an independent enumerator; the registered mathematical control 'delete one schema proof' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true},{"control":"promote bounded search","description":"Reconstructed reproduce K0/G(empty) with an independent enumerator; the registered implementation control 'promote bounded search' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"bb4859e67b63a621632e6acfbbd473fe214c6d04f65329d7f45933019878580e","findings":["The exact computed-frozen-invariant disposition, ordered stable-ID statuses, and Work-87 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"bb051e03a8162a2713ede4b8822b15a77cc988335fb1f94daf187d5c35b2c801","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":135,"gate":"audit4.exp102","passed":true,"stdout":"Experiment 102 complete: 135 PASS, 0 FAIL\n","stdout_sha256":"c8830c83c766b47d290922f4e06cc0c3bf8c37100a815b6b5e3397195c8f59b4"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:08Z","reviewer":"/root","schema":"audit4-review-v1","work":87}
-->
