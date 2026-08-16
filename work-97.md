# Work 97 — Geometric `UAPoly` disposition

Status: implementation in progress; integration and independent review are
pending Work 96.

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
resealed adversarial mutations, and 15 repository/formal checks.  Its final
primary artifact hashes, pre-promotion manifest, post-promotion manifest, and
independent-review transcript will be inserted after Work 96 is frozen.
Promotion will update only `category.geometric-uapoly`; the inherited broad
scalar and unrestricted connectivity records remain unchanged.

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
