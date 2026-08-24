# Work 90 — Honest path and intermediate-size bounds

Status: complete and independently reviewed.

Work 90 quantifies the cost information actually available after the selected
Work-88 verdict `negative_for_M_total`.  The central conclusion is deliberately
logical rather than asymptotic: there is no valid *total* finite upper-bound
specification on all certified equal-`Phi` pairs for this presentation,
because such a specification must supply a path and the certified
`K0/G(empty)` pair has none.  This does not assign that pair infinite distance,
does not prove large distances inside connected components, and is not a
complexity lower bound.

For paths which Work 89 does certify, the module records exact request costs.
It also promotes one schema-uniform lower potential—carrier tetrahedron
count—and gives every other preregistered candidate an explicit disposition
and repair route.  Qualitative PL existence, closed-`S^3` bounds, flat output
growth, and proof-DAG sharing remain at their actual interfaces.

Artifacts:

- `apoly/kernel_bounds.py` — source pins, eight measure conventions, exact
  costs, no-total-bound consequence, potential campaign, PL audits, flat/DAG
  separations, and side-by-side bound summary;
- `env-lean/EnvLean/GeometricPathComplexity.lean` — the formal no-total-bound
  consequence, length-indexed bounded-change theorem, Lipschitz lower-bound
  lemma, and the four tetrahedron changes;
- `experiments/exp105_kernel_bounds.py` — independent calculations and
  freshly resealed scope attacks; and
- this Work log.

## 1. Frozen dependency and branch

`Work90SourceBinding` pins the final reviewed bytes of
`apoly/kernel_paths.py`, the exact public Work-89 API consumed here, the
Work-89 binding and frozen Work-85 presentation digests, and the selected
`negative_for_M_total` verdict.  It separately pins Work 66's
`apoly/complexity.py`, because the flat-output comparison is inherited from
that result and not from the concurrently developed Work 91.  A source edit,
missing public export, presentation change, or branch change fails closed.

The negative branch controls the upper-bound lane.  Work 90 does not run a
positive normalization branch after the classification has selected a
counterexample, and does not turn a breadth-first traversal into a global
bound.  The complete Work-87 `ONE_FOUR` graph is used only for the exact
supported requests inherited from Work 89.

## 2. Eight separate measures

`FrozenMeasureConvention` names exactly these eight families:

1. semantic cells, as the ordered triple `(vertices, edges, faces)`;
2. maximum semantic-face valence;
3. mesh-only boundary vertices;
4. current carrier tetrahedra;
5. semantic-label bit-size;
6. ordinary path length after deterministic proof-DAG unrolling;
7. coordinatewise maximum intermediate size; and
8. stored reachable proof-DAG nodes.

No weighted sum converts one coordinate into another.  Label size uses two
tag bits per constant label and two tag bits plus
`max(1, bit_length(atom_code+1))` for an atom.  Intermediate size retains the
cell triple, valence, mesh, tetrahedron, and label coordinates separately.
Proof-DAG reporting retains stored reachable nodes, stored ground-step nodes,
unrolled ground steps, and their sharing difference; a compressed proof is
not silently charged as its ordinary unrolling or vice versa.

`EndpointSize`, `MaximumIntermediateSizes`, and `ProofDAGSize` reconstruct
these values from the certified endpoint and path payloads.  Exact
`PathCostCertificate` records always have quantifier “one exact certified
request.”  Their upper value is the witnessed length, not a function on an
unbounded input class.

## 3. The selected branch has no valid total bound specification

`NoTotalUpperBoundCertificate` binds the Work-88 classification digest to the
Work-89 search-free obstruction for `K0/G(empty)`.  Its quantifier is every
certified equal-`Phi` pair in the exact frozen `M_total`.  A valid total
path-length, intermediate-size, or proof-DAG bound specification includes a
path witness for each pair.  Since the bound class contains the certified
equal-`Phi` disconnected pair, no such valid total specification is
inhabited.

All three numeric upper-function fields are therefore `None`, accompanied by
the same exact reason.  The record also freezes these nonpromotions as false:

```text
infinite-distance convention
connected distances are unbounded
complexity/asymptotic lower bound
polynomial-bound conclusion
failure for all presentations
settlement of inherited unrestricted connectivity
```

This matters: a total numeric function can of course be written down, but it
is not a valid path bound if the required path does not exist.  Conversely,
the failure of this all-pairs specification gives no growth theorem for pairs
which are connected.

Lean formalizes the same consequence.  `TotalFiniteUpperBounds` exposes the
three functions and, separately, the minimum validity obligation
`connectsEqualPhi`.  `noTotalFiniteUpperBounds` specializes that obligation to
the already formalized equal-`Phi` `K0/G(empty)` pair and contradicts
`no_frozenAggregatePath_K0_to_GEmpty`.

## 4. Exact supported request costs

Work 90 replays three Work-89 paths:

- the literal identity request, with exact global shortest length `0`;
- the first forward edge in the complete named `ONE_FOUR` universe, with
  exact induced shortest length `1`; and
- its reverse edge, also with exact induced shortest length `1`.

Only identity has a global shortest claim.  The two nonidentity results are
shortest in the named finite induced graph, not among paths whose
intermediates may leave it.  Every cost record has
`global_bound_claim = false` and `asymptotic_claim = false`.

The Work-89 sharing fixture is reported separately.  It contains three stored
reachable nodes, of which two are unique step leaves, while deterministic
unrolling produces three ground-step occurrences.  This proves a concrete
proof-syntax sharing distinction only.  It supplies no shortest-path,
arithmetic-circuit, extension-complexity, or path-bound theorem.

## 5. The promoted bounded-change potential

For a certified endpoint `B`, set

```text
V_T(B) = number of oriented tetrahedra in its current carrier state.
```

The four frozen vertical schemas change this integer by

```text
1->4 : +3     4->1 : -3     2->3 : +1     3->2 : -1.
```

These counts are read from the actual Work-82 schema rows.  They are
independent of the ground site; the frozen occurrences have empty label
substitution, identity whiskering, and no context generators.  Both
orientation-preserving whole-sphere structural reindex directions preserve
carrier cardinality, and the horizontal schema family is empty.  Thus every
admitted ground step changes `V_T` by at most the uniform constant `3`.

For every existing frozen path `p:s->t`, triangle induction gives

```text
abs(V_T(t) - V_T(s)) <= 3 * length(p),
```

and hence the conditional lower bound

```text
ceil(abs(V_T(t) - V_T(s)) / 3) <= length(p).
```

The displayed forward and reverse requests change tetrahedron count by three,
so this lower bound is one and agrees with their exact induced shortest
length.  The identity lower bound is zero.  No distance is assigned to the
disconnected pair.  Lean's generic `boundedChange_path_variation_le` and
`lipschitz_path_length_lower_bound` prove this scheme with natural ceiling
division for a length-indexed path.  The concrete
`tetrahedron_path_length_lower_bound_formula` rewrites it to the displayed
`(variation+3-1)/3` formula, and a formal regression proves that variations
one and two both round up to one.  Positivity of the step constant is explicit
so a conserved statistic with constant zero cannot be divided into a spurious
bound.

## 6. All five potential candidates

The candidate campaign retains every Audit-4 suggestion, including currently
unavailable directions.

| family | exact disposition | present reason | research route retained |
|---|---|---|---|
| torsion/gap coordinate | unavailable global endpoint map | the Work-83 bounded occurrence/interface quotient is not a natural integer map on every certified ball | construct a natural endpoint cochain and prove a uniform coboundary bound |
| face-isolation depth | unavailable schema-uniform proof | no canonical distinguished face or locality-independent update theorem exists | fix a radius and natural marking, then prove site/label/carrier-uniform change |
| zero-port distance | rejected scope mismatch | zero ports are constructor-relative, not canonically marked on arbitrary balls | build an `E_geom`/`M_v`-natural marking before measuring distance |
| tetrahedral complexity | promoted, constant `3` | all schema, substitution, and context cases are discharged | seek a different potential only for a stronger constant or restricted family |
| Newton/support statistics | conserved only, constant `0` | they are functions of exact conserved `Phi` | under a repaired horizontal family, test a local support-change statistic not determined by `Phi` |

This gives the discarded ideas real research surface without allowing analogy
or a bounded fixture to masquerade as a global potential.

## 7. External PL bounds and the flat-output boundary

The pinned Casali result supplies qualitative connectivity for finite
triangulations of one compact PL manifold agreeing literally on the boundary.
It supplies no effective search radius, path-length function, or
intermediate-size function.  Its decoration and exact frozen-presentation
translation therefore remain outside an effective Work-90 bound.

The pinned Mijatovic result is an explicit theorem in a closed `S^3` setting.
No discharged capping, fixed-boundary, decoration, size-convention, and move-
translation adapter carries it to these decorated boundary balls.  Work 90
records it as unavailable rather than applying an `S^3` formula to a different
domain.

From Work 66, the family
`p_n = product_i (1+x_i)` has flat active-face output size `2^n`, while its
displayed shared arithmetic DAG uses `0` operations at `n=0` and `2n-1`
operations for `n>0`.  This is an output-representation comparison.  Work 90
has no polynomial-size circuit-to-geometry encoder and no theorem that
compatible circuit rewrites correspond to frozen moves, so `2^n` is neither a
path-length nor an intermediate-size lower bound.  The result does not import
Work 91 back into its predecessor.

## 8. Side-by-side bound register

`BoundSummary` serializes the following without fitting regression data:

- no total all-equal-`Phi` upper specification, with the disconnected-pair
  reason;
- exact request upper costs `0` and `1` for supported identity/forward paths;
- no effective Casali or Mijatovic bound at the present adapter boundary;
- the all-ground-step tetrahedron lower formula with constant `3`;
- exact induced shortest lower values `1` in both edge directions; and
- the Work-66 exponential flat-output fact as a non-path row.

Every row stores its quantifier class, formula or explicit no-bound reason,
constant when applicable, effectiveness flag, and whether its statement is
global.  The summary fixes both polynomial path and polynomial intermediate-
size claims to false.

## 9. Adversarial gate and reproduction

Experiment 105 independently recomputes the four vertical count changes,
endpoint/intermediate tetrahedron values, exact path lengths, the flat
`2^n`/`2n-1` sample, external source hypotheses, repository phases, and Lean
surface.  Freshly resealed attacks reject:

- summing incomparable measure coordinates;
- a stale Work-89 source pin;
- calling disconnectedness a complexity lower bound;
- supplying a number without the missing path;
- promoting induced BFS shortestness or an exact request cost globally;
- omitting substitution coverage or forging tetrahedron constant `2`;
- promoting a zero-change conserved statistic;
- applying the undischarged `S^3` adapter;
- importing flat output growth as move distance or as a Work-91 result;
- equating stored DAG size with unrolled path size; and
- fitting regression data as an asymptotic theorem.

The deterministic no-argument command is

```text
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-work90-exp105 \
  python experiments/exp105_kernel_bounds.py
```

The focused formal command is

```text
./lean-env.sh lake build EnvLean.GeometricPathComplexity
```

Implementation checkpoint:

```text
Python compile:                     PASS
focused Lean module:                PASS, 8714 jobs
exp105 exact gate:                  PASS, 82 PASS / 0 FAIL
independent review:                 PASS (hash-bound; no remaining blocker)
```

The independent review rebuilt the complete 468-state/432-edge `ONE_FOUR`
census and all eight size coordinates, recovered exact request costs
`0,1,1`, and verified the schema changes `+3,-3,+1,-1`.  It rejected the
first formal lower-bound interface because that interface justified only a
floor-shaped witness; the repaired Lean surface proves the actual natural
ceiling bound and includes remainder-one and remainder-two regressions.  A
separate reachable DAG with nine stored nodes, two unique leaves, and 128
unrolled steps confirmed that ordinary path cost charges the complete
unrolling.  Fresh attacks on source pins, mixed measures, substitutions,
external PL adapters, asymptotic promotion, flat-output conflation, and the
selected-branch total-bound scope all failed closed.

## 10. Exact conclusion and nonclaims

Work 90 establishes one honest global schema-uniform lower-potential theorem
and exact costs for the supported Work-89 identity/`ONE_FOUR` requests.  On
the upper side it establishes that no valid total finite bound specification
can cover all certified equal-`Phi` pairs of the selected disconnected
presentation.  It does not establish unbounded connected distance, a global
shortest path outside the named induced universe, a polynomial or
superpolynomial path bound, an effective decorated-ball PL bound, a circuit
or extension-complexity theorem, a Work-91 PIT reduction, or inherited
unrestricted evaluation connectivity.

<!-- audit4-review-v1
{"accepted_disposition":"refuted-total-bound-specification","accepted_scope":"no total path-bound specification can cover the disconnected equal-Phi pair","accepted_statuses":[{"id":"geometry.kernel-path-complexity","status":"refuted"}],"artifacts":[{"path":"apoly/kernel_bounds.py","sha256":"faafc924c397cc1099491523f7d8e4eeb2ad49d503e370a716c86614d1621b04"},{"path":"env-lean/EnvLean/GeometricPathComplexity.lean","sha256":"a209da6cf78b1e37b66874acddb542c0a63e9e3afec310e5f6f018443b9b1d81"},{"path":"experiments/exp105_kernel_bounds.py","sha256":"87bcc022cf346d0c518a5381516b34de8c16344a2a3aef6a88afb13bf4a0146f"},{"path":"work-90.md","sha256":"38a48fe209b17130e4cb98ebc4fe17cf551322dfba633bdbfb26b3a2cc4f9e10"}],"attacks":[{"control":"assign infinite distance","description":"Reconstructed rederive dimensions and one bound from definitions; the registered mathematical control 'assign infinite distance' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true}],"bundle_sha256":"355b772d6d0ff0f9733d7ca95b400726e051c142b04666164af67f75fa7f1463","findings":["The exact refuted-total-bound-specification disposition, ordered stable-ID statuses, and Work-90 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"38a48fe209b17130e4cb98ebc4fe17cf551322dfba633bdbfb26b3a2cc4f9e10","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":82,"gate":"audit4.exp105","passed":true,"stdout":"Experiment 105 complete: 82 PASS, 0 FAIL\n","stdout_sha256":"8f90811b2c7a24da861b890bde6e543f0764b1f37f0eaeac82d967eb266e1cf4"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:11Z","reviewer":"/root","schema":"audit4-review-v1","work":90}
-->
