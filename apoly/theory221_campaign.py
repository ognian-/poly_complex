#!/usr/bin/env python3
"""Theory221 campaign contract, phase panels, and 384 append-only Work receipts."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory221_common import (ROOT, finalize_panel, load, seal, topic_rows,
                              valid_digest, write_claims, write_json)


def T(slug, title, statement, guard):
    return (slug, title, statement, guard)


PHASES = {
    "governance": (1, 23841, (
        T("freeze-evidence-rule", "Freeze evidence, not ontology", "Theory221 records positive carriers and failed promotions without closing open receiver ontologies.", "Every assertion remains carrier- and authority-scoped."),
        T("native-Fuss-question", "Native Fuss receiver question", "The campaign asks how far ternary Fuss syntax promotes toward a standard invariant.", "Counts alone never identify receivers."),
        T("twelve-phase-plan", "Twelve-phase campaign", "Works 23841 through 24224 form twelve phases of thirty-two evidence addresses.", "Work receipts are not commit boundaries."),
        T("semantic-commit-policy", "Semantic commit policy", "Commits record coherent validated mathematical states.", "Fine granularity stays in Work files."),
        T("authority-firewall", "Authority firewall", "Finite proof, computation, formal model, analogy, and proposal remain distinct.", "Search cannot promote authority."),
        T("parent-pins", "Theory220 parent pins", "Theory220 grammar, atlas, synthesis, and closure are digest-pinned.", "No historical replay ritual is introduced."),
        T("receiver-ladder-plan", "Receiver ladder plan", "Carrier, operations, positivity, Markov law, standard invariant, and tube completion are separate rungs.", "No rung implies its successor."),
        T("governance-synthesis", "Governance synthesis", "The campaign is discovery-led and independently reconstructible.", "Negative results remain first-class atlas data."),
    )),
    "fuss_carrier": (33, 23873, (
        T("even-block-carrier", "Even-block noncrossing carrier", "Even-block noncrossing partitions form the tested native Fuss carrier.", "The carrier is not inferred from counts alone."),
        T("Fuss-prefix", "Fuss prefix", "The carrier counts are 1,1,3,12,55,273 through degree five.", "This is a bounded exact census."),
        T("three-hundred-forty-five", "Three hundred forty-five objects", "All 345 carrier objects through degree five are addressed.", "Addresses and degrees remain explicit."),
        T("profile-stack", "Profile stack reconstruction", "Block half-sizes at minima reconstruct the partition uniquely by a stack.", "Noncrossing and evenness are checked."),
        T("tree-partition-inverse", "Tree/partition inverses", "Ternary trees and even noncrossing partitions mutually reconstruct.", "Rooting conventions are retained."),
        T("carrier-native-not-standard", "Carrier is not standard invariant", "A native carrier still lacks planar trace and box-space structure.", "No subfactor receiver is claimed."),
        T("carrier-hostiles", "Carrier hostile controls", "Count match, colour erasure, and unrooted projection cannot promote the receiver.", "Each loss has a named residual."),
        T("carrier-synthesis", "Carrier synthesis", "The former count analogy becomes an explicit combinatorial realization.", "Higher receiver rungs stay open."),
    )),
    "dyck_adapter": (65, 23905, (
        T("two-Dyck-word", "Two-Dyck word", "Preorder internal and leaf steps produce a balanced 2-Dyck word after the final leaf is omitted.", "The omitted leaf fixes the root convention."),
        T("Dyck-profile", "Dyck/profile equivalence", "Consecutive up-steps before each down-step recover block profiles.", "Step order is not erased."),
        T("profile-splice", "Profile splice", "Addressed leaf substitution transports ternary operad insertion.", "Leaf addresses are mandatory."),
        T("splice-census", "Splice census", "All 146 bounded splice tests land in the expected Fuss degree.", "This is bounded operational evidence."),
        T("operad-conjugacy", "Bounded operad conjugacy", "The bijection conjugates rooted nonsymmetric insertion to profile substitution.", "Full planar tangles are not implied."),
        T("adapter-invertible", "Invertible adapter", "The tree/profile/partition route is lossless in both directions.", "Root cuts and histories remain typed."),
        T("adapter-search-port", "Adapter search port", "ExactFussBijection and ProfileSpliceAction become reviewed grammar sorts.", "Ports inherit finite authority."),
        T("adapter-synthesis", "Dyck adapter synthesis", "The 2-Dyck layer converts enumeration into an operation-preserving bridge.", "No analytic or subfactor structure is inferred."),
    )),
    "planar_generators": (97, 23937, (
        T("dihedral-action", "Dihedral action", "Rotation and reflection close on all carrier objects through degree five.", "The boundary size grades each action."),
        T("cap-action", "Adjacent cap action", "Contracting adjacent points preserves the even noncrossing carrier.", "Closed loops are counted separately."),
        T("cup-action", "Adjacent cup action", "Cup insertion is a section of cap with one closed loop.", "The insertion gap is addressed."),
        T("tensor-action", "Ordered tensor action", "Boundary-shifted disjoint union preserves the carrier.", "Order and boundary cut are retained."),
        T("root-cut-residual", "Root-cut residual", "Transported rotation changes 2832 rooted trees and therefore retains the cut.", "Unrooted orbit quotienting is lossy."),
        T("orbit-profile", "Dihedral orbit profile", "Orbit sizes and stabilizers are exactly enumerated by degree.", "Isotropy is not discarded."),
        T("one-boundary-guard", "One-boundary guard", "The operations form a bounded one-boundary generator receiver.", "They are not all shaded multi-input tangles."),
        T("planar-generator-synthesis", "Planar generator synthesis", "The native carrier gains geometric operations without premature standard-invariant promotion.", "Missing planar operations remain named."),
    )),
    "gram_wall": (129, 23969, (
        T("bounded-join", "Bounded join semilattice", "Ambient noncrossing join closes through degree five.", "An all-degree proof remains open."),
        T("semilattice-laws", "Semilattice laws", "Commutativity, idempotence, and bounded associativity hold exactly.", "The associativity census ends at degree four."),
        T("join-Gram", "Join-Gram form", "The exponent is the number of blocks of the join.", "The loop parameter remains explicit."),
        T("determinant-prefix", "Gram determinant prefix", "Exact determinants factor through degree four.", "Sage output has independent integer controls."),
        T("discriminant-five", "Discriminant-five wall", "Degree four introduces the squared factor x^2-5x+5.", "Arithmetic adjacency is not invariant equality."),
        T("inertia-wall", "Inertia wall", "Degree four is indefinite at x=3 and positive definite at x=4.", "Only these finite parameters are certified."),
        T("cup-Gram-law", "Cup/Gram scaling", "Simultaneous cup multiplies the Gram form by x.", "This is weaker than adjointness."),
        T("Gram-synthesis", "Gram-wall synthesis", "Factorization, positivity, and planar operations meet in one exact client.", "All-degree positivity remains open."),
    )),
    "receiver_ladder": (161, 24001, (
        T("seven-rung-ladder", "Seven-rung receiver ladder", "Carrier through symmetric envelope are separately typed.", "No rung is collapsed."),
        T("finite-positive-receiver", "Finite positive receiver", "The x=4 Gram spaces are positive through degree four.", "This is finite and parameter-specific."),
        T("adjoint-test", "Native cap-adjoint test", "Cup/cap adjointness is exhaustively tested through degree four.", "The native cap is not silently changed."),
        T("first-28-defects", "First 28 adjoint defects", "The first failure occurs in degree three with 28 addressed cases.", "Every failure is retained."),
        T("degree-four-defects", "Degree-four defect census", "There are 1386 exponent-minus-one defects in degree four.", "Counts carry exact addresses."),
        T("formal-envelope", "Formal planar envelope", "Adjoints and composites can be freely adjoined as a formal filler.", "Formal filling is not native realization."),
        T("standard-invariant-separator", "Standard-invariant separator", "The cap-adjoint defect blocks promotion to the Bisch-Jones receiver.", "Count and positivity matches remain insufficient."),
        T("receiver-synthesis", "Receiver ladder synthesis", "The native frontier is now an explicit law rather than a missing label.", "Symmetric envelope remains open."),
    )),
    "tube_l2": (193, 24033, (
        T("dihedral-tube-shadow", "Dihedral tube shadow", "Cyclic action groupoids form exact finite tube controls.", "They are not subfactor tube algebras."),
        T("orbit-count-profile", "Orbit-count profile", "Orbit counts are 1,2,4,10,31 through degree five.", "Stabilizers remain attached."),
        T("zero-mass-profile", "Rotation zero-mass profile", "The zero masses are 1,2/3,1/3,2/11,31/273.", "The trace is the finite permutation trace."),
        T("cycle-determinant", "Cycle determinant law", "An orbit of size m has reduced rotation-Laplacian determinant m squared.", "Zero modes are explicitly removed."),
        T("degreewise-determinants", "Degreewise determinants", "All finite orbit determinants are exactly multiplied by degree.", "They are not yet torsion."),
        T("signed-cap-totalizer", "Signed cap totalizer", "The natural alternating cap sum is tested as a differential.", "Signs and loop weights remain explicit."),
        T("square-nonzero", "Nonzero-square obstruction", "The cap totalizer has nonzero square in degrees two through five.", "A false chain complex is rejected."),
        T("tube-L2-synthesis", "Tube/L2 synthesis", "Spectral data advance while the chain and standard-invariant inputs remain open.", "No L2 torsion is claimed."),
    )),
    "interfaces_search": (225, 24065, (
        T("six-live-clients", "Six live clients", "The carrier, operations, Gram, receiver, tube, and search clients receive reviewed interfaces.", "Negative contracts override broad defaults."),
        T("one-hundred-eighteen-sorts", "One hundred eighteen port sorts", "The enriched structural index exposes 118 sorts.", "Tokens grant no strict port."),
        T("strict-search", "Strict search", "Search exposes 9262 typed construction routes.", "Routes are not theorem promotions."),
        T("one-axis-search", "One-axis relaxation", "One-axis relaxation exposes 3758 quarantined routes.", "Exactly one guarded proxy is used."),
        T("two-axis-search", "Two-axis relaxation", "Two-axis relaxation exposes 606 stronger hostiles.", "Two debts remain explicit."),
        T("recursive-fixed-point", "Recursive fixed point", "The live grammar reaches closure at depth two.", "Depth is typed closure, not arbitrary truncation."),
        T("masked-recovery", "Masked-link recovery", "All six withheld native links are reconstructed.", "The hidden link is not passed to search."),
        T("hostile-rejection", "Hostile rejection", "All six receiver-confusing hostiles are rejected.", "Calibration remains local."),
    )),
    "benchmark_halo": (257, 24097, (
        T("standard-support-three", "Standard-invariant partial support", "Three of six completion inputs are now constructed.", "The remaining three are native debts."),
        T("L2-partial-support", "L2-torsion partial support", "Degreewise determinants exist while a Hilbert chain complex does not.", "Determinants are not torsion."),
        T("factorization-advance", "Factorization advance", "The join semilattice and determinant wall form a new exact factorization client.", "All-degree formulas remain open."),
        T("Hodge-wall-control", "Hodge wall control", "A positivity-wall template becomes searchable.", "No cycle-class passage follows."),
        T("Kahler-wall-control", "Kahler wall control", "A finite response degeneracy control is available.", "Off-diagonal response remains open."),
        T("Lie-isotropy-control", "Discrete-Lie isotropy control", "Dihedral orbits strengthen finite action-groupoid spectra.", "Measurable building globalization remains absent."),
        T("three-unchanged-gaps", "Three unchanged external gaps", "Hodge, Kahler, and discrete-Lie native lifts are not promoted.", "Benchmark honesty is part of progress."),
        T("benchmark-synthesis", "Benchmark synthesis", "The campaign improves controls most strongly in planar, spectral, and factorization lanes.", "Cross-lane ontology remains separated."),
    )),
    "adjudication": (289, 24129, (
        T("forty-findings", "Forty adjudicated findings", "Every retained strict and relaxed portfolio route plus central candidates is reviewed.", "No score decides truth."),
        T("eighteen-validated", "Eighteen validated routes", "Exact finite rule compositions account for eighteen findings.", "Validation is construction-scoped."),
        T("twelve-separators", "Twelve separators", "Receiver, chain, and benchmark confusions yield twelve negative results.", "Negative paths stay searchable."),
        T("five-conditionals", "Five conditional routes", "Five candidates name concrete missing mathematical inputs.", "Unnamed hope is excluded."),
        T("four-analogies", "Four analogy routes", "Four arithmetic or benchmark patterns remain analogy-only.", "Analogy authority is explicit."),
        T("scope-correction", "One scope correction", "BuildingNativeLift remains zero-support in this campaign.", "Absence is not global impossibility."),
        T("eight-counterexamples", "Eight minimal counterexamples", "Independent hostiles cover receiver, chain, planar, Hodge, and Lie languages.", "Each has a first defect."),
        T("adjudication-synthesis", "Adjudication synthesis", "Search volume becomes a typed ledger of usable and rejected routes.", "Manual mathematics remains authoritative."),
    )),
    "formal_synthesis": (321, 24161, (
        T("four-Lean-modules", "Four Lean modules", "Reusable encoding, wall, receiver, and summary kernels are formalized.", "Computational censuses retain separate authority."),
        T("inverse-encoding-kernel", "Inverse encoding kernel", "Mutual inverse maps imply injectivity and surjectivity.", "The concrete census is not hidden in the abstraction."),
        T("balance-kernel", "Ternary balance kernel", "Full and truncated ternary words have balances minus one and zero.", "Prefix nonnegativity remains computational here."),
        T("wall-arithmetic-kernel", "Wall arithmetic kernel", "The quadratic wall has values minus one and one at three and four and discriminant five.", "Inertia is separately certified."),
        T("receiver-firewall-kernel", "Receiver firewall kernel", "Finite positivity and cup scaling do not automatically grant native adjointness.", "The model records the exact finite witness."),
        T("torsion-firewall-kernel", "Torsion firewall kernel", "Determinants without a square-zero differential are not torsion-ready.", "Analytic determinant class remains separate."),
        T("promotion-firewall-kernel", "Promotion firewall kernel", "No authority automatically promotes in the formal summary.", "Manual adjudication is required."),
        T("formal-synthesis", "Formal synthesis", "Stable reusable logic is kernel-checked without pretending to formalize every calculation.", "Source and computation scopes remain visible."),
    )),
    "closure": (353, 24193, (
        T("fifteen-discoveries", "Fifteen discoveries", "The discovery ledger records ten positive and five negative or scope results.", "All authorities are named."),
        T("aggregate-theorem", "Aggregate theorem", "A native positive Fuss receiver and exact obstruction boundary are jointly established.", "Standard invariant and torsion remain open."),
        T("primary-successor", "Primary successor", "A native Markov correction-or-impossibility theorem is the highest-value continuation.", "Any fitted correction must satisfy all planar relations."),
        T("join-successor", "Join and factor successor", "An all-degree join and Gram-factor theorem is ranked second.", "Finite evidence does not prove it."),
        T("shaded-box-successor", "Shaded box-space successor", "A genuine Bisch-Jones comparison is ranked third.", "Full planar action is mandatory."),
        T("L2-successor", "L2 chain successor", "A corrected square-zero planar bar complex is ranked fourth.", "Determinants alone are insufficient."),
        T("append-only-publication", "Append-only publication", "Grammar and atlas deltas extend Theory220 without mutation.", "All parent digests are pinned."),
        T("campaign-closure", "Theory221 closure", "All campaign gates pass with zero automatic promotions.", "The next frontier remains discovery-led."),
    )),
}


PHASE_ARTIFACT = {
    "governance": "synthesis", "fuss_carrier": "fuss-partition", "dyck_adapter": "fuss-partition",
    "planar_generators": "planar", "gram_wall": "gram", "receiver_ladder": "receiver",
    "tube_l2": "tube-l2", "interfaces_search": "search", "benchmark_halo": "benchmarks",
    "adjudication": "adjudication", "formal_synthesis": "checkers", "closure": "synthesis",
}


def phase_panel(phase, write=False):
    artifact = load(f"theory221-{PHASE_ARTIFACT[phase]}.json")
    topics = PHASES[phase][2]
    result = seal({"schema": f"Theory221-{phase}-phase-result-v1", "phase": phase,
                   "artifact": PHASE_ARTIFACT[phase], "artifact_digest": artifact["digest"],
                   "topic_slugs": [row[0] for row in topics], "automatic_promotions": 0})
    checks = {"artifact_digest_valid": valid_digest(artifact), "eight_topics": len(topics) == 8,
              "unique_topic_slugs": len({row[0] for row in topics}) == 8,
              "all_statements_nonempty": all(row[2] and row[3] for row in topics),
              "no_automatic_promotions": result["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": f"Theory221-{phase}-phase-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / f"theory221-{phase}-phase-result.json", result)
        write_json(ROOT / f"theory221-{phase}-phase-panel.json", panel)
    return panel, result


def build(write=False):
    contract = seal({"schema": "Theory221-campaign-contract-v1", "theory": 221,
        "objective": "native Fuss partition receiver and standard-invariant obstruction boundary",
        "work_range": [23841, 24224], "phase_count": 12, "works_per_phase": 32,
        "parent_atlas": "atlas-deltas/theory220/atlas/manifest.json",
        "parent_grammar": "atlas-deltas/theory220/grammar-manifest.json",
        "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory221-campaign-contract.json", contract)
    panels = {}
    for phase, (claim, first, topics) in PHASES.items():
        panel, _ = phase_panel(phase, write); panels[phase] = panel
        rows = topic_rows(first, topics)
        if len(rows) != 32:
            raise RuntimeError(f"{phase} does not have 32 works")
        if write:
            write_claims(rows=rows, start_claim=claim, phase=phase,
                         panel_path=ROOT / f"theory221-{phase}-phase-panel.json", panel=panel)
    checks = {"contract_valid": valid_digest(contract), "twelve_panels": len(panels) == 12,
        "all_panels_pass": all(row["failures"] == 0 for row in panels.values()),
        "all_384_work_documents": not write or all((ROOT / f"work-{n}.md").exists()
                                                     for n in range(23841, 24225)),
        "no_automatic_promotions": contract["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory221-campaign-generation-panel-v1",
                            "contract_digest": contract["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-campaign-generation-panel.json", panel)
    return panel, contract


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, contract = build(args.write)
    print(json.dumps({"failures": panel["failures"], "work_range": contract["work_range"],
                      "phases": list(PHASES)}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
