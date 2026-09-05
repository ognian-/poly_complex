# Astra audit: improving mathematical discovery

Date: 2026-09-05. Repository baseline: `6571c6a` (`Work 1258`).

The project's strongest asset is its accumulated mathematics about what an
observer preserves, forgets, and fails to reconstruct. Its largest discovery
opportunity is to make that mathematics drive the construction of new
questions. Several recent “blind searches” currently rank supplied questions
using supplied features. Their independence from native names is real, but
their ability to generate an unexpected mathematical statement has not been
demonstrated by those searches.

My main recommendation is to connect the existing executable mathematical
constructors, relation charts, and counterexamples to one reusable candidate
generator, then evaluate it on withheld mathematical families. Keep the
roadmap's separation of discovery, proof, and computation. Improve what
happens before the proof gate.

This audit also develops two small exact counterexamples that sharpen the
next mathematical campaign: full boundary response does not determine every
grove partition, and marked-grove measures need not inherit spanning-tree
negative dependence. Neither contradicts the scoped all-rank theorem in
[Theory 74](theory-74.md).

## 1. Scope and lessons from the history

I read the complete [global roadmap](global-relation-complex-roadmap.md),
surveyed the theory sequence, inspected selected earlier audits and work
records, and traced representative discoveries through their implementations.
The main samples were the early completeness corrections, Works 556–565,
743, 813, 1042, 1135–1137, 1167, and the recent network and grove campaigns
through Work 1258. I also checked relevant primary literature and ran the
small diagnostics reproduced below. This is a selective discovery-process
audit, not a verification of every proof in the 1,258 work documents or 74
theory syntheses.

Several improvements often recommended to research projects already exist
here: explicit nonclaims, negative controls, independent reconstruction,
formalization boundaries, append-only evidence, and dependency-sensitive
replay. The audit therefore concentrates on gaps between those principles
and the operational discovery loop.

| Historical episode | What it actually teaches | Opportunity to reuse it |
|---|---|---|
| [Audit 2](audit-2.md), especially the seeded connectivity census and the nonreduced pentagon ideal | Generating a search space from the desired relation can make a success tautological. Reduced points can also hide the structure that matters: the audit recorded 20 reduced points but scheme length 113. | Generate objects independently of the relation being tested; automatically escalate observers when coarse invariants collide. These are historical lessons, not claims that the original errors remain unrepaired. |
| [Works 556](work-556.md), [557](work-557.md), and [564](work-564.md) | A grammar generated 3,072 admissible matrices and 296 permutation classes before a tournament selected the prime-switched pair. Independent enumeration recovered it. | This is a stronger model of generative discovery than supplying a candidate table. Reuse its architecture for networks, boundary partitions, and typed proof paths. |
| [Work 743](work-743.md) | Natural join and existential projection compute actual boundary relations; semantic keys pack alternative derivations without merging different meanings. | There is already an executable foundation for relation-first search. Extend its domains and connect it to later grammars. |
| [Work 813](work-813.md) | Bounded grammars generated 188 candidates and used train/holdout gates. Its observer ablation explicitly limited the interpretation of an intentionally orthogonal panel. | Preserve this experimental discipline and expand to withheld families; holdout and ablation are not new ideas that need another charter. |
| [Work 1167](work-1167.md) | Actual type-B Cambrian counterexamples broke the scalar resistance/rank-jump analogy and motivated the full network response. | A failed transport can reveal the next useful mathematical carrier. Make such transitions searchable. |
| [Works 1252](work-1252.md)–[1256](work-1256.md) | The all-rank forest formulas were explicitly constructed and tested before anonymous ranking, then proved by matrix-forest identities and Schur transitivity. | Credit the candidate construction, testing, and proof separately. Generalization across endpoint cases is valuable; the ranking alone does not establish that the atlas generated the generalization. |

The repeated productive pattern is: independently generated objects collide
under an observer; a finer observation or hostile example exposes a missing
structure; a native proof explains the separation or transport. That pattern
should become an executable operation across the atlas.

## 2. The principal process gaps

### Candidate ranking is being mistaken for candidate generation

In [grove_plucker_blind_search.py](apoly/grove_plucker_blind_search.py),
`RAW_CANDIDATES` contains all twenty candidates' feature bits, sieve decisions,
sample counts, guard counts, risk values, endpoint coverage, and reconstruction
availability. `candidates()` wraps these constants. `score()` ranks them.
The source pins authenticate upstream artifacts, but the candidate builder
does not extract its candidates or features by traversing those artifacts.

Moreover, `fixture_panel()` in the preceding
[grove_plucker_sieves.py](apoly/grove_plucker_sieves.py) already constructs
both all-rank formulas, including the powers `drop - 1` and `drop`, and tests
them coefficientwise. The Git sequence confirms that Work 1252 precedes the
Work-1253 ranking. The ranking schedules further work on existing conjectures;
it does not originate those conjectures.

A direct diagnostic found that winner `X014` scores 193, ahead of `X013` at
175. More significantly, it weakly dominates every other candidate in all
eleven transformed coordinates used by the score, and strictly improves at
least one coordinate against each competitor. Any strictly positive weighted
sum of these same coordinates will select it. Score tuning or removal of
native names cannot establish a discovery advantage on that table.

The same general pattern appears in
[response_jet_forest_blind_search.py](apoly/response_jet_forest_blind_search.py)
and [dirichlet_stasheff_blind_search.py](apoly/dirichlet_stasheff_blind_search.py).
This finding concerns these inspected search implementations, not every
reflective experiment in the repository.

**Advice:** record how each candidate first arose: object enumeration,
composition search, human generalization, literature transport, or a supplied
shortlist. Treat anonymous ranking as useful triage. For a discovery claim,
retain a reproducible derivation from the input corpus and grammar to the
candidate statement. Features such as “clean reconstruction available” can
inform scheduling, but are poor evidence that an unsolved question was found
without prior outcome knowledge.

### The recent route counts do not measure mathematical proof paths

The three search implementations above construct `compatible_routes` by
taking unordered combinations of active feature codes `Q0`, `Q1`, and so on.
They do not compose the declared productions' actual inputs and outputs.
I reproduced the reported totals directly from the number of active bits:

| Search | Candidates | Allowed feature-subset size | Reported routes | Feature subsets, including the empty subset |
|---|---:|---:|---:|---:|
| Work 1194 | 14 | 0–2 | 184 | 184 |
| Work 1222 | 16 | 0–3 | 1,417 | 1,417 |
| Work 1253 | 20 | 0–3 | 3,235 | 3,235 |

For Work 1253, each candidate with `k` active bits contributes exactly
`1 + k + binomial(k,2) + binomial(k,3)`. This total contains no information
about ordering, intermediate mathematical objects, substitutions, discharged
guards, or higher-cell boundaries beyond the supplied feature membership.

There are actual typed paths elsewhere in the project. The issue is that
these feature subsets cannot establish the roadmap's claimed growth in
searchable proof geometry. Likewise,
[grove_plucker_ranked_grammar.py](apoly/grove_plucker_ranked_grammar.py)
checks production arities, identifiers, and the existence of guards and
derivation steps; those checks do not execute the displayed derivations.

**Advice:** distinguish feature combinations, executable derivation paths,
verified proof paths, and comparisons between proofs in the reports. A real
derivation should retain production IDs, ordered argument bindings,
intermediate objects, coefficient and branch context, remaining obligations,
and evidence references. Its representation can be packed; it must still
support reconstruction of an individual derivation.

### One existing route query accepts a malformed path

This matters before using the older query kernel as a general generator.
In [relative_descent_atlas_queries.py](apoly/relative_descent_atlas_queries.py),
`route_receipt()` computes whether consecutive edges compose.
`coherence_query()` then uses the union of the routes' edge-ID sets to find
an exact coherence and sets `certified_equal` without requiring the routes
to be composable.

The following malformed left route repeats `R.kahler-law`:

```python
left = (
    "R.kahler-law", "R.kahler-law",
    "R.law-current", "R.current-flux",
)
right = ("R.kahler-flux",)
```

The current query returns `left.composable == False` and
`certified_equal == True`. Removing the duplicate gives the intended valid
comparison. This is a reproduced query bug; it does not refute the native
Kähler result or establish that a published proof used the malformed path.

**Advice:** make composability a prerequisite, and match a higher cell's
ordered, oriented left and right boundary expressions. A set of edge IDs
loses multiplicity and order. Also, `first_missing_guard` currently selects
the alphabetically first collected guard; without an assumption context and
a discharge check, that is not a computed missing hypothesis.

This is a suitable first repair for a successor implementation. The audit
does not modify the frozen implementation or its evidence.

### Discovery effectiveness needs its own evidence

“Zero promotions by score” is a necessary authority boundary. It says little
about how much discovery the search accomplished. Hash equality, a fixed
winner, and large counts of fixture checks answer other useful questions,
but they do not measure whether the mechanism finds better questions.

Use prospective comparisons on the same corpus and computational budget:

- constructor enumeration and exact evaluation without atlas guidance;
- typed composition with existing certified productions;
- the same engine with a new observer or production enabled;
- a simple random or breadth-first ordering baseline.

Hold out mathematical families or graph topologies, not just a few parameter
values of the construction that inspired the rule. Before adding a new
production, record which obligations were reachable and the cost of reaching
them. After adding it, measure new candidates and proof savings on withheld
tasks. Identify dependency leakage when a held-out result has already entered
through a corollary, template, or manually supplied feature.

Good outcomes include a conjecture absent from the input, a smaller
counterexample, a necessary hypothesis inferred from failures, or an old
theorem reconstructed through a materially better route. Report literature
novelty separately. The explicit repository-local novelty boundary in
[reflective_discovery_theorem.py](apoly/reflective_discovery_theorem.py) is a
good precedent.

## 3. An executable discovery loop

The next infrastructure increment should connect existing parts. It does
not require a new universal foundation or exhaustive formalization.

1. **Generate mathematical objects and expressions.** Use typed constructors
   for sparse presentations, graphs, boundary subsets, partitions, folds,
   and observers. Enumerate bounded terms and compositions. Store the recipe
   that created each object. Start with the matrix census and one network
   chart rather than importing the entire archive.
2. **Compute comparable observations.** Evaluate each generated object in
   its declared coefficient, branch, orientation, and support context. Group
   objects by coarse observations. Equality of fingerprints creates a
   conjecture or comparison request, not an equality in the trusted atlas.
3. **Generate separating questions.** On a collision, ask which available
   finer observer distinguishes the pair. Conversely, on agreeing parallel
   routes, anti-unify their expressions and vary the rank or support to
   propose a family. Homogeneous degree equations can infer candidate
   denominator exponents; exact checks must then challenge the result.
4. **Choose an informative experiment.** Prefer a test that separates many
   remaining explanations at low cost. Keep diversity across coefficient
   characteristic, topology, singularity type, and observer species. Even a
   simple “new distinctions per unit cost” rule is more informative than
   hand-assigned axis and risk scores.
5. **Use counterexamples constructively.** Minimize a failed example, locate
   the failed assumption, and propose a corrected guard or a richer carrier.
   Store the semantic mutation and its witness so future campaigns can use
   it. A counterexample only transports through an adapter when the required
   witness and direction of transport are available.
6. **Reconstruct and feed back.** Prove, refute, or retain the candidate as
   open. A promoted result adds an executable guarded production. Record
   which subsequent search task that production makes easier.

For expression-heavy regions, equality saturation can pack equivalent terms
and help discover reusable rules. The relevant precedents are
[Willsey et al., *egg*](https://arxiv.org/abs/2004.03082) and
[Nandi et al., *Rewrite Rule Inference Using Equality Saturation*](https://arxiv.org/abs/2108.10436).
My proposed adaptation is to use such machinery inside individual typed
charts, with the project's existing proof provenance and residuals around
it. Cross-chart analogy, numerical agreement, and an unproved candidate must
not trigger trusted equality merges. Directed and multivalued adapters still
need their native relation representation.

Several lightweight changes would support this loop:

- Give an observer an executable signature, applicability predicate, cost,
  and evidence-backed loss contract. Organize observers by established
  factorization relations; there need not be one total ladder.
- Distinguish a guard that is proved, disproved, or unresolved in the current
  context. Collecting guard strings is insufficient for application.
- Keep compact, content-addressed derivation DAGs and materialize a requested
  proof path on demand. “Preserve alternatives” need not mean listing every
  feature permutation or repeatedly expanding the same proof tree.
- Index open obligations by their exact missing data. Reopen a dormant chart
  when a new theorem supplies those data, rather than repeating its frontier
  paragraph in every campaign.
- Attach formalization to individual obligations. For example,
  [the Tamari formal boundary](tamari-rank-jump-formal-boundary.md) explains
  exactly which algebraic statements Lean checks and which combinatorial
  reconstruction supplies the larger theorem. Reuse that granularity.

## 4. Mathematical opportunities with concrete starting experiments

### A. Find the precise information that higher grove partitions require

The next roadmap slice proposes arbitrary boundary partitions and higher
minors. Before assuming that these can be reconstructed from pair channels,
run a response-collision experiment. The following exact example already
shows that a universal response-only reconstruction is impossible.

Let `B = {0,1,2,3}`. Compare a star with one interior vertex and four unit
conductances with the complete graph on `B` having conductance `1/4` on
every edge. Eliminating the star's center gives exactly the second network's
response:

\[
\Lambda_B=I_4-\tfrac14\mathbf1\mathbf1^T.
\]

Write `Z_01|23` for the grove partition function connecting `0` to `1` and
`2` to `3`, with the two components distinct.

| Quantity | Unit star | Effective complete graph |
|---|---:|---:|
| Boundary-rooted partition `Phi_B` | 4 | 1 |
| Any single-pair ratio `Psi_ij / Phi_B` | 1/4 | 1/4 |
| Two-pair ratio `Z_01\|23 / Phi_B` | 0 | 1/16 |

In the star, the two connecting paths would both use the center and therefore
cannot belong to disjoint components. In the complete graph, the two required
edges form the unique grove of that partition, of weight `(1/4)^2`.
Consequently even the full response matrix, and hence all functions of its
minors, cannot determine every normalized boundary-partition weight on
general networks. The discrepancy is a partition residual, beyond elimination
history alone.

Retaining the absolute rooted and single-pair totals does not resolve this
example either. Attach an interior leaf of conductance `4` to boundary
vertex `0` of the effective complete graph. The leaf changes no boundary
response and multiplies every grove partition function by `4`, since its
edge must occur in every admissible grove. This network now has `Phi_B = 4`
and every `Psi_ij = 1`, exactly matching the star. Its two-pair partition
function is still nonzero (`1/4`), while the star's is zero.

This does not contradict circular-planar reconstruction. The star is circular
planar; the effective complete graph cannot put all four boundary vertices
on one outer face. Kenyon and Wilson establish reconstruction of grove
connection probabilities from boundary measurements in the planar boundary
setting. That hypothesis is doing substantial work here.
[Primary source: *Boundary Partitions in Trees and Dimers*.](https://arxiv.org/abs/math/0608422)

**First experiment:** enumerate boundary partitions on four and five ports,
group networks by exact response, and compute the first separating partition.
Use the star/complete-graph pair as a required control. Determine which
partition combinations the oriented all-minors measurements retain and
which lie in their measurement kernel. Compare the general and circular-planar
classes explicitly.

**Potential result:** a minimal enrichment of response that composes under
the requested higher-partition folds, or a sharp obstruction to any proposed
enrichment. Keep the full partition vector as a reference receiver, represented
lazily when necessary. Seek a smaller sufficient packet instead of declaring
that storing the entire source solves reconstruction.

### B. Construct nested grove substitution above the endpoint identity

Theory 74 proves equality of normalized direct and staged folds for
`B ⊂ C ⊂ D`. The roadmap correctly retains the different expansion histories.
The next discovery target should be a map or correspondence between expanded
forest objects, with an explicit formula for its fibres.

Begin with a flag dropping two ports in different orders. Expand both sides
over the original edge variables, clear the common denominators, and group
terms by edge monomial and boundary partition. Equal polynomial coefficients
can produce a noncanonical matching of expanded terms, but they do not
provide a local, natural substitution rule. Distinguish this easy matching
from the mathematical structure being sought.

Search for a common refinement whose pushforwards give the direct and staged
expansions. If no natural bijection exists, a weight-preserving correspondence
with a computable fibre sum may be the correct object. Keep repeated edge
occurrences, possible cycles during substitution, and Work2 parent histories.
Test a three-stage flag only after defining the two-stage comparison; its
coherence condition should be derived from that construction.

**First experiment:** use small series, parallel, diamond, and four-port
fixtures; classify the smallest obstruction to a naive substitution bijection.
Test whether deletion/contraction of an original edge commutes with the
proposed refinement. This could turn the current endpoint theorem into a
composable mechanism that the discovery grammar can actually execute.

### C. Turn information loss into a compositional residual law

[Work 1245](work-1245.md) already supplies finite data-processing and
fibre-lumpability controls. The missing step is a probabilistic interpretation
of the actual forest substitution maps. It would connect the grove,
information, and history charts more strongly than further tensor examples.

For a positive finite family with score `S = grad_theta log p_theta(X)` and
a parameter-independent observation `Y = f(X)`, differentiation of the
marginal gives

\[
S_Y=\mathbb E[S\mid Y],\qquad
g_X-g_Y=\mathbb E[\operatorname{Cov}(S\mid Y)]\succeq0.
\]

For a further observation `Z = h(Y)`, conditional variance gives

\[
g_X-g_Z=
\mathbb E[\operatorname{Cov}(S\mid Y)]
+\mathbb E[\operatorname{Cov}(\mathbb E[S\mid Y]\mid Z)].
\]

These are elementary conditional-expectation identities, proposed here as
the target law for a new adapter. They say exactly what an additive positive
information residual would mean. Equality requires the score to be constant
on the relevant fibres, almost surely; sufficiency for an entire family
requires the condition throughout that family.

Do not assume that a Schur fold itself is such a fixed observation. Its
effective conductances depend on the parameters, and equality of partition
polynomials does not automatically identify sample spaces or supply a
parameter-independent coupling. The same caution applies to the signed
Hessian of a ratio of partition functions.

**First experiment:** construct a fixed sample map on expanded, decorated
forest configurations from opportunity B. Compare the independently computed
Fisher difference with its conditional-covariance residual. Test whether the
two elimination orders give the same total residual but different conditional
decompositions. If no suitable fixed map exists, record the parameter-dependent
transition term explicitly. That failure would explain why the simpler
data-processing adapter cannot apply.

### D. Classify which forest ensembles retain negative dependence

[Work 1206](work-1206.md) already knows the spanning-tree transfer-current
formula and negative pair correlations. There is a broader established
framework: real-stable generating polynomials and strongly Rayleigh measures
give powerful negative-dependence properties and closure operations.
[Borcea, Brändén, and Liggett, *Negative dependence and the geometry of polynomials*.](https://arxiv.org/abs/0707.2340)

The opportunity is to determine the exact boundary of transport into the
project's rooted and marked ensembles. A nonzero boundary-rooted forest
partition is a determinant of a principal Laplacian block; equivalently,
identifying its roots gives a spanning-tree model with labelled edges and
discarded loops. This suggests a direct stable-polynomial adapter. Arbitrary
marked partitions need a separate check.

Here is an exact hostile example for that extension. Take boundary vertices
`a,b,c`, interior vertex `s`, and edges

\[
ab:x_0,\quad as:x_1,\quad sb:x_2,\quad sc:x_3.
\]

Groves realizing the boundary partition `{a,b}|{c}` have partition function

\[
Z=x_0x_1+x_0x_2+x_0x_3+x_1x_2.
\]

At positive conductances `(1,1,1,2)`, the four groves have weights
`1,1,2,1`. Both series-edge indicators have mean `2/5`, while their joint
inclusion probability is `1/5`. Thus

\[
\operatorname{Cov}(1_{as},1_{sb})=\tfrac15-\tfrac4{25}
=\tfrac1{25}>0.
\]

Even this small marked-grove measure is not strongly Rayleigh. Its support
also fails the matroid basis-exchange test: from basis `{ab,sc}` toward
`{as,sb}`, removing `ab` cannot be repaired by either incoming edge.
Positivity of weights, positive semidefiniteness of Fisher information, and
negative off-diagonal covariance are different conditions.

**First experiment:** classify small partition constraints under which
stability survives. Reuse tree and rooted-forest certificates as positive
controls and this four-edge model as a negative control. Compute symbolic
Rayleigh differences to infer a missing topology or partition hypothesis.
Publish a guarded stability production if a useful family survives. The
counterexample should prune future false matroid analogies automatically.

### E. Reopen singular network response as a linear relation

[Work 1172](work-1172.md) separates removable floating gauges from coupled
signed singularities, and [Work 1203](work-1203.md) adds deformation germs
and poles. Those distinctions should remain. There is also a promising
bridge to the actual relational composition already implemented in Work 743.

Over a field, retain the boundary potential/current relation

\[
\mathcal R_L=
\{(u_B,j_B):\exists u_I,\quad
L_{IB}u_B+L_{II}u_I=0,\quad
j_B=L_{BB}u_B+L_{BI}u_I\}.
\]

When `L_II` is invertible, this is the graph of the usual response map.
At a singularity it still records the admissible potentials and currents,
even when no response function exists on all boundary potentials.

For example, put conductances `1` and `-1` on a two-edge path with its middle
vertex internal. The interior equation becomes `u_1 = u_2`. The boundary
currents satisfy `j_1 + j_2 = 0`, with arbitrary `j_1`. The relation is
well-defined although a total potential-to-current matrix is unavailable.

The categorical source is concrete, not a new global ontology: Baez and
Fong construct compositional black-box semantics for passive linear networks
using Lagrangian relations. Extending the project's signed singular examples
requires its own scoped algebraic reconstruction; the source's passive
hypotheses should not be silently enlarged.
[Primary source: *A Compositional Framework for Passive Linear Networks*.](https://arxiv.org/abs/1504.05625)

**First experiment:** implement the relation by exact nullspace/projection
calculations on the existing singular fixtures. Compare simultaneous and
staged existential elimination and retain the internal-solution fibre.
This can yield a network-to-relational-chart adapter that continues through
some points where the response-function grammar stops. It does not give a
smooth response jet at a pole or preserve hidden interior histories by itself.

### F. Use the older arithmetic charts as an independent discovery benchmark

The prime-switched presentation family, higher jets, and primary thickness
already supply an excellent second domain. The improvement is adaptive
observer selection across generated families, rather than another isolated
fixed-depth jet example.

For bounded presentations over `Z[q]` or the existing Laurent ring, generate
collisions under Smith specialization, residue-field ranks, support, and
Fitting data. Then search small test algebras such as
`F_p[epsilon]/(epsilon^(n+1))` for a least-cost separator. Retain orientation
and coefficient labels. Learn which hypothesis distinguishes the failed
transport, then reconstruct its general mathematical meaning.

[Work 563](work-563.md) already exhibits modules with equal first jets and
different higher thickness. The successors in
[the higher-jet atlas](higher-jet-homological-sieve-atlas.md) should be reused.
The task is to choose and compose these observers automatically. A bounded
search must report “no separator within this budget,” not module isomorphism:
the family `R/(p,q^n)` itself warns against a universal fixed jet-depth claim.

**First experiment:** freeze a new presentation family before choosing a
winning pair. Compare a fixed observer order with adaptive selection by the
number of unresolved collisions separated per computation. After selecting
the observer policy, test it on withheld primes, primary exponents, and matrix
support patterns. This gives a discovery benchmark whose success cannot be
explained solely by the current grove campaign's carefully prepared inputs.

### G. Connect relative attachments to Morse and Floer flow categories

The inspected repository contains no Floer or Fukaya construction or adapter.
The nearby cellular and Morse work, including [Work 456](work-456.md), retains
an explicit boundary before Conley-index or continuation claims. Floer theory
is therefore a new research direction for this atlas, not an interpretation
already established by its existing attachment grammar.

The relevant mathematical precedent is the Cohen–Jones–Segal program of
Floer homotopy theory. In suitable settings, compactified trajectory spaces
determine stable cell-attaching maps, realizing a Floer complex as a
CW-spectrum or related stable object. For regular unparametrized trajectories,

\[
\dim\mathcal M(x,y)=\mu(x,y)-1,
\]

where `mu(x,y)` is the relative index. Isolated trajectories define the
differential. With the appropriate compactification, ends of one-dimensional
families describe broken trajectories and give the boundary cancellation
behind `d^2 = 0`. Higher-dimensional moduli spaces retain further attaching
data. Compactness, transversality, and gluing are substantive requirements;
the framed spectrum construction additionally requires compatible framings.
Bubbling can obstruct the simple broken-trajectory description.
[Primary source: Cohen, *Floer homotopy theory, realizing chain complexes by module spectra, and manifolds with corners*.](https://arxiv.org/abs/0802.2752)

**Proposed adapter:** make a flow category a native chart. Its objects are
critical points or periodic orbits, and its morphism spaces are compactified
trajectory moduli. Retain relative index, orientations, boundary strata,
composition maps, and any required framing or coefficient data. The chain
complex and its homology become observers of this richer chart. A numerical
trajectory census or a matrix satisfying `d^2 = 0` does not reconstruct it.

The project must separately establish how relative index maps to its relative
attachment rank. Index difference, moduli-space dimension, ambient geometric
dimension, and the grammar's semantic attachment role should remain distinct
coordinates until that adapter is proved. This is also an opportunity to test
whether the current attachment language expresses geometric composition
boundaries without losing their product structure.

**First experiment:** begin with finite-dimensional Morse theory on the
two-torus, using `f(theta,phi) = cos(theta) + cos(phi)` and the product metric.
Its four critical points give a small, explicit model with index levels
`0,1,1,2`. Reconstruct the trajectory spaces, signed zero-dimensional counts,
and compactified one-dimensional boundaries. Export those data to a typed
attachment chart and compare its chain homology with the torus's known
homology. This is a proposed experiment, not a computation performed by this
audit.

Use a missing broken-trajectory endpoint as a hostile control: retain the
same chain differential but remove one declared endpoint of an interval
moduli space. A geometric boundary checker should reject the incomplete
attachment even though the unchanged matrix still satisfies `d^2 = 0`.
After this adapter works, compare two Morse choices through explicit
continuation data and select one sourced Floer example with the necessary
analytic hypotheses. A useful outcome is a reusable attachment or continuation
law, or an obstruction identifying geometric data the current grammar cannot
yet express. Floer homology itself need not be the first deliverable.

## 5. External bridges and campaign priorities

The project should distinguish three achievements when citing literature:
recognizing a relevant theorem, translating its statement into the atlas,
and implementing the adapter on a native example. Each is useful; they
create different search capabilities.

For instance, [the planar grove chart](grove-plucker-planar-chart.md)
carefully identifies the expanded electrical boundary-measurement adapter.
Its implementation runs a wheel partition panel and an independent positive
`Gr(2,5)` control. Those panels do not themselves calculate the map from the
wheel's groves to that Grassmannian control. The file explicitly retains the
need for the expanded adapter. That existing open port deserves a constructive
experiment before the grammar treats the two controls as an executable route.

[Lam's electroid construction](https://arxiv.org/abs/1402.6261) and
[Chepuri–George–Speyer's isotropic Grassmannian description](https://arxiv.org/abs/2106.15418)
provide precise targets. Compute one native boundary-measurement matrix,
its sign convention, and its grove/Plücker coordinates, then verify one actual
electrical move through the map. Distinguish dual Grassmannian conventions
explicitly. This is a recommendation to implement a known bridge, not a
claim that the project overlooked the literature entirely.

Apply the same rule to the recurring Kähler, condensed, and perfectoid ports:
name the smallest missing object, completed tensor calculation, comparison
map, or naturality square. If the necessary source data have not changed,
leave the port dormant until a new production can address it. Reserve some
research capacity for independently chosen older charts so that the newest
campaign does not define the whole future search distribution.

| Priority | Deliverable | Evidence that it improved discovery |
|---|---|---|
| Immediate | A successor route checker with ordered boundaries, composability, and contextual guard discharge; honest labels for feature-subset counts | It rejects the reproduced malformed path while preserving the valid comparison. Generated routes replay through actual productions. |
| Next infrastructure iteration | A bounded constructor-driven search on one network chart and one presentation chart | At least one candidate is reconstructed from inputs without a hand-entered candidate row; all provenance and budgets are available. A null result is reported honestly. |
| Next mathematical iteration | Response-collision and marked-partition classification, beginning with opportunities A and D | A new residual, a necessary guard, or a general theorem is established beyond the two audit controls. |
| Following bridge iteration | A common refinement for a small boundary flag, with conditional information transport if applicable | The construction explains a direct/staged fibre discrepancy and supplies an executable composition or a precise obstruction. |
| Selective realization | Singular-response relations or one actual electrical Grassmannian adapter | A previously blocked typed composition becomes executable on a native fixture. |
| Frontier incubation | A finite Morse flow-category adapter as the first step toward Floer homotopy theory, opportunity G | The chart reconstructs trajectory boundaries and rejects missing geometric data that the chain differential alone cannot detect. |

For a small discovery dashboard, measure independently generated candidate
families, distinct minimized counterexamples, proof obligations discharged,
verified adapters reused outside their original campaign, and search cost on
withheld tasks. Give syntactic variants and feature subsets no additional
discovery credit. A theorem's number of checks and a chart's connectedness
remain useful engineering facts, but they are not substitutes for those
outcomes.

The formal checking gate should stay selective. First formalize the reusable
composition and boundary laws that this experiment exercises. Mathematical
exploration should not wait for the entire archive to be formalized, nor
should new templates receive theorem authority merely because their
serialization is well checked.

## 6. Reproducing the audit's bounded checks

The following commands run from the repository root and do not write evidence
or rerun the historical campaign gates. The first recomputes the three small
ranker outputs and compares route totals to feature-subset counts.

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python - <<'PY'
import importlib
from math import comb

for name, depth in (
    ("dirichlet_stasheff_blind_search", 2),
    ("response_jet_forest_blind_search", 3),
    ("grove_plucker_blind_search", 3),
):
    module = importlib.import_module(name)
    corpus, search = module.products()
    subsets = sum(
        sum(comb(sum(row["feature_bits"]), j) for j in range(depth + 1))
        for row in corpus["candidates"]
    )
    print(name, search["winner"], search["total_routes"], subsets)

import grove_plucker_blind_search as g

def coordinates(row):
    return (
        row["clean_reconstruction_available"],
        row["hostile_control_available"], row["axis_count"],
        min(row["sample_count"], 120) // 5, sum(row["feature_bits"]),
        sum(x == 1 for x in row["sieve_signature"]),
        row["defect_retained"], row["endpoint_coverage"],
        -row["guard_count"],
        -sum(x == -1 for x in row["sieve_signature"]), -row["risk"],
    )

rows = g.candidates()
winner = next(row for row in rows if row["id"] == "X014")
w = coordinates(winner)
assert all(all(a >= b for a, b in zip(w, coordinates(r))) for r in rows)
assert all(any(a > b for a, b in zip(w, coordinates(r)))
           for r in rows if r["id"] != winner["id"])
print("X014 dominates every other supplied candidate:", g.score(winner))
PY
```

Observed route totals are `184`, `1417`, and `3235`; each equals its
corresponding subset count. The dominance assertions pass and the score is
`193`.

This second command reproduces the route bug and the two grove controls using
the existing exact arithmetic helpers. Their elementary mathematical
derivations are given in section 4, so the conclusions do not rest solely on
these helper implementations.

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python - <<'PY'
from fractions import Fraction as Q
from itertools import combinations
import relative_descent_atlas_queries as query
from grove_graph_common import grove_ensemble, grove_partition_ensemble
from grove_response_common import response

right = ("R.kahler-flux",)
valid = ("R.kahler-law", "R.law-current", "R.current-flux")
bad = ("R.kahler-law",) + valid
for route in (valid, bad):
    result = query.coherence_query(route, right)
    print("composable, certified_equal:",
          result["left"]["composable"], result["certified_equal"])

boundary = (0, 1, 2, 3)
star_edges = tuple((i, 4, 1) for i in boundary)
mesh_edges = tuple((i, j, Q(1, 4)) for i, j in combinations(boundary, 2))
models = (
    ("star", boundary + (4,), star_edges),
    ("mesh", boundary, mesh_edges),
    ("mesh_with_leaf", boundary + (4,), mesh_edges + ((0, 4, 4),)),
)
responses, ratios, phis, pair_totals = [], [], [], []
for name, vertices, edges in models:
    responses.append(response(vertices, edges, boundary))
    phi = sum(w for _, w in grove_ensemble(vertices, edges, boundary))
    phis.append(phi)
    pair_totals.append(tuple(
        sum(w for _, w in grove_ensemble(vertices, edges, boundary, pair))
        for pair in combinations(boundary, 2)
    ))
    z = sum(w for _, w in grove_partition_ensemble(
        vertices, edges, boundary, ((0, 1), (2, 3))))
    ratios.append(z / phi)
    print(name, "Phi:", phi, "two-pair ratio:", z / phi)
assert responses[0] == responses[1] == responses[2]
assert ratios == [Q(0), Q(1, 16), Q(1, 16)]
assert phis[0] == phis[2] == Q(4)
assert pair_totals[0] == pair_totals[2] == (Q(1),) * 6

edges = ((0, 1, 1), (0, 3, 1), (3, 1, 1), (3, 2, 2))
ensemble = grove_ensemble((0, 1, 2, 3), edges, (0, 1, 2), (0, 1))
z = sum(w for _, w in ensemble)
p1 = sum(x[1] * w for x, w in ensemble) / z
p2 = sum(x[2] * w for x, w in ensemble) / z
p12 = sum(x[1] * x[2] * w for x, w in ensemble) / z
assert p12 - p1 * p2 == Q(1, 25)
print("marked-grove covariance:", p12 - p1 * p2)
PY
```

At the audited commit, the valid and malformed routes print `(True, True)`
and `(False, True)`. The grove assertions pass. These are bounded audit
diagnostics and proposed controls for successor work. This document adds
advice and evidence; it does not promote new project theorems, change the
roadmap, or modify existing code and certificates.
