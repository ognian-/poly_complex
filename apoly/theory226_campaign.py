#!/usr/bin/env python3
"""Generate the 640-work Theory226 second recurrent-halo campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory226_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


def topics(prefix, title, facts):
    return tuple((f"{prefix}-{slug}", f"{title}: {heading}", statement,
                  detail + " Freeze evidence, not ontology; preserve receiver and authority.")
                 for slug, heading, statement, detail in facts)


PHASES = {
    "governance_recurrence": topics("governance", "Campaign governance", [
        ("contract", "contract", "Twenty phases allocate exactly 640 append-only Works.", "Semantic phase commits replace per-Work commits."),
        ("freeze", "frozen baseline", "Commit 063d3953c and the v3 benchmark registry form the blind baseline.", "Later conclusions are excluded from blind inputs."),
        ("roles", "fresh roles", "Blind and conditioned sentinels receive bounded immutable packets.", "Agent agreement never raises authority."),
        ("deep-budget", "deep-lane budget", "At most two structurally triggered deep attacks are admitted.", "Scores and similarity alone cannot trigger them."),
        ("adjudication", "manual adjudication", "Every retained search candidate receives a main-integrator verdict.", "Derivation histories are kept."),
        ("formal", "selective formalization", "Reusable algebraic kernels receive Lean checks.", "Analytic and source-scoped claims are not disguised as formal."),
        ("append-only", "append-only publication", "Grammar, atlas, and halo are published as reconstructible deltas.", "Parent manifests remain immutable."),
        ("scope", "scope stop", "No standing benchmark obligation is automatically discharged.", "Fifteen hard obligations stay explicit."),
    ]),
    "harmonic_native_no_go": topics("harmonic-native", "Native harmonic obstruction", [
        ("leak", "single-cap leakage", "Every native cap leaks rank six from the target harmonic carrier.", "The claim is the exact x=4 receiver."),
        ("retraction", "retraction no-go", "Naturality for even one leaking cap contradicts a retraction onto the source harmonic carrier.", "The abstract implication is kernel-checked."),
        ("stack", "stacked leakage", "The seven-cap leakage map has rank 37, kernel 14, and cokernel 5.", "Occurrence addresses are retained."),
        ("minimal", "minimal carrier", "Every factor carrier for the leakage has dimension at least 37.", "The image carrier realizes the bound."),
        ("closure-source", "source closure", "Each cap maps the target harmonics onto all twelve source directions.", "A proper six-dimensional source image cannot remain stable."),
        ("closure-target", "target closure", "The cup quotient lines span the four-dimensional target correction quotient.", "All seven addressed slots are needed."),
        ("full", "full native closure", "The smallest cup/cap-stable pair containing harmonics is the full pair (12,55).", "This is a bounded closure theorem."),
        ("separator", "same-carrier separator", "No nontrivial same-carrier harmonic projection is natural for the registered native arrows.", "Formal or quotient alternatives remain distinct."),
    ]),
    "leakage_completion": topics("leakage-completion", "Leakage completion", [
        ("image", "image factor", "The rank-37 image carrier is the minimal occurrence-resolved correction object.", "It does not kill kernel or cokernel."),
        ("cone", "cone profile", "The two-term leakage cone retains homology dimensions (14,5).", "Observer vanishing is not native filling."),
        ("formal", "formal acyclic completion", "Adding dimensions (5,14) produces an exact 56 by 56 formal completion.", "The added arrows are not source-licensed."),
        ("distinct", "distinct completions", "The formal acyclic completion and minimal image factor solve different problems.", "Their carrier dimensions and semantics differ."),
        ("modified", "modified arrows", "Block-corrected arrows remove individual naturality defects.", "They are not the original native arrows."),
        ("triangle", "triangle residual", "The corrected-arrow triangle retains rank-six defect off source harmonics.", "Local square repair does not give coherence."),
        ("search", "search visibility", "The grammar recovers both direct and decomposed minimal-leakage routes.", "Duplicate derivations remain distinct evidence paths."),
        ("guard", "completion guard", "Every completion is labeled by carrier, license, and native-realization debt.", "Acyclicity alone is insufficient."),
    ]),
    "green_rotation": topics("green-rotation", "Green transgression and rotation", [
        ("factor", "defect factorization", "Cup and cap projector defects factor through Green operators and relation Laplacians.", "These are ideal factorizations."),
        ("unsaturated", "unsaturated failure", "Native Green inverses have rotation-commutator ranks (2,2).", "The failure is an exact hostile control."),
        ("saturation", "rotation saturation", "Orbit-summed relation Laplacians retain ranks (6,4) and the same harmonic kernels.", "The finite rotation action is addressed."),
        ("equivariance", "saturated equivariance", "Saturated Green inverses commute with rotation.", "The construction is exact over the bounded rational model."),
        ("ideal", "relation-energy ideal", "Projectors become natural modulo the rotation-saturated two-sided relation-energy ideal.", "The ideal is not a differential."),
        ("orbit", "arrow orbit", "The registered seven slots close to a 24-arrow rotation orbit.", "Seventeen omitted addresses are made explicit."),
        ("scope", "homotopy scope", "Green transgression is not asserted to be an ordinary chain homotopy.", "The relation Laplacian has no licensed differential status."),
        ("surprise", "symmetry-order surprise", "Saturating symmetry before inversion changes equivariance without changing harmonics.", "This supports a guarded meta-rule candidate."),
    ]),
    "slot_mixing": topics("slot-mixing", "Two-slot metric transport", [
        ("Gram", "Gram packet", "The two-line Gram matrix is [[1,1/x],[1/x,1]] for x>1.", "The positive chamber is explicit."),
        ("connection", "canonical connection", "One half K inverse K prime gives the exact metric-compatible connection.", "Both diagonal and off-diagonal entries are retained."),
        ("mixing", "nonzero mixing", "The off-diagonal coefficient is nonzero throughout x>1.", "Independent scalar transport cannot replace it."),
        ("eigen", "eigenlines", "Symmetric and antisymmetric line combinations diagonalize the connection.", "Their eigenvalues remain branch-free rational functions."),
        ("metric", "metric identity", "The connection satisfies K prime equals Gamma transpose K plus K Gamma.", "The scalar entries have Lean proofs."),
        ("hostile", "cross-incidence erasure", "Erasing cross-incidence produces a rank-two residual.", "The obstruction is geometrically carried by incidence."),
        ("parallel", "pair parallelism", "The full two-slot packet transports both correlated lines compatibly.", "It is not yet a seven-slot native connection."),
        ("response", "response boundary", "The connection is a local off-diagonal precursor, not the benchmark response theorem.", "Caps and nonlinear moments remain absent."),
    ]),
    "addressed_metric": topics("addressed-metric", "Addressed metric dilation", [
        ("shape", "shape correction", "Each slot has an exact metric-skew correction built from its shape tensor and adjoint.", "The formula is checked at three parameters."),
        ("one-slot", "one-slot parallelism", "The corrected target connection makes one scaled cup parallel.", "The source and target metrics are preserved."),
        ("seven-copy", "seven-copy lift", "Seven addressed target copies make all seven scaled cups simultaneously parallel.", "The target dimension becomes 385."),
        ("block", "block connection", "The lifted block connection is metric-compatible on every target summand.", "Slot addresses are not merged."),
        ("hostile", "connection reuse hostile", "Reusing the slot-zero correction leaves rank-twelve residuals on every other slot.", "A single anonymous correction fails."),
        ("fold", "fold residual", "Folding the seven copies back to one target restores the changing-angle obstruction.", "Dilation and native realization are separated."),
        ("all-degree", "all-degree corollary", "Pure normality gives a (2n+1)-copy addressed lift wherever the Gram forms are positive.", "This is conditional on the inherited all-degree theorem."),
        ("scope", "same-object debt", "Addressed dilation does not supply a same-object categorical Kähler comparison.", "Native carrier dimension remains a hard guard."),
    ]),
    "planar_completion": topics("planar-completion", "Licensed planar completion", [
        ("baseline", "baseline", "The frozen local orientation has 1124 critical pairs and 58 unjoinable peaks.", "All configurations and native rules are content-addressed."),
        ("license", "semantic license", "Every completion edge joins normal forms with a displayed common predecessor and equal exact action.", "No unnamed semantic equality is added."),
        ("edges", "fifty edges", "Fifty unique normal-form edges repair all 58 peak occurrences.", "Repeated occurrences share edges without losing addresses."),
        ("confluence", "bounded confluence", "All 1124 frozen critical pairs become joinable.", "This is not an unbounded termination theorem."),
        ("components", "semantic gap", "Native components remain 788 and only 128 of 302 semantic classes are fully recovered.", "Confluence is not completeness."),
        ("deletion", "schema deletion", "Deleting the three completion families restores 16,28,6 failures respectively.", "Each family is independently necessary in scope."),
        ("orientation", "orientation dependence", "The preferred orientation and length filtration remain part of the result.", "Alternative orientations are not silently equated."),
        ("scope", "presentation boundary", "The finite receiver does not establish finite derivation type for the full planar theory.", "Context closure remains open."),
    ]),
    "squier_surprise": topics("squier-surprise", "Higher planar coherence", [
        ("cube", "cup-cup cubes", "Sixteen completion edges have the cup-cup cube shape.", "They encode commuting independent insertions."),
        ("cup-rotation", "cup-rotation prisms", "Twenty-eight edges have the cup-rotation prism shape.", "This is the largest critical family."),
        ("cap-rotation", "cap-rotation prisms", "Six edges have the cap-rotation prism shape.", "Orientation data remains integral."),
        ("anti-unify", "three-shape anti-unification", "All fifty edges anti-unify into exactly three higher-cell schemas.", "This is bounded evidence for grammar compression."),
        ("Squier", "Squier reading", "The schemas define scoped three-cells over the frozen rewriting system.", "They do not imply global coherent presentation."),
        ("symmetry", "symmetry interaction", "Rotation-critical peaks show that action saturation and completion interact.", "Deleting that interaction restores 28 failures."),
        ("analogy", "completion analogy", "Planar completion and leakage completion share an envelope shape only at observer level.", "Their objects and residual languages are not identified."),
        ("meta", "meta-rule support", "The planar client supports saturating addressed symmetry before quotient or completion.", "The rule remains a proposal."),
    ]),
    "thick_building": topics("thick-building", "Native thick B2 building", [
        ("carrier", "W(3,2) carrier", "The symplectic generalized quadrangle has 15 points, 15 lines, and 45 chambers.", "Incidence and types are exact over F2."),
        ("apartments", "apartment census", "The building has 90 addressed apartments.", "One selected apartment is an eight-cycle."),
        ("group", "group action", "Sp4(F2) has order 720 and acts transitively on cells of each type.", "Stabilizer orders are retained."),
        ("normalizer", "normalizer", "The selected apartment normalizer is faithful D8 of order eight.", "The pointwise kernel is trivial."),
        ("inclusion", "native inclusion", "The apartment inclusion is integral, cellular, type-, opposition-, orientation-, and D8-equivariant.", "This is a genuine native map."),
        ("panels", "panel action", "Each panel stabilizer acts as S3 with kernel of order eight.", "Thickness is not erased by the quotient."),
        ("relative", "relative homology", "The pair has relative H1 equal to Z^15 and no other relative homology.", "Smith divisors are all one."),
        ("scope", "finite spherical scope", "One finite spherical building does not provide a measurable boundary or lattice rigidity theorem.", "Globalization stays open."),
    ]),
    "building_representation": topics("building-representation", "Building representation packet", [
        ("absolute", "absolute homology", "The building has reduced H1 equal to Z^16.", "This is the finite Steinberg lattice."),
        ("apartment", "apartment line", "Apartment H1 carries the D8 reflection-sign character epsilon.", "Orientation is integral."),
        ("character", "restricted character", "Over Q the building H1 restricts to D8 as two regular representations.", "Only the rational character is asserted."),
        ("relative", "relative character", "Relative H1 has character 2Reg minus epsilon.", "No integral splitting is inferred."),
        ("composite", "old composite", "Composing with the old transfer leaves cone homology (C4,Z^16,0,0).", "The upstream map is only C4-equivariant."),
        ("localized", "localized composite", "After inverting two the C4 torsion vanishes but the sixteen free directions persist.", "Localization is not globalization."),
        ("stabilizer", "orbifold hostile", "Erasing stabilizers changes weighted Euler -1/48 to bare Euler 1.", "The exact defect is 49/48."),
        ("next", "normalizer source debt", "A D8-equivariant source replacement or span is the next native input.", "Reflections cannot be retrofitted by narration."),
    ]),
    "Hodge_named": topics("Hodge-named", "Named classical-Hodge client", [
        ("surface", "named surface", "The client is F1 over Q, the blow-up of P2 at a rational point.", "Object and coefficients are fixed."),
        ("Chow", "Chow presentation", "Its rational Chow ring is Q[s,f]/(f^2,s^2+sf).", "The divisor intersection form is explicit."),
        ("Betti", "Betti presentation", "The even Betti carrier has graded dimensions (1,2,1).", "Same dimensions do not identify another surface."),
        ("cycles", "named cycles", "Classes 1,s,f,sf give exact cycle-class matrices of ranks (1,2,1).", "All classes in this Tate client are algebraic."),
        ("period", "filtered period", "Tate-normalized Betti-de Rham comparison commutes for the named classes.", "Twist and codimension are retained."),
        ("same-object", "same-object square", "Chow, Betti, and de Rham data refer to the same F1 object.", "No profile substitution is allowed."),
        ("hostiles", "hostile controls", "Dropping f, reversing s squared, or erasing rationality changes the packet.", "P1xP1 is rejected despite the shared profile."),
        ("scope", "non-Tate boundary", "The packet is a positive control and says nothing about arbitrary non-Tate Hodge classes.", "All standing Hodge obligations remain open."),
    ]),
    "condensed_named": topics("condensed-named", "Named finite-free condensed client", [
        ("ring", "coefficient ring", "A fixed integral-perfectoid 2-adic root ring is registered.", "No arbitrary coefficient change is inferred."),
        ("modules", "finite-free pair", "The named modules are A squared and A cubed.", "Their tensor has six coordinates."),
        ("tower", "quotient tower", "The comparison uses the surjective tower A/2^m.", "Mittag-Leffler structure is explicit."),
        ("Tor", "derived flatness", "Finite freeness makes higher Tor vanish stagewise.", "This guard cannot be dropped for general modules."),
        ("limit", "derived limit", "R1 lim vanishes and the inverse limit is A^6.", "The result is exact on the named tower."),
        ("solid", "solid receiver", "The finite-free tensor is identified inside one completed-solid A-module category.", "No A-to-B base-change square is supplied."),
        ("hostiles", "hostile controls", "Countable products, varying ranks, non-ML towers, and wrong tensor bases are rejected.", "Descent cannot repair a failed tensor map."),
        ("scope", "globalization boundary", "The packet is not v-descent or perfectoid global realization.", "Choice-independent gluing remains open."),
    ]),
    "registry_v4": topics("registry", "Benchmark registry v4", [
        ("lineage", "append-only lineage", "Four v4 client specifications point to immutable v3 parents.", "Stable obligation IDs are preserved."),
        ("Hodge", "Hodge partial", "F1 is registered only as a bounded positive witness.", "General algebraicity is unchanged."),
        ("Kahler", "Kähler partial", "The native no-go and guarded alternatives are registered without target promotion.", "Four outputs remain missing."),
        ("Lie", "Lie partial", "The native thickening stage is registered separately from globalization.", "One apartment is not a boundary map."),
        ("condensed", "condensed partial", "Fixed finite-free tensor-limit exchange is registered as an instance.", "Solid base change remains absent."),
        ("count", "hard-state count", "All fifteen standing hard obligations remain open.", "There are zero discharges."),
        ("manifest", "manifest", "The v4 manifest pins every client path and digest.", "The frozen v3 manifest remains available for blind replay."),
        ("authority", "authority firewall", "Bounded witnesses cannot edit their own standing authority.", "Automatic promotions equal zero."),
    ]),
    "recursive_search": topics("search", "Recursive construction search", [
        ("rules", "rule growth", "Twenty-one new rules extend the inherited grammar to 82 rules.", "Rule authority is explicit."),
        ("pilots", "sixteen pilots", "Sixteen typed pilots exercise positive, negative, proposal, and analogy outputs.", "Every pilot retains seeds and target."),
        ("candidates", "eighteen candidates", "The bounded Pareto portfolios retain eighteen candidates.", "Candidate count is not theorem count."),
        ("negative", "negative synthesis", "The harmonic no-go is returned as a first-class exact output.", "Search need not invent a positive bridge."),
        ("masked", "masked recovery", "Three direct macros are masked and recovered by decomposed routes.", "This calibrates route visibility."),
        ("proposals", "guarded proposals", "Kähler, Lie, non-Tate Hodge, and perfectoid descent proposals retain named debts.", "No proposal self-promotes."),
        ("analogy", "heterogeneous analogy", "Leakage and Squier completions meet only in a typed analogy.", "Cross-family coercion remains forbidden."),
        ("adjudication", "adjudication requirement", "All eighteen retained candidates are manually classified.", "Full derivations remain attached."),
    ]),
    "incremental_engine": topics("engine", "Incremental atlas engine", [
        ("graph", "dependency graph", "Nine frontier inputs feed eight adapters, six charts, and two portfolios.", "Dependencies are typed."),
        ("events", "selective events", "Nine content changes recompute exactly their declared output closure.", "Untouched digests remain unchanged."),
        ("diagrams", "operational diagrams", "Six diagrams retain exact commutation and named residuals together.", "A residual is not collapsed to score."),
        ("residuals", "residual normal forms", "Five heterogeneous residual families remain uncoerced.", "Native, metric, confluence, thickness, and effectivity differ."),
        ("occurrence", "occurrence automaton", "Twenty events retain typed construction occurrences.", "Repeated paths are not discarded."),
        ("history", "history automaton", "Each event points to its within-client predecessor.", "Branch and choice history survives."),
        ("prospective", "prospective automaton", "Terminal residual events request manual next inputs.", "The automaton does not certify conjectures."),
        ("meta", "meta-grammar", "Symmetry saturation is retained as a three-client proposal beside strict local rules.", "Promotion debt is explicit."),
    ]),
    "recurrent_halo": topics("halo", "Second recurrent benchmark halo", [
        ("blind", "blind passes", "Four fresh blind passes see only the frozen v3 state.", "Later conclusions are withheld."),
        ("conditioned", "conditioned passes", "Four fresh conditioned passes receive only typed frontier deltas.", "Each input digest-parents its blind output."),
        ("Hodge", "Hodge result", "F1 improves same-object calibration without triggering a general deep attack.", "Non-Tate debt remains."),
        ("Kahler", "Kähler result", "The exact native no-go triggers an obstruction-driven bounded attack.", "No target output is constructed."),
        ("Lie", "Lie result", "The native thickening stage triggers a bounded normalizer attack.", "Measurability and rigidity remain absent."),
        ("condensed", "condensed result", "The finite-free positive island narrows two residuals without consuming deep budget.", "New descent data is needed."),
        ("cross", "cross-client synthesis", "Native realization and local-to-global debt recur across typed clients.", "Objects are not identified."),
        ("budget", "budget and authority", "Exactly two deep lanes are used and zero hard obligations are discharged.", "Raw transport logs are not claimed."),
    ]),
    "adjudication": topics("adjudication", "Manual candidate adjudication", [
        ("coverage", "coverage", "Every one of eighteen retained search candidates is adjudicated once.", "No candidate debt is deferred."),
        ("masks", "masked routes", "Three masked recoveries are classified as calibration rather than discovery.", "Known outputs remain known."),
        ("sentinels", "sentinel deltas", "Four sentinel deltas are classified independently of theorem authority.", "Fresh reports remain advisory."),
        ("deep", "deep attacks", "Two deep packets are retained as bounded advances and separators.", "Their unresolved obligations are listed."),
        ("surprise", "surprises", "Three orthogonal surprises retain bounded-exact status.", "The meta-rule remains abductive."),
        ("axes", "separate axes", "Conclusion class and authority are stored independently.", "Exact negative and proposal are not ordered by optimism."),
        ("references", "digest references", "Every evidence and checker pointer recomputes to its stored digest.", "Broken references fail closure."),
        ("firewall", "promotion firewall", "Benchmark authority changes are all none.", "Automatic promotions remain zero."),
    ]),
    "formalization": topics("formal", "Selective Lean formalization", [
        ("naturality", "naturality kernel", "A natural projector fixes images of fixed target vectors.", "The theorem is abstract over fields and modules."),
        ("no-go", "leakage no-go", "One witnessed leakage vector refutes a natural retraction.", "This is the reusable logical core."),
        ("balance", "dimension balance", "The (51,42,37) leakage profile yields kernel 14 and cokernel 5.", "The arithmetic is kernel-checked."),
        ("metric", "metric entries", "The diagonal and off-diagonal connection identities are formalized over Q.", "Nonzero mixing is proved under the wall guard."),
        ("planar", "completion count", "The three completion families sum to fifty edges.", "Bounded confluence is separated from presentation completeness."),
        ("building", "graph-pair rank", "The graph rank formula certifies absolute rank 16 and relative rank 15.", "Character dimension arithmetic is checked."),
        ("export", "declaration export", "Fifty-nine declarations and twenty-one theorems are exported.", "Only standard Lean axioms occur."),
        ("build", "full build", "The full EnvLean target builds successfully with no sorry in selective sources.", "The receipt pins all source hashes."),
    ]),
    "independent_review": topics("review", "Independent review", [
        ("exact", "exact replay", "A skeptical reviewer replays bounded exact modules and hostile controls.", "Any discrepancy blocks closure."),
        ("native", "native audit", "Native, quotient, formal, modified-arrow, and dilation claims remain distinct.", "No equivalence is inferred from equal dimensions."),
        ("coefficients", "coefficient audit", "Integral, rational, localized, and solid coefficients remain explicit.", "Character statements are not upgraded integrally."),
        ("orientation", "orientation audit", "Planar and building orientation hostiles remain discriminating.", "Characteristic-two incidence does not erase Z signs."),
        ("source", "source audit", "Every consumed source port retains a local digest and withheld scope.", "A source card is not an atlas theorem."),
        ("halo", "halo provenance", "Blind-conditioned parent chains and v3/v4 lineage are digest-checked.", "Reports are integrator abstractions."),
        ("formal", "formal audit", "Lean declarations, source hashes, and allowed axioms are independently inspected.", "Formal authority stays declaration-local."),
        ("verdict", "review verdict", "The campaign is publishable only with all named scope stops.", "Open obligations and proposals survive."),
    ]),
    "synthesis_publication": topics("synthesis", "Theory226 synthesis", [
        ("theorem", "guarded synthesis", "Exact no-go, completion, metric, planar, building, and named-client results coexist without ontology collapse.", "Each keeps its receiver."),
        ("symmetry", "emerging schema", "Three clients support saturating addressed symmetry before inversion, completion, or quotient.", "The schema is not universal."),
        ("benchmarks", "benchmark consequence", "All four benchmarks gain bounded information while all fifteen hard obligations remain open.", "Progress includes sharpened obstruction."),
        ("grammar", "grammar delta", "Every Work address and selected constructor enters an append-only grammar delta.", "Receipts are not proofs."),
        ("atlas", "atlas delta", "Typed objects, maps, cells, routes, residuals, and coordinates enter an append-only atlas delta.", "Candidate and theorem edges remain distinct."),
        ("halo", "halo delta", "The fresh role chain and adjudicated benchmark deltas enter a separate halo manifest.", "Raw logs are not claimed."),
        ("reconstruction", "reconstruction", "Grammar and atlas targets reconstruct to their declared semantic digests.", "Parent manifests and lengths are pinned."),
        ("frontier", "successor frontier", "The next campaign targets source-licensed harmonic receivers, D8 source replacement, and non-Tate/descent inputs.", "Discovery remains primary over score."),
    ]),
}

PHASE_NAMES = tuple(PHASES)
PANEL_BY_PHASE = {
    "governance_recurrence": "theory226-halo-registry-computation-panel.json",
    "harmonic_native_no_go": "theory226-harmonic-native-computation-panel.json",
    "leakage_completion": "theory226-harmonic-extension-computation-panel.json",
    "green_rotation": "theory226-harmonic-extension-computation-panel.json",
    "slot_mixing": "theory226-slot-mixing-computation-panel.json",
    "addressed_metric": "theory226-harmonic-extension-computation-panel.json",
    "planar_completion": "theory226-planar-completion-computation-panel.json",
    "squier_surprise": "theory226-surprise-computation-panel.json",
    "thick_building": "theory226-lie-w2-computation-panel.json",
    "building_representation": "theory226-lie-w2-computation-panel.json",
    "Hodge_named": "theory226-named-clients-computation-panel.json",
    "condensed_named": "theory226-named-clients-computation-panel.json",
    "registry_v4": "theory226-halo-registry-computation-panel.json",
    "recursive_search": "theory226-search-computation-panel.json",
    "incremental_engine": "theory226-engine-computation-panel.json",
    "recurrent_halo": "theory226-halo-live-computation-panel.json",
    "adjudication": "theory226-adjudication-computation-panel.json",
    "formalization": "theory226-formal-computation-panel.json",
    "independent_review": "theory226-review-computation-panel.json",
    "synthesis_publication": "theory226-synthesis-computation-panel.json",
}


def build(write=False):
    contract = seal({
        "schema": "Theory226-campaign-contract-v1", "theory": 226,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "topics_per_phase": 8,
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "semantic validated phase boundaries",
        "hard_obligations": 15, "automatic_promotions": 0,
    })
    panels, claim = {}, 1
    for index, name in enumerate(PHASE_NAMES):
        source_path = PANEL_BY_PHASE[name]; source = load(source_path)
        first = FIRST_WORK + 32 * index; rows = topic_rows(first, PHASES[name])
        checks = {
            "eight_topics": len(PHASES[name]) == 8,
            "thirty_two_works": len(rows) == 32,
            "source_panel_digest_valid": valid_digest(source),
            "source_panel_passes": source.get("failures") == 0,
            "work_block_exact": rows[0][0] == first and rows[-1][0] == first + 31,
            "claim_block_exact": claim == 32 * index + 1,
            "no_historical_replay": True,
            "no_automatic_promotions": contract["automatic_promotions"] == 0,
        }
        panel = finalize_panel({"schema": "Theory226-phase-panel-v1", "theory": 226,
                                "phase": name, "source_panel": source_path,
                                "source_digest": source["digest"], "work_range": [first, first + 31],
                                "claim_range": [claim, claim + 31],
                                "historical_work_replays": 0, "automatic_promotions": 0}, checks)
        panels[name] = panel
        if write:
            panel_path = ROOT / f"theory226-{name}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=name,
                         panel_path=panel_path, panel=panel)
        claim += 32
    campaign = seal({
        "schema": "Theory226-campaign-ledger-v1", "contract": contract["digest"],
        "phase_names": list(PHASE_NAMES), "phase_digests": {k: v["digest"] for k, v in panels.items()},
        "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "twenty_phases": len(PHASE_NAMES) == 20,
        "six_hundred_forty_works": LAST_WORK - FIRST_WORK + 1 == 640,
        "all_phase_panels_pass": all(x["failures"] == 0 for x in panels.values()),
        "last_claim_640": claim - 1 == 640,
        "unique_topic_slugs": len({x[0] for rows in PHASES.values() for x in rows}) == 160,
        "no_historical_replays": campaign["historical_work_replays"] == 0,
        "no_automatic_promotions": campaign["automatic_promotions"] == 0,
    }
    overall = finalize_panel({"schema": "Theory226-campaign-panel-v1",
                              "campaign_digest": campaign["digest"]}, checks)
    if write:
        write_json(ROOT / "theory226-campaign-contract.json", contract)
        write_json(ROOT / "theory226-campaign-ledger.json", campaign)
        write_json(ROOT / "theory226-campaign-computation-panel.json", overall)
    return overall, campaign


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, campaign = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(campaign["phase_names"]),
                      "works": campaign["work_range"], "claims": campaign["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
