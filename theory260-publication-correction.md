# Theory260 append-only formal-substitution declaration correction

This correction concerns the published native input binding of `P44384`,
not the mathematical validity of truncated formal substitution. The frozen
receiver `formal_jet_reparameterization` expects one packet with precisely
`coefficient`, `coefficients`, `parameter`, and `order`. It does not consume
a simple-root polynomial packet and does not itself compute a polynomial's
formal solution. The v1 declaration's first input role `SimpleRootPolynomial`
was therefore incorrect. `P44384` and every other v1 record remain unchanged
as historical evidence; their incompatible old binding is explicitly rejected
by the new correction metadata.

The replacement is exactly one appended production, `P44393`, with abstract
input roles `TruncatedFormalJet` and `ZeroConstantSeries`. Each role supplies
`coefficient`, `coefficients`, and `order`. Manual packing is:

| Receiver packet field | Exact source |
| --- | --- |
| `coefficient` | `Q`, requiring both supplied coefficient tags to equal `Q` |
| `coefficients` | the supplied `TruncatedFormalJet.coefficients`, in order |
| `parameter` | the supplied `ZeroConstantSeries.coefficients`, in order |
| `order` | the shared value of both supplied `order` fields |

The shared order `N` must be an integer with `0<=N<=32`; both arrays must
have exactly `N+1` entries. Entries are exact integers or accepted rational
strings, not floating-point values or booleans. The parameter's constant
coefficient must be zero. Arrays of different declared precision must first
undergo an explicit, separately reviewed common truncation; the declaration
does not silently reinterpret their orders or invent missing coefficients.
These are the same supplied inputs, coefficient order, and shared truncation
passed to the unchanged receiver.

For `f(t)=sum(c_k t^k)` and `p(0)=0`, the result is `f(p(t))` modulo
`t^(N+1)`. Zero constant term makes substitution well-defined on these
truncated classes: a term of degree greater than `N` in `f` contributes only
terms above degree `N` after substitution. No nonsingular polynomial root,
invertible linear parameter term, analytic convergence, or inverse series
is required or inferred. Polynomial-to-jet construction remains a distinct
receiver and is not added as an implicit producer by this correction.

`apoly/theory260_publication_correction.py` contains a nonpublishing
`verify_receiver_contract()` check. Its positive instance substitutes
`p=t+2t²` into `f=2+3t+5t²+7t³` through order three and expects
`2+3t+11t²+27t³`. A zero-order check retains the constant term. Hostiles reject
a nonzero parameter constant, either wrong array length, an order changed
without truncating both arrays, the wrong coefficient tag, order 33,
floating entries, and a polynomial packet substituted for the coefficient
array. These checks are necessary inputs to the correction's explicit build,
not new execution authority.

The correction builder appends one grammar record, one corrective atlas node,
and one edge pointing to `t260-formal-jet-substitution`. Other atlas collection
segments are empty. It retains all v1 prefixes and coordinates, adds metadata
identifying the rejected old binding and replacement, and updates the stale
inherited `aggregate_theorem` field to the actual Theory260 centre: composable
finite receivers, exact profunctor/cochain comparisons, and bounded explicit
construction programs with enriched/native-realization guards retained.

The appended declaration has `semantic_executable=false`, `executor=null`,
and a manual packet description only. No frozen receiver or planner rule is
changed; `automatic_promotions=0`. The correction is neither an additional
held-out performance result nor a new mathematical discovery claim.

The explicit build targets are:

- `atlas-deltas/theory260/grammar-manifest-v2.json`, with the one-row
  `grammar-correction-v2.jsonl`;
- `atlas-deltas/theory260/atlas/manifest-v2.json`, parented by the unchanged
  v1 atlas and using separate `*-correction-v2.jsonl` segments;
- `theory260-publication-v2.json`, including the preserved v1 publication
  pointer and exact receiver-contract checks.

The coordinate and reviewed-registry pointers remain the v1 Theory260
pointers. The v2 live entry point is `apoly/theory260_live_search_v2.py`, class
`AtlasConstructiveCurrentSearch`, supplied by the root. The v1 live wrapper
also remains unchanged because existing smoke/closure artifacts pin it.
The root owns the new live selection and closure/index tests. Importing the builder does
not write files. The main agent must explicitly authorize/run `build()`;
preparing this script and correction argument does not itself publish v2.
