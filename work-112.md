# Work 112 — literal fibred disposition

Status: complete.  The selected literal `v3.1` geometric-kernel theorem is
refuted unconditionally for the exact recursively expanded presentation.
Every path in the spectrum-blind admitted relation preserves two polygonal
semantic-face spectra in addition to `Phi`; the zero-`Phi` fibre contains a
countably infinite family in the actual zigzag component quotient.  This
result does not use Work 111's additional
`BoundedFacePersistence` premise.

Artifacts:

- `apoly/literal_fibred_disposition.py` — recursive 21-slot generator
  inventory, ten-schema triangular census, six-variant typed total-step and
  path relation, two exact spectrum invariants, cancellation and prism
  families, and the typed ladder disposition;
- `env-lean/EnvLean/LiteralFibredDisposition.lean` — triangular-replacement
  discharge for `H` and `P`, exact six-constructor semantic relation,
  reflexive-transitive and equivalence-closure induction, all-degree
  cancellation and prism separation, and quotient-component injection;
- `experiments/exp127_literal_fibred_disposition.py` — the no-argument
  provenance, typed coverage, endpoint, mutation, formal, and source-hash
  gate;
- `theory-3.md`, `theorem-ledger-3.json`, `audit-6-coverage.md`, and
  `audit-6-reviews.json` — versioned integration surfaces; and
- this Work log.

## 1. Exact result

Let `H(S)` be the multiset of valences of syntactically active semantic
macrofaces of `S` whose valence is at least four.  Let `P(S)` be the same
multiset without the activity filter.  These inspect the original semantic
faces, not triangles of the tagged refinement `tau(S)`.

For the exact selected presentation

```text
M_total/post-audit5/defect-wallet-pilot/v3.1
9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de,
```

every spectrum-blind admitted typed one-step cell and every arbitrary finite
path preserves

```text
(Phi, H, P).
```

Consequently the literal geometric-kernel implication

```text
Phi(B)=Phi(B')  =>  B ~v3.1 B'
```

is false.  `Phi` remains sound on zigzag components, but the induced component
map is not injective.

## 2. Exhaustive selected-presentation audit

Work 111 correctly showed that a naked Work-79 `LocalSchema` can delete an
opaque face and that generic finite-AST well-formedness does not imply face
persistence.  Work 112 does not reverse that result.  It opens the selected
manifest chain

```text
v3.1 -> v3 -> v2 -> Work85
```

and defines a new typed sum accepting only these exact payloads:

| variant | registered slots | preservation reason |
|---|---:|---|
| Work-82 vertical | 4 | the semantic `FibreBase` is literal |
| retained v2 horizontal | 4 | fixed whole tetrahedra, no context closure |
| retained Work-85 structural | 2 | total label- and orientation-preserving cellular reindex |
| Work-109 zero Pachner | 4 | triangular changed disks, literal complement and common labels |
| Work-109 tetra reindex | 1 family | both whole endpoints are all-zero tetrahedra |
| Work-110 wallet compound | 6 | triangular selected disks, the same certified literal context |

The total is `21` slots: four vertical, fourteen directed horizontal, two old
structural rows, and one new structural family.  Raw Work-110 debt flips,
arbitrary Work-79 schemas, unlifted Work-86 occurrence rules, the unpromoted
`v3.2` extension, and fine `tau(S)` triangles are outside the tagged sum.

The ten contextual schema ASTs have exact source/target changed-face counts

```text
Z22: 2->2, 2->2
Z13/Z31: 1->3, 3->1
wallet: 9->13, 13->9, 13->13, 13->13, 13->9, 9->13,
```

and every one of those changed faces has exactly three recorded boundary
edges.  Admission of the six-way tagged sum tests only registry membership,
typed payload validity, and exact endpoints.  The wrapper does not inspect
cached `H`/`P` metadata or add endpoint equality guards.  Intrinsic registered
payload contracts remain unchanged: Work-109/110 payload validity already
includes its own exact `Phi` certificate.

Six separate family proof rows derive the corresponding semantic
decomposition: identity, triangular ground endpoints, a total face
permutation, or triangular replacement in a literal context.  The typed
occurrence certificates supply the fact absent from a generic Work-79 AST:
the complete complement and its common labels are literal.  Lean defines
exactly six semantic-shadow constructors and proves by cases that they
preserve both cutoff-four spectra.  This is an exact theorem about the
selected registry, not an instantiation of the rejected generic
`BoundedFacePersistence` premise.

One representative typed payload for every registry slot replays.  In
particular, the four vertical fixtures cover all four Work-82 move kinds and
the six wallet fixtures cover all forward and reverse compound directions.
Each step first passes `H/P`-blind wrapper admission and only then derives
`H/P` and revalidates `Phi` from its actual endpoint snapshots.  A self-resealed wrapper
with forged spectrum metadata remains admitted but fails certification, so
stored invariant metadata cannot act as an admission guard.

## 3. Countable cancellation moduli

For every integer `n>=0`, define

```text
K_n = G([+x_1^n, -x_1^n]).
```

The Work-80 constructor gives

```text
Phi(K_n)=0,
H(K_n)=(n+4,n+4),
H(G(empty))=().
```

Thus no `K_n` reaches literal empty.  If `m!=n`, then
`H(K_m)!=H(K_n)`, so `K_m` and `K_n` are also path-separated.  Lean forms the
genuine zigzag component type as the quotient by `Relation.EqvGen`, transports
`H` through relation, symmetry, reflexivity, and transitivity, and proves

```text
Nat -> pi0(Phi^{-1}(0)).
```

The executable panel at degrees `0,1,2,5,125` has spectra

```text
(4,4), (5,5), (6,6), (9,9), (129,129).
```

It audits the constructor.  It is not used to infer the universal quantifier.
Degree zero already supplies the decisive quadrilateral obstruction; the
Work-111 degree-125 witness is retained as a lineage check without its former
finite-bound premise.

## 4. Independent all-zero prism moduli

For every integer `n>=4`, let `P_n` be the oriented all-zero `n`-gonal prism.
It has

```text
V=2n, E=3n, F=n+2,
semantic triangles=0,
tau triangles=carrier tetrahedra=6n,
Phi=0, U=empty.
```

Its activity-filtered spectrum is empty, so `H` is deliberately not cited as
the obstruction.  The activity-free invariant is

```text
P(P_n)=sort(replicate(n,4) ++ [n,n]),
P(G(empty))=().
```

The multiset cardinality is `n+2`, proving pairwise injectivity.  Hence every
prism is separated from literal empty and from every prism with another side
count.  Positive near-miss tests matter: the excluded triangular prism
admits a Work-109 `Z13`, and splitting one cube side into two triangles admits
a Work-109 `Z22`.  A noncanonical Work-82 `1->4` refinement of the cube
carrier still preserves its semantic spectrum.

## 5. Typed ladder disposition

On the declared certified domain, forward projection, occurrence extraction,
coefficient collection, replay to `Phi`, and Work-86 occurrence
classification remain proved.  The reverse ladder now has the exact status:

```text
first non-unconditional arrow
  carrier-fibre connectivity B -> C(S)
  conditional on the named Work-82 external PL adapters;

first refuted arrow
  semantic-section reduction C(S) -> G(U(S))
  refuted for exact v3.1 by the all-zero prism family alone;
  cancellation is not evidence here because raw U retains its opposite pair;

all-four occurrence lift
  refuted because faithful cancellation is impossible in v3.1;
  factor swap, ordered occurrence swap, and birth remain individually open;

component classification by Phi
  refuted; the zero fibre has at least countably many literal components.
```

This locates a false original-category arrow before the proposed
Morse-localized construction.  The next stage may therefore classify the
localized category, but it cannot reflect that theorem back to literal
geometry without collapsing the proved polygonal moduli.

## 6. Verification and commitments

The focused gate completes

```text
exp127              129 PASS, 0 FAIL
inventory digest    700585696372cdab0413aa4fcd33e7f5ec53532cc14d114d294da861eeecf5ec
invariant digest    d2407eae9a64619f60d75ecd307bc60d1c9c17ce797212ba485057929bc920d5
component quotient  f1d3677faf7011c1cf9453294e0821f869f210f49dfc8771f4d600988e53d5e9
cancellation        210a3dd0039278b77c2ca61431c3ca79bcf3d27ba0927971465d369db5544830
prisms              e48ebf2d75827a2d83d7a5b7b43824321439e925a631b618f355ebbb123a7348
report               f39e9ee496a258ca3a6ff609aeadd84cf062559131b64bece206fc4e987762fb.
```

Normal execution and execution from fresh external Python, XDG, and temporary
cache roots both complete with `129 PASS, 0 FAIL` and the same digests.

Stable source commitments are

```text
production  ea5679c40307c7d8282fc9f41a56b33c617f814fdf67218446bdadab4c70aab5
Lean        04569992e7e7afb28a8da7a10a0e78dfee5f8908e9fbdb94adf8ca6c8b5f7668
exp127      4e4912ff6617f9fc287d06739e1234bf96a49d413375ec90a5ae647cef3306c0.
```

The gate attacks cutoff `3` and cutoff `5`, set-for-multiset collapse,
opposite-sign cancellation inside `H`, inactive `-1`, stale activity data,
fine-triangle confusion, changed quadrilateral faces, wrong tagged payloads,
double payloads, admission of arbitrary Work-79 or raw debt rows, a forged
spectrum wrapper that must remain raw-admitted but fail certification, removal
of the `EqvGen` quotient adapter, false active-prism evidence, and promotion of
either refuted ladder arrow back to open.

## 7. Retained boundary and next scope

Work 112 does not enumerate every literal component, construct paths in a
Morse localization, or prove a reflection theorem.  It supplies no exact
path complexity, arbitrary carrier transcript, coherence, convergence, or
finite derivation type.  The Work-82 arbitrary-carrier counit remains at its
named external seam.

Proceed to Work 113.  Construct the universal tree-cotree Morse certificate
and polynomially weighted critical normal object in an explicitly localized
category.  Its theorem must retain choices and comparison cells honestly and
must not identify localized equality with the now-refuted literal
connectivity relation.
