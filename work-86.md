# Work 86 — Structural normalization and algebraic lifting

Status: complete and independently reviewed.

Work 86 reaches the negative exit allowed by Audit 4, but it also closes the
algebraic occurrence problem completely.  The finite occurrence schemas give
an exact coefficient normal form and decide occurrence connectivity.  They do
not lift through the frozen Work-85 geometric presentation, because Work 85
selected no horizontal generator.  The first failed geometric induction base
is serialized as an exact counterexample candidate for Work 87.

Artifacts:

- `apoly/geometric_normalization.py` — ordered occurrence syntax, replayable
  normalization/connectivity certificates, the frozen-move invariant,
  Work-82 relative wrapper, and exact obstruction family;
- `env-lean/EnvLean/GeometricKernelReduction.lean` — universal occurrence
  classification, canonical coefficient normal form, polynomial replay, and
  the exact raw-boundary obstruction;
- `experiments/exp101_geometric_normalization.py` — independent coefficient,
  semantic, carrier, presentation, mutation, and repository gate; and
- this Work log.

The Python construction and Lean theorem are deliberately parallel evidence.
Lean proves the occurrence classification for arbitrary finite lists using
the same four literal local constructors, then proves the geometric exit on
raw arithmetic boundaries.  It does not manufacture the boundary projection
missing from the abstract Work-82 carrier syntax.  The geometric ledger exit
is the exact frozen-presentation counterexample below.

## 1. Honest exit from the frozen input

The input is the final Work-85 presentation with digest

```text
9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8.
```

Its selected horizontal family is empty, so `M_total = M_v`: four guarded
interior bistellar schemas change only a certified carrier over one literal
semantic boundary.  Its unconditional equation theory `E_geom` contains only
the forward and reverse orientation-preserving label-preserving reindexings.
The exact Work-85 disposition remains 18 candidates split into 16
obstructed/excluded rows and two conditional/structural-only wallet rows; the
wallet rows are not selected generators or unconditional equations.

That frozen shape precludes the originally hoped-for universal reduction.
The strongest honest Work-86 result is therefore the following split:

1. complete algebraic classification of ordered signed occurrence words;
2. the existing Work-82 conditional reduction inside one literal semantic
   carrier fibre; and
3. a primitive semantic invariant refuting universal normalization by the
   frozen `M_total`.

This is stronger than merely reporting a missing construction lemma.  The
first requested induction obligation is false for the selected presentation.

## 2. Finite occurrence schemas and canonical normal form

An `OrderedSignedOccurrence` retains sign and the literal order of its atom
factors.  An `OccurrenceWord` retains the literal order and multiplicity of
occurrences.  Its exact coefficient table sorts the atom tuple of each
monomial, sums integer signs, and deletes only zero coefficients.  It never
reduces multiplicity to support and never asks SymPy equality to stand in for
a rewrite transcript.

There are exactly four local rule kinds:

```text
adjacent-factor-swap
adjacent-occurrence-swap
opposite-pair-cancellation
opposite-pair-birth
```

The normalizer compiles a word in three finite phases.  It bubble-sorts the
factors within every occurrence, bubble-sorts the resulting signed
occurrences by monomial and sign, and cancels adjacent opposite pairs.  The
output contains `abs(c_m)` copies of each monomial `m`, all with the sign of
its nonzero coefficient `c_m`.  Every step stores its exact source, target,
word position, and, for a factor swap, factor position.  Replay independently
checks adjacency, literal endpoint replacement, and coefficient-table
preservation.

For two words with equal coefficient tables, normalize both and concatenate
the left normalization path with the literal inverse of the right path.  For
unequal tables, coefficient preservation is a separating invariant.  Thus the
executable classification is precisely

```text
OccurrenceConnected(a,b) iff collect(a) = collect(b).
```

This covers empty words, constants, repeated variables, arbitrary integer
coefficients represented by repeated occurrences, and unbounded finite
degrees.  The independent gate exercises coefficient 24 after cancellation
and a reversed degree-37 monomial, beyond the historical bounded catalogues.
A whole-list permutation, target-aware extraction, same-sign cancellation,
or a nonadjacent swap is not one of the four schemas.

The formal theorem

```text
occurrenceConnected_iff_collectCoefficients_eq
```

uses a genuine strong induction.  A zero-collected nonempty word has an
opposite-sign occurrence with the same commutative monomial in its tail; all
factor permutations are compiled through adjacent factor swaps, that exact
atom list is moved adjacent through occurrence swaps, the literal pair is
cancelled, and the proof recurses on a shorter word.  Cancel/birth never use a
whole-monomial equality macro.  The formal `normalize` sorts atom lists and
finite coefficient support and expands each nonzero coefficient into
same-sign copies; `normalize_path` follows from the universal theorem.  A
separate `Finsupp.lift` theorem replays this coefficient normal form into the
original commutative semantic polynomial.

## 3. Frozen geometric invariant

For a Work-80 semantic sphere, the implementation records:

- the vertex-label multiset;
- the label-incidence multiset across all oriented macroface cycles;
- the face-valence multiset; and
- exact vertex, edge, and face counts.

Every selected Work-82 vertical move fixes the entire semantic sphere
literally.  Every `E_geom` equation has an explicit total vertex bijection
whose verifier requires the source and target labels to agree.  Therefore
every frozen-`M_total` path preserves the constant-incidence profile

```text
(number of zero face incidences,
 number of one face incidences,
 number of negative-one face incidences).
```

The invariant theorem is bound to the complete final Work-85 digest, the four
exact vertical identifiers, the empty horizontal identifier tuple, the two
exact structural identifiers, the Work-84 candidate digest, the empty
horizontal digest, and the exact 18/16/2/4/2 census.  It also derives the
source and target face-label incidence table separately for each `E_geom` row
and requires literal equality, rather than relying only on a vertex-label
multiset or an indirect structural verifier.  Substituting the earlier
candidate digest, duplicating an incidence row, or deleting either structural
direction invalidates the certificate.

Lean states the invariant on a separate raw-boundary relation generated by
literal-boundary vertical equality and oriented label-preserving vertex/face
renaming.  This relation is sufficient to prove path-profile preservation and
the exact no-path theorem for the literal Python-parity `K0` and
`canonicalZeroBoundary`.  Because `Work82CarrierSyntaxRealization` currently
replays only semantic polynomials and has no raw-boundary projection, the Lean
file links the final computad only through the proved counts `M_h=0` and
`M_v=4`; it does not advertise an unconditional generic final-computad
boundary theorem.  Such a theorem would require a separately reviewed
boundary-faithful realization adapter.

This invariant is deliberately elementary.  It is strong enough to refute
the requested claim without importing a recognition heuristic, a bounded
search result, or a value-only endpoint comparison.

The resulting classification ladder has two separately checked strict
converses:

```text
frozen-M_total connectivity
  => same literal semantic boundary up to permitted reindexing
  => same U
  => same Phi.
```

The first implication uses that vertical moves fix the semantic sphere and
that each `E_geom` row explicitly preserves its occurrence bag.  Work 80 gives
`collect(U(B)) = Phi(B)` for the last implication.  The converse from same `U`
to connectivity is false by `K0` versus `G(empty)` below.  The converse from
same `Phi` to same `U` is false by the cancellation family: its source has the
literal pair `[+x_1^n,-x_1^n]`, while its target has empty `U`.  These are two
distinct strictness witnesses, not an unsupported claim that every semantic
boundary invariant is complete.

## 4. Smallest failed induction obligation

Let `K0` be the canonical cone over the oriented tetrahedral semantic sphere
whose four semantic vertices are all labelled zero.  Its faces are literally

```text
(1,2,3), (0,3,2), (0,1,3), (0,2,1).
```

All four face products vanish, hence

```text
U(K0)   = empty,
Phi(K0) = 0.
```

The requested target is not chosen after looking for a separator: it is
literally `G(U(K0)) = G(empty)`, the Work-80 occurrence section endpoint.  It
also has empty `U` and zero `Phi`.  Both endpoints have exact shape

```text
(semantic vertices, edges, faces, tau triangles, carrier tetrahedra)
= (4, 6, 4, 12, 12).
```

Their constant-incidence profiles differ:

```text
K0:          (12, 0, 0),
G(empty):     (6, 6, 0).
```

They are not oriented label-preserving cellularly isomorphic.  Both retain
exact Work-80 canonical-cone evidence and independently replayable Work-82
canonical fibre certificates.  Work 82 intentionally normalizes carrier
construction provenance to `DIRECT` when forming a fibre base, so the
certificate compares the rebuilt literal semantic sphere at that seam while
separately checking the exact endpoint snapshot and exact fibre object.

The failed obligation is stored verbatim as

```text
EMPTY_OCCURRENCE_BASE:
U(B)=empty does not imply frozen-M_total connectivity to G(empty).
```

This `K0` witness refutes the universal assertion that
`Path_Mtotal(B,G(U(B)))` holds for every certified arithmetic macroball `B`.
It does not assert failure for every `B`.  It also shows why occurrence
cancellation cannot simply be called as a geometric macro.

## 5. Parametric cancellation family

For each tested nonnegative degree `n`, the implementation additionally
constructs

```text
K_n = G([+x_1^n, -x_1^n]),
L   = G(empty).
```

They have equal zero `Phi`, but distinct semantic invariants and no oriented
label-preserving isomorphism.  The exact `K_n` shape is independently checked
against

```text
vertices             = 2n + 7,
edges                 = 4n + 13,
faces                 = 2n + 8,
tau triangles         = 8n + 26,
carrier tetrahedra    = 8n + 26.
```

The frozen panel uses `n = 0, 1, 2, 4, 10, 37`.  Each member has its own digest
over the primitive source/target snapshots, invariants, and shapes.  This
family certificate additionally stores and replays the complete frozen-total
invariant theorem and binds its exact `M_total` digest in the family digest.
It is supplied to Work 87 as escalating independent-test input; Work 86 does
not infer from six members a theorem about all repaired presentations.

## 6. The retained Work-82 positive theorem

The `SameFibreReduction` wrapper calls the existing Work-82
`canonical_relative_reduction`.  It checks that the source and `C(S)` have the
same literal encoded `tau(S)` boundary, retains all nine source-adapter
replays, and returns a `RelativePachnerAdapter`.  It does not manufacture an
explicit Pachner path.

The conclusion remains conditional on the pinned Casali/Pachner imports and
applies only inside one fixed semantic fibre.  This is the exact positive
carrier theorem that survives the geometric-normalization failure.

## 7. Independent attack surface

The no-argument gate reconstructs the coefficient table without production
normalization helpers and attacks:

- factor, occurrence, cancellation, and birth steps separately;
- constants, repeated variables, large coefficients, zero, and degree 37;
- a same-sign cancellation and a forged nonadjacent permutation;
- an equality or inequality advertised without its typed path/separator;
- omission of a vertical or structural identifier;
- replacement of the final `M_total` digest by the Work-84 candidate digest;
- independent face-product, occurrence, incidence-profile, shape, and
  oriented-map calculations for the minimal pair;
- mutation of a semantic zero label to one;
- replacement of the requested `G(U(B))` endpoint by another equal-value
  endpoint;
- exact Work-82 fibre and nine-predicate adapter replay;
- stale degrees and reordered cancellation-family members;
- foreign objects, unhashable lists, malformed nested profiles, and malformed
  primitive snapshots injected into public certificate fields;
- repository phase, recursive immutability, and nonclaim boundaries.

Public verifiers perform exact outer and nested type checks before cached or
dependent calls, so malformed frozen replacements return `False` rather than
raising.  All failures are exact and deterministic.  There is no random
sampling, floating arithmetic, timed search, hash-only endpoint acceptance,
or Boolean proof alias.

## 8. Ledger disposition and formal boundary

Independent review moved `geometry.kernel-reduction` from open to machine
`refuted` / Markdown `counterexample`.  Its evidence is the complete
positive occurrence classifier together with the exact failure of the
geometric universal reduction under the frozen presentation.  No new stable
identifier is needed for the internal occurrence lemma, so the 103-record
ledger order remains unchanged.

The intended statement is narrow: the frozen Work-85 `M_total` does not
generate this equal-`Phi` pair.  Work 86 does not refute every finite local
presentation, does not prove an all-locality diagonal theorem, and does not
promote an algebraic normal form to a geometric path.

## 9. Reproduction

The focused command is:

```text
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-work86-exp101 \
  python experiments/exp101_geometric_normalization.py
```

The Work-85 gate and relevant Work-80/82 predecessor gates should also replay.
The formal focused command is:

```text
./lean-env.sh lake env lean EnvLean/GeometricKernelReduction.lean
```

The final Python gate and formal results are:

```text
exp101:                            108 PASS, 0 FAIL
focused GeometricKernelReduction: PASS
aggregate EnvLean build:          PASS (8,736 jobs)
```

The live manifest, obstruction, family, and artifact digests are emitted by
the gate and supplied to the independent reviewer.  They are not embedded in
this Work log because the experiment hashes this file; keeping them external
makes the manifest self-reference safe.  The formal review independently
checked all four local constructors, the universal quantifiers, literal K0
parity, raw-boundary scope, exact final schema counts, standard axiom
dependencies, and the focused and aggregate builds.

## 10. Exact conclusion and nonclaims

The algebraic occurrence relation is classified completely by its exact
coefficient table.  The universal geometric normalization is refuted at its
empty-occurrence base by two exact certified macroballs with the same `U`, the
same `Phi`, and different frozen-move invariants.

In particular:

- occurrence connectivity is not geometric connectivity;
- the result does not refute every finite local presentation;
- it does not promote either conditional correction-wallet template;
- it supplies no path-length, intermediate-size, or runtime bound;
- it does not discharge Work-80 formal zero-port coverage;
- it does not infer a raw-boundary projection from the abstract Work-82
  carrier syntax or claim an unconditional final-computad profile theorem;
  and
- any repaired collar or promoted horizontal generator requires a new
  presentation digest and a fresh review.

The recommended next scope is Work 87: consume the serialized minimal witness
and parametric cancellation family independently, reconstruct the invariant
without calling the Work-86 verifier, and escalate detector/falsifier searches
against the exact final Work-85 digest before Work 88 issues the branch-total
finite-generation verdict.

<!-- audit4-review-v1
{"accepted_disposition":"refuted-universal-normalization","accepted_scope":"K0 refutes B~G(U(B)) for the exact frozen M_total","accepted_statuses":[{"id":"geometry.kernel-reduction","status":"refuted"}],"artifacts":[{"path":"apoly/geometric_normalization.py","sha256":"8e63d9cd1459ef9ceadb9905d14581a88c6b6e96d29d37df71f5ef1c447f1fb9"},{"path":"env-lean/EnvLean/GeometricKernelReduction.lean","sha256":"ffa48b8c36e32cc8c4e0f766d4cdef36162eb454ec9833991782cb2cd0756ffd"},{"path":"experiments/exp101_geometric_normalization.py","sha256":"7983e118c22770f3ee5367b37f78ec63e42471307cda511a15b6952f12bc14ac"},{"path":"work-86.md","sha256":"15627adb869f33c20bb7b853a0970e880f3306366974b6df3b4e89b503673d0f"}],"attacks":[{"control":"cancel semantically before occurrence normalization","description":"Reconstructed check the induction on padded and symbolic fixtures; the registered implementation control 'cancel semantically before occurrence normalization' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"9d48998b4b7cfd5005a968ca47188f5efbc58088c2b7cd855c545f7988de951f","findings":["The exact refuted-universal-normalization disposition, ordered stable-ID statuses, and Work-86 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"15627adb869f33c20bb7b853a0970e880f3306366974b6df3b4e89b503673d0f","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":108,"gate":"audit4.exp101","passed":true,"stdout":"Experiment 101 complete: 108 PASS, 0 FAIL\n","stdout_sha256":"92d00c455a47265f7a7ea3e521cb90dc48df20e8577dd9d14406dbefa431fb9d"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:07Z","reviewer":"/root","schema":"audit4-review-v1","work":86}
-->
