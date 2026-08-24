# Work 97 — Geometric `UAPoly` disposition

Status: complete and independently reviewed at ledger marker 97.

Work 97 selects exactly the Work-88 branch `negative_for_M_total`.  On the
Work-79 certified arithmetic-macroball class, the exact Work-85 presentation
therefore gives a well-defined map

```text
barPhi : pi0(M_total) -> im(Phi),   [B] |-> Phi(B),
```

which is onto its implemented image by definition but is not injective.  The
certified `K0` and `G(empty)` endpoints have equal value `0` and lie in
different `M_total` components.  This is a direct set-level refutation for the
frozen presentation, not an inference from search failure, normalization, or
path coherence.

The result does not quantify over every finite local presentation.  It does
not close the inherited unrestricted evaluation-connectivity record.  Work
94's geometric double-coherence, globular-coherence, and finite-derivation-
type verdicts remain three independent `OPEN` rows.

Artifacts:

- `apoly/geometric_uapoly.py` — exact component relation, induced semantic
  map, endpoint witness, scalar comparison, Work-94 cross-link, frozen source
  pins, and branch scope;
- `env-lean/EnvLean/GeometricUAPoly.lean` — the component setoid, induced map
  to the implemented image, definitional surjectivity, direct noninjectivity,
  scalar contrast, and independent coherence tags;
- `experiments/exp112_geometric_uapoly.py` — fail-closed replay, adversarial
  mutations, source and phase guards, and the Lean gate; and
- this Work log.

## 1. Exact component quotient

The domain is exactly the Work-79 certified arithmetic-macroball class with
replayable carrier certificates.  Its relation is the reflexive, symmetric,
and transitive closure of every typed finite occurrence admitted by the final
Work-85 `M_total`.  The presentation has four inverse-closed vertical schemas,
empty `M_h`, and the two structural directions frozen by Work 85.

The quantifiers are unchanged from Work 88: paths have arbitrary finite
length, intermediate carriers have arbitrary size, and the step theorem
covers every schema occurrence rather than a bounded search panel.  Semantic
soundness makes `Phi` constant on each component, so `barPhi` is well defined.
Choosing `im(Phi)` as codomain makes it surjective; this tautological
surjectivity supplies no kernel completeness.

Lean packages the exact Work-85 step relation, inverse closure, semantic
soundness, and a map from each exact step into Work 88's broader obstruction
relation.  It reverses arbitrary exact paths, constructs a `Setoid`, descends
`Phi` through `Quotient.lift`, and sends an alleged exact endpoint path to the
already-refuted broader path.  The existence of the executable certified
adapter is not introduced as a Lean axiom.

## 2. Direct noninjectivity witness

The witness imports and independently binds the exact Work-87/88 certificate:

| datum | `K0` | `G(empty)` |
|---|---:|---:|
| `Phi` | `0` | `0` |
| raw occurrence bag | empty | empty |
| constant vertex counts `(-1,1,0)` | `(0,0,4)` | `(0,2,2)` |
| constant face-incidence counts | `(0,0,12)` | `(0,6,6)` |

Every admitted finite path preserves the full Work-87 detector.  Hence no
path joins the two representatives, their quotient classes are distinct, and
their images under `barPhi` agree.  Lean proves both class inequality and
image equality before deriving

```text
not Function.Injective barPhi.
```

The supporting all-degree cancellation family is not needed for this smallest
witness.  The machine field for a theorem against all finite local
presentations remains literally false.

## 3. Scalar and geometric quotients remain different

Work 67's scalar result quotients cartesian diagrams *by evaluator equality
itself*.  Its map to exact integer-polynomial maps is therefore an
equivalence.  The geometric quotient instead uses the independently declared
move relation; Work 88 proves this relation is a proper subrelation of the
semantic kernel on the selected pair.

The comparison has the common semantic target but no reflection step:

```text
GBall  --Phi-->  im(Phi)
  | q             ^
  v               | barPhi
pi0(M_total) ------+
```

The triangle commutes because `barPhi([B])=Phi(B)`.  Scalar semantic-kernel
completeness neither identifies geometric components nor repairs geometric
injectivity.  Likewise, a normal-form section for a separately typed syntax
does not supply full faithfulness or reflect equality into an `M_total` path.

## 4. Coherence is a separate axis

The exact Work-94 geometric aggregate is replayed and its three dispositions
are copied without strengthening:

| property | Work-94 status | role in Work 97 |
|---|---|---|
| double coherence modulo | `OPEN` | not a premise of noninjectivity |
| globular coherence | `OPEN` | not inferred from `pi0` |
| finite derivation type | `OPEN` | not a component-completeness theorem |

FDT or coherent completion would organize paths already present; it would not
create a path between components.  Conversely, a set-level component
counterexample says nothing about identities among parallel proof paths.
Both forbidden implications are stored as literal false fields and rejected
after resealing adversarial mutations.

## 5. Source and trust boundary

The Python aggregate byte-pins the final Work-67, Work-85, Work-87, Work-88,
and Work-94 production modules.  Verification rebuilds the exact Work-85
presentation, Work-88 branch, endpoint representatives, Work-94 geometric
report, and scalar presentation before accepting any stored Boolean or
digest.  It also binds the Work-79 certified-carrier restriction literally;
resealing the aggregate after dropping that restriction is rejected.

The formal file contains no `sorry`, `admit`, or custom axiom declaration.
The quotient theorems use only the standard `propext`, `Classical.choice`, and
`Quot.sound` trust surface inherited from the imported exact quotients.

## 6. Verification and review

The fail-closed experiment has exactly **89** runtime checks: 16 aggregate
checks, 13 induced-map checks, 15 comparison/coherence checks, 30 fully
resealed adversarial mutations, and 15 repository/formal checks.  The first
full pre-promotion review passed all mathematical, comparison, mutation,
formal, phase, and immutable-prefix checks through E8, then rejected E8b: its
three non-Work97 ledger digests predated the exact independently reviewed
Work-96 promotion.  Reviewer `/root` recomputed the record, canonical
artifact, and ordered artifact digests from marker 96 and rebound only those
three freeze constants.  No mathematical payload or scope changed.

The repaired pre-promotion run then completed **89 PASS, 0 FAIL**, including
every predecessor from `exp94` through `exp111` and their nested sweeps.  Its
transcript SHA-256 is
`cae2525c5d8b40a79b9403491d17bd49fc5857d7ccf13af78faa4c07c347cc42`.
The fixed production, Lean, and gate SHA-256 values are
`ddabbe51358d14267fd4a31556db43f208279606f6cf962d4969d4d195ff55dc`,
`f0069504b583a24ea002861ce6d1c4f3abe0760b40d90277969667921525f211`,
and `d6506e2350120c691157c73d1f4a789b15f70fc731988e3cba84f756b1b7219d`.
The reviewed pre-promotion Work-log hash is
`88305bc18027acce9907daac01176d1fdb3350642f466d218b6e650a54f6ba2f`.
Review independently reconstructed the exact quotient and induced map,
checked the direct `K0`/`G(empty)` witness, and attacked source provenance,
certificate resealing, phase transitions, quantifier scope, scalar/geometric
type separation, and every Work-94 coherence nonimplication without finding
a remaining mathematical blocker.

Promotion updated only `category.geometric-uapoly`; the inherited broad
scalar and unrestricted-connectivity records remain unchanged.  The promoted
aggregate Lean root built all **8,746 jobs** successfully, with transcript
SHA-256
`e9eaede986946149e8165eaa7632569278c685ca5c1a62078197cdd2fc899ef9`.
The phase-aware post-promotion replay then completed **89 PASS, 0 FAIL**,
again replaying every predecessor from `exp94` through `exp111` and
recompiling the promoted aggregate Lean root.  Its transcript SHA-256 is
`b73bc06fa1e2c6bd53e1082dee724c453c02763782ae5734c0a252c783d5d5d5`.
The promoted gate saw Work-log hash
`4e79d34592418699e90a97bc604dc94c19767265a72d5e2a3370aee96b96e573`.

## 7. Exact nonclaims

Work 97 does not claim:

- incompleteness of every finite local presentation;
- a result for `CircuitMacroball`, braided/ribbon syntax, or arbitrary PL
  complexes;
- that scalar evaluator-kernel universality implies geometric completeness;
- that a normal-form section is fully faithful for geometric move paths;
- that surjectivity onto `im(Phi)` implies injectivity;
- that an FDT or coherence result implies `pi0` completeness, or conversely;
- that the certified-carrier restriction can be dropped;
- double or globular coherence, finite derivation type, or uniqueness of
  proof paths; or
- that the Work-88 supporting all-degree family is needed for the decisive
  two-endpoint counterexample.

## 8. Recommended next scope

After the typed detector sieve in Work 96 and this exact branch propagation,
proceed to Work 98: build the immutable Audit-4 manifest, replay `exp94`
through `exp112` in fresh external caches, integrate only the earned theorem
wording into `theory-1.md`, and obtain the independent two-phase capstone
attestation.

<!-- audit4-review-v1
{"accepted_disposition":"refuted-geometric-uapoly-injectivity","accepted_scope":"the induced map from exact frozen M_total components to im(Phi) is onto its image but noninjective on K0/G(empty)","accepted_statuses":[{"id":"category.uapoly-universality","status":"conditional"},{"id":"category.geometric-uapoly","status":"refuted"}],"artifacts":[{"path":"apoly/geometric_uapoly.py","sha256":"ddabbe51358d14267fd4a31556db43f208279606f6cf962d4969d4d195ff55dc"},{"path":"env-lean/EnvLean/GeometricUAPoly.lean","sha256":"f0069504b583a24ea002861ce6d1c4f3abe0760b40d90277969667921525f211"},{"path":"experiments/exp112_geometric_uapoly.py","sha256":"d6506e2350120c691157c73d1f4a789b15f70fc731988e3cba84f756b1b7219d"},{"path":"work-97.md","sha256":"2c9302cdecfd99104f9fc18a26230ad94f79607a7994ccef3210ca169a6c92f1"}],"attacks":[{"control":"infer injectivity from surjectivity","description":"Reconstructed audit all Work-88 branches and the scalar/geometric square; the registered mathematical control 'infer injectivity from surjectivity' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true}],"bundle_sha256":"d1d43c9cd126db59bc1c09b08875ae497883e73321197b4056177ec606ecac67","findings":["The exact M_total quotient, definitional surjectivity onto im(Phi), direct K0/G(empty) noninjectivity, scalar/geometric type separation, and independent Work-94 coherence boundary were reconstructed without a broader locality claim."],"independent":true,"prefix_sha256":"2c9302cdecfd99104f9fc18a26230ad94f79607a7994ccef3210ca169a6c92f1","repairs":["The previously recorded marker-96 non-target freeze-digest repair was rechecked; no further mathematical or phase repair was required."],"replay":[{"checks":89,"gate":"audit4.exp112","passed":true,"stdout":"SUMMARY: 89 PASS, 0 FAIL\n","stdout_sha256":"b4404faf4ede465f72a34ff49cf80b181a08497975d224d6b58e6fed279f499e"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:18Z","reviewer":"/root","schema":"audit4-review-v1","work":97}
-->
