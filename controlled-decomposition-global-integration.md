# Controlled decomposition, response fibres, and reflective rule geometry

Status: integrated at Work 1773.

## 1. The common object is a controlled quotient with a typed fibre

The campaign finds one relation more general than its three source lanes. A
fold should be studied as

\[
 (q:X\to Y,\mathcal D_q,\Gamma_q,\operatorname{Res}_q,
 \operatorname{Prov}_q),
\]

where \(\mathcal D_q\) is the point-inverse decomposition, \(\Gamma_q\)
records ambient and control hypotheses, and `Res` records what the quotient
forgets. Its fibres have three distinct possible roles.

1. **Shrinkable fibre.** An all-scales ambient shrinking family makes the
   quotient a near-homeomorphism. Finite and null interval models are
   constructive examples.
2. **Reconstructible fibre.** The quotient is lossy, but a finite typed
   residual restores the source. Source/flat Peirce splitting and the
   sum/difference or BGP-complement folds are examples.
3. **Semantic-moduli fibre.** The fibre has intrinsic topology and should not
   be erased. Generic rank-two factorization fibres are `CP1=S2`; after one
   trace response they are `S1`; a framed projector completes them to points.

This is an atlas, not an assertion that every fibre lies in exactly one
globally decidable class. Wild decomposition spaces and non-ANR settings
remain open.

## 2. The higher-rank response laboratory

For a source star with arbitrary-dimensional source and one-dimensional
sinks, put

\[
 P_e=a_e^*a_e,\qquad S=\sum_eP_e,
\]

and use the source-native balanced flow at \(z=x+iy\), \(y>0\). Functional
calculus gives commuting operator differences even when the individual
\(P_e\) do not commute. The exact mass identity is

\[
 m'=\sum_e\operatorname{tr}
 \bigl(P_e(\gamma_eI-\Gamma)(\theta_eI-\Theta)\bigr)\le0.
\]

It is strict away from the zero representation. Thus every such source-star
flow is forward complete and converges to zero. This is strictly stronger
than the commuting-channel result that opened the lane.

Endpoint BGP reflection has an exact static complement

\[
 P+K=pI,
\]

but the middle curvature shifts by the state-dependent scalar \(pI\).
Same-\(z\) dynamic covariance holds for an isolated edge and fails with a
live second arm. Static reconstruction and dynamic conjugacy are therefore
separate cells.

Away from eigenvalue collision, the off-diagonal projector response has the
form

\[
 \dot\Pi_{ij}=-\frac{(\theta_1-\theta_3)[P,Q]_{ij}}{(s_i-s_j)^2}.
\]

At collision the correct object is the whole spectral block. Rees
degeneration and tropical valuation must retain coefficient residue, gap
order, projector residue, and HN/building flag in a strict information tower.

## 3. Decomposition theory and factorization strengthen each other

The map

\[
 (P,Q)\longmapsto S=P+Q
\]

is not merely a many-to-one computation. For positive rank-two \(S\),
whitening identifies its generic fibre with the rank-one projector space
`CP1=S2`. Adding \(p=\operatorname{tr}P\) cuts this to a Rayleigh level:
`S1` in the interior and a point at an endpoint. On rank-one \(S\), the fibre
is an interval.

The generic `S2` and `S1` fibres have nonzero reduced homology. In the
standard compact-ANR realization they are not cell-like point inverses, so
the corresponding quotient is not Bing shrinkable. This negative result is
constructive guidance: phase/projector is genuine factorization moduli, not
redundant syntax. Residual completion, rather than indiscriminate shrinking,
is the correct fold operation there.

Conversely, factorization gives explicit stratified test fibres on which
topological language has computational meaning. Rank, trace, spectral gap,
phase, and frame determine transitions

\[
 S^2\rightsquigarrow S^1\rightsquigarrow\{*\},
\]

while rank loss produces an interval. This turns `cell-like`, `acyclic`,
`small`, and `reconstructible` into distinguishable observer predicates.

## 4. The rule complex is another controlled quotient

The inherited grammar normalizes to 559 ground productions and 48 schemas.
Ground productions form vertices; produced-sort/input-slot matches form
incidences; overlapping and parallel derivations form higher cells. There are
810 length-two derivations and 72 nontrivial endpoint fibres in the first
chart. Only one external disjoint-support square initially has a native
filler.

Proof abbreviation is itself a fold from derivations to macro packets. It is
safe only when expansion remains available. A filled square identifies two
evaluations but does not erase its two boundary paths. This exactly parallels
the distinction between a reconstructible fibre and an erased fibre in the
geometric lane.

Search generated 609 macro candidates, retained 542 reversible certified
abbreviations, refuted ten false shortcuts by counterexample-guided guard
refinement, and exposed a 14-point Pareto frontier. None of those statistics
is theorem authority.

After independent adjudication, 42 native operations enter the persistent
grammar as `P608`--`P649`. The enlarged rule complex has 60 new-to-new
incidences and produces 60 second-round macro candidates. All 42 new outputs
and eight frozen cross-lane queries become reachable, and every displayed
route traverses an independently reconstructed step.

## 5. Relative object-per-dimension coordinates

This campaign strengthens object-per-dimension by making several dimensions
simultaneous rather than forcing them into one ambient degree:

\[
 (r_{\mathrm{fibre}},r_{\mathrm{control}},r_{\mathrm{response}},
   r_{\mathrm{valuation}},r_{\mathrm{proof}}).
\]

- fibre rank records topology or factorization moduli;
- control rank records covers, ambient maps, and all-scale coherence;
- response rank records derivatives needed after a lossy fold;
- valuation rank records support, residue, gap, projector, and flag layers;
- proof rank records rules, paths, overlap shells, and fillers.

These are relative attachment coordinates. The same datum can be a vertex in
one fibre, a residual face of another quotient, and a higher coherence cell
in the rule complex without semantic contradiction.

## 6. Connections to the established lineages

- **Fold:** gains a native fibre-decomposition classification and a sharp
  choice between shrinking, residual completion, and semantic moduli.
- **Poly/factorization:** gains geometric fibre topology, a Rees response
  tower, and a criterion explaining why phase/projector data is essential.
- **ETP:** receives the controlled quotient as a typed multi-operation
  receiver; arity and attachment are preserved by the promoted spans.
- **EML:** receives guarded analytic macro interfaces, but branch/domain data
  remains a residual and no EML identity is inferred from matrix analogy.
- **Work2/topology:** supplies proof-history and BGP/derived-heart fibres;
  higher fillers preserve paths rather than quotienting them away.
- **Kähler/dynamics:** gains a genuine noncommuting higher-rank source-star
  Lyapunov theorem and a sharply located BGP covariance boundary.
- **Tropical/perfectoid/condensed:** gains a residue-aware HN/building packet;
  a sheafified or condensed realization remains open.

## 7. Formal and global footprint

Nineteen Lean theorems formalize the stable algebraic spine: PL contraction
and collar expansion, metric compensation, complement and sum/difference
reconstruction, the spectral-gap denominator and collision control, mass-term
aggregation, phase-residue separation, proof-history retention, and the
nonpromotion of heuristic candidates. The imported deep topology and the
analytic Loewner argument are explicitly outside the formal claim.

The global relation atlas now contains 631 nodes, 1,300 typed edges, 412
higher cells, and 327 residual signatures. Its persistent grammar has 649
productions. The inherited atlas and every alternative proof path are
retained.

## 8. Live frontier

The next frontier is not a larger census. Four exact boundaries now meet:

1. classify wild or higher-dimensional fold fibres using complement, shape,
   and controlled-homology observers;
2. extend the source-star theorem to higher-rank sinks or non-source quiver
   orientations while retaining BGP's state-dependent shift;
3. replace singular eigenprojector charts by block-valued collision dynamics
   compatible with Rees/HN data; and
4. use the rule complex and a homological sieve to prioritize native fillers
   without converting search visibility into proof authority.

That intersection is the first plausible setting for a general controlled
residual-fibration theorem.

> **Freeze evidence, not ontology.**
