# Work 91 — circuit-to-geometry boundary and the PIT shadow

Status: complete and independently reviewed.

Work 91 closes the literal circuit-to-geometry question in the negative and
opens a separately typed succinct syntax only as a prototype.  For

```text
p_n = product_i (1+x_i),
```

the supplied positive shared DAG has `2n-1` operation nodes and `3n`
reachable typed node records for `n>0`.  Every ordinary Work-80 macroball with
the same literal semantic-face evaluator has at least `2^n` active semantic
macrofaces.  Lean proves that `2^n` eventually exceeds
`C * (3n)^d` for arbitrary fixed natural `C,d`; hence there is no
polynomial-output encoder into the unchanged flat target under the declared
size contract.  This is not a general circuit lower bound, not an
extension-complexity lower bound, and not an unconditional PIT reduction.

Artifacts:

- `apoly/circuit_geometry.py` — typed encoder obligations, immutable shared
  circuit semantics, exact forgetful expansion, size maps, the flat boundary,
  and conditional PIT records;
- `env-lean/EnvLean/CircuitGeometryBoundary.lean` — the universal all-`n`
  active-face and no-polynomial-output proof;
- `experiments/exp106_circuit_geometry.py` — deterministic exact replay and
  adversarial gate; and
- this work record.

The implementation reuses Work 66's `apoly/complexity.py` and Work 74's
`apoly/circuit_polyhedra.py` directly.  It does not duplicate their cube,
circuit, positive-syntax, Newton, extended-formulation, or fanout-sharing
results.

## 1. The typed encoder contract

The source and target are different declared types:

```text
source: Work74 positive binary ADD/MUL arithmetic DAG
target: Work80 Macroball with literal semantic macrofaces
```

The source encoding measure is the number of reachable typed node records.
The target output measure is the number of active semantic macrofaces.  The
operation-node count is retained as a second source measure for the displayed
`2n-1` comparison, but it is not silently substituted for encoded size.

An encoder must discharge five separate obligations:

1. a total typed map on every validated positive source circuit;
2. polynomial construction time in reachable typed node records;
3. polynomial output active-face count in that same source measure;
4. exact evaluator commutation in `ZZ[X]`; and
5. compatibility with one explicitly declared target move relation.

Python stores these as five `EncoderRequirementSpec` values carrying their
source type, target type, and applicable size measures.  Lean's
`FlatCubeEncoder` separately stores its output family, evaluator square,
construction-time proposition, and move-compatibility proposition.
`PolynomialOutputBound` stores fixed `C,d` and the exact inequality

```text
activeFaces(encode(p_n)) <= C * cubeCircuitNodes(n)^d.
```

Construction time and move compatibility are genuine requirements of the
full encoder contract, but they are not needed for the contradiction: the
evaluator square and output-size field already conflict on the displayed
family.

## 2. Exact flat active-face lower bound

The ordinary Work-80 evaluator is a sum over semantic macrofaces.  Every
active face has atomic labels, `1`, and `-1`, so it contributes one signed
monomial occurrence.  Inactive faces contain a literal zero and contribute
nothing.  Therefore the number of active semantic faces bounds the
coefficient `l1` norm from below.

For `p_n`, distributivity gives one distinct squarefree monomial for every
subset of the `n` variables, each with coefficient `+1`.  Thus

```text
coefficient-l1(p_n) = support(p_n) = 2^n,
active semantic faces of every flat target for p_n >= 2^n.
```

`CarrierSignature.cube_activeFaces_lower_bound` is the universal signed-face
argument from Work 66.  Work 91 does not infer universality from the bounded
Python table.  Its Python `certify_flat_cube_lower_bound` is a per-object
replay against a genuine Work-80 `Macroball`; the all-`n` quantifier lives in
Lean.

The atom namespaces are explicit.  Circuit payloads use `x0,x1,...`, Work-80
atomic labels evaluate to `x_1,x_2,...`, and `CircuitMacroball.atom_map` is the
only bridge.  The gate checks the evaluator square after crossing that map.

## 3. The all-n no-small-encoder theorem

The displayed Work-66 DAG shares one constant leaf.  For `n>0` it has:

```text
n variable leaves + one constant leaf + n ADD + (n-1) MUL,
operation nodes       = 2n-1,
reachable node records = 3n.
```

At `n=0`, the circuit is the one constant leaf with zero operations.  Lean
freezes these conventions as `cubeCircuitOperations` and
`cubeCircuitNodes`.

The theorem

```text
exists_two_pow_gt_cubeNodePolynomial (C d : Nat) :
  exists n > 0, C * (3*n)^d < 2^n
```

is derived from Mathlib's theorem that every fixed power is little-o of
`2^n`.  It is not regression fitting and does not search for a cutoff.  The
main theorem

```text
no_polynomial_output_encoder (encoder : FlatCubeEncoder) :
  not Nonempty (PolynomialOutputBound encoder)
```

combines that strict inequality, evaluator commutation, and the universal
flat active-face lower bound.  Consequently no encoder satisfying all five
requirements exists for the unchanged target and the declared size maps.

Python's `search_growth_witness` is deliberately weaker.  It can exhibit an
exact separating `n` for chosen `C,d`, but cutoff exhaustion returns
`GrowthSearchUnknown` with the statement that a finite cutoff is not a
polynomial bound.  No bounded row is promoted to the asymptotic theorem.

## 4. Separately typed `CircuitMacroball`

The positive direction changes syntax rather than pretending the flat target
is succinct.  `CircuitMacroball` carries:

- an immutable, densely reindexed `SharedCircuitDAG`;
- a disjoint domain tag for positive ADD/MUL syntax or integer PIT syntax;
- one injective ordered variable-to-Work-80-atom map; and
- an exact shared-DAG evaluator.

It is intentionally not a subclass of `Macroball`.  An ordinary Work-80
macroball carries a literal polygonal semantic sphere, while the prototype
carries one shared semantic DAG.  There are currently no declared local
circuit moves, carrier moves, or sound geometric lifts on this enriched type.

The exact forgetful map is

```text
CircuitMacroball
  -> expand every integer coefficient into unit signed occurrences
  -> Work80.G(occurrences)
  -> ordinary Work80 Macroball.
```

Every coefficient multiplicity is materialized and charged.  The
`ForgetfulMacroballCertificate` records source operations, source node
records, expanded active occurrences, total/inactive semantic faces, mesh
triangles, carrier tetrahedra, evaluator commutation, and the exact
`U(G(a))=a` occurrence square.  For the displayed family the expansion count
is exactly `2^n`; sharing is never charged as constant.

The integer-PIT domain is separate from the positive encoder domain.  For
example `x + (-x)` is rejected as a positive source, but its signed
`CircuitMacroball` forgets to the zero occurrence bag and the canonical
Work-80 zero macroball.  Coefficient `2` becomes two positive occurrences and
coefficient `-1` becomes one negative occurrence.  These examples test the
forgetful map; they do not extend the positive no-encoder theorem to a general
circuit theorem.

Until sound lifted moves are supplied, enriched connectivity, carrier moves,
and `UAPoly` are all recorded as `conditional/unavailable`.

## 5. Exact implemented size maps

The bounded table is a replay surface for the universal formulas and for the
implemented maps.  It is not their proof.

| `n` | circuit operations | reachable node records | flat expansion / lower bound | recursive EF inequalities | recursive EF equations |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 3 | 2 | 2 | 4 |
| 2 | 3 | 6 | 4 | 4 | 16 |
| 3 | 5 | 9 | 8 | 6 | 36 |
| 4 | 7 | 12 | 16 | 8 | 64 |
| 5 | 9 | 15 | 32 | 10 | 100 |
| 6 | 11 | 18 | 64 | 12 | 144 |
| 7 | 13 | 21 | 128 | 14 | 196 |
| 8 | 15 | 24 | 256 | 16 | 256 |

Only two cross-type comparisons are admitted:

1. the exact Work-91 coefficient-expansion/`G` map compares shared circuit
   operations or node records with literal active faces; and
2. Work 74's exact unrolled positive-circuit construction compares circuit
   syntax with recursive EF inequalities and separately records equations.

No map from `CircuitMacroball` into the project's proof-DAG syntax has been
constructed, so no proof-DAG size comparison is available.  The Work-74
three-dimensional fanout control is replayed: naively identifying a shared
Minkowski lift yields three projected vertices instead of seven and loses
four.  Thus a shared DAG is not silently treated as a valid shared extended
formulation.  At `n=3`, the visible measures are five circuit operations, six
EF inequalities, 36 EF equations, and eight flat active faces; they are not
one invariant in four notations.

## 6. The exact PIT conditional

Work 74 already proves a linear syntactic interreduction between arithmetic
circuit PIT and scalar evaluator-kernel equality.  Work 91 does not turn that
scalar fact into geometric connectivity.  `PITConnectivityBoundary` activates
only under all six supplied hypotheses:

1. a typed polynomial-size encoder for integer PIT circuits;
2. exact evaluator commutation;
3. sound lifted target moves;
4. kernel completeness of target connectivity;
5. a polynomial encoded-object bound; and
6. a polynomial connectivity-certificate bound with polynomial verification.

Only under those assumptions does the record state that PIT maps to geometric
connectivity and that yes-instances have polynomially bounded verifiable
paths.  The default record has none of the six geometric premises and is
inactive.  Removing any one premise keeps it inactive.  Supplying six Boolean
hypotheses constructs a conditional conclusion, not evidence that the project
has proved those hypotheses.

In particular this is not an unconditional PIT reduction, not a claim that
PIT is hard, and not a deterministic polynomial-time PIT algorithm.

## 7. Lean proof surface

`CircuitGeometryBoundary.lean` exports:

```text
cubeCircuitNodes
cubeCircuitOperations
cubeCircuitNodes_eq
cubeCircuitOperations_eq
FlatCubeEncoder
PolynomialOutputBound
exists_two_pow_gt_cubeNodePolynomial
no_polynomial_output_encoder
CircuitMacroballBoundary
PITConnectivityPremises
pit_connectivity_only_under_all_premises
```

The proof file imports Work 66's `CarrierSignature` theorem rather than
restating its coefficient argument.  It contains no `sorry`, `admit`, or
custom axiom declaration.  The `CircuitMacroballBoundary` and PIT structures
are boundaries, not fabricated move or completeness proofs.

## 8. Adversarial controls

Experiment 106 attacks at least:

- raw operation and face counts juxtaposed without the exact forgetful map;
- a shared DAG whose exponential coefficient expansion is charged as one;
- a naive shared Minkowski lift that loses four Newton vertices;
- cancellation, zero constants, or negative constants entering the positive
  source type;
- Boolean, floating, forward-reference, malformed-arity, and payload/reference
  corruption at the shared-DAG boundary;
- missing, reordered, or duplicated variable-to-atom maps;
- an unrelated active-face count or lower-bound dimension spliced into a
  certificate;
- a finite growth cutoff advertised as an asymptotic theorem;
- equations hidden behind Work 74's inequality-only EF convention;
- an unavailable proof-DAG comparison advertised as implemented;
- a partial PIT premise set advertised as a reduction; and
- enriched connectivity or `UAPoly` advertised without sound lifted moves.

All arithmetic is exact.  No random seed, floating fallback, timeout result,
or sampled identity is accepted.

## 9. Reproduction

Run the Python gate in Environment A, with its Sage executables on `PATH`:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp106-pycache \
  python -u experiments/exp106_circuit_geometry.py
```

Compile the Lean surface in the pinned Lean environment:

```bash
cd env-lean
lake env lean EnvLean/CircuitGeometryBoundary.lean
lake env lean EnvLean.lean
```

The frozen gate passes 129 exact checks and prints a canonical manifest digest
plus all four artifact hashes.  It pins the production module at
`aeb8a55e6c220710b5387fff05b3522b680fbdc99cebb321de78d588787cef5f`
and the Lean file at
`1094e9e50c7168ca5cf2cd9984d13d8a981bd45a278d89624156580de79f0354`.

The final `#print axioms` audit reports:

```text
cubeCircuitOperations_eq:
  [propext, Quot.sound]
exists_two_pow_gt_cubeNodePolynomial:
  [propext, Classical.choice, Quot.sound]
no_polynomial_output_encoder:
  [propext, Classical.choice, Quot.sound]
pit_connectivity_only_under_all_premises:
  []
```

These are Mathlib's standard quotient/extensionality/choice dependencies; no
custom axiom declaration is present.

Independent review reconstructed the coefficient-`l1` active-face lower
bound, the `2n-1` operation and `3n` reachable-record counts, Lean's
all-polynomial domination theorem, the charged flat expansion, the exact
Work-66/74 source adapters, and every premise of the conditional PIT boundary.
It also attacked nonpositive circuits, malformed shared DAGs, fanout and
Minkowski accounting, the unavailable proof-DAG comparison, and partial PIT
premise sets with fresh exact substitutions.  The hash-bound disposition was
PASS with no blocker.

## 10. Exact nonclaims

Work 91 does not prove:

- a lower bound for general arithmetic circuits;
- operation-minimality of the supplied `2n-1` DAG;
- an extension-complexity lower bound or equality with a circuit measure;
- a proof-DAG compression theorem;
- sound local circuit moves or geometric lifts for `CircuitMacroball`;
- connectivity, carrier moves, or `UAPoly` for the enriched syntax;
- a polynomial bound on ordinary geometric paths;
- an unconditional reduction from PIT to geometric connectivity;
- a deterministic polynomial-time PIT algorithm; or
- a PIT or geometric-connectivity hardness theorem.

<!-- audit4-review-v1
{"accepted_disposition":"refuted-flat-polynomial-output","accepted_scope":"the positive cube family defeats polynomial output in unchanged flat face syntax","accepted_statuses":[{"id":"geometry.circuit-encoder","status":"refuted"}],"artifacts":[{"path":"apoly/circuit_geometry.py","sha256":"aeb8a55e6c220710b5387fff05b3522b680fbdc99cebb321de78d588787cef5f"},{"path":"env-lean/EnvLean/CircuitGeometryBoundary.lean","sha256":"1094e9e50c7168ca5cf2cd9984d13d8a981bd45a278d89624156580de79f0354"},{"path":"experiments/exp106_circuit_geometry.py","sha256":"5247e29ca4c51b23eec6462f860bb529e8e664925d201cdd2e2e8fb1dce6e388"},{"path":"work-91.md","sha256":"2464cd5a8cf7e282943c34f3493f29b8d706dd947336542a3a69465bbc047c99"}],"attacks":[{"control":"change the source/target size measure","description":"Reconstructed prove the flat lower bound independently; the registered mathematical control 'change the source/target size measure' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true}],"bundle_sha256":"98e4f62b73de21df9325db8bffce18d4aa2fce1468bf5ee836288115badff190","findings":["The exact refuted-flat-polynomial-output disposition, ordered stable-ID statuses, and Work-91 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"2464cd5a8cf7e282943c34f3493f29b8d706dd947336542a3a69465bbc047c99","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":129,"gate":"audit4.exp106","passed":true,"stdout":"Experiment 106 complete: 129 PASS, 0 FAIL\n","stdout_sha256":"24fa8477235204715c84320be9cd8eca5b55332db902dbbd87ece582af4204e6"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:12Z","reviewer":"/root","schema":"audit4-review-v1","work":91}
-->
