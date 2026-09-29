# Theory320 strict-blind sentinel: discrete-Lie and condensed-perfectoid

Status: frozen advisory packet, prepared before any Theory320 frontier, plan,
notes, corpus suggestions, or conditioned results were read. No atlas or
grammar mutation. `automatic_promotions = 0`.

## Baseline and visibility

Repository baseline: `07fb516882d521767740fe84b78531e2f5c42384`
(Theory319 complete). This sentinel read `AGENTS.md`, the complete
`benchmark-halo-protocol.md`, the two v31 client specifications,
`theory319-conditioned-halo.json`, and the existing Theory319 RDIC/fold
proofs. The Theory319 main integration and baseline record were consulted
only as baseline provenance. No source mirror or external literature was
read. Discovery bounds: one manual typed pass over these two named receivers;
no global route search, no new source theorem, no test of an unspecified
lattice or perfectoid tower. Reading a baseline result does not re-prove it.

| Frozen artifact | SHA256 |
| --- | --- |
| `AGENTS.md` | `b33054b19d7e863e12eaa4e561cae61511c256c8f0be58d44593d0d6d725e0bb` |
| `benchmark-halo-protocol.md` | `6f6bdeb40cc70ddda542eed541839849f65e3458a7a93af66e91e83ebd7cdf71` |
| `atlas-deltas/theory319/atlas/manifest.json` | `cd646a3efc8a91754a454dfabb0780a6601c69505c31420a27f73e973d9dd6f6` |
| `atlas-deltas/theory319/grammar-manifest.json` | `7b4ac515a514becc1aba32d43913c5d8e25565188fb897a8fe68281dd0a26721` |
| `theory319-conditioned-halo.json` | `2132399da19d17febb0df941deed5bfe0827911fb0b182aca4a04727130b01cd` |
| `benchmark-clients/discrete-lie-v31.json` | `c75dc9d459e6b4f600ac221116361f3aa060e3f327adba10df6e24eb9fd9ac67` |
| `benchmark-clients/condensed-perfectoid-v31.json` | `887ec09c378780f29ed645dd8b9051719f021f65937dccdfee9eab9da4bc0420` |
| `theory319-rdic.md` | `afeac01a167151a80c04d4adc80acd3cd7df0c21090b1149c3f6ea2f4e854bba` |
| `theory319-fold.md` | `5feb1d14114e80fd7fec99a2aae55ccf32cc71f6620b5596b1185f258bc48e79` |

## Discrete-Lie: candidate directions and hostile controls

### BDL1: transport the entire action through a period-retaining fold

Typed source: a specified action on a finite oriented multigraph cochain
complex with labelled edges, coefficient action, and metric. Typed candidate
target: an equivariant folded cochain complex with its conjugated action,
transported metric, and every period retained. The Theory319 fold is a
cochain isomorphism, but its weighted mean/period splitting is not generally
an invariant direct-sum decomposition for an arbitrary edge action.

Cheapest falsifier, independently reconstructed here: take two parallel
edges with weights `(1,2)` and the involution swapping them while fixing
both vertices. In coordinates `(mu,delta)` the inherited fold and action are

    F = [[1/3,2/3],[-1,1]],
    F^-1 = [[1,-2/3],[1,1/3]],
    P = [[0,1],[1,0]],
    F P F^-1 = [[1,-1/3],[0,-1]].

Thus `mu -> mu-delta/3`, not `mu -> mu`. The folded differential is still
`x1-x0 -> (x1-x0,0)` and the period action is the sign representation.
Deleting the period or declaring the mean invariant would erase genuine
action data. Also `P^T diag(1,2) P-diag(1,2)=diag(1,-1)`: this involution
is a chain action but not an isometry for the given metric. Transporting a
metric through F does not make a nonisometric original action isometric.
For a permutation action, invariance of the weighted mean is equivalent to
invariance of the weight vector under that permutation; this follows by
comparing the coefficients of every edge coordinate.

Proposed checker: exact rational matrix equations for the full action,
`F rho(g) F^-1`, chain compatibility, relations in the supplied acting
group, and metric compatibility separately. Exact `Fraction` arithmetic
checked the displayed conjugation, inverse, and chain vector. An initial
floating-point exploratory calculation was not used as the exact receipt;
the optional SymPy check was unavailable, so the dependency-free rational
check was used. This is a finite algebraic separator, not a building result.

Guards: retain edge addresses/orientations, coefficient action and
handedness, stabilizers, every period coordinate, group relations, and
metric versus module-trace data separately. For a nontrivial building
application, additionally supply panel incidence, apartment overlaps,
opposition compatibility and the actual lattice action. Residual:
`missing-native-output(EquivariantChainMap, named lattice/building receiver)`.
Reopening trigger: a real benchmark action and overlap diagram to which
these equations apply. No such diagram is supplied by the baseline fold.

### BDL2: bounded completed actions are stronger than smooth chain lifts

Typed source: Theory319's weighted vertical complex on its fixed L2
receiver and a measure-preserving action on the base. Candidate: a bounded
invertible degreewise action preserving the chosen closed total domain.
First test its vertical chain equation; then its operator norm, inverse,
group cocycle, and domain invariance. A formal cocycle alone is insufficient.

Cheapest falsifier is already present in the baseline: reflection for a
nonconstant endpoint-degenerate weight has the smooth chain lift
`R0=P0+[w(t-u)/w(u)]Q0`, with unbounded multiplier on the fixed Hilbert space.
For instance `w(u)=u` on `(0,1)` makes the ratio `(1-u)/u` unbounded.
Fixed-metric unitary fiber maps cannot repair this reflection because the
pointwise Frobenius norm of the differential would have to agree at u and
1-u. This does not rule out every altered receiver or arbitrary nonlocal
operator; those are changed questions. A declared metric change must also
declare its completion and cannot silently erase the original obstruction.

Native debt: a specified lattice, building/boundary, measurable equivariance,
stabilizers, and rigidity hypotheses. No deep benchmark attack is triggered
merely by constructing a bounded action for this one-dimensional toy base.

## Condensed-perfectoid: candidate directions and hostile controls

### BCP1: uniform realization bounds before passing from finite folds to limits

Typed source: a coherent inverse/direct system of the named finite graph
folds, with specified transition maps and complete normed coefficient
receiver. Candidate target: a continuous limit comparison retaining periods.
One must separately check compatibility with transitions, completeness,
uniform inverse bounds in the intended receiver, and the actual tensor/limit
exchange map. Neither an unspecified limit nor ordinary tensor is a proxy
for a solid completed limit.

Cheapest falsifier: already at two edges take weights `(1,epsilon)` with
positive epsilon tending to zero. The transported period metric is
`epsilon/(1+epsilon)`. The folded vector `(mu,delta)=(0,1)` reconstructs to
`(-epsilon/(1+epsilon),1/(1+epsilon))` and has squared energy
`epsilon/(1+epsilon)`. Its ordinary Euclidean period norm stays one.
Therefore no epsilon-uniform equivalence with an unweighted period norm
exists. Keeping the exact transported metric gives an isometry at each
stage; this counterexample targets only the forgotten-metric shortcut.
No bonding maps were specified here, so this is not claimed as a counterexample
to a particular inverse-limit equivalence.

Independent baseline completion control: the restrictions of `1/u` to
`(1/(N+1),1)` are compatible bounded primitives for `w(u)=u`, while their
squared scalar L2 norms are N. There is no global L2 primitive for the
supported constant test cycle. Compatibility of finite-stage sections is
weaker than a uniform global L2 bound. The baseline's monotone-convergence
argument supplies the exact positive criterion in this exhaustion only.

Guards: keep the tower/site, coefficient ring and topology, actual bonding
maps, completed tensor direction, uniformity hypothesis, and descent data.
Residual: `missing-native-output(TensorLimitExchange, specified solid tower)`
plus `missing-native-output(PerfectoidRealization, effective descent)`.
Reopening trigger: an actual comparison in the client's specified category,
or an all-stage coherent obstruction in that same category.

### BCP2: boundary/interface data before gluing cut-domain total complexes

Candidate: derive a boundary trace complex and an explicit chain-compatible
boundary relation for Theory319's minimal cut-domain totalization, then ask
whether a chosen extension preserves D-squared zero and closedness. This is
a native analytic-domain problem before it is a condensed descent problem.
The baseline minimal extension deliberately keeps open strata separate.

Cheapest falsifier to automatic gluing: on a regular scalar derivative
component, a section constant with unequal values on the two sides of an
interior cut has distributional derivative equal to its jump times a Dirac
mass. It is not a section with L2 weak derivative on the uncut interval.
Smoothing a fixed jump across width epsilon forces derivative energy at
least `|jump|^2/epsilon` by Cauchy-Schwarz. Thus chartwise constants do not
automatically satisfy a global graph-domain condition. This test does not
classify the singular logarithmic connection's trace spaces or extensions;
that classification remains a proposed mathematical task.

Guards: coefficient module, cochain/spatial degree separation, actual
minimal/maximal domains, trace existence at singular endpoints, interface
condition, invariant core or equivalent proof of D-squared zero. No
selfadjoint Laplacian, Fredholmness, or global cohomology is inferred.
Native debt: realization in a specified condensed/solid site and effective
descent. An analytic interface theorem alone is not that adapter.

## Frozen no-change receipts

Discrete-Lie v31 internal digest:
`b129c3f2a2dfd8270b6ce053e7823abe0e05a05a7afd562b6036384c27789e20`.
All four normalized residual ASTs are unchanged:
`LIE-EQUIVARIANT-CHAIN-MAP`, `LIE-MEASURABLE-BOUNDARY-MAP`,
`LIE-APARTMENT-GLOBALIZATION`, `LIE-COVOLUME-ARITHMETICITY`.
No named lattice action, native measurable boundary map, building gluing,
or rigidity realization is produced in this blind bounded slice.

Condensed-perfectoid v31 internal digest:
`64d4c6fb6ea57b061b68a2c2d3cdbb9e09450d071f1e8060aed8e1f29ec5c34b`.
All four broad normalized residual ASTs are unchanged:
`COND-FINITE-FREE-COMPARISON`, `COND-SOLID-BASE-CHANGE`,
`COND-TENSOR-LIMIT-EXCHANGE`, `COND-PERFECTOID-REALIZATION`.
Retain, rather than reopen as unsolved, the inherited Theory271 scoped
tensor/limit discharge for its named solid B-module receiver and compact E.
Its transport to the benchmark's specified perfectoid tower/site remains
absent. The present finite-fold and L2 examples neither strengthen nor
invalidate that scoped result.

Conclusion class: no benchmark progress under this frozen visible slice;
finite action/metric separators and bounded candidate directions only.
Authority: advisory, with explicit elementary derivations and one exact
rational computation; no automatic promotion and no formal proof claim.
Conditioned work should compare a future typed delta against these exact
guards and residuals, not reinterpret these candidates as predicted results.
