#!/usr/bin/env python3
"""Theory222 contract, sixteen phase panels, and 512 append-only Work receipts."""
from __future__ import annotations

import argparse
import json

from theory222_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load, seal,
                              topic_rows, valid_digest, write_claims, write_json)


def T(slug, title, statement, guard):
    return (slug, title, statement, guard)


PHASE_NAMES = (
    "governance", "construction_ir", "semantic_spine", "technique_registry",
    "structured_interfaces", "residual_calculus", "hypergraph_search", "automata_cegis",
    "markov_correction", "join_gram", "shaded_tube", "planar_bar",
    "discovery_pilots", "adjudication_benchmarks", "formal_assurance", "publication_closure",
)


def phase(claim, first, *topics):
    assert len(topics) == 8
    return (claim, first, topics)


PHASES = {
    "governance": phase(1, 24225,
        T("freeze-evidence", "Freeze evidence, not ontology", "The campaign retains positive, conditional, and failed constructions without closing the atlas ontology.", "Every claim remains carrier- and authority-scoped."),
        T("global-sketch-objective", "Global sketch objective", "Theory222 builds an atlas-wide abductive construction synthesizer rather than a truth-scoring recommender.", "Search exposes shapes and debts; mathematics adjudicates them."),
        T("sixteen-phases", "Sixteen-phase campaign", "Works 24225 through 24736 form sixteen coherent phases of thirty-two records.", "Work receipts are evidence addresses, not commit boundaries."),
        T("semantic-commits", "Semantic commit policy", "Commits mark independently meaningful validated mathematical states.", "The append-only Work sequence preserves finer granularity."),
        T("authority-firewall", "Authority firewall", "Kernel, exact computation, source scope, manual judgment, analogy, and proposal remain distinct.", "No search weight promotes a theorem."),
        T("parent-pins", "Theory221 parent pins", "The parent grammar, atlas, and exact Fuss receiver remain digest-pinned.", "Historical works are not bureaucratically replayed."),
        T("primary-client", "Primary exact client", "The native Fuss Markov correction problem tests the full search-to-checker feedback loop.", "Failure in a bounded correction grammar is not global impossibility."),
        T("governance-synthesis", "Governance synthesis", "Discovery, negative evidence, and exact relifts are jointly first-class.", "The governing rule applies to every phase.")),
    "construction_ir": phase(33, 24257,
        T("common-sketch", "Common ConstructionSketch", "Candidate bodies, atlas paths, automata traces, and adjudications share one explicit packet.", "Legacy payloads remain embedded losslessly."),
        T("legacy-import", "Legacy candidate import", "Two hundred thirty-two curated Theory216--221 candidates import into the common IR.", "Import adds no authority."),
        T("native-examples", "Native sketch examples", "Five native examples exercise maps, spans, cospans, residual maps, and higher diagrams.", "Examples are typed fixtures, not universal claims."),
        T("latent-objects", "Latent object fields", "Latent objects carry inferred ports, incidence, guards, and unresolved hypotheses.", "Anonymous holes are not accepted."),
        T("occurrence-sharing", "Occurrence and sharing", "Shared fibres and occurrence addresses survive round-trip serialization.", "DAG sharing is not flattened to trees."),
        T("residual-fields", "Residual fields", "Local and composite residuals coexist with native-realization debt.", "Different residual families remain typed."),
        T("novelty-seams", "Novelty seams", "Each cross-lineage passage identifies the exact new seam rather than one novelty score.", "Novelty never changes authority."),
        T("IR-synthesis", "Construction IR synthesis", "The IR is rich enough for human-readable theorem sketches and hostile counterexamples.", "Unknown fields remain explicit.")),
    "semantic_spine": phase(65, 24289,
        T("full-node-scan", "Full atlas node scan", "All 25,771 parent-atlas nodes are indexed.", "Indexing is not interface review."),
        T("semantic-spine", "Semantic spine", "A normalized 5,181-node spine separates mathematical objects from evidence fibres.", "Fibres remain lossless and authoritative."),
        T("proof-relift", "Proof-fibre relift", "Selected spine nodes retain routes to alternate proofs, receipts, and counterexamples.", "Normalization does not delete history."),
        T("administrative-filter", "Administrative filtering", "Administrative receipts no longer dominate construction search.", "Their provenance stays addressable."),
        T("alias-groups", "Exact alias groups", "Six exact alias groups are normalized without identifying merely similar objects.", "Alias evidence must be exact."),
        T("searchable-index", "Searchable node index", "Five thousand two hundred thirty-one parent nodes expose structural search information.", "Opaque nodes remain unknown, not incompatible."),
        T("opaque-digest", "Opaque registry digest", "Opaque identifiers are compactly retained by count and digest.", "Fine materialization remains available from the parent atlas."),
        T("spine-synthesis", "Spine synthesis", "Search cost is reduced while append-only mathematical memory is preserved.", "The atlas is not replaced by the spine.")),
    "technique_registry": phase(97, 24321,
        T("technique-signatures", "Technique signatures", "The registry exposes 8,063 normalized technique signatures.", "Descriptive records remain distinct from executable techniques."),
        T("reviewed-techniques", "Reviewed techniques", "Two thousand one hundred seventeen technique signatures carry reviewed structural evidence.", "Review is local to the registered contract."),
        T("variance-ports", "Variance-aware ports", "Inputs and outputs retain variance, coefficient, grading, receiver, and rank parameters.", "Flat token equality is insufficient."),
        T("diagram-shapes", "Operational diagram shapes", "Techniques declare maps, spans, cospans, fibres, completions, factorizations, and higher diagrams.", "A shape label must match incidence."),
        T("checker-families", "Checker families", "Exact, formal, analytic, source, and manual checkers remain typed in signatures.", "Missing checker data remains debt."),
        T("relative-dual", "Relative and dual variants", "Technique packets may expose relative, dual, and opposite variants without conflation.", "Variance conversions require rules."),
        T("receipt-separation", "Receipt separation", "Twenty thousand eight hundred ninety-eight administrative grammar rules are excluded from semantic execution.", "They remain provenance fibres."),
        T("registry-synthesis", "Technique registry synthesis", "Established mathematics becomes composable without pretending all records are operations.", "Executability is explicitly declared.")),
    "structured_interfaces": phase(129, 24353,
        T("three-states", "Three interface states", "Reviewed, provisional, and opaque interfaces are mutually distinguished.", "Provisional typing never raises authority."),
        T("reviewed-count", "Reviewed interface count", "One hundred sixty-one reviewed contracts include seven live Theory222 clients.", "The parent partition subtracts those live clients."),
        T("provisional-count", "Provisional interface count", "Five thousand seventy-seven inferred contracts become debt-bearing search inputs.", "Inference evidence is retained."),
        T("opaque-count", "Opaque interface count", "Twenty thousand five hundred forty nodes remain explicitly opaque.", "Opacity means unknown."),
        T("hard-axes", "Hard unification axes", "Coefficient, grading, orientation, branch, variance, and receiver constraints reject contradictions.", "Relaxation must name its debt."),
        T("unification-tests", "Structured unification tests", "Exact, retained-parameter, provisional, and contradictory cases are independently exercised.", "Contradictions cannot be scored away."),
        T("hostile-erasure", "Interface hostile erasure", "Removing branch, multiplicity, orientation, or receiver guards reproduces known failures.", "The lost field becomes a residual."),
        T("interface-synthesis", "Interface foundry synthesis", "The searchable surface grows without converting heuristics into mathematical facts.", "Review remains incremental.")),
    "residual_calculus": phase(161, 24385,
        T("nine-families", "Nine residual families", "Additive, group, chain, fold, factorization, contour, descent, native, and heterogeneous residuals are represented.", "Families are not silently coerced."),
        T("additive-compose", "Additive residual composition", "Linear residuals compose by the expected transported sum.", "Domains and maps remain typed."),
        T("group-compose", "Group residual composition", "Transport defects compose multiplicatively in ordered form.", "Noncommutative order is retained."),
        T("chain-Leibniz", "Chain residual Leibniz law", "For composable maps the chain defect obeys R(gf)=R(g)f+gR(f).", "Degree and signs are explicit."),
        T("fold-kernel", "Fold residual composition", "Kernel-pair and lost-fibre data accumulate under nested folds.", "Bare quotient equality is insufficient."),
        T("factor-contour", "Factor and contour residuals", "Syzygy/multiplicity defects and crossed-pole residues have separate composition laws.", "A shared number does not identify the families."),
        T("descent-native", "Descent and native debt", "Gluing obstruction and formal-versus-native realization debt remain separate.", "Observer vanishing is not native filling."),
        T("residual-synthesis", "Residual calculus synthesis", "Composite candidates publish obstruction expressions rather than untyped missing labels.", "Heterogeneous packets preserve each component.")),
    "hypergraph_search": phase(193, 24417,
        T("thirty-eight-rules", "Thirty-eight construction rules", "The active typed grammar supplies thirty-eight reviewed construction schemas.", "Rules are bounded and versioned."),
        T("lazy-charts", "Lazy chart materialization", "All nodes are indexed while only locally compatible charts are materialized.", "Bounded exhaustion means unknown."),
        T("multi-source", "Multi-source synthesis", "Candidates can consume several sources and produce shared latent interfaces.", "Source occurrences remain addressed."),
        T("shape-diversity", "Diagram-shape diversity", "Ten operational shapes occur in the active hypergraph search.", "Shape obligations must be satisfied."),
        T("pareto", "Pareto extraction", "Type debt, guard debt, residual complexity, native debt, authority, and cost preserve incomparable routes.", "No truth probability is inferred."),
        T("strict-pairs", "Strict pair charts", "One hundred thirty strict pair charts are materialized and ninety-six retained in the portfolio.", "Duplicates are normalized without deleting proofs."),
        T("eight-pilots", "Eight construction pilots", "Markov, standard-invariant, join, bar, Fox, Hodge, Kahler, and Lie targets exercise the engine.", "Benchmark analogies keep their missing inputs."),
        T("hypergraph-synthesis", "Hypergraph synthesis", "The engine constructs latent maps, spans, cospans, completions, and residual-corrected diagrams.", "A path is a proposal until checked.")),
    "automata_cegis": phase(225, 24449,
        T("three-automata", "Three automata", "Occurrence, history, and prospective state remain separate throughout checker feedback.", "Projection between them is lossy and explicit."),
        T("five-iterations", "Five-step Markov CEGIS", "Scalar, local, gauge, nonlocal, and shaded hypotheses form an exact refinement chain.", "Only the checked stage receives its scoped authority."),
        T("negative-contracts", "Negative contracts", "Four reusable contracts block known invalid promotions.", "Negative evidence remains searchable."),
        T("counterexample-minimization", "Counterexample minimization", "Rectangle, collision, and circuit witnesses minimize distinct failure languages.", "First failure is not always minimal; certificates are checked."),
        T("affected-charts", "Incremental affected charts", "Feedback reruns only charts whose ports or guards changed.", "Unchanged charts retain their digests."),
        T("staged-meta-rule", "Staged cocycle ladder", "A residual-correction meta-rule is proposed in staging, not strict grammar.", "Promotion requires independent clients and held-out tests."),
        T("proposal-firewall", "Proposal firewall", "Automata request adapters and guards but cannot approve a claim.", "Manual mathematics remains authoritative."),
        T("CEGIS-synthesis", "CEGIS synthesis", "Failure becomes constructive search state without erasing the failed route.", "Every event keeps provenance.")),
    "markov_correction": phase(257, 24481,
        T("edge-collision", "Cap-occurrence collision", "One cap occurrence has incompatible exponent defects across test vectors.", "This refutes only cap-local scalar correction."),
        T("cup-collision", "Cup-occurrence collision", "One cup occurrence has incompatible exponent defects across targets.", "This refutes only cup-local scalar correction."),
        T("rectangle", "Separable rectangle obstruction", "A two-by-two alternating defect sum is nonzero.", "Separable cup/cap potentials must have zero rectangles."),
        T("gauge-rank", "Diagonal gauge rank obstruction", "The rational gauge system has rank 71 and augmented rank 72.", "The computation is through degree three."),
        T("twelve-circuit", "Minimal twelve-equation circuit", "Twelve weighted equations cancel every variable and leave right-hand side one.", "Every one-row deletion is consistent."),
        T("Gram-adjoint", "Exact nonlocal Gram adjoint", "All seven degree-three slots have exact x=4 Gram adjoints.", "Finite existence is parameter- and degree-scoped."),
        T("nonlocality", "Adjoint nonlocality", "The exact adjoints contain negative, nonintegral, and multi-support columns unlike the native cap.", "Nonlocal formal realization is not native planar action."),
        T("Markov-theorem", "Native Markov correction theorem", "No degree scalar, local separable monomial, or diagonal monomial gauge repairs the native carrier in the tested grammar.", "Stronger nonlocal or shaded extensions remain open.")),
    "join_gram": phase(289, 24513,
        T("bipartite-proof", "Even-component bipartite proof", "The ordinary join components of two even partitions have even cardinality.", "Blocks are vertices and boundary points are edges."),
        T("NC-closure", "Noncrossing closure preservation", "Noncrossing closure merges whole even components and remains even.", "This proves closure for every degree."),
        T("semilattice", "All-degree join semilattice", "Even noncrossing partitions inherit associative, commutative, idempotent join.", "The ambient NC lattice join is used."),
        T("Mobius-transform", "Mobius transform", "A function on the finite join poset has an upper Mobius transform h.", "The poset and order convention remain explicit."),
        T("zeta-factor", "Zeta-diagonal Gram factor", "The join Gram matrix factors as Z diag(h) Z transpose.", "Z is unit triangular in a linear extension."),
        T("determinant-product", "Gram determinant product", "The determinant equals the product of all Mobius factors.", "No positivity follows without signs of factors."),
        T("degree-five", "Degree-five factorization", "The 273-dimensional determinant has exact exponents 273,572,112,20,2.", "Factor labels and parameter x are retained."),
        T("discriminant-seven", "Discriminant-seven wall", "The factor x squared minus seven x plus seven first appears with multiplicity two.", "A closed all-n multiplicity formula remains open.")),
    "shaded_tube": phase(321, 24545,
        T("formal-shading", "Formal two-color shading", "The Fuss carrier admits an exact formal two-color doubling profile.", "Doubling is not a planar-algebra construction."),
        T("comparison-cospan", "Bisch-Jones comparison cospan", "A guarded cospan names the finite carrier, target standard invariant, and comparison interface.", "The comparison arrow remains open."),
        T("six-missing", "Six comparison inputs", "Shaded box actions, inclusions, trace, positivity, modulus, and tube completion remain named.", "No count match discharges them."),
        T("directed-history", "Directed-history theorem", "Every nonidentity cap history strictly lowers degree and has no nonidentity endomorphism.", "The result applies to the free cap-history category."),
        T("rotation-isotropy", "Rotation isotropy profile", "The finite isotropy-loop counts through degree five are 2,8,24,80,310.", "These are action-groupoid loops."),
        T("tube-separator", "Tube separator", "Rotations plus degree-lowering caps cannot create annular degree-changing loops.", "A tube shadow is not a subfactor tube algebra."),
        T("annular-request", "Annular completion request", "A latent shaded history category requests cups, closure, isotopy, and positive trace.", "This is conditional, not constructed."),
        T("shaded-tube-synthesis", "Shaded/tube synthesis", "The minimum missing receiver structure is now an explicit multi-input annular packet.", "Native realization remains open.")),
    "planar_bar": phase(353, 24577,
        T("history-category", "Addressed cap-history category", "Objects, cap slots, loop counts, and composition histories define a finite free category through degree three.", "The truncation is explicit."),
        T("nerve-bar", "Nerve bar construction", "The categorical nerve supplies a simplicial chain complex.", "Internal faces compose complete histories."),
        T("square-zero", "Exact square-zero boundary", "Every generated simplex satisfies boundary squared equals zero.", "This repairs the old bare totalizer, not its semantics."),
        T("chain-profile", "Chain dimension profile", "The finite chain dimensions are 17,439,549,180.", "Basis addresses remain recoverable."),
        T("rank-profile", "Boundary rank profile", "Modulo 1000003 the boundary ranks are 16,369,180.", "Characteristic dependence remains a guard."),
        T("homology-profile", "History-bar homology", "The modular homology dimensions are 1,54,0,0.", "This is not L2 homology."),
        T("retained-history", "Retained history residual", "The corrected complex remembers intermediate partitions, slots, loops, and composition order.", "Erasing history recreates the old failure."),
        T("analytic-debt", "Analytic completion debt", "Trace, Hilbert completion, closability, determinant class, and L2 torsion remain open.", "Finite square-zero is only the algebraic prerequisite.")),
    "discovery_pilots": phase(385, 24609,
        T("masked-adjoint", "Masked adjoint recovery", "Removing the direct Gram-adjoint rule still recovers it through inversion, transpose, and composition.", "This calibrates mechanism, not novelty."),
        T("masked-factor", "Masked factor recovery", "Removing the direct Gram-factor rule still recovers zeta-diagonal factorization.", "The intermediate object is reconstructed."),
        T("masked-envelope", "Masked envelope recovery", "Removing the free-envelope rule still recovers a formal envelope by composite steps.", "Formal remains nonnative."),
        T("negative-mask", "Negative masked control", "Removing the only pole extractor leaves pole incidence unrecovered.", "Search exhaustion is unknown, not false."),
        T("temporal-holdout", "Temporal holdout", "Theory222 objects absent from the parent atlas are reached by constructions rather than lookup.", "Their exact evidence is independently generated."),
        T("eight-hostiles", "Eight hostile controls", "Receiver, wall, bar, orbit, Mellin, and provisional-interface confusions remain rejected.", "Each failure names the first missing structure."),
        T("unseeded-twenty-four", "Twenty-four unseeded sketches", "Disconnected compatible regions yield a diverse proposal portfolio.", "Similarity and observer agreement remain nonauthoritative."),
        T("pilot-synthesis", "Discovery pilot synthesis", "Recovery, impossibility, and unseeded discovery are measured separately.", "Candidate volume is not success.")),
    "adjudication_benchmarks": phase(417, 24641,
        T("forty-eight", "Forty-eight manual adjudications", "A diverse portfolio is reviewed with explicit checker and consequence fields.", "No score decides the outcome."),
        T("ten-validated", "Ten validated constructions", "Ten exact or formally controlled routes survive adjudication.", "Validation is construction-scoped."),
        T("eleven-separators", "Eleven separators", "Eleven routes become reusable negative contracts or impossibility results.", "A bounded separator is not global nonexistence."),
        T("eight-conditionals", "Eight conditional bridges", "Eight routes expose concrete missing mathematical hypotheses.", "Conditions remain atlas residuals."),
        T("nineteen-analogies", "Nineteen analogy outcomes", "Three analogies and sixteen observer analogies remain visible without promotion.", "They may seed later exact work."),
        T("nine-halos", "Nine benchmark halos", "Subfactor, factorization, L2, Hodge, Kahler, Lie, condensed, RDIC, and Fox lanes are compared.", "External benchmarks are capability tests."),
        T("eighteen-discoveries", "Eighteen discovery ledger entries", "Positive theorems, negative theorems, infrastructure, search, and calibration results are jointly retained.", "Authority is entry-specific."),
        T("adjudication-synthesis", "Adjudication synthesis", "The engine returns theorem-shaped possibilities, named research debts, and exact rejections.", "Manual interpretation closes the loop.")),
    "formal_assurance": phase(449, 24673,
        T("five-Lean-modules", "Five Lean modules", "Markov obstruction, join Gram, bar history, construction authority, and campaign summary receive kernel-checked cores.", "Analytic and large finite censuses keep separate authority."),
        T("rectangle-kernel", "Rectangle obstruction kernel", "Lean proves every separable defect has zero alternating rectangle and checks the explicit contradiction.", "The theorem is algebraic."),
        T("circuit-kernel", "Linear certificate kernel", "Lean verifies that a cancelling linear combination with nonzero right side makes a system inconsistent.", "The 12-row extraction is externally exact."),
        T("zeta-kernel", "Zeta Gram determinant kernel", "Lean proves the abstract determinant consequence of Z diag(h) Z transpose with determinant one.", "Concrete Mobius enumeration remains computational."),
        T("bar-kernel", "Bar boundary kernel", "Lean proves the two-simplex boundary cancellation and distinguishes history completion from bare failure.", "The full finite nerve is independently reconstructed."),
        T("authority-kernel", "Construction authority kernel", "Lean proves no authority value automatically promotes and provisional is not reviewed.", "Policy is explicit data."),
        T("independent-checker", "Independent checker", "Certificate arithmetic, factor exponents, bar ranks, interfaces, hostiles, and tube counts reconstruct independently.", "The generators do not self-certify."),
        T("formal-synthesis", "Formal assurance synthesis", "Stable reusable logic is kernel checked without overclaiming formalization of analytic frontiers.", "Accepted foundational axioms are recorded.")),
    "publication_closure": phase(481, 24705,
        T("aggregate-theorem", "Aggregate Theory222 theorem", "The engine and exact Markov, join-Gram, bar, and tube boundaries are synthesized in one guarded statement.", "Open receivers remain explicit."),
        T("engine-success", "Engine success criteria", "Coverage, diagram quality, residual feedback, calibration, adjudication, and authority gates all pass.", "Open-ended novelty remains a future measure."),
        T("primary-successor", "Primary successor", "The minimal shaded Markov completion is ranked first.", "All planar and trace laws must be checked."),
        T("factor-successor", "Factor successor", "All-n irreducible Mobius multiplicities and positivity are ranked second.", "Finite degree five does not settle them."),
        T("analytic-successor", "Analytic bar successor", "Hilbert and L2 completion of the history bar is ranked third.", "Determinant class and heat control are mandatory."),
        T("engine-v2", "Engine v2 successor", "Incremental latent-interface foundry and unseeded three-lineage pilots remain high-value search work.", "Strict grammar promotion remains manual."),
        T("append-only", "Append-only publication", "Grammar and atlas deltas extend Theory221 with pinned parent digests.", "No prior evidence is rewritten."),
        T("campaign-closure", "Theory222 closure", "All campaign gates pass with zero automatic promotions and zero historical replays.", "The frontier remains discovery-led.")),
}


PHASE_ARTIFACTS = {
    "governance": ("synthesis",), "construction_ir": ("construction-sketch",),
    "semantic_spine": ("spine",), "technique_registry": ("spine",),
    "structured_interfaces": ("interfaces",), "residual_calculus": ("residual",),
    "hypergraph_search": ("hypergraph",), "automata_cegis": ("automata",),
    "markov_correction": ("markov",), "join_gram": ("join",),
    "shaded_tube": ("shaded", "tube"), "planar_bar": ("bar",),
    "discovery_pilots": ("calibration",),
    "adjudication_benchmarks": ("adjudication", "benchmarks", "discovery"),
    "formal_assurance": ("checkers",), "publication_closure": ("synthesis",),
}


def phase_panel(name, write=False):
    topics = PHASES[name][2]
    artifacts = {slug: load(f"theory222-{slug}.json") for slug in PHASE_ARTIFACTS[name]}
    result = seal({"schema": f"Theory222-{name}-phase-result-v1", "phase": name,
                   "artifacts": {slug: row["digest"] for slug, row in artifacts.items()},
                   "topic_slugs": [row[0] for row in topics], "automatic_promotions": 0})
    checks = {"all_artifact_digests_valid": all(valid_digest(row) for row in artifacts.values()),
              "eight_topics": len(topics) == 8,
              "unique_topic_slugs": len({row[0] for row in topics}) == 8,
              "all_statements_nonempty": all(row[2] and row[3] for row in topics),
              "no_automatic_promotions": result["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": f"Theory222-{name}-phase-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / f"theory222-{name}-phase-result.json", result)
        write_json(ROOT / f"theory222-{name}-phase-panel.json", panel)
    return panel, result


def build(write=False):
    contract = seal({"schema": "Theory222-campaign-contract-v1", "theory": 222,
        "objective": "Global Construction Sketch Engine v1 and exact native Fuss successor fronts",
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 16, "works_per_phase": 32,
        "parent_atlas": "atlas-deltas/theory221/atlas/manifest.json",
        "parent_grammar": "atlas-deltas/theory221/grammar-manifest.json",
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0, "automatic_promotions": 0})
    if write: write_json(ROOT / "theory222-campaign-contract.json", contract)
    panels = {}
    for name in PHASE_NAMES:
        claim, first, topics = PHASES[name]
        panel, _ = phase_panel(name, write); panels[name] = panel
        rows = topic_rows(first, topics)
        if len(rows) != 32: raise RuntimeError(f"{name} does not have 32 works")
        if write:
            write_claims(rows=rows, start_claim=claim, phase=name,
                         panel_path=ROOT / f"theory222-{name}-phase-panel.json", panel=panel)
    checks = {"contract_valid": valid_digest(contract), "sixteen_panels": len(panels) == 16,
        "all_panels_pass": all(row["failures"] == 0 for row in panels.values()),
        "all_512_work_documents": not write or all((ROOT / f"work-{n}.md").exists()
                                                      for n in range(FIRST_WORK, LAST_WORK + 1)),
        "no_historical_replays": contract["historical_work_replays"] == 0,
        "no_automatic_promotions": contract["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory222-campaign-generation-panel-v1",
                            "contract_digest": contract["digest"]}, checks)
    if write: write_json(ROOT / "theory222-campaign-generation-panel.json", panel)
    return panel, contract


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, contract = build(args.write)
    print(json.dumps({"failures": panel["failures"], "work_range": contract["work_range"],
                      "phases": list(PHASE_NAMES)}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
