# Search operator manual — Theory380 reviewed frontier

The maintained entry point is `apoly/current_atlas_search.py` with
`search-current.json`, frozen as `theory380-search-current-v1.json`.
The reviewed library contains {total} entries: {scoped} scoped mathematical
records and {pending} pending questions. Theory380 adds {new_records} reviewed
clauses. Its written atlas, grammar and coordinates are
`atlas-deltas/theory380/atlas/manifest.json`,
`atlas-deltas/theory380/grammar-manifest.json` and
`theory380-coordinate-delta.json`. Native Source remains the frozen Theory368
installation: 427 rules and 439 interfaces.

```bash
./campaign-code/theory361/run-python.sh apoly/reviewed_frontier_search.py info
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query t380-original-Work2-positive-half-square --reviewed-only --limit 1
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query t380-CM11-integral-Frobenius-fixed-vector-nonlifting --reviewed-only --limit 1
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query object-jacobian-metric-gamma-rdic --reviewed-only --limit 4
```

Reviewed retrieval checks pinned evidence and prioritizes exact record/parent
addresses, then literal overlap with stable ID ties. It retains the eligible
ranking. Public queries have a4096-character limit; term-cover queries for longer
questions return a union of rankings. Retrieval neither executes a checker nor
synthesizes its receiver.

The registry contains {services} separately callable checked services, including
{new_services} new Theory380 services. The fifteen inherited services retain their
exact records and implementations. Discover schemas, guards and literal examples:

```bash
python3 apoly/checked_source_service.py list
python3 apoly/checked_source_service.py list --query Gamma
python3 apoly/checked_source_service.py execute CM11-Tate-weight --input campaign-code/theory380/geometry/cm11-positive-input-v1.json
python3 apoly/checked_source_service.py execute toric-response-Floer --input campaign-code/theory380/geometry/floer-changed-input-v1.json
python3 apoly/checked_source_service.py execute integral-cubical-power-homotopy --input campaign-code/theory380/integral-history/homotopy-changed-input-v1.json
python3 apoly/checked_source_service.py execute EML-real-Henon-recorder --input campaign-code/theory380/integral-history/henon-changed-input-v1.json
python3 apoly/checked_source_service.py execute integral-exterior-power-resolution --input campaign-code/theory380/integral-history/integral-exterior-changed-input-v1.json
python3 apoly/checked_source_service.py execute fixed-bit-rational-Gamma --input campaign-code/theory380/analytic/fixedbit-positive-input-v1.json
python3 apoly/checked_source_service.py execute retained-integer-Gamma-bridge --input campaign-code/theory380/analytic/bridge-changed-input-v1.json
python3 apoly/checked_source_service.py execute retained-filtered-homotopy-lift --input campaign-code/theory380/root/retained-lift/changed-positive-input-v1.json
python3 apoly/checked_source_service.py execute integer-presented-padic-lift --input campaign-code/theory380/root/retained-lift/padic-changed-positive-input-v2.json
```

Registry pins cover implementations, repository dependencies, evidence and
example files, with exact schemas and byte/time budgets. Arithmetic environment
receipts identify external libraries. These bounded programs are not a security
sandbox. Public results distinguish checked, checked-partial, guard-rejected,
execution-failed and budget-stop. A mathematical obstruction with an exact
certificate can be a successful checked instance.

CM11 weight execution accepts only the actual reductions at23 and67 and bounded
wedge counts. The written proof extends rational divisor generation to every
power; integral cycle saturation remains separate. Toric response execution
retains independent T^n actions, formal Novikov exponents and declared spin/sign
holonomies. The derivative arrays explicitly label their coordinates. Its Floer
interpretation imports the stated Cho–Oh theorem; it does not supply the original
diagonal-circle quilt or categorical continuation map.

Cubical execution checks the sign-sensitive integral multiplicative homotopy of
a supplied native power map. Full higher coherence remains pending. The exterior
service constructs bounded segments of the integral augmentation resolution and
a semilinear power comparison; general exterior modules require another adapter.
The EML Hénon service retains both real coordinates, an exact inverse, derivatives
and the full metric. Its state-bit budget may return a checked orbit prefix.
This does not identify the original tag dynamics or forcing system.

Fixed-bit Gamma execution bounds ideal fair-bit cutoff, ambiguity and rejection
failure for finite positive rational shapes. Seeded PRNG runs provide reproducible
numerical evidence; they do not certify a physical random source. Arithmetic
library and process failures lie outside the probability bound. Conditioning on
success does not preserve the exact Gamma law. The whole512-atom changed cusp has
a separate fractional-observer continuum certificate, not an entropy or
first-moment certificate. The new service leaves the older marginal program's
bit-refinement limitation intact. Integer-Gamma bridges implement the conditional
Dirichlet kernel at a supplied retained total, under positive integer shapes and
common rate; fresh conditional randomness cannot recover discarded history.

The retained homotopy checker uses consecutive prime-power rings, actual free
cochain maps, a supplied lower witness, and optional marked diagonal submodules
and linear operators. It returns the full correction fibre or an obstruction.
The integer-presented p-adic service uses an exact Smith certificate to construct
a compatible ordinary tower or a finite congruence obstruction. It accepts
integer equations; it does not infer geometric cochains, semilinear Frobenius,
arbitrary Nygaard filtrations or solid tensor/limit exchange. The actual CM11
application retains a chosen local Tate-module generator and duality convention.

Inherited services and examples remain in [Theory379](theory379-search-manual-v1.md)
and [Theory378](theory378-search-manual-v3.md). Their limitations and historical
receipts remain unchanged. The separate integral degree-two service is available
through `apoly/integral_degree_two.py` with its Theory377 schema.

The native backend checks its original policy digest. Use the explicit reviewed
policy view for native execution:

```bash
python3 apoly/policy_bound_search.py prepare --directory ../.poly-complex-theory380-search-view --config theory380-search-current-v1.json
python3 apoly/policy_bound_search.py run --directory ../.poly-complex-theory380-search-view -- interfaces --output-sort FiniteProjectiveNygaardCones367 --given campaign-code/theory367/runtime-prep/examples/t367-nygaard-inputs.json --limit 4
```

After `--`, pass only the search subcommand and arguments. The helper supplies
launcher, entrypoint and frozen configuration. Preparation hardlinks immutable
repository files, copies historical policy and separately pins current policy.
Keep repository and view directory entries stable while a native owner runs.
Native modes and sorts remain documented in [Theory368](theory368-search-manual-v3.md).
Interface discovery is not payload execution. No-path outputs are bounded by
that configuration, visible slice and budget.

New written entries have `semantic_executable=false`, `native_ports=0`,
`receiver_scope_binding=false` and `automatic_promotions=0`. A callable service
link does not create a native Source rule. Broad benchmarks remain pending.
The complete successor preserves63 parents,557 operative facets,2298 bindings,
46 source actions and5307 historical contexts. The86 completed whole bindings
and new scoped clauses are inputs; unresolved broader tests remain actionable.
Fresh blind and conditioned benchmark passes, source readers, skeptical review
and trajectory evaluation are pinned in the current configuration. All15 standing
gates remain open. Unchanged empty-given selectors were not replayed without a
new trigger. Trajectory evaluation reports bounded symbolic comparisons and
holdout limitations; it performs no learning or automatic promotion.
