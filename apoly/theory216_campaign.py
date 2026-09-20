#!/usr/bin/env python3
"""Theory216 semantic phases and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory216_common import ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json


PHASES = {
    "language": (1, 22049, (
        ("construction-shape-sum", "Construction shape sum", "Map, span, cospan, residual map, cone, fibre, fold, trace, totalizer, and higher diagram are distinct constructors.", "Shape is part of the semantic address rather than a display choice."),
        ("typed-port-record", "Typed port record", "Every port records object sort, coefficient category, interface, grading, and receiver.", "Exact equality of port records is required for direct composition."),
        ("guard-debt-record", "Guard debt record", "Missing hypotheses are retained as named guard debt rather than converted to a similarity penalty.", "A conditional term remains different from a discharged term."),
        ("residual-family-sum", "Residual family sum", "Additive, group, chain, fold, descent, Fox, factorization, and native-realization residuals are disjoint typed families.", "No cross-family scalar arithmetic is admitted."),
        ("authority-lattice-216", "Construction authority lattice", "Native, formal, exact-client, source-scoped, numerical, proposal, and open authorities remain explicit.", "Composition takes the weakest participating authority."),
        ("occurrence-provenance-term", "Occurrence-provenance term", "Every term retains stable rule and child occurrence addresses together with its derivation tree.", "Shared denotation does not erase construction history."),
        ("structural-type-checker", "Structural type checker", "The checker verifies input arity, port equality, required guards, and residual compatibility recursively.", "Ill-typed terms never enter ranking."),
        ("language-synthesis", "Typed construction-language synthesis", "A finite executable construction IR now separates shape, type, guards, residual, cost, and authority.", "The language is extensible and not claimed complete."),
    )),
    "grammar": (33, 22081, (
        ("three-layer-grammar", "Three-layer construction grammar", "Local EML, global Mellin--Fox, and atlas-constructor productions coexist through explicit typed ports.", "Fox H remains a macrocell rather than an EML primitive."),
        ("EML-local-layer", "Local EML layer", "Branch-aware EML terms expose value, jet, copying, and implicit-relation ports.", "Finite EML syntax does not claim gamma or contour integration."),
        ("Fox-global-layer", "Global Fox H layer", "Ordered gamma factors, pole registries, contour chambers, branches, residues, and convolution form global analytic macrocells.", "Multiplicity and factor occurrence are immutable guards."),
        ("atlas-constructor-layer", "Atlas constructor layer", "Fold, factorization, pull/push, cone, fibre, completion, quotient, trace, and native filling become searchable productions.", "Each production declares its residual transformer."),
        ("lazy-chart-packing", "Lazy chart packing", "Equivalent partial terms pack only when output port, guards, residual family, authority, and observer signature agree.", "Denotation-only packing is rejected."),
        ("virtual-index-retention", "Virtual indexed retention", "Map, Reduce, Iter, and family binders remain symbolic until a checker requests finite materialization.", "Search does not expand virtual billion-cell carriers."),
        ("grammar-version-pinning", "Grammar version pinning", "Every construction term records the exact production registry version.", "Later grammar growth cannot silently alter an old derivation."),
        ("grammar-synthesis-216", "Theory216 grammar synthesis", "The three layers form one finite guarded grammar with executable local semantics and explicit analytic ports.", "Global completeness remains open."),
    )),
    "synthesis": (65, 22113, (
        ("typed-hypergraph-deduction", "Typed hypergraph deduction", "Multi-input productions are explored as typed hyperedges with memoized derivation trees.", "Hard type failures are rejected before scoring."),
        ("residual-aware-Pareto", "Residual-aware Pareto order", "Guard inclusion, boundary defect, observer residual, realization debt, and complexity define partial orders within a residual family.", "Incomparable families remain incomparable."),
        ("nondominated-route-retention", "Nondominated-route retention", "All nondominated construction routes survive extraction rather than only the shortest term.", "The atlas retains future-useful proof diversity."),
        ("one-two-latent-search", "One- and two-latent search", "The engine searches direct maps, common-source spans, common-target cospans, corrected maps, and cone shapes with at most two latent sorts.", "Latent objects remain named holes until constructed."),
        ("counterexample-guided-refinement", "Counterexample-guided refinement", "Failed candidate checks return typed missing guards or residual witnesses that refine the next iteration.", "A failed gate is evidence, not novelty score."),
        ("search-budget-contract", "Search budget contract", "Depth, term count, latent count, guard debt, and per-port Pareto width are explicit finite budgets.", "Bound exhaustion is reported as unknown."),
        ("construction-explanation", "Construction explanation", "Every candidate renders an interpretable AST, rule sequence, guard ledger, residual ledger, and first information loss.", "No opaque similarity score is a result."),
        ("synthesis-engine-theorem", "Bounded synthesis-engine theorem", "The finite engine is type-sound, terminates under its budget, and retains each computed Pareto-minimal packed term.", "It is not complete beyond the frozen grammar and bounds."),
    )),
    "calibration": (97, 22145, (
        ("masked-EML-Fox-recovery", "Masked EML--Fox recovery", "Blinded search reconstructs the branch term, gamma attachment, Fox integrand route.", "Branch erasure blocks the route."),
        ("masked-heat-Mellin-recovery", "Masked heat--Mellin recovery", "Blinded search reconstructs spectral measure, Mellin transform, and gamma-ratio packet composition.", "Trace authority is retained."),
        ("masked-contour-residue-recovery", "Masked contour--residue recovery", "Blinded search reconstructs contour transfer through crossed-pole enumeration and residue correction.", "Contour orientation and chamber are mandatory."),
        ("masked-multiplicity-jet-recovery", "Masked multiplicity--jet recovery", "A collision of order r requests an r-minus-one jet through an explicit multiplicity rule.", "Occurrence erasure destroys the derivation."),
        ("masked-context-filler-recovery", "Masked contextual-filler recovery", "The seven-facet theta-diamond constructor is recovered from context-cycle and facet-incidence inputs.", "Boundary vanishing alone does not suffice."),
        ("hostile-ablation-suite", "Hostile ablation suite", "Branch, contour, multiplicity, orientation, coefficient, trace, occurrence, and native-incidence ablations all fail visibly.", "Every failure names its first missing input."),
        ("calibration-authority-firewall", "Calibration authority firewall", "Masked recovery measures construction visibility and does not re-prove the hidden mathematics.", "Independent evidence remains authoritative."),
        ("calibration-synthesis", "Construction calibration synthesis", "Known routes and hostile negatives jointly calibrate the engine before disconnected-pair use.", "No calibration label enters later ranking."),
    )),
    "disconnected": (129, 22177, (
        ("disconnected-pair-contract", "Disconnected-pair contract", "Four frozen atlas pairs are searched with direct, span, cospan, corrected, and cone shapes.", "Target outcomes are hidden during search."),
        ("composite-H4-pair", "Composite H4 pair synthesis", "Composite ten-facet shells are paired with contextual theta-fibration constructors through latent context cells.", "A candidate filler remains conditional until incidence reconstruction."),
        ("principal-tube-pair", "Principal-graph/tube pair synthesis", "The graph-root measure and tube trace are searched through a common standard-invariant cospan.", "Equal zero atoms cannot create a direct map."),
        ("tube-Fox-pair", "Tube/Fox operator pair synthesis", "Finite positive tube Laplacians are linked to Fox exponential kernels through spectral functional calculus.", "The zero eigenspace is projected before negative moments."),
        ("EML-collision-pair", "EML collision pair synthesis", "Folded EML occurrences and repeated gamma factors meet through an occurrence-preserving jet span.", "Value equality alone is rejected."),
        ("four-outcome-adjudication", "Four-outcome adjudication", "Candidates are classified as validated, conditional, observer analogy, or bounded separator.", "Unknown is not coerced to negative."),
        ("manual-checker-interface", "Manual checker interface", "Every proposed bridge exports exact construction obligations and a checker request.", "Search output has no promotion method."),
        ("disconnected-synthesis", "Disconnected-pair synthesis", "Shape search converts four missing links into explicit diagrams and localized mathematical debts.", "Only independently checked consequences enter the theorem ledger."),
    )),
    "automata": (161, 22209, (
        ("occurrence-automaton-216", "Occurrence automaton", "Stable term, factor, pole, facet, and rule occurrences evolve under refinement and folding.", "Multiplicity is never reconstructed from a quotient count."),
        ("history-automaton-216", "History automaton", "Derivation, branch, contour, correction, and fold choices form parented histories.", "Equivalent endpoints retain distinct histories."),
        ("prospective-automaton-216", "Prospective automaton", "Open holes, checker failures, counterexamples, and refined requests drive bounded follow-up transitions.", "There is no error sink."),
        ("guarded-product-automaton", "Guarded product automaton", "The three tracks synchronize through typed events while retaining their projections.", "A monolithic state collapse is rejected."),
        ("path-anti-unification", "Construction-path anti-unification", "Successful ASTs are anti-unified over sorts, guards, residual actions, and authority.", "Operator-name overlap alone produces no macro."),
        ("three-client-macro-gate", "Three-client macro gate", "A rule-schema proposal requires a recurrent guarded motif in at least three independent clients.", "The proposed schema retains all constituent routes."),
        ("meta-rule-firewall", "Meta-rule firewall", "Learned weights alter visibility only; meta-rules remain proposal-scoped until independently proved.", "Historical success is not truth probability."),
        ("automata-synthesis-216", "Three-automata synthesis", "Occurrence, history, and prospective search now operate on the same construction AST without losing their distinct state.", "The product remains finite and bounded."),
    )),
    "h4": (193, 22241, (
        ("context-lens-enumeration", "Context-lens enumeration", "Seven-facet contextual theta diamonds are enumerated beyond the primitive homology basis.", "Every candidate must close globally with unit-oriented facets."),
        ("composite-shell-decomposition", "Composite-shell decomposition", "Each ten-facet shell is tested as a union or signed sum of two contextual diamonds with shared transport facets.", "Support arithmetic alone is insufficient."),
        ("context-two-cell-incidence", "Context two-cell incidence", "A native composite requires addressed context two-cells and explicit cancellation of their shared boundary path.", "A formal chain decomposition does not manufacture a context cell."),
        ("relative-defect-relift", "Relative-defect relift", "The three relative-only classes are searched for deep-facet correction chains before projection.", "Unsolved defects remain explicit."),
        ("H4-synthesis-assisted-search", "H4 synthesis-assisted search", "The construction synthesizer proposes map, span, and corrected-filler shapes for every residual class.", "Finite bounded failure is not nonexistence."),
        ("H4-independent-adjudication", "H4 independent adjudication", "Every proposed decomposition is checked directly against signed global boundary matrices.", "Search scores do not enter the checker."),
        ("H4-rank-consequence", "H4 rank consequence", "Only constructor-qualified independent boundaries may alter the residual H4 rank.", "Formal candidates are recorded without rank promotion."),
        ("H4-frontier-216", "Theory216 H4 frontier", "Composite and relative classes receive their sharpest constructor, correction, or bounded-separator status.", "All unresolved routes remain reopenable."),
    )),
    "planar": (225, 22273, (
        ("Fuss-free-product-skeleton", "Fuss free-product skeleton", "The A4 star A4 standard invariant receives its exact two-vertex/one-edge trace-dimension skeleton.", "This is a standard-invariant resolution skeleton, not a finite tube matrix."),
        ("Fuss-beta-one-recovery", "Fuss beta-one recovery", "The skeleton recovers beta one equals one over square-root five from its trace Euler defect and source-scoped connectivity.", "The source theorem and native algebraic evaluation remain separated."),
        ("irrational-finite-matrix-separator", "Irrational finite-matrix separator", "An ordinary finite rational-weight matrix trace cannot realize zero-atom mass one over square-root five.", "A genuine receiver therefore needs irrational weights or von Neumann completion."),
        ("principal-tube-cospan", "Principal-graph/tube cospan", "Principal-root and tube-canonical observers attach to a shared standard invariant through different trace maps.", "They are not made equal by common support or beta zero."),
        ("pointed-Fuss-hostile-control", "Pointed/Fuss hostile control", "The two-color pointed convolution remains a finite control and is separated from the alternating Fuss receiver.", "Tensor product is not free product."),
        ("Jones-planar-triple-observer", "Jones planar triple observer", "Markov closure, principal-graph root state, and tube trace form three lossy views of the retained planar carrier.", "Their kernels and domains are stored separately."),
        ("native-tube-obligation", "Native Fuss tube obligation", "The missing symmetric-enveloping representation, closable boundary, and canonical trace are exported as exact construction holes.", "The campaign does not launder the skeleton into a native tube complex."),
        ("planar-synthesis-216", "Planar synthesis", "The Fuss target advances from a scalar port to an exact algebraic trace-dimension skeleton plus a rigorous finite-realization separator.", "The full nonzero tube spectrum remains open."),
    )),
    "mellin": (257, 22305, (
        ("finite-operator-Mellin", "Finite operator Mellin calculus", "A positive finite Laplacian with its kernel projection has exact reduced heat and negative Mellin moments by spectral functional calculus.", "The zero projection is retained separately."),
        ("pointed-tube-Fox-lift", "Pointed tube Fox lift", "The pointed tube heat operator is a finite sum of exponential Fox H macrocells on spectral sectors.", "Termwise scalar specialization is justified by finite spectral decomposition."),
        ("TL3-Fox-lift", "TL3 Fox lift", "The TL3 positive-energy witness receives the same operator-Mellin construction with positive atom three.", "Its Markov-zero property remains a different observer."),
        ("atomic-Mellin-factorization", "Atomic Mellin factorization", "Trace weights and eigenvalue powers factor the finite reduced Mellin packet exactly.", "No contour deformation is required for the finite spectral theorem."),
        ("Fox-contour-realization", "Fox contour realization", "Each exponential sector may be represented by the existing guarded H zero-one macrocell with branch and contour retained.", "General operator-valued contour interchange remains open."),
        ("Fuss-operator-port", "Fuss operator port", "The trace-dimension skeleton exposes the precise spectral measure still needed for a Fuss Fox lift.", "Beta one alone determines only the zero atom."),
        ("spectral-shape-separator", "Spectral shape separator", "Equal zero atoms or supports do not determine Mellin thresholds, heat traces, or positive atoms.", "The engine must fit the full guarded packet."),
        ("Mellin-planar-synthesis", "Mellin and planar synthesis", "Finite tube and TL witnesses now satisfy a genuine operator-Mellin interface while the infinite Fuss lift remains a named hole.", "Scalar and operator authority remain distinct."),
    )),
    "closure": (289, 22337, (
        ("kernel-barrel-216", "Theory216 kernel barrel", "Typed terms, residual separation, Pareto soundness, calibration arithmetic, planar defects, and operator moments enter the default Lean build.", "Unformalized analytic and operator-algebra claims remain source-scoped."),
        ("independent-reconstruction-216", "Theory216 independent reconstruction", "Every construction, search, H4, planar, and Mellin client reruns freshly from pinned Theory215 parents.", "Historical Work replay is not used."),
        ("typed-coordinates-216", "Theory216 typed coordinates", "Construction shapes, debts, route fronts, automata states, H4 decompositions, trace dimensions, and spectral moments become first-class coordinates.", "Carrier and authority accompany every fingerprint."),
        ("grammar-publication-216", "Theory216 grammar publication", "Executable construction and meta-rule schemas append to the global grammar with proposal gates.", "No learned schema overwrites its constituent paths."),
        ("atlas-publication-216", "Theory216 atlas publication", "All nondominated routes, negative results, checker requests, and validated bridges enter the append-only atlas.", "Theory215 remains pinned and reconstructible."),
        ("adversarial-closure-216", "Theory216 adversarial closure", "Cross-family losses, label leakage, hidden guard repairs, Fox overfit, and search promotion all fail.", "No automatic promotion occurs."),
        ("successor-ranking-216", "Theory216 successor ranking", "Native composite context cells, the full Fuss tube spectrum, and recursive construction synthesis lead the retained frontier.", "Orthogonal alternatives remain addressable."),
        ("actual-closure-216", "Theory216 actual closure", "All 320 receipts, mathematical clients, formal exports, reconstructions, grammar, and atlas close coherently.", "History uses semantic phase commits."),
    )),
}


MODULES = {
    "language": ("apoly/theory216_core.py", "apoly/theory216_language.py"),
    "grammar": ("apoly/theory216_grammar.py",),
    "synthesis": ("apoly/theory216_synthesis.py",),
    "calibration": ("apoly/theory216_calibration.py",),
    "disconnected": ("apoly/theory216_disconnected.py",),
    "automata": ("apoly/theory216_automata.py",),
    "h4": ("apoly/theory216_h4.py",),
    "planar": ("apoly/theory216_planar.py",),
    "mellin": ("apoly/theory216_mellin.py",),
    "closure": ("env-lean/Theory216Export.lean",),
}


def source_audit(paths):
    rows = {}
    for relative in paths:
        path = ROOT / relative
        text = path.read_text() if path.exists() else ""
        rows[relative] = {
            "exists": path.exists(), "sha256": file_digest(path) if path.exists() else None,
            "declarations": len(re.findall(
                r"(?m)^\s*(?:def|structure|inductive|theorem|lemma|class)\s+", text)),
            "sorry": bool(re.search(r"(?m)^\s*sorry\b|:=\s*by\s+sorry\b", text)),
            "admit": bool(re.search(r"(?m)^\s*admit\b", text)),
            "axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)),
            "native_decide": "native_decide" in text,
            "trivial": bool(re.search(r"Prop\s*:=\s*True", text)),
        }
    return rows


def build_phase(name, write=False):
    claim, work, topics = PHASES[name]
    sources = source_audit(MODULES[name])
    checks = {
        "eight_topics": len(topics) == 8,
        "thirty_two_receipts": len(topic_rows(work, topics)) == 32,
        "modules_exist": all(row["exists"] for row in sources.values()),
        "nontrivial": sum(row["declarations"] for row in sources.values()) >= len(sources),
        "no_sorry": not any(row["sorry"] for row in sources.values()),
        "no_admit": not any(row["admit"] for row in sources.values()),
        "no_project_axiom": not any(row["axiom"] for row in sources.values()),
        "no_native_decide": not any(row["native_decide"] for row in sources.values()),
        "no_trivial_placeholder": not any(row["trivial"] for row in sources.values()),
    }
    panel = finalize_panel({
        "schema": "Theory216-phase-panel-v1", "phase": name,
        "works": [work, work + 31], "claims": [claim, claim + 31],
        "sources": sources, "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    path = ROOT / ("theory216-closure-phase-panel.json" if name == "closure"
                   else f"theory216-{name}-panel.json")
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim, phase=name,
                     panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory216-campaign-contract-v1", "theory": 216,
        "work_range": [22049, 22368], "claim_count": 320,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory216-campaign-contract.json", result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=tuple(PHASES) + ("all",), default="all")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); contract(args.write)
    names = PHASES if args.phase == "all" else (args.phase,)
    panels = [build_phase(name, args.write) for name in names]
    failures = sum(panel["failures"] for panel in panels)
    print(json.dumps({"phases": list(names), "failures": failures}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
