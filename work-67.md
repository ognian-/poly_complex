# Work 67 — scoped `UAPoly` integration and Audit-3 capstone

Status: complete and independently adversarially reviewed; findings fixed
(2026-08-14).

Work 67 integrates the Audit-3 lanes without collapsing their theorem scopes.
The cartesian scalar semantic-kernel quotient, fixed braided/ribbon data,
closed state sums, regular boundary maps, and geometric move presentations are
different typed layers.  Only the exact Work-48 scalar quotient receives an
unconditional evaluator/reifier equivalence.  A geometric arithmetic quotient
identifies with its semantic image only under an explicit kernel-completeness
hypothesis, which neither Work 52 nor bounded Work 63 supplies.

The isolated capstone artifacts are:

- `apoly/uapoly.py` — exact scalar quotient integration, separately typed
  ribbon/state-sum/boundary semantic contracts, finite negative controls,
  conditional geometric presentation, campaign manifest, ledger parity, and
  Lean trust-surface audit;
- `env-lean/EnvLean/UAPoly.lean` — imported Work-48 quotient equivalence,
  generic quotient universal property, conditional geometric injectivity, and
  named imports of the Work-51, Work-52, and Work-66 theorems;
- `experiments/exp82_uapoly_capstone.py` — deterministic fail-fast integration,
  negative-control, artifact, ledger, coverage, and formal-surface checks;
- `work-67.md` — this theorem boundary and final campaign record.

The final integration also updates `theory-1.md`, `audit-3-coverage.md`,
`theorem-ledger.json`, the live ledger validator, the Work-47 campaign freeze,
and the Lean aggregate import.  Every preceding stage had an independent final
disposition before the Work-67 gate was closed.

## 1. The unconditional cartesian scalar quotient

Work 48 defines, for natural-number arities `n,m`, typed cartesian diagrams
with nullary zero and one, addition, multiplication, additive antipode, copy,
deletion, and finite coordinate permutations.  Its semantic hom-set is

```text
PolyMap_Z(n,m) = ZZ[x0,...,x_(n-1)]^m.
```

The relation is not a finite equation panel.  It is the explicit evaluator
kernel

```text
D ~ E  iff  eval(D)=eval(E) as exact polynomial tuples.
```

`ScalarKernelPresentation` imports this definition literally.  For every
accepted polynomial tuple `P`, `certify_scalar_surjectivity(P)` imports Work
48's structural certificate and checks

```text
eval(reify(P)) = P.                                  (67.1)
```

For every diagram `D`, `certify_scalar_normalization(D)` checks

```text
[reify(eval(D))] = [D]                               (67.2)
```

in the evaluator-kernel quotient.  Both certificates replay the Work-48
derivations and reject changed targets, normal forms, diagrams, or imported
proof payloads.  Arity-zero constants, zero-output deletion maps, unused and
duplicated inputs, and arbitrary finite integer polynomial tuples remain in
scope.

The finite 18-row equation panel from Work 48 remains only a sound displayed
panel.  Work 67 neither assumes nor proves that it syntactically generates the
whole evaluator kernel.

## 2. One relation is not silently redundant

The capstone includes an exhaustive two-element countermodel for the displayed
scalar rows.  On the Boolean semiring use

```text
zero=0, one=1, add=OR, multiply=AND, antipode(x)=0,
copy(x)=(x,x), deletion=(), and literal coordinate permutations.
```

All Boolean input tuples satisfy the other 17 displayed rows.  The omitted
additive-inverse row fails exactly at input `(1)`.  Thus removing that row
changes the model class.  This is an independence control for the displayed
panel, not a completeness theorem for the remaining relations.

## 3. Cartesian symmetry is not ribbon braiding

The positive and negative Work-45 two-strand crossings induce the same
coordinate permutation `(1,0)` under scalar forgetting, but their Artin words
and writhes remain different:

```text
sigma_0       -> permutation (1,0), writhe +1,
sigma_0^(-1)  -> permutation (1,0), writhe -1.
```

No crossing or twist generator is admitted to `UAPoly.scalar-kernel`.
`RibbonFunctorCertificate` instead replays all 12 fixed Work-56 ribbon orbits
in the exact number-field target, including both hexagon orientations and
balancing.  The source and target layers are named explicitly, and scalar
forgetting is recorded as nonfaithful.

The orientation and gauge controls retain the actual Work-56 distinctions.
Categorical reverse is exact on all 12 orbits: it fixes precisely the four
symmetric pointed branches and exchanges the other eight.  Complex mirror
retains the required gauge and dimension-root correction.  A generic
Fibonacci vertex gauge changes the displayed off-diagonal `F` entries while
preserving their product and the orbit-level `R` data; it is not counted as a
new functor.

## 4. State-sum and boundary functors stay separately typed

For every one of the 12 ribbon orbits, `StateSumFunctorCertificate` replays the
exact Work-57 weighted `2-3` and `1-4` local relations.  Its source is the
fixed spherical fusion data and its target is the declared closed
triangulation state sum.  Deleting either relation invalidates the contract.
This typed map is not identified with a cartesian scalar evaluation.

The regular `A=1` boundary maps are replayed for Fibonacci and both pointed
`Z/2` cocycle representatives.  Exact projectors, inverse intertwiners, and
dimension pairings hold, but each certificate retains

```text
formal_phi_recovered = false,
scalar_specialization = a=b=d_X.
```

This imports Work 58's obstruction instead of hiding it behind the capstone:
the regular ansatz maps the two formal variables to the same nontrivial simple
and cannot recover formal `Phi`.

## 5. The geometric universal statement is conditional

Let a declared typed move family generate a setoid `R_move` on a syntax set
`S`, and let

```text
sem : S -> T
```

be sound on every declared move.  Soundness alone induces

```text
S/R_move -> T.                                       (67.3)
```

The capstone names the missing hypothesis

```text
GeometricComplete:
  sem(s)=sem(t) -> R_move(s,t) for every typed s,t.   (67.4)
```

Under (67.4), the induced map (67.3) is injective and therefore identifies
the move quotient with its implemented semantic image.  This is the exact
conditional geometric-kernel statement.  The Work-51/52 four-rule syntax is
narrower and retains a modulo-equations coherence obstruction.  The Work-63
classification is exhaustive only in its frozen finite census and expanded
forward closure.  Neither is evidence for the global quantifier in (67.4).

The Python factory therefore issues the current geometric contract only with

```text
completeness_discharged = false.
```

A finite analogue makes the boundary executable.  For a finite object set,
the code computes both the undirected move components and exact semantic
fibres.  A three-object complete fixture has equal component and fibre
partitions.  Removing one required move leaves a sound relation with two move
components inside one semantic fibre; an unsound move between unequal fibres
fails separately.  Stored soundness or completeness booleans are never
trusted over recomputation.

## 6. Formalization and trust surface

`EnvLean/UAPoly.lean` imports, rather than reconstructs,

- `EnvLean.Lawvere.eval_reifyTuple` and
  `EnvLean.Lawvere.quotient_reify_eval`;
- `EnvLean.ACRewrite.StepAC.wellFounded` from Work 51;
- `EnvLean.ACCompletion.eGen_not_wellFounded` from Work 52; and
- `EnvLean.CarrierSignature.cube_activeFaces_lower_bound` from Work 66.

It defines

```text
quotientEval   : SemanticQuotient n m -> PolynomialTuple n m,
quotientReify  : PolynomialTuple n m -> SemanticQuotient n m,
semanticKernelEquiv : SemanticQuotient n m ~= PolynomialTuple n m.
```

The two inverse laws are exactly the imported Work-48 theorems.  The formal
geometric presentation consists of a move setoid, a semantic map, and a
soundness proof.  Lean's quotient eliminator gives the universal factorization
of every move-respecting map and its uniqueness.  The semantic quotient map's
injectivity theorem takes `Complete presentation` as a visible argument; no
constant, instance, or theorem supplies that hypothesis in the repository.

The four presentation layers are separate constructors, with checked
inequalities between the cartesian scalar and fixed ribbon layer and between
the ribbon and state-sum layers.

The focused build succeeds without a project-local `axiom`, `sorry`, or
`admit`.  The current `#print axioms` surface is:

```text
semanticKernelEquiv:
  [propext, Classical.choice, Quot.sound]
geometric quotient injectivity and universal-factor uniqueness:
  [Quot.sound]
fourRuleTermination:
  [propext, Classical.choice, Quot.sound]
literalACOrientationObstruction:
  []
signedMonomialLowerBound:
  [propext, Classical.choice, Quot.sound]
```

These are standard imported Mathlib/quotient dependencies, not project-local
postulates.

## 7. Campaign manifest and parity

`campaign_manifest()` freezes exactly 21 contiguous stages, Work 47 through
Work 67, with experiment numbers `work+15`, matching work logs, reusable
Python/formal artifacts, and their stable claim identifiers.  The capstone
file audit requires every declared path to exist.

The ledger audit independently and strictly parses `theorem-ledger.json` and
`audit-3-coverage.md`.  Duplicate JSON keys fail closed.  It requires:

1. exactly 70 unique machine records and 70 artifact-index rows with identical
   identifier sets;
2. exactly 70 parsed human parity rows, one per machine identifier, with the
   exact machine status and Markdown disposition;
3. an existing indexed path named in record evidence, and a Work-log citation
   for every owning Audit-3 stage;
4. all 21 stage gates marked complete and independently reviewed;
5. final update number 67; and
6. retention of the unrestricted rewrite, FDT, broad boundary-pairing, and
   global geometric-completeness nonclaims.

File, ledger, and Lean trust reports retain their resolved repository root and
recompute before verification.  Altering a stored count, deleting declaration
rows, or otherwise forging a report therefore fails both `verify()` and the
derived parity/clean predicate.  Duplicate coverage identifiers and duplicate
stage-gate rows are retained by parsing and rejected explicitly rather than
silently overwritten by a dictionary.

The formal trust audit strips nested Lean comments and strings before scanning
the five Audit-3 formal artifacts.  It rejects live declarations containing
`axiom`, `sorry`, or `admit` and requires each file to contribute a real
definition or theorem.  The aggregate import must name `ACRewrite`,
`ACCompletion`, `Lawvere`, `CarrierSignature`, and `UAPoly` exactly once.

## 8. Verification record

The independently reviewed capstone acceptance suite has this exact split:

```text
scalar quotient and dropped relation                 18 checks
typed ribbon/state-sum/boundary extensions           20 checks
conditional geometric presentation                   12 checks
campaign/ledger/formal parity                         30 checks
total                                                  80 checks
```

The adversarial reviewer independently obtained:

```text
exp54_definition_ledger.py        56 PASS, 0 FAIL
exp62_contracts.py                56 PASS, 0 FAIL
exp82_uapoly_capstone.py           80 PASS, 0 FAIL
independent scalar reifications    18/18
independent finite presentations 1024/1024
focused Lean build                8710 jobs
aggregate Lean build              8728 jobs
```

The independent Boolean interpreter found one and only one failed displayed
row, additive inverse at `(1)`.  Python bytecode compilation uses an external
cache prefix.  The root campaign integration performs the remaining complete
experiment sweep before declaring the user goal finished.

## 9. Proposed machine-ledger disposition

The capstone closes the planned integration stage but not the global geometric
completeness hypothesis.  The proposed stable record is therefore
`conditional`, not an unconditional geometric theorem:

```json
{
  "id": "category.uapoly-universality",
  "status": "conditional",
  "object": "separately typed scalar, fixed ribbon/state-sum, boundary, and geometric UAPoly presentations",
  "hypotheses": [
    "the Work-48 cartesian scalar semantic-kernel quotient",
    "the fixed Work-56 ribbon, Work-57 state-sum, and Work-58 regular-boundary data remain separately typed",
    "a geometric presentation names its exact typed move family and supplies move soundness",
    "identification of a geometric move quotient with the semantic image additionally assumes global geometric-kernel completeness"
  ],
  "quantifiers": "all finite scalar arities and integer-polynomial tuples; all 12 fixed ribbon/state-sum rows and three regular-boundary rows; every declared geometric presentation only under its explicit completeness hypothesis",
  "scope": "the scalar evaluator-kernel quotient has an imported formal equivalence and every declared move quotient has the exact quotient universal property; fixed extension data replay in separate targets; geometric semantic injectivity remains conditional because neither scoped Work 52 nor bounded Work 63 proves global completeness",
  "evidence": [
    "apoly/uapoly.py",
    "env-lean/EnvLean/UAPoly.lean",
    "experiments/exp82_uapoly_capstone.py",
    "work-67.md",
    "theory-1.md"
  ],
  "permitted_wording": "the exact scalar semantic-kernel quotient is equivalent to integer-polynomial tuples, fixed ribbon/state-sum/boundary semantics are separately typed, and a geometric move quotient has the stated conditional kernel presentation",
  "forbidden_wording": "the implemented moves are exactly all universally valid geometric arithmetic relations, cartesian symmetry carries nontrivial ribbon braiding, or bounded/scoped computations discharge global geometric completeness"
}
```

The artifact-index entry should be exactly the five evidence paths above.

## 10. Exact nonclaims

Work 67 does not establish:

- syntactic completeness of Work 48's 18 displayed scalar equations;
- a free braided, Frobenius, ribbon, or state-sum PROP beyond the exact fixed
  data already implemented in its own lane;
- that cartesian symmetry retains positive versus negative braid crossings;
- a formal-`Phi` boundary state for the obstructed Work-58 regular ansatz;
- convergence or finite derivation type for the Work-51/52 four-rule
  presentation modulo explicit AC proof paths;
- global ball-preserving completeness, finite generation, unrestricted
  disconnection, or polynomial intermediate bounds from Work 63;
- geometric-kernel completeness for any unrestricted move family;
- a general realization-space, minimal-carrier, or categorical-classification
  algorithm; or
- that every relation valid in a target semantic model is generated by the
  displayed geometric moves.

## 11. Independent adversarial review disposition

The independent review completed on 2026-08-14.  The scalar quotient boundary,
finite displayed-equation nonclaim, Boolean relation-removal model,
braid/symmetry distinction, twelve ribbon and state-sum rows, three regular
boundary rows, gauge/orientation controls, conditional geometric quotient,
Lean aliases and axiom surface, all 70 ledger rows, all 70 artifact rows, all
70 human rows, and all 21 stage gates were attacked directly.

Two integration-audit findings required repair.  First, the original campaign
report checked required Audit-3 identifiers but did not make its stored total
of 70 load-bearing: replacing that count by zero still returned parity.
Second, an empty forged Lean trust report was vacuously clean, while the stage
parser could overwrite duplicate rows.  Reports are now bound to independent
replay from their recorded root; exact full-ledger key/status/artifact parity,
duplicate rows, indexed path evidence, every owning work log, and exact stage
gates are checked.  The manifest also retains the unrestricted open rewrite
record and the aggregate Lean artifact.  Exp82 contains explicit negative
controls for all three forged-report paths.

No repair promoted the finite 18-equation panel, the regular-boundary ansatz,
the scoped AC computation, or the bounded ball classification.  The final
ledger disposition remains `conditional`, and the Work-67 gate is complete
and independently reviewed.
