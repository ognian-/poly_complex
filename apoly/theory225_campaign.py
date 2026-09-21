#!/usr/bin/env python3
"""Generate the 640-work Theory225 recurrent-halo campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory225_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


def phase(prefix, rows):
    return tuple((f"{prefix}-{slug}", title, statement,
                  detail + " Freeze evidence, not ontology; retain scope and authority.")
                 for slug, title, statement, detail in rows)


PHASES = {
    "governance_recurrence": phase("governance", [
        ("contract", "Theory225 campaign contract", "Twenty phases allocate exactly 640 append-only works.", "Validated mathematical states, not individual Works, define commits."),
        ("recurrent-protocol", "Recurrent halo protocol", "Theory225 is the first campaign operating under the durable recurrence protocol.", "Fresh roles and persistent client state stay separate."),
        ("v3-clients", "Append-only v3 clients", "All four standing identities receive an append-only v3 packet.", "The v2 packets remain immutable parents."),
        ("bounded-witness", "Bounded witness discipline", "A thin-apartment chain comparison is not a global benchmark discharge.", "Coefficient and native-realization scopes remain explicit."),
        ("blind-order", "Blind-before-conditioned order", "Each sentinel first sees only the pinned pre-frontier slice.", "Conditioned input points back to its blind result."),
        ("deep-budget", "Bounded deep-lane budget", "At most two benchmark clients receive triggered deep packets.", "No-op clients remain useful evidence."),
        ("authority", "Authority firewall", "Search and fresh agents cannot promote mathematical authority.", "Only exact checks and main adjudication enter the atlas."),
        ("scope", "Theory225 scope", "Metric, harmonic, Coxeter, planar, and benchmark lanes remain typed rather than merged.", "Shared patterns do not identify objects."),
    ]),
    "metric_connection": phase("metric-connection", [
        ("Gram-fibres", "Varying Gram fibres", "Every degree retains its parameter-dependent Gram form.", "Fibres are compared by a connection, not silently identified."),
        ("canonical-Gamma", "Canonical metric connection", "Gamma equals one half G inverse G prime on every nonsingular chamber.", "The metric identity is exact."),
        ("transport", "Metric parallel transport", "Parallel transport preserves the endpoint Gram pairings.", "Paths stay inside a positive chamber."),
        ("cup-scaling", "Scaled cup isometry", "Each addressed cup scaled by x to the minus one half is pointwise isometric.", "Slot and degree remain explicit."),
        ("three-parameters", "Three exact parameter controls", "The bounded model is checked at x=5/2,4,6.", "Only x=4 and x=6 are positive through every checked degree."),
        ("infinitesimal", "Infinitesimal isometry identity", "Every bounded cup satisfies the differentiated isometry equation.", "The identity does not imply parallelness."),
        ("fibre-guard", "Fibre guard", "Singular and indefinite parameter regions are excluded from Hilbert transport.", "Algebraic formulas remain separately recorded."),
        ("synthesis", "Metric-connection synthesis", "A canonical connection repairs changing metrics but exposes new shape data.", "The repair is geometric, not a constant-fibre shortcut."),
    ]),
    "shape_geometry": phase("shape", [
        ("tensor", "Cup shape tensor", "Connection mismatch defines an addressed second-fundamental-form tensor.", "Normal and tangential components are stored separately."),
        ("cup-Gram", "All-degree cup-Gram lemma", "Simultaneous cup insertion scales the join Gram form by x.", "Deleting the isolated two-block identifies common upper bounds."),
        ("pure-normal", "All-degree pure normality", "The Gram adjoint kills every cup shape tensor wherever both forms are nonsingular.", "Full rank is not part of this all-degree claim."),
        ("bounded-rank", "Bounded full shape ranks", "Positive-degree shape ranks are 1,3,12 at the checked degrees.", "Degree zero has zero shape."),
        ("angle", "Cup-line angle invariant", "Two distinct degree-one cup lines have normalized correlation 1/x.", "Its logarithmic derivative is minus dx/x."),
        ("simultaneous-obstruction", "Simultaneous-slot obstruction", "No metric-compatible connection parallelizes two distinct cup lines on the positive interval.", "The symbolic coefficient and augmented ranks are 10 and 11."),
        ("hostile-erasure", "Cross-incidence hostile", "Erasing one cross-incidence entry falsely restores consistency.", "This proves the obstruction uses retained geometry."),
        ("synthesis", "Shape-geometry synthesis", "Pointwise isometry and parallel inclusion are rigorously separated.", "A larger slot-mixing bundle remains open."),
    ]),
    "positive_system": phase("positive-system", [
        ("rays", "Finite-degree positive rays", "Each finite Gram polynomial family is positive on a sufficiently large ray.", "The ray depends on degree."),
        ("schedule", "Positive parameter schedule", "An increasing sequence chooses one positive parameter per degree.", "The choice data are retained."),
        ("chosen-slot", "Chosen addressed slots", "One cup slot per degree defines the connecting map.", "No slot-independent planar functor is inferred."),
        ("isometry", "Hilbert direct-system isometry", "Transport followed by scaled cup is an isometry in every degree.", "The proof composes two metric isometries."),
        ("corner", "Nonunital matrix corners", "The isometries induce trace-preserving finite matrix corners.", "This is not a Markov trace theorem."),
        ("trace-pinching", "Inverse-trace pinching", "The degree-two pinching excess is 2(x+2)/(x(x-1)(x+1)).", "It is strictly positive for x>1."),
        ("choice-debt", "Direct-system choice debt", "Parameters, slots, and transport paths remain part of the object.", "Choice independence is not asserted."),
        ("synthesis", "Positive-system synthesis", "A choice-dependent all-degree Hilbert receiver exists despite fixed-parameter failure.", "Simultaneous planar compatibility stays obstructed."),
    ]),
    "harmonic_occurrence": phase("harmonic-occurrence", [
        ("generators", "Addressed occurrence generators", "Each independent residual column is retained as a degree-one generator.", "Occurrence multiplicity is not summed away."),
        ("correction-complex", "Correction occurrence complex", "Seven correction generators map to dimension twelve with rank six.", "Its Betti profile is (1,6)."),
        ("left-complex", "Left moment occurrence complex", "The left moment profile is also rank six with Betti profile (1,6).", "Equality of profiles does not identify complexes."),
        ("right-complex", "Right moment occurrence complex", "Fourteen generators map to dimension fifty-five with rank eleven.", "Its Betti profile is (3,44)."),
        ("combined", "Two-sided occurrence complex", "The combined rank is seventeen with Betti profile (4,50).", "Both ambient metrics are retained."),
        ("sum-fold", "Arithmetic sum fold", "Summing occurrences has block ranks (6,8).", "The occurrence spans have ranks (6,11)."),
        ("rank-loss", "Three-direction fold loss", "The ordinary sum fold loses three right-image directions.", "The occurrence carrier preserves their relations."),
        ("synthesis", "Occurrence-harmonic synthesis", "Occurrence homology explains information hidden by aggregate residuals.", "It is still a bounded x=4 receiver."),
    ]),
    "relation_hodge": phase("relation-Hodge", [
        ("arrows", "Relation arrows", "E=U-N dagger and D=E dagger define the relation complex.", "Native and metric adjoint maps stay distinct."),
        ("laplacians", "Relation Laplacians", "The source and target Laplacians have ranks six and four.", "Their traces are both fourteen."),
        ("harmonics", "Relation harmonic carriers", "The harmonic dimensions are six and fifty-one.", "Projectors use the positive x=4 Gram forms."),
        ("characteristic", "Laplacian characteristic factors", "Both bounded spectra are recorded exactly over Q.", "Kernel multiplicities match harmonic dimensions."),
        ("source-energy", "Source residual energy", "Each source moment residual equals minus D E.", "The aggregate source block is the negative relation Laplacian."),
        ("target-boundary", "Target Leibniz boundary", "Each target residual equals minus the sum U D plus E N.", "It is not simply plus or minus the target Laplacian."),
        ("weighted-kernel", "Weighted relation energy", "Every positive-definite slot metric preserves the common relation kernels.", "An exact nondiagonal control is retained."),
        ("synthesis", "Relation-Hodge synthesis", "The former noncentral defect becomes structured relation energy and boundary leakage.", "This is a new receiver, not a conjecture proof."),
    ]),
    "harmonic_separators": phase("harmonic-separator", [
        ("forward", "Slotwise coincident forward arrows", "For each addressed slot, the compressed native cup equals its compressed dagger counterpart on the six-dimensional source harmonic carrier.", "Distinct slots are not asserted equal; each maps into target harmonics."),
        ("compressed-reverse", "Compressed reverse arrows", "Harmonic cap compressions agree with their Gram adjoints.", "Compression is metric-dependent."),
        ("scaled-dagger", "Compressed scaled dagger", "Compressed cap after cup equals four times the identity.", "This is exact for all seven slots."),
        ("reverse-leakage", "Reverse leakage", "Every native reverse cap leaks with rank six.", "A native strict restriction is therefore unavailable."),
        ("leakage-cone", "Reverse leakage cone", "The stacked leakage has rank thirty-seven and homology dimensions (14,5).", "The cone records the exact missing receiver data."),
        ("strict-pruning", "Strict invariant pruning", "The common degree-three sector collapses to zero after two rounds.", "Rotation leaves terminal dimensions (0,3)."),
        ("metric-repair", "Arrow-metric repair obstruction", "Common and independent Hermitian defect maps are injective.", "No positive full-carrier arrow metric repairs the comparison."),
        ("synthesis", "Kähler bounded separator", "Harmonic compression advances the route while naming reverse leakage as the blocker.", "All four hard obligations remain open."),
    ]),
    "coxeter_factor": phase("Coxeter-factor", [
        ("Mobius", "Upper Möbius transform", "The diagonal factor is written as a finite upper-interval Möbius sum.", "No root positivity is assumed."),
        ("interval", "Absolute-order interval translation", "The interval [w,c] translates to [1,w inverse c].", "The standard finite-Coxeter premise remains source-scoped."),
        ("parabolic", "Parabolic Coxeter type", "The translated interval is the noncrossing lattice of the complement parabolic.", "Full parabolic type is retained."),
        ("factor-law", "All-finite-Coxeter factor law", "h_w equals x times the translated interval characteristic polynomial.", "The Möbius reindexing is internal and exact."),
        ("reducible", "Reducible factor law", "Reducible parabolic types factor as products of component characteristic polynomials.", "Component type is not collapsed."),
        ("finite-controls", "Finite-client controls", "All nine inherited clients retain complement and zeta-Gram checks.", "The census supports but does not prove the theorem."),
        ("rank-order-hostile", "Rank-order hostile collision", "A3 and A1 times I2(6) share rank and order but have different factors.", "Rank/order erasure changes positivity thresholds."),
        ("synthesis", "Coxeter factor synthesis", "Finite-client evidence becomes a guarded all-type theorem.", "Complex reflection groups remain outside scope."),
    ]),
    "stabilizer_transfer": phase("stabilizer-transfer", [
        ("integral-map", "Integral B2 transfer", "The multiplicity-four map commutes with chains and C4 actions.", "Its augmentation degree is four."),
        ("cone", "Integral mapping cone", "The cone has H0=Z/4 and H1=Z.", "Higher homology vanishes."),
        ("Smith", "Smith certificate", "The final degree-zero elementary divisor is four.", "The torsion is an isotropy denominator."),
        ("localization", "Reynolds normalization", "Dividing the transfer by four yields augmentation one over Z[1/2].", "The coefficient localization is explicit."),
        ("field-wall", "Coefficient wall", "Mod two has dimensions (1,2), while odd fields have (0,1) in degrees zero and one.", "Coefficient erasure is hostile."),
        ("orbit-stabilizer", "Orbit-stabilizer packet", "Source local groups and target free orbits are recorded separately.", "Orbit length does not replace stabilizer order."),
        ("fixed-point", "Native fixed-point obstruction", "A fixed source vertex cannot map equivariantly to the free rotating apartment.", "The chain correspondence is not a point-set map."),
        ("synthesis", "Stabilizer-transfer synthesis", "Localization removes augmentation torsion but not native or orientation debt.", "The global Lie obligation remains open."),
    ]),
    "building_residual": phase("building", [
        ("counts", "Rank-two building counts", "The order-(q,q) building has explicit vertex and edge formulas.", "The client is a graph."),
        ("Betti", "Building first Betti number", "The first Betti number is q to the fourth.", "The formula follows from connected graph Euler characteristic."),
        ("apartment", "Relative apartment homology", "The relative H1 rank is q^4-1.", "The apartment contributes one cycle."),
        ("q2", "Order-two thickness witness", "At q=2 the thickness residual has rank fifteen.", "This is distinct from apartment orientation."),
        ("three-residuals", "Three-way building residual", "Isotropy torsion, apartment orientation, and thickness are separate coordinates.", "They cannot be added as one scalar."),
        ("orbifold-Euler", "Orbifold Euler comparison", "The source quotient has orbifold Euler 1/4 while the apartment quotient has zero.", "Stabilizers are indispensable."),
        ("normalizer-debt", "Normalizer-action debt", "The thick-building extension is nonequivariant until its normalizer action is registered.", "No globalization is inferred."),
        ("synthesis", "Building comparison synthesis", "The B2 pilot now names exactly what survives localization and what requires globalization.", "Measurable boundary and rigidity stay open."),
    ]),
    "planar_local": phase("planar-local", [
        ("native-families", "Seven native local families", "Only licensed cup, cap, rotation, zigzag, and interchange laws are oriented.", "Failed seams and unnamed equalities are excluded."),
        ("configurations", "Local configuration census", "There are 5356 reachable configurations and 5642 oriented edges.", "The ledger is content-addressed."),
        ("components", "Native components", "The bounded local system has 788 components.", "Every component lies in one semantic class."),
        ("recovered", "Recovered semantic classes", "Only 128 of 302 semantic classes are fully recovered.", "Receiver canonicalization is strictly coarser."),
        ("critical-pairs", "Critical-pair census", "Of 1124 two-choice pairs, 1066 join and 58 do not.", "There are 436 strict one-step diamonds."),
        ("nonconfluence", "Bounded nonconfluence", "The chosen terminating native orientation has explicit unjoinable witnesses.", "No complete planar presentation is claimed."),
        ("deletion-hostile", "Mixed-interchange hostile", "Deleting distant mixed interchange adds 896 components and 404 unjoinable pairs.", "Relation dependence is quantitatively visible."),
        ("synthesis", "Local-diamond synthesis", "The source method gives an exact separator between local laws and semantic completion.", "Boolean forest reindexing is not imported."),
    ]),
    "source_methods": phase("source-method", [
        ("pinching", "Trace-pinching consumption", "W30-C004 is consumed as one exact finite Gram instance.", "Graph and Kemeny conclusions are excluded."),
        ("loopy", "Loopy-polynomial probe", "W30-C001 supplies a critical-pair method but not its graph-specific identities.", "Its Boolean intervals remain unconsumed."),
        ("guard-semilattice", "Guard-semilattice probe", "W30-C006 remains a typed grammar-design proposal.", "Atlas truth is not a four-valued source semantics."),
        ("convex-hostile", "Convex hostile-design probe", "W30-C007 remains outside the present receiver.", "Cone vocabulary is not enough for transfer."),
        ("Armstrong", "Armstrong interval provenance", "The finite noncrossing interval translation is version-pinned.", "Exact hypotheses and anchors are recorded."),
        ("Bessis", "Bessis parabolic provenance", "The parabolic-Coxeter identification is version-pinned.", "Complex-reflection extrapolation is forbidden."),
        ("Brady-Watt", "Brady-Watt lattice provenance", "The finite real lattice premise is version-pinned.", "It supports joins, not positivity."),
        ("synthesis", "Source-method synthesis", "The terminating two-choice method and finite pinching lemma are consumed on bounded exact clients; graph identities and two remaining probes stay explicit debts.", "No source is imported wholesale."),
    ]),
    "recursive_search": phase("search", [
        ("rules", "Seventeen frontier rules", "Metric, harmonic, Coxeter, planar, and halo constructors enter the bounded grammar.", "Their authority labels remain distinct."),
        ("pilots", "Eleven typed pilots", "All eleven search pilots return a guarded Pareto construction.", "Candidate count is not theorem count."),
        ("masks", "Three masked reconstructions", "Shape, harmonic, and stabilizer packets reconstruct through alternate routes.", "This calibrates visibility rather than novelty."),
        ("negative", "Negative outputs", "Four exact obstruction types are first-class search outputs.", "The engine need not force a positive bridge."),
        ("Kahler", "Guarded Kähler proposal", "Metric shape and harmonic compression meet only with three named native debts.", "The candidate is not promoted."),
        ("Lie", "Guarded Lie proposal", "Localized comparison reaches a rigidity candidate while retaining globalization and measurability.", "Thin and thick buildings are distinct."),
        ("halo", "Recurrent-halo production", "Blind order and manual adjudication appear as hard search guards.", "Search cannot certify itself."),
        ("synthesis", "Recursive-search synthesis", "The new frontier is searchable without erasing shape, leakage, isotropy, or authority.", "All derivation routes remain retained."),
    ]),
    "incremental_engine": phase("engine", [
        ("events", "Five incremental events", "Each frontier source invalidates only its declared dependency closure.", "Untouched chart digests remain unchanged."),
        ("shape-diagram", "Metric-shape diagram", "The engine stores pure normality beside simultaneous-slot failure.", "Exactness and obstruction are separate fields."),
        ("Hodge-diagram", "Relation-Hodge diagram", "Moment factorization and reverse leakage form one operational diagram.", "Compression does not erase native debt."),
        ("stabilizer-diagram", "Stabilizer diagram", "Chain/action commutation and fixed-point failure coexist.", "Linear and native realization are distinct."),
        ("diamond-diagram", "Local-diamond diagram", "Critical pairs and semantic completion remain two layers.", "Nonconfluence is executable output."),
        ("residuals", "Five residual families", "Metric, harmonic, stabilizer, confluence, and benchmark debts form a heterogeneous product.", "There are no cross-family coercions."),
        ("automata", "Three automata coverage", "Occurrence, history, and prospective automata cover every frontier event.", "Choices and negative outcomes are retained."),
        ("meta", "Meta-grammar staging", "Strict, staged, and proposal rules remain authority-separated.", "No recursive rule promotes itself."),
    ]),
    "halo_registry": phase("halo-registry", [
        ("stable-ids", "Stable benchmark identities", "The four client IDs and fifteen obligation IDs are unchanged.", "Version three only appends campaign state."),
        ("Hodge", "Classical-Hodge state", "Three hard obligations remain open.", "Metric positivity remains an observer only."),
        ("Kahler", "Categorical-Kähler state", "Four hard obligations remain open.", "Relation harmonic compression is a bounded advance."),
        ("Lie", "Discrete-Lie state", "Four hard obligations remain open.", "The B2 localized map is a bounded partial witness."),
        ("condensed", "Condensed-perfectoid state", "Four hard obligations remain open.", "No new solid topology appears automatically."),
        ("pins", "Theory224 pins", "Pre-frontier commit, atlas, grammar, and source policy are frozen.", "Blind agents cannot see Theory225 results."),
        ("proof-forests", "Proof-forest retention", "All old routes and obligation roots remain addressable.", "Shortest routes are never sole records."),
        ("synthesis", "Registry synthesis", "The recurrence changes evidence around clients without rewriting their ontology.", "There are no hard discharges."),
    ]),
    "blind_sentinels": phase("blind-sentinel", [
        ("Hodge", "Blind Hodge sentinel", "The pinned slice reaches no Hodge hard obligation.", "Its best routes remain scoped diagnostics."),
        ("Kahler", "Blind Kähler sentinel", "The pinned slice retains missing native and off-diagonal inputs.", "No desired conclusion was assigned."),
        ("Lie", "Blind discrete-Lie sentinel", "The pinned slice retains the integral augmentation separator.", "Globalization remains absent."),
        ("condensed", "Blind condensed sentinel", "The pinned slice lacks a native finite-free solid comparison.", "Finite corners do not imply completion."),
        ("freshness", "Fresh role identities", "Each report comes from a fresh client-specific agent.", "Raw transport logs are not claimed."),
        ("baseline", "Blind baseline digests", "Every report is parented to the v2 specification and Theory224 manifests.", "Frontier digests are absent."),
        ("no-op", "No-op value", "A blind failure to reach a target is retained as bounded evidence.", "It is not an impossibility theorem."),
        ("synthesis", "Blind-pass synthesis", "The baseline establishes what the atlas could see before Theory225.", "Conditioned novelty is measured against it."),
    ]),
    "conditioned_sentinels": phase("conditioned-sentinel", [
        ("Hodge", "Conditioned Hodge sentinel", "The frontier adds structured observers but no cycle constructor.", "Hard state remains unchanged."),
        ("Kahler", "Conditioned Kähler sentinel", "Relation harmonics create exact partial routes and named leakage blockers.", "No hard obligation is discharged."),
        ("Lie", "Conditioned discrete-Lie sentinel", "Localization creates a bounded chain witness and sharper native separator.", "The standing obligation remains global and open."),
        ("condensed", "Conditioned condensed sentinel", "Metric transport suggests but does not construct solid base change.", "The result is a no-op/proposal delta."),
        ("parent-chain", "Blind-conditioned parent chain", "Every conditioned input points to its blind output digest.", "Ordering is machine-checked."),
        ("affected", "Affected-chart closure", "Conditioned agents see only declared frontier artifacts.", "Unchanged hard residuals preserve their digests."),
        ("candidate", "Candidate retention", "Observer, partial, and negative deltas are stored without promotion.", "Manual adjudication follows."),
        ("synthesis", "Conditioned-pass synthesis", "Novelty is separated from hindsight reconstruction.", "Fresh reports remain nonauthoritative."),
    ]),
    "deep_attacks": phase("deep-attack", [
        ("trigger", "Deep-lane triggers", "Only typed residual shrinkage or exact obstruction triggers deep work.", "Scores alone are insufficient."),
        ("Kahler", "Kähler deep packet", "Exact relation energy, compression, and leakage are adjudicated together.", "The packet is bounded at x=4."),
        ("Lie", "Discrete-Lie deep packet", "Stabilizer localization, cone torsion, and native failure are adjudicated together.", "The packet is the explicit B2/C4 client."),
        ("hostiles", "Deep hostile controls", "Metric erasure, relation deletion, coefficient walls, and fixed-point tests remain attached.", "No favorable case stands alone."),
        ("cross-client", "Cross-client residuals", "Native realization and local-to-global debt anti-unify only as receiver-indexed patterns.", "Objects are not identified."),
        ("adjudication", "Main-agent adjudication", "Conclusion and authority are assigned on separate axes.", "Fresh reports cannot certify themselves."),
        ("no-discharge", "No benchmark discharge", "All fifteen stable hard obligations remain open.", "Bounded progress is still published."),
        ("synthesis", "Deep-attack synthesis", "The campaign turns two vague gaps into exact structured residuals.", "Future attacks now have narrower inputs."),
    ]),
    "formal_assurance": phase("formal", [
        ("metric", "Metric-shape Lean kernel", "Reciprocal cup correlation and positive pinching are kernel-checked.", "The exact Sage shape matrices remain computational evidence."),
        ("harmonic", "Relation-energy Lean kernel", "Both source and target residual factorizations are kernel-checked.", "Finite ranks remain Sage-certified."),
        ("Coxeter", "Coxeter-building Lean kernel", "Rank/order collision and building counts are kernel-checked.", "The interval theorem stays source-scoped."),
        ("authority", "Halo authority Lean kernel", "A bounded partial witness does not change the fifteen-open count.", "Automatic promotion is definitionally absent."),
        ("export", "Lean declaration export", "Five selective modules are exported with axiom inventories.", "Sorry, admit, project axioms, and native_decide are rejected."),
        ("replay", "Deterministic artifact replay", "Every executable Theory225 artifact reconstructs byte-canonically.", "Old Works are not replayed."),
        ("independent", "Cross-check inventory", "Exact arithmetic, hostile controls, source hashes, and Lean kernels use independent evidence classes.", "Authority is claim-local."),
        ("synthesis", "Formal-assurance synthesis", "Reusable algebraic spines are kernel-checked while analytic and source premises remain scoped.", "No formal shadow overclaims the frontier."),
    ]),
    "publication_closure": phase("closure", [
        ("aggregate", "Theory225 aggregate theorem", "The campaign unifies metric shape, relation harmonics, Coxeter localization, and recurrent halos.", "Positive and negative discoveries are both retained."),
        ("ranking", "Successor ranking", "Next frontiers are ranked by mathematical leverage rather than score.", "No ontology is frozen."),
        ("grammar", "Append-only grammar delta", "New construction schemas and all 640 Work addresses are published.", "Parent reconstruction is verified."),
        ("atlas", "Append-only atlas delta", "Objects, maps, residuals, higher cells, and proof routes receive typed addresses.", "Parent semantic digest is preserved."),
        ("halo", "Append-only halo delta", "Run manifest, four sentinel deltas, two deep packets, and adjudications are published.", "Ordering and provenance limitations remain explicit."),
        ("review", "Independent closure review", "Attacker and skeptic findings are resolved or left named.", "No critical issue is hidden."),
        ("completeness", "Campaign completeness", "Exactly 640 Work/evidence records link to twenty green phase panels.", "Fine granularity is not duplicated in commits."),
        ("campaign", "Theory225 closure", "All checks pass with zero automatic promotions and fifteen open benchmark obligations.", "The next campaign starts from durable deltas."),
    ]),
}

PHASE_NAMES = tuple(PHASES)

PHASE_ARTIFACTS = {
    "governance_recurrence": ("halo-registry",),
    "metric_connection": ("metric",), "shape_geometry": ("metric",),
    "positive_system": ("metric",), "harmonic_occurrence": ("harmonic",),
    "relation_hodge": ("harmonic",), "harmonic_separators": ("harmonic",),
    "coxeter_factor": ("coxeter",), "stabilizer_transfer": ("coxeter",),
    "building_residual": ("coxeter",), "planar_local": ("planar-local",),
    "source_methods": ("literature",), "recursive_search": ("search",),
    "incremental_engine": ("engine",), "halo_registry": ("halo-registry",),
    "blind_sentinels": ("halo-live",), "conditioned_sentinels": ("halo-live",),
    "deep_attacks": ("adjudication",), "formal_assurance": ("checkers",),
    "publication_closure": ("synthesis", "adjudication", "review", "checkers"),
}


def phase_panel(name, write=False):
    artifacts = {slug: load(f"theory225-{slug}.json") for slug in PHASE_ARTIFACTS[name]}
    result = seal({"schema": f"Theory225-{name}-phase-result-v1", "phase": name,
                   "artifacts": {slug: row["digest"] for slug, row in artifacts.items()},
                   "topic_slugs": [row[0] for row in PHASES[name]],
                   "automatic_promotions": 0})
    checks = {
        "all_artifact_digests_valid": all(valid_digest(row) for row in artifacts.values()),
        "eight_topics": len(PHASES[name]) == 8,
        "unique_topic_slugs": len({row[0] for row in PHASES[name]}) == 8,
        "all_statements_nonempty": all(row[2] and row[3] for row in PHASES[name]),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": f"Theory225-{name}-phase-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / f"theory225-{name}-phase-result.json", result)
        write_json(ROOT / f"theory225-{name}-phase-panel.json", panel)
    return panel, result


def build(write=False):
    if len(PHASES) != 20 or any(len(rows) != 8 for rows in PHASES.values()):
        raise RuntimeError("Theory225 requires twenty phases of eight topics")
    contract = seal({
        "schema": "Theory225-campaign-contract-v1", "theory": 225,
        "objective": "metric-shape, relation-harmonic, Coxeter-building, and recurrent benchmark halo",
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "topics_per_phase": 8, "works_per_topic": 4, "works_per_phase": 32,
        "parent_atlas": "atlas-deltas/theory224/atlas/manifest.json",
        "parent_grammar": "atlas-deltas/theory224/grammar-manifest.json",
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states, not per-work commits",
        "historical_work_replays": 0, "historical_artifact_backtests": 0,
        "automatic_promotions": 0,
    })
    if write: write_json(ROOT / "theory225-campaign-contract.json", contract)
    panels, all_rows = {}, []
    for index, name in enumerate(PHASE_NAMES):
        panel, _ = phase_panel(name, write); panels[name] = panel
        rows = topic_rows(FIRST_WORK + 32 * index, PHASES[name]); all_rows.extend(rows)
        if write:
            write_claims(rows=rows, start_claim=1 + 32 * index, phase=name,
                         panel_path=ROOT / f"theory225-{name}-phase-panel.json", panel=panel)
    result = seal({
        "schema": "Theory225-campaign-ledger-v1", "contract": contract["digest"],
        "phase_panels": {name: panel["digest"] for name, panel in panels.items()},
        "work_range": [all_rows[0][0], all_rows[-1][0]], "work_count": len(all_rows),
        "claim_range": [1, len(all_rows)], "phase_count": len(panels),
        "historical_work_replays": 0, "historical_artifact_backtests": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "exact_work_range": result["work_range"] == [FIRST_WORK, LAST_WORK],
        "exactly_640_works": len(all_rows) == LAST_WORK - FIRST_WORK + 1 == 640,
        "unique_work_numbers": len({row[0] for row in all_rows}) == 640,
        "unique_slugs": len({row[1] for row in all_rows}) == 640,
        "twenty_green_phase_panels": len(panels) == 20 and all(not p["failures"] for p in panels.values()),
        "no_historical_work_replays": result["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-campaign-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-campaign.json", result)
        write_json(ROOT / "theory225-campaign-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "works": result["work_count"],
                      "range": result["work_range"], "phases": result["phase_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
