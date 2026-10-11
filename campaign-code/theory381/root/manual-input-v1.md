# Search operator manual — Theory381 reviewed frontier

The maintained entry point is `apoly/current_atlas_search.py` with
`search-current.json`, frozen as `theory381-search-current-v1.json`.
The reviewed library contains {total} entries: {scoped} scoped mathematical
records and {pending} pending questions. Theory381 adds {new_records} reviewed
clauses. Its written atlas, grammar and coordinates are
`atlas-deltas/theory381/atlas/manifest.json`,
`atlas-deltas/theory381/grammar-manifest.json` and
`theory381-coordinate-delta.json`. Native Source remains the frozen Theory368
installation: 427 rules and 439 interfaces.

```bash
./campaign-code/theory361/run-python.sh apoly/reviewed_frontier_search.py info
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query t381-original-Work2-signed-compact-slice --reviewed-only --limit 1
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query t381-CM11-etale-bar-Frobenius-homotopy --reviewed-only --limit 1
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query object-jacobian-metric-gamma-rdic --reviewed-only --limit 4
```

Reviewed retrieval checks pinned evidence and prioritizes exact record/parent
addresses, then literal overlap with stable ID ties. It retains the eligible
ranking. Public queries have a4096-character limit; term-cover queries for longer
questions return a union of rankings. Retrieval does not execute a checker or
synthesize its receiver.

The registry contains {services} separately callable checked services, including
{new_services} new Theory381 services. The24 inherited service records and
implementations are unchanged. Discover schemas, guards and literal examples:

```bash
python3 apoly/checked_source_service.py list
python3 apoly/checked_source_service.py list --query Gamma
python3 apoly/checked_source_service.py execute CM11-divisor-lattice --input campaign-code/theory381/root/service-adapters/cm11-lattice-positive-input-v3.json
python3 apoly/checked_source_service.py execute CM11-etale-bar-homotopy --input campaign-code/theory381/root/service-adapters/cm11-bar-changed-input-v3.json
python3 apoly/checked_source_service.py execute t381-cubical-ternary --input campaign-code/theory381/integral-history/ternary-changed-cli-input-v1.json
python3 apoly/checked_source_service.py execute t381-exterior-principal --input campaign-code/theory381/integral-history/exterior-changed-cli-input-v1.json
python3 apoly/checked_source_service.py execute t381-SL3-flag-building --input campaign-code/theory381/integral-history/flag-changed-input-v1.json
python3 apoly/checked_source_service.py execute rational-conditional-Gamma-bridge --input campaign-code/theory381/analytic/bridge-positive-input-v1.json
python3 apoly/checked_source_service.py execute original-damped-Stein-Gram --input campaign-code/theory381/analytic/stein-changed-input-v1.json
python3 apoly/checked_source_service.py execute retained-lattice-flag-homotopy --input campaign-code/theory381/root/nygaard/cm11-p67-flag-input-v1.json
```

Registry pins cover implementations, repository dependencies, evidence and
examples, with schemas and byte/time budgets. Environment receipts identify
external arithmetic libraries. Public results distinguish checked,
checked-partial, guard-rejected, execution-failed and budget-stop. An exact
mathematical obstruction can be a successful checked instance. These programs
are separately callable; their wrappers add no native Source composition ports.

The CM11 lattice checker constructs five actual divisor classes in the chosen
polarization-compatible local marking and verifies integral saturation for the
accepted reductions23 and67. It does not choose a physical global marking or
prove integral cycle generation on every power. The bar checker verifies an
integral quadratic cochain homotopy on the actual étale model, with continuous
binomial functions on Z2. Reduction modulo2 still requires coordinate data
modulo4 for these functions. The finite polynomial complex covers degrees1,2;
geometric descent is a written theorem import, not a consequence of finite
matrix ranks. No prismatic or Nygaard filtration is inferred.

Cubical ternary execution supplies the next integral coherence Q for supplied
bounded powers and cells. Fourth and higher coherences remain pending. The
exterior checker treats the primitive principal module E/(d ell), its torsion,
syzygies and semilinear power maps; general modules require another adapter.
The SL3 service retains an incident primitive rational flag and subgroup
element, then checks incidence, inverse and equivariance under diag(2,1,1).
It supplies a rational spherical-building map. Extended Bruhat–Tits framing,
scaled rays and the original Work2 identification remain separate questions.

The rational Gamma bridge normalizes certified finite-bit envelopes at a
supplied total. Its coupling and stopping bound require independent ideal fair
bits and a common rate. PRNG seeds certify reproducibility only. The accepted
output sums exactly to the supplied total; conditioning on success does not
give an exact continuous Dirichlet law. An observer on the fixed-total simplex
uses a caller-defined simplex fallback, such as g e1, when interpreting the
unconditional error theorem. The CLI itself returns a typed stop. Random
resampling does not recover erased history or install a native inverse.

The original damped Stein checker encloses Laplace derivatives and a finite
Gram for the actual infinite-mean law. Strictly positive damping is required.
Its mathematical Gram is positive semidefinite; a finite interval calculation
can leave a minor undecided. The written maximal absolute Mellin strip is
1-u/2 < Re(z) <3/2. No finite Fox-H parameter list or inverse-contour decay
certificate is supplied by this finite Gram.

The retained lattice-flag solver checks one common homotopy against every
supplied full-rank lattice stage, retained residue and optional linear
operator. Exact Smith certificates produce a compatible p-adic affine fibre
or an obstruction. Separately solvable stages need not be jointly solvable.
The actual CM11 quotient application retains its declared coefficient flags;
Frobenius does not descend that scalar projection. The separate written solid
tensor/limit theorem applies to the projective Nygaard iteration tower and
finite perfect coefficients. Neither that theorem nor the CLI infers an
A_inf base-change interchange or a nonsplit geometric prismatic model.

Inherited examples remain in [Theory380](theory380-search-manual-v1.md) and its
linked predecessors. Their historical limitations and receipts remain intact.

The native backend checks its original policy digest. Use the explicit policy
view for native execution:

```bash
python3 apoly/policy_bound_search.py prepare --directory ../.poly-complex-theory381-search-view --config theory381-search-current-v1.json
python3 apoly/policy_bound_search.py run --directory ../.poly-complex-theory381-search-view -- interfaces --output-sort FiniteProjectiveNygaardCones367 --given campaign-code/theory367/runtime-prep/examples/t367-nygaard-inputs.json --limit 4
```

After `--`, pass only the search subcommand and arguments. The helper supplies
launcher, entrypoint and frozen configuration. Preparation hardlinks immutable
repository files, copies historical policy and separately pins current policy.
Keep repository and view directory entries stable while a native owner runs.
Native modes and sorts remain documented in [Theory368](theory368-search-manual-v3.md).
Interface discovery is not payload execution. A no-path output is bounded by
its configuration, visible slice and budget.

New written entries have `semantic_executable=false`, `native_ports=0`,
`receiver_scope_binding=false` and `automatic_promotions=0`. The successor
preserves63 parents,557 operative facets,2298 bindings,46 source actions and5307
historical contexts. The86 completed whole bindings and27 new scoped clauses
are inputs; broader tests remain actionable. Fresh blind and conditioned halo,
source readers, skeptical review and trajectory evaluation are pinned in the
configuration. All15 standing gates remain open. Unchanged empty-given selectors
were not replayed. Trajectory evaluation reports bounded symbolic comparisons
and holdout limitations; it performs no learning or automatic promotion.
