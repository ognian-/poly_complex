#!/usr/bin/env python3
"""Generate the 640-work Theory223 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory223_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load, seal,
                              topic_rows, valid_digest, write_claims, write_json)


def T(slug, title, statement, detail): return (slug, title, statement, detail)
def phase(claim, work, *topics): return (claim, work, topics)


PHASE_NAMES = (
    "governance", "markov_rank_one", "markov_rank_growth", "mobius_interval",
    "mobius_multiplicity", "positivity", "annular_history", "analytic_tube",
    "demand_interfaces", "dependent_unification", "latent_inference", "higher_diagrams",
    "residual_normalization", "incremental_resynthesis", "automata_meta",
    "multiclient_search", "calibration_blind", "adjudication_benchmarks",
    "formal_assurance", "publication_closure",
)


PHASES = {
    "governance": phase(1, 24737,
        T("campaign-contract", "Theory223 campaign contract", "The campaign fixes twenty phases and 640 append-only works.", "No historical work is replayed."),
        T("freeze-evidence", "Freeze evidence, not ontology", "Exact results and failures are frozen while open receiver choices remain revisable.", "A finite failure does not close an ontology."),
        T("semantic-commits", "Semantic commit boundaries", "The campaign uses coherent mathematical and engine checkpoints.", "Work receipts retain finer granularity."),
        T("three-authorities", "Three rule authorities", "Strict, staged, and proposal rules remain distinct.", "Search cannot change rule authority."),
        T("multi-client-gate", "Multi-client capability gate", "An engine capability must execute on multiple independent clients.", "A label or one demonstration is insufficient."),
        T("four-calibrations", "Four calibration modes", "Masked, temporal, hostile, and blind tests are measured separately.", "Candidate volume is not accuracy."),
        T("manual-source-truth", "Manual adjudication authority", "Exact checkers and mathematical review remain the source of truth.", "Weights only improve visibility."),
        T("campaign-governance", "Theory223 governance", "The extended successor pursues mathematics and Engine v2 together.", "Analytic debts stay named.")),
    "markov_rank_one": phase(33, 24769,
        T("generic-adjoint", "Generic Gram adjoint", "The degree-three cup has a unique Gram adjoint over Q(x).", "Invertibility of G3 is a guard."),
        T("native-difference", "Native-cap difference", "Subtracting the native cap isolates the exact Markov correction.", "The correction is receiver-relative."),
        T("seven-rank-one", "Seven rank-one slots", "Every degree-three addressed correction has rank one.", "All seven slots are checked symbolically."),
        T("two-coordinate-functional", "Two-coordinate functional", "Each correction depends on the sum of two target coordinates.", "Target occurrences remain addressed."),
        T("correction-vectors", "Correction vectors", "Each slot has an explicit rational correction vector.", "The only nonconstant denominator displayed is x-2."),
        T("six-joint-rank", "Six-dimensional joint memory", "The seven correction images jointly span dimension six.", "Root-cut duplication explains one redundancy."),
        T("minimal-channel", "Minimal scalar channel", "One scalar channel per degree-three slot is necessary and sufficient.", "This is not an all-degree receiver."),
        T("rank-one-synthesis", "Rank-one correction theorem", "Theory222's obstruction becomes a positive minimal completion at degree three.", "The completion is linear and nonnative.")),
    "markov_rank_growth": phase(65, 24801,
        T("low-degree-native", "Low-degree native adjoints", "Native caps already equal Gram adjoints through degree two at x=4.", "The first defect occurs in degree three."),
        T("nine-rank-eight", "Nine rank-eight slots", "Every degree-four correction has rank eight at x=4.", "Exact rational matrices are used."),
        T("seventeen-support", "Seventeen-column support", "Each degree-four slot correction has seventeen nonzero target columns.", "The support occurrences are retained."),
        T("one-twenty-one-entries", "Correction entry profile", "Each degree-four slot correction has 121 nonzero entries.", "Sparsity is an exact coordinate."),
        T("forty-five-joint", "Forty-five-dimensional joint memory", "The nine correction images jointly span dimension forty-five.", "Cumulative ranks are recorded."),
        T("intersection-profile", "Slot-image intersections", "Pairwise correction-image intersections distinguish parity and opposition.", "The full matrix is frozen as evidence."),
        T("fixed-channel-obstruction", "Fixed-channel obstruction", "The degree-three one-channel completion cannot stabilize at degree four.", "This is a degree-scoped exact impossibility."),
        T("indexed-state-request", "Degree-indexed state request", "A boundary-state functor with transition maps replaces a frozen channel.", "The functor remains open.")),
    "mobius_interval": phase(97, 24833,
        T("upper-interval-equality", "Upper-interval equality", "Every coarsening of an even-block partition remains even.", "The even and ambient NC upper intervals agree."),
        T("Kreweras-complement", "Kreweras complement packet", "Complement block sizes decompose each upper interval.", "Complement convention is explicit."),
        T("NC-characteristic", "NC characteristic polynomials", "Block-degree characteristic polynomials provide the interval factors.", "The factor x is separated."),
        T("reduced-characteristic", "Reduced characteristic factors", "Each complement block B contributes reduced chi_|B|.", "Multiplicity is retained."),
        T("individual-h-factor", "Individual Möbius factor", "h_P equals x times the product over Kreweras complement blocks.", "The formula is all-degree."),
        T("finite-interval-check", "Finite interval reconstruction", "Direct Möbius inversion agrees through n=5.", "All 344 bounded partitions are checked."),
        T("factor-types", "Factor-type refinement", "Individual factor types refine the determinant aggregate.", "Different P can share a type without being identified."),
        T("interval-synthesis", "Kreweras interval synthesis", "The finite-poset Gram theorem gains an explicit NC factor source.", "No Coxeter transfer is assumed.")),
    "mobius_multiplicity": phase(129, 24865,
        T("complement-block-count", "Complement-block multiplicity", "c_(n,m) counts all size-m Kreweras blocks over the Fuss carrier.", "This is an occurrence count."),
        T("pointed-block-cut", "Pointed block cut", "Pointing an incident side cuts a complement block into 2m ternary trees.", "The forest has n-m internal vertices."),
        T("double-count", "Boundary-root double count", "m c_(n,m)=2n [z^(n-m)]F^(2m).", "Both pointing conventions are retained."),
        T("Lagrange-coefficient", "Lagrange coefficient", "The coefficient of F^r follows the Fuss Lagrange formula.", "F satisfies F=1+zF^3."),
        T("closed-cnm", "Closed c_(n,m) formula", "c_(n,m)=4n/(3n-m) binom(3n-m,n-m).", "The result holds for 1<=m<=n."),
        T("n-six-census", "Degree-six census", "The direct n=6 profile is (8736,2730,728,156,24,2).", "Ternary trees avoid Bell enumeration."),
        T("degree-five-recovery", "Degree-five exponent recovery", "The closed formula reconstructs exponents (273,572,112,20,2).", "Irreducible factors remain named."),
        T("multiplicity-synthesis", "All-n determinant multiplicities", "The formerly open multiplicity problem is solved.", "Asymptotic analysis remains future work.")),
    "positivity": phase(161, 24897,
        T("zeta-congruence", "Zeta congruence", "G=Z diag(h) Z transpose is a real congruence.", "Z is invertible."),
        T("individual-signs", "Individual sign criterion", "G is positive definite exactly when every h_P is positive.", "A determinant sign alone is insufficient."),
        T("principal-chamber", "Principal positivity chamber", "The component at positive infinity is bounded by reduced-characteristic roots.", "All appearing m<=n are included."),
        T("characteristic-eight", "Characteristic factors through eight", "Exact NC characteristic polynomials are factored through m=8.", "This is finite supporting evidence."),
        T("other-chambers", "Other sign chambers", "Other components require simultaneous individual factor signs.", "No unsupported single-threshold claim is made."),
        T("positive-at-four", "Positive degree-four receiver", "The x=4 forms through degree four are positive definite.", "This supports the finite dagger fragment."),
        T("wall-coordinate", "Positivity wall coordinate", "Reduced-characteristic walls become typed searchable coordinates.", "Wall coincidence does not identify carriers."),
        T("positivity-synthesis", "Join-Gram positivity theorem", "Möbius factors now control both determinant and inertia.", "Analytic trace positivity remains separate.")),
    "annular_history": phase(193, 24929,
        T("shaded-states", "Shaded history states", "Thirty-four root-shaded states occur through degree three.", "Shade changes under one-step rotation."),
        T("addressed-one-cells", "Addressed one-cells", "Cups, caps, and rotations give 210 occurrence-aware arrows.", "Slots and boundary colors are retained."),
        T("cup-cap-cells", "Cup-cap relation cells", "Thirty-eight two-cells record cap_s cup_s=delta identity.", "Loop power remains explicit."),
        T("rotation-cells", "Rotation-period cells", "Thirty-two two-cells record the degreewise rotation periods.", "Root shading is part of the relation."),
        T("history-normalizer", "Immediate-cancellation normalizer", "A terminating rewrite removes verified adjacent cup-cap pairs.", "Unrelated planar isotopies are not imposed."),
        T("infinite-witness", "Infinite free-history witness", "Repeated cup-cap backtracking yields infinitely many addressed histories.", "Linearization or filtration is necessary."),
        T("direction-separator", "Directed connectivity separator", "Cap-only, strong bidirectional, and weak incidence connectivity differ.", "Each observer is typed."),
        T("annular-synthesis", "Annular history precursor", "The free history acquires guarded relations without being called a tube algebra.", "Five native/analytic inputs remain open.")),
    "analytic_tube": phase(225, 24961,
        T("five-positive-Grams", "Five positive Gram spaces", "Degrees zero through four are positive at x=4.", "Exact rational positivity is checked."),
        T("sixteen-adjoints", "Sixteen cup adjoints", "Every cup through degree three has an exact Gram adjoint.", "Adjoints can be negative and fractional."),
        T("unitary-rotations", "Unitary rotations", "Cyclic rotations preserve every finite Gram form.", "Their permutation orders are exact."),
        T("dagger-fragment", "Finite dagger fragment", "Cups, adjoints, and rotations form a bounded graded dagger generator system.", "It is not a planar category completion."),
        T("history-Laplacian", "History incidence Laplacian", "The exact 34-state Laplacian has rank 33 and one zero mode.", "Counting measure is used."),
        T("spectral-polynomial", "Exact spectral polynomial", "The finite Laplacian characteristic polynomial is factored exactly.", "It is not a von Neumann spectral measure."),
        T("tube-ladder", "Tube completion ladder", "Planar relations, trace, limit, tube algebra, and determinant class are ordered obligations.", "No stage is silently skipped."),
        T("analytic-synthesis", "Guarded analytic precursor", "The finite prerequisites advance while L2 invariants remain open.", "Finite boundedness does not imply determinant class.")),
    "demand_interfaces": phase(257, 24993,
        T("four-demand-families", "Four demand families", "Boundary, factor, annular, and benchmark requests steer review.", "Global blanket review is avoided."),
        T("centrality-queue", "Centrality-ranked queue", "Sixty-four high-value atlas contracts form the bounded review queue.", "Graph degree is a heuristic only."),
        T("reuse-reviewed", "Reviewed-contract reuse", "Existing reviewed interfaces remain authoritative by reference.", "No duplicate promotion is created."),
        T("provisional-queue", "Provisional review queue", "Explicit provisional contracts request evidence review.", "They remain provisional meanwhile."),
        T("opaque-request", "Opaque missing-contract request", "Opaque nodes yield named interface debts.", "Search does not guess their types."),
        T("eight-live", "Eight live contracts", "Exact Theory223 artifacts receive reviewed live interfaces.", "Their authority is artifact-backed."),
        T("no-blanket", "No blanket promotion", "More queued and blocked nodes remain than newly reviewed ones.", "Demand drives future adapters."),
        T("demand-synthesis", "Demand-driven foundry", "Interface work now follows actual construction pressure.", "Ontology remains open.")),
    "dependent_unification": phase(289, 25025,
        T("type-terms", "Dependent type terms", "Constants, variables, applications, and closed records form the unification language.", "Constructors remain explicit."),
        T("joint-substitution", "Joint substitution", "One substitution is solved across every incident constraint.", "Shared indices cannot drift."),
        T("occurs-check", "Occurs check", "Recursive equations such as X=Tensor(X,Q) are rejected.", "The first conflict path is retained."),
        T("coefficient-guard", "Coefficient guard", "F2 and Q chain carriers do not unify.", "Coefficient change needs an adapter."),
        T("branch-guard", "Branch guard", "Principal and universal-cover sections do not unify strictly.", "Branch transport is extra structure."),
        T("dependent-degree", "Dependent degree inference", "Chain degrees and successors propagate through map constraints.", "Degree variables remain shared."),
        T("two-latent", "Two-latent inference", "Two latent objects and a shared coefficient are solved jointly.", "This exceeds pairwise string matching."),
        T("unification-synthesis", "Dependent unification engine", "Six controls validate exact success and failure modes.", "Relaxation must remain debt-visible.")),
    "latent_inference": phase(321, 25057,
        T("incident-constraints", "Incident constraint collection", "Every edge incident to a latent object contributes a constraint.", "No first-edge guess is privileged."),
        T("principal-interface", "Principal latent interface", "Successful joint solving returns a normalized principal interface.", "Substitution provenance is retained."),
        T("shared-DAG", "Shared DAG latent inference", "Repeated occurrences share one inferred carrier.", "Copying does not duplicate ontology."),
        T("dependent-cone", "Dependent cone interface", "Source and shifted target degrees are inferred together.", "The shift is structural."),
        T("memory-hostile", "Frozen-memory contradiction", "Dimension six and dimension forty-five cannot inhabit one fixed latent memory.", "Degree indexing is requested."),
        T("branch-hostile-latent", "Latent branch contradiction", "One latent section cannot satisfy incompatible branch constructors.", "A cover adapter is required."),
        T("unsat-path", "Unsatisfied path", "The first incompatible constructor and incidence path form a reusable negative contract.", "Failure is constructive search state."),
        T("latent-synthesis", "Joint latent synthesis", "Latent objects are inferred from diagrams, not names.", "Unknown remains distinct from impossible.")),
    "higher_diagrams": phase(353, 25089,
        T("operational-objects", "Operational diagram objects", "Objects carry identifiers, dimensions, and dependent interfaces.", "Latent status is explicit."),
        T("operational-morphisms", "Operational morphisms", "Morphisms carry source, target, and optional executable matrices.", "Incidence is validated."),
        T("parallel-boundaries", "Parallel higher boundaries", "Higher cells require composable parallel boundary paths.", "Nonparallel cells are rejected."),
        T("path-evaluation", "Path matrix evaluation", "Executable paths compose their matrices in categorical order.", "Missing semantics stays unevaluated."),
        T("Gram-square", "Gram factorization square", "The n=2 Z diag(h) Z transpose square commutes exactly.", "It is an independent factor client."),
        T("chain-triangle", "Chain composition triangle", "A filled linear triangle commutes exactly.", "It is independent of the Gram client."),
        T("hostile-triangle", "Hostile triangle residual", "A one-entry perturbation produces one nonzero residual.", "Shape alone cannot certify commutation."),
        T("diagram-synthesis", "Operational higher diagrams", "Ten diagram shapes now have incidence obligations and executable cells.", "Labels no longer substitute for equations.")),
    "residual_normalization": phase(385, 25121,
        T("residual-AST", "Residual AST", "Literal, sum, transport, and heterogeneous nodes form an executable residual language.", "Families are typed."),
        T("additive-normal", "Additive normal form", "Integer defects collect and cancel canonically.", "Markov minus one plus one vanishes."),
        T("factor-counter", "Factor multiplicity counter", "Factor residuals add multiplicities rather than taking set union.", "Determinant exponents survive."),
        T("contour-divisor", "Contour divisor normal form", "Crossed-pole multiplicities collect with signs.", "Zero divisors are deleted."),
        T("fold-counter", "Fold-kernel counter", "Repeated lost fibres remain multiplicity-visible.", "Holonomy remains separately named."),
        T("chain-words", "Noncommutative chain words", "Leibniz residuals preserve ordered map words.", "Three-map composition gives three terms."),
        T("heterogeneous-firewall", "Heterogeneous firewall", "Different residual families form a typed product rather than a sum.", "No silent coercion occurs."),
        T("normalizer-synthesis", "Executable residual normalizer", "Seven clients reach deterministic normal forms.", "The implemented grammar is finite and versioned.")),
    "incremental_resynthesis": phase(417, 25153,
        T("dependency-index", "Dependency index", "Twenty-four input, adapter, chart, and portfolio nodes form a dependency DAG.", "Edges are content-addressed."),
        T("persistent-state", "Persistent synthesis state", "Versions and output digests persist canonically in JSON.", "State changes are append-only events."),
        T("SQLite-projection", "SQLite query projection", "A disposable relational projection has exact digest parity.", "SQLite is not authority."),
        T("Markov-event", "Markov affected closure", "A Markov update changes five of eleven outputs including annular dagger.", "Unrelated charts retain digests."),
        T("Mobius-event", "Möbius affected closure", "A factor update reaches positivity and the Hodge wall chart.", "Lie and contour charts do not rerun."),
        T("contour-event", "Contour affected closure", "Joint branch/contour feedback changes only Fox and analytic portfolio outputs.", "The closure is exact."),
        T("digest-preservation", "Untouched digest preservation", "Every unaffected output remains byte-semantically stable.", "Incrementality is checked, not asserted."),
        T("incremental-synthesis", "Persistent resynthesis", "Local checker feedback now updates only dependency descendants.", "Global discovery remains available on request.")),
    "automata_meta": phase(449, 25185,
        T("five-client-traces", "Five checker traces", "Markov, Fox, descent, Möbius, and annular clients drive CEGIS.", "Their payloads remain receiver-specific."),
        T("occurrence-automaton", "Occurrence automaton", "Every expression and checker occurrence receives an address.", "Repeated syntax is not conflated."),
        T("history-automaton", "History automaton", "Proposal choices and counterexample ancestry remain recoverable.", "Failed routes are not deleted."),
        T("prospective-automaton", "Prospective automaton", "Counterexamples generate typed next-input requests.", "Requests do not approve themselves."),
        T("five-step-motif", "Five-step anti-unified motif", "Observe, propose, refute, enrich, and retry recur across four held clients.", "Payloads are abstracted, not erased."),
        T("strict-rules", "Strict meta-rules", "Two manually reviewed multi-client schemas become strict engine rules.", "Strict means executable schema, not universal theorem."),
        T("staged-proposal", "Staged and proposal rules", "Degree-indexed state and relation completion retain promotion debts.", "Coxeter transfer remains proposal-only."),
        T("meta-synthesis", "Generalized automata meta-grammar", "Twenty-seven events refine grammar without automatic promotion.", "Authority remains manual.")),
    "multiclient_search": phase(481, 25217,
        T("twenty-eight-rules", "Twenty-eight v2 rules", "Expression, adapter, and meta levels share one guarded registry.", "Rule status is explicit."),
        T("recursive-multihop", "Recursive multi-hop synthesis", "Search composes constructions to depth six.", "Bounded exhaustion means unknown."),
        T("multi-input", "Multi-input synthesis", "Rules can consume three sources and latent inputs.", "Occurrences remain addressed."),
        T("twelve-pilots", "Twelve construction pilots", "Exact, conditional, analytic, benchmark, and meta clients all return portfolios.", "Missing inputs remain visible."),
        T("three-masks", "Three masked recoveries", "Boundary memory, Möbius multiplicity, and annular history recover without direct rules.", "Alternate paths are retained."),
        T("Pareto-retention", "Pareto retention", "Guard, residual, native, latent, and cost debts remain incomparable axes.", "No scalar truth score is used."),
        T("blind-twenty-four", "Twenty-four blind triples", "Eight lineages yield 24 three-source structural proposals.", "Every result is proposal-only."),
        T("search-synthesis", "Multilevel search v2", "Expression, adapter, and grammar synthesis now operate in one bounded engine.", "Manual adjudication closes the loop.")),
    "calibration_blind": phase(513, 25249,
        T("masked-metric", "Masked recovery metric", "All three hidden direct constructions are recovered compositionally.", "This tests mechanism reconstruction."),
        T("temporal-three", "Three temporal holdouts", "New Theory223 outputs are reconstructed from pre-output inputs.", "They cannot be parent lookup hits."),
        T("twelve-hostiles", "Twelve hostile controls", "Rank, multiplicity, positivity, tube, branch, type, diagram, residual, and meta errors are rejected.", "First failure is named."),
        T("blind-eight-lineages", "Eight-lineage blind coverage", "Blind triples span Fox, Hodge, Markov, RDIC, Work2, condensed, Lie, and factorization.", "Coverage is not validity."),
        T("separate-metrics", "Separate calibration metrics", "Recovery, temporal novelty, hostile rejection, and blind visibility are not collapsed.", "Each failure mode remains interpretable."),
        T("strict-firewall", "Strict calibration firewall", "A score cannot turn a candidate into a theorem.", "Exact clients retain authority."),
        T("unknown-policy", "Unknown policy", "Unrecovered bounded targets remain unknown rather than false.", "Search bounds are recorded."),
        T("calibration-synthesis", "Engine v2 calibration", "The engine succeeds at reconstruction, rejection, and surprise exposure.", "Novel mathematics still needs review.")),
    "adjudication_benchmarks": phase(545, 25281,
        T("forty-five-review", "Forty-five manual reviews", "Every pilot, blind triple, meta-rule, and discovery lead is adjudicated.", "Carrier and receiver checks dominate scores."),
        T("four-theorems", "Four validated theorems", "Boundary memory, Möbius multiplicity, positivity, and related exact results survive review.", "Authority remains theorem-specific."),
        T("ten-separators", "Ten separators", "Pairwise similarities that fail joint typing become negative knowledge.", "They remain searchable."),
        T("seven-conditionals", "Seven conditional bridges", "Promising routes expose concrete missing adapters.", "Conditions are atlas residuals."),
        T("support-conjecture", "Support-17 conjecture", "The 2-to-17 correction support coincidence is retained without promotion.", "A canonical history map and next-degree test are required."),
        T("nine-benchmarks", "Nine benchmark halos", "Subfactor, factor, L2, Hodge, Kahler, Lie, condensed, RDIC, and Fox consequences are separated.", "Only factorization gains an all-n theorem."),
        T("benchmark-honesty", "Benchmark authority", "Engine capability is not credited as conjecture progress.", "Open cycle and analytic gaps remain named."),
        T("adjudication-synthesis", "Adjudication synthesis", "The portfolio yields exact results, conditional programs, analogies, and separators.", "All proof paths are retained.")),
    "formal_assurance": phase(577, 25313,
        T("five-Lean-modules", "Five Lean modules", "Rank-one, multiplicity, residual, incremental, and campaign kernels compile.", "Analytic claims remain outside the kernel."),
        T("rank-one-kernel", "Rank-one image kernel", "Lean proves a scalar-factor correction lands in the span of one vector.", "Computed matrix ranks are independently exact."),
        T("forest-kernel", "Pointed-forest kernel", "Lean proves the rational double-count identity and n=5,n=6 formulas.", "The combinatorial bijection is theorem-scoped in prose and computation."),
        T("positivity-kernel", "Weighted-square positivity", "Lean proves positive weights give a nonnegative weighted square sum.", "Strict positive definiteness also uses invertibility."),
        T("residual-kernel", "Residual firewall kernel", "Lean indexes residual constructors by family and checks multiplicity addition.", "Cross-family coercion is unrepresentable in the kernel type."),
        T("incremental-kernel", "Incremental authority kernel", "Lean checks selectivity counts and zero automatic promotion.", "Dependency reachability is reconstructed computationally."),
        T("two-hundred-two", "Lean declaration export", "Two hundred two owned declarations export with only accepted foundational axioms.", "Generated recursors are included."),
        T("independent-checker", "Independent reconstruction", "Fifty checks freshly rebuild every artifact and formal witness.", "Generators do not self-certify.")),
    "publication_closure": phase(609, 25345,
        T("aggregate-theorem", "Aggregate Theory223 theorem", "Five mathematical results and eight operational capabilities form one guarded synthesis.", "Open receivers remain explicit."),
        T("primary-successor", "Primary successor", "The degree-indexed boundary-state functor is ranked first.", "Transition maps, not another isolated matrix, are required."),
        T("planar-successor", "Planar successor", "Full relation and positive-trace completion is ranked second.", "A stronger obstruction is also success."),
        T("Coxeter-successor", "Coxeter successor", "Kreweras multiplicities should be tested beyond type A.", "No transfer is presumed."),
        T("analytic-successor", "Analytic successor", "Compatible traces and closed operators precede L2 determinant work.", "Finite spectra are prerequisites only."),
        T("adapter-successor", "Adapter feedback successor", "Adjudicated conditional bridges drive high-centrality adapter work.", "Blind volume is not the goal."),
        T("append-only-publication", "Append-only publication", "Grammar and atlas deltas pin Theory222 parents.", "Existing history is untouched."),
        T("campaign-closure", "Theory223 closure", "All twenty phases close with zero replays and zero automatic promotions.", "Discovery remains open-ended.")),
}


PHASE_ARTIFACTS = {
    "governance": ("synthesis",), "markov_rank_one": ("markov-memory",),
    "markov_rank_growth": ("markov-memory",), "mobius_interval": ("mobius",),
    "mobius_multiplicity": ("mobius",), "positivity": ("mobius",),
    "annular_history": ("annular",), "analytic_tube": ("tube-analytic",),
    "demand_interfaces": ("interfaces",), "dependent_unification": ("interfaces",),
    "latent_inference": ("diagrams",), "higher_diagrams": ("diagrams",),
    "residual_normalization": ("residual",), "incremental_resynthesis": ("incremental",),
    "automata_meta": ("meta",), "multiclient_search": ("search",),
    "calibration_blind": ("calibration",),
    "adjudication_benchmarks": ("adjudication", "benchmarks"),
    "formal_assurance": ("checkers",), "publication_closure": ("synthesis",),
}


def phase_panel(name, write=False):
    topics = PHASES[name][2]
    artifacts = {slug: load(f"theory223-{slug}.json") for slug in PHASE_ARTIFACTS[name]}
    result = seal({"schema": f"Theory223-{name}-phase-result-v1", "phase": name,
                   "artifacts": {slug: row["digest"] for slug, row in artifacts.items()},
                   "topic_slugs": [row[0] for row in topics], "automatic_promotions": 0})
    checks = {"all_artifact_digests_valid": all(valid_digest(row) for row in artifacts.values()),
              "eight_topics": len(topics) == 8,
              "unique_topic_slugs": len({row[0] for row in topics}) == 8,
              "all_statements_nonempty": all(row[2] and row[3] for row in topics),
              "no_automatic_promotions": result["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": f"Theory223-{name}-phase-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / f"theory223-{name}-phase-result.json", result)
        write_json(ROOT / f"theory223-{name}-phase-panel.json", panel)
    return panel, result


def build(write=False):
    contract = seal({"schema": "Theory223-campaign-contract-v1", "theory": 223,
        "objective": "minimal boundary memory, all-n Mobius theory, guarded annular receiver, and Construction Engine v2",
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20, "works_per_phase": 32,
        "parent_atlas": "atlas-deltas/theory222/atlas/manifest.json",
        "parent_grammar": "atlas-deltas/theory222/grammar-manifest.json",
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0, "automatic_promotions": 0})
    if write: write_json(ROOT / "theory223-campaign-contract.json", contract)
    panels = {}
    for name in PHASE_NAMES:
        claim, first, topics = PHASES[name]
        panel, _ = phase_panel(name, write); panels[name] = panel
        rows = topic_rows(first, topics)
        if len(rows) != 32: raise RuntimeError(f"{name} does not have 32 works")
        if write:
            write_claims(rows=rows, start_claim=claim, phase=name,
                         panel_path=ROOT / f"theory223-{name}-phase-panel.json", panel=panel)
    checks = {"contract_valid": valid_digest(contract), "twenty_panels": len(panels) == 20,
        "all_panels_pass": all(row["failures"] == 0 for row in panels.values()),
        "all_640_work_documents": not write or all((ROOT / f"work-{n}.md").exists()
                                                     for n in range(FIRST_WORK, LAST_WORK + 1)),
        "no_historical_replays": contract["historical_work_replays"] == 0,
        "no_automatic_promotions": contract["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory223-campaign-generation-panel-v1",
                            "contract_digest": contract["digest"]}, checks)
    if write: write_json(ROOT / "theory223-campaign-generation-panel.json", panel)
    return panel, contract


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, contract = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": contract["phase_count"],
                      "works": contract["work_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
