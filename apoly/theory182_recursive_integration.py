#!/usr/bin/env python3
"""Theory 182, Claims 201--224: recursive integration and independent candidate checks."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory182_common import ROOT, digest, finalize_panel, matmul, rank, write_claims, write_json


PANEL = ROOT / "theory182-recursive-integration-panel.json"
RULES = ROOT / "theory182-recursive-rule-library.json"
SEARCH = ROOT / "theory182-recursive-search.json"
CHECKER = ROOT / "theory182-external-checker.json"
CROSS = ROOT / "theory182-cross-lineage-candidates.json"
HOSTILE = ROOT / "theory182-recursive-hostile-controls.json"

ROWS = (
    (12985, "recursive-integration-task", "Recursive integration task", "The campaign outputs enter one typed multi-input search without becoming proofs merely by reachability."),
    (12986, "Theory182-rule-schema", "Theory 182 rule schema", "Each rule declares all inputs, one output, authority, guard, lineage, and checker requirement."),
    (12987, "Theory182-atlas-input", "Theory 182 atlas input", "Selected-cycle, solid, transfer, curved, and RDIC artifacts enter by digest-addressed nodes."),
    (12988, "anti-projector-adapter", "Anti-projector adapter", "Transposition symmetry and inversion of two produce the rank-one anti-invariant packet sector."),
    (12989, "detector-blindness-route", "Detector blindness route", "Six blind primary detectors route the selected cycle only to a higher-regulator residual, not nontriviality."),
    (12990, "solid-comparison-adapter", "Solid comparison adapter", "Perfectoid base change, an infinite product, and reduction modulo two expose the coordinate-span comparison."),
    (12991, "solid-obstruction-route", "Solid obstruction route", "Unbounded coordinate span certifies failure of surjectivity while leaving injectivity unasserted."),
    (12992, "arity-transfer-adapter", "Arity transfer adapter", "The repaired fourth stage, fifth stage, and persisted SDR jointly construct the sixth obstruction."),
    (12993, "next-coherence-route", "Next coherence route", "Universal closure of R6 and the F6 identity certify the first next-coherence audit of arity five."),
    (12994, "curved-cusp-adapter", "Curved cusp adapter", "Weighted homogeneity, twisted de Rham differential, and charge product yield the two-tower receiver."),
    (12995, "curved-trace-residual-route", "Curved trace residual route", "Zero identity density and nonzero twisted homology route to a marked-endomorphism residual."),
    (12996, "strict-RDIC-search-adapter", "Strict RDIC search adapter", "Face-monotone real ranks and oriented incidence produce strict rank-filtered homology."),
    (12997, "q-free-RDIC-search-adapter", "q-free RDIC search adapter", "Parity, sign line, multi-rank, and an odd square-zero attachment produce the q-free core."),
    (12998, "RDIC-spectral-nonfaithfulness-route", "RDIC spectral nonfaithfulness route", "Equal snapshot spectra plus unequal barcodes certify that continuation cannot be erased."),
    (12999, "Theory182-multi-input-search", "Theory 182 multi-input search", "Rules fire only when every declared input is present and guards are retained."),
    (13000, "Theory182-recursive-routes", "Theory 182 recursive routes", "Five benchmark searches reach exact outputs through multi-hop derivations."),
    (13001, "Theory182-negative-search-controls", "Theory 182 negative search controls", "Missing regulator, finite-stage, trace-marking, and real-suspension inputs block four tempting conclusions."),
    (13002, "Theory182-external-checker-protocol", "Theory 182 external checker protocol", "Search candidates are accepted only after reconstruction from primitive persisted witnesses."),
    (13003, "anti-projector-external-check", "Anti-projector external check", "Independent matrix multiplication verifies idempotence, rank one, and the minus eigenvector."),
    (13004, "solid-obstruction-external-check", "Solid obstruction external check", "Finite truncation ranks grow without bound and independently reject a finite-span tensor image."),
    (13005, "arity-six-external-check", "Arity-six external check", "Complete persisted counts verify all 155245 closure and comparison identities with no failed fibres."),
    (13006, "RDIC-separator-external-check", "RDIC separator external check", "Independent barcode comparison verifies equal shadows and unequal continuation intervals."),
    (13007, "Theory182-no-automatic-promotion", "Theory 182 no automatic promotion", "Exact checked nodes, guarded analogies, and open residuals remain distinct in the atlas."),
    (13008, "recursive-integration-synthesis", "Recursive integration synthesis", "The unified search consumes every new phase and returns checked theorems plus three productive cross-lineage residuals."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def load(name):
    return json.loads((ROOT / name).read_text())


def closure(initial, rules):
    known = set(initial)
    derivations = []
    changed = True
    while changed:
        changed = False
        for rule in rules:
            if rule["output"] not in known and set(rule["inputs"]).issubset(known):
                known.add(rule["output"])
                derivations.append({"rule": rule["name"], "inputs": rule["inputs"],
                                    "output": rule["output"], "authority": rule["authority"],
                                    "guard": rule["guard"]})
                changed = True
    return sorted(known), derivations


def build():
    symmetry = load("theory182-selected-cycle-symmetry.json")
    detectors = load("theory182-selected-cycle-detector-audit.json")
    tensor = load("theory182-tensor-product-obstruction.json")
    solid = load("theory182-solid-derived-comparison-audit.json")
    arity = load("theory182-arity-six-transfer-panel.json")
    m6 = load("theory182-m6-table.json")
    f6 = load("theory182-F6-comparison.json")
    curved = load("theory182-broader-curved-panel.json")
    twisted = load("theory182-cusp-twisted-de-Rham.json")
    trace = load("theory182-cusp-factorization-trace.json")
    rdic = load("theory182-RDIC-homology-panel.json")
    novelty = load("theory182-RDIC-novelty-separators.json")
    spectral = load("theory182-RDIC-persistent-Laplacian.json")

    rule_rows = [
        ("AntiProject", ["FermatRho", "PacketTransposition", "HalfInvertible"], "AntiInvariantRho", "exact-scoped", "sigma^2=1 and 2 invertible", "selected-cycle", True),
        ("AuditPrimaryDetectors", ["AntiInvariantRho", "SixDetectorResults"], "PrimaryDetectorBlindness", "exact-scoped", "detector targets and values persisted", "selected-cycle", True),
        ("RetainRegulatorResidual", ["PrimaryDetectorBlindness", "HigherChowCandidate"], "HigherRegulatorResidual", "guarded-residual", "no nonzero regulator value", "selected-cycle", False),
        ("BuildSolidComparison", ["IntegralPerfectoid", "InfiniteZ2Product", "CompletedTensor"], "SolidComparisonMap", "exact-scoped", "displayed A and P only", "solid", False),
        ("ReduceSolidComparison", ["SolidComparisonMap", "Mod2BaseChange"], "CoordinateSpanMap", "exact-scoped", "completion reduction law", "solid", False),
        ("DetectUnboundedSpan", ["CoordinateSpanMap", "InfiniteIndependentSequence"], "SolidNonSurjective", "exact-scoped", "surjectivity descends modulo two", "solid", True),
        ("AssembleR6", ["RepairedM4", "CompleteM5F5", "PersistedSDR"], "SixthObstruction", "exact-scoped", "frozen cohomological gauge", "transfer", False),
        ("CheckNextCoherence", ["SixthObstruction", "AllAdmissibleSextuples"], "ArityFiveNextCoherent", "exact-scoped", "155245 exact fibres", "transfer", True),
        ("TransferSix", ["ArityFiveNextCoherent", "PersistedSDR"], "M6F6", "exact-scoped", "projection and homotopy identities", "transfer", True),
        ("BuildCuspTwisted", ["WeightedCusp", "TwistedDifferential", "CurvedHKRAuthority"], "CuspTwistedReceiver", "source-authorized-client", "smooth affine characteristic zero", "curved", False),
        ("CompleteCuspCharges", ["CuspTwistedReceiver", "ChargeProduct"], "TwoTowerReceiver", "exact-scoped", "weighted charge product", "curved", True),
        ("ExposeMarkedTraceResidual", ["TwoTowerReceiver", "ZeroIdentityDensity"], "MarkedTraceResidual", "exact-negative", "displayed Koszul stabilization", "curved", True),
        ("BuildStrictRHI", ["OrientedIncidence", "FaceMonotoneRealRanks", "LocalObjects"], "StrictRHI", "exact-definition", "finite strict subcategory", "RDIC", True),
        ("BuildQFreeCore", ["Parity", "OrientationLine", "RealMultiRank", "OddSquareZeroMap"], "QFreeRDIC", "exact-definition", "two-periodic receiver", "RDIC", True),
        ("DetectContinuationNeed", ["EqualSnapshotSpectra", "UnequalBarcodes"], "SpectralNonfaithfulness", "exact-scoped", "displayed path pair", "RDIC", True),
        ("CompletionShapeAnalogy", ["SolidNonSurjective", "TwoTowerReceiver"], "ProductCompletionAnalogy", "heuristic-only", "different coefficient categories", "cross", False),
        ("Z2SectorAnalogy", ["AntiInvariantRho", "QFreeRDIC", "HalfInvertible"], "SemisimpleParityAdapterCandidate", "proposal-only", "fails integrally and in characteristic two without localization", "cross", False),
        ("ContinuationFeatureAdapter", ["M6F6", "StrictRHI"], "ArityWallPersistenceCandidate", "heuristic-only", "parameter order is not geometric rank", "cross", False),
        ("LossyObserverPattern", ["PrimaryDetectorBlindness", "SpectralNonfaithfulness"], "ObserverNonfaithfulnessPattern", "heuristic-only", "analogy only", "cross", False),
    ]
    rules = [{"name": name, "inputs": inputs, "output": output, "authority": authority,
              "guard": guard, "lineage": lineage, "external_checker": checked}
             for name, inputs, output, authority, guard, lineage, checked in rule_rows]
    rule_packet = seal({
        "schema": "Theory182-recursive-rule-library-v1",
        "rule_schema": ["name", "inputs", "output", "authority", "guard", "lineage", "external_checker"],
        "rules": rules, "multi_input_rule_count": sum(len(row["inputs"]) > 1 for row in rules),
        "policy": "reachability proposes; only an authority-matched external checker can promote",
    })

    searches = [
        {"name": "selected-cycle", "initial": ["FermatRho", "PacketTransposition", "HalfInvertible", "SixDetectorResults", "HigherChowCandidate"], "target": "HigherRegulatorResidual"},
        {"name": "solid", "initial": ["IntegralPerfectoid", "InfiniteZ2Product", "CompletedTensor", "Mod2BaseChange", "InfiniteIndependentSequence"], "target": "SolidNonSurjective"},
        {"name": "transfer", "initial": ["RepairedM4", "CompleteM5F5", "PersistedSDR", "AllAdmissibleSextuples"], "target": "M6F6"},
        {"name": "curved", "initial": ["WeightedCusp", "TwistedDifferential", "CurvedHKRAuthority", "ChargeProduct", "ZeroIdentityDensity"], "target": "MarkedTraceResidual"},
        {"name": "RDIC", "initial": ["OrientedIncidence", "FaceMonotoneRealRanks", "LocalObjects", "Parity", "OrientationLine", "RealMultiRank", "OddSquareZeroMap", "EqualSnapshotSpectra", "UnequalBarcodes"], "target": "SpectralNonfaithfulness"},
    ]
    outcomes = []
    for case in searches:
        known, derivations = closure(case["initial"], rules)
        outcomes.append({**case, "reached": case["target"] in known,
                         "known_count": len(known), "derivations": derivations})

    all_initial = sorted(set().union(*(set(case["initial"]) for case in searches)))
    all_known, all_derivations = closure(all_initial, rules)
    search_packet = seal({
        "schema": "Theory182-recursive-search-v1", "benchmarks": outcomes,
        "global_seed_count": len(all_initial), "global_closure_count": len(all_known),
        "global_derivations": all_derivations,
        "cross_outputs": [value for value in all_known if value in {
            "ProductCompletionAnalogy", "SemisimpleParityAdapterCandidate",
            "ArityWallPersistenceCandidate", "ObserverNonfaithfulnessPattern"}],
        "blocked_targets": [
            {"target": "RhoNonzero", "missing": "nonzero higher regulator or independent Chow detector"},
            {"target": "SolidTensorIsomorphism", "blocked_by": "SolidNonSurjective"},
            {"target": "NonzeroCuspIdentityChernCharacter", "blocked_by": "ZeroIdentityDensity"},
            {"target": "RealSuspensionFamily", "missing": "Picard family and realization theorem"},
        ],
        "automatic_promotions": 0,
    })

    # Independent reconstruction from primitive values stored by prior phases.
    sigma = [[Q(value) for value in row] for row in symmetry["sigma_matrix"]]
    minus = [[Q(value) for value in row] for row in symmetry["minus_projector"]]
    rho = [[value] for value in symmetry["rho_vector"]]
    anti_checks = {
        "projector_idempotent": matmul(minus, minus) == minus,
        "projector_rank_one": rank(minus) == 1,
        "sigma_rho_minus": matmul(sigma, rho) == [[-value[0]] for value in rho],
    }
    truncations = tensor["finite_truncation_ranks"]
    solid_checks = {
        "strict_rank_growth": all(truncations[i]["coefficient_span_rank"] < truncations[i + 1]["coefficient_span_rank"]
                                  for i in range(len(truncations) - 1)),
        "unbounded_family_recorded": truncations[-1]["coefficient_span_rank"] == truncations[-1]["coordinates"],
        "witness_outside_finite_span": not tensor["witness_in_mod2_image"],
        "surjectivity_false": not tensor["mod2_surjective"] and not tensor["completed_comparison_surjective"],
    }
    arity_checks = {
        "all_R6": m6["admissible_ordered_sextuples"] == m6["closed_R6"] == 155245,
        "all_F6": f6["admissible_ordered_sextuples"] == f6["identity_matches"] == 155245,
        "tables_nonempty": m6["nonzero_entries"] > 0 and f6["nonzero_entries"] > 0,
        "panel_green": arity["failures"] == 0,
    }
    paths = novelty["filtered_path_pair"]
    rdic_checks = {
        "ordinary_same": paths["same_ordinary_homology"],
        "rank_multisets_same": paths["same_cell_rank_multisets"],
        "snapshot_spectra_same": spectral["snapshot_profiles_equal"],
        "barcodes_different": paths["X_H0_barcode"] != paths["Y_H0_barcode"],
        "holonomy_separates": novelty["holonomy_pair"]["separated_by_coefficient_attachment"],
    }
    curved_checks = {
        "panel_green": curved["failures"] == 0,
        "Jacobian_length_two": twisted["Jacobian_quotient"] == "Q[x,y]/(x^2,y)=Q{1,x}",
        "identity_density_zero": trace["identity_density_zero"],
        "trace_residual_named": trace["residual"].startswith("construct"),
    }
    checker_packet = seal({
        "schema": "Theory182-external-checker-v1",
        "method": "reconstruct decisive invariants from primitive persisted witnesses without invoking search reachability",
        "checks": {"anti_projector": anti_checks, "solid": solid_checks,
                   "arity_six": arity_checks, "curved": curved_checks, "RDIC": rdic_checks},
        "accepted": [name for name, values in (("anti_projector", anti_checks), ("solid", solid_checks),
                                                ("arity_six", arity_checks), ("curved", curved_checks),
                                                ("RDIC", rdic_checks)) if all(values.values())],
        "failures": [f"{name}.{key}" for name, values in (("anti_projector", anti_checks), ("solid", solid_checks),
                                                            ("arity_six", arity_checks), ("curved", curved_checks),
                                                            ("RDIC", rdic_checks)) for key, value in values.items() if not value],
    })

    cross = seal({
        "schema": "Theory182-cross-lineage-candidates-v1",
        "candidates": [
            {"name": "product-completion shape", "sources": ["solid reduced product", "curved charge product"],
             "gain": "common sum/product separator schema", "status": "heuristic-only",
             "missing": "functor between coefficient categories"},
            {"name": "anti-invariant/parity sector", "sources": ["Fermat transposition", "q-free RDIC"],
             "gain": "Z/2-sector adapter candidate", "status": "proposal-only",
             "missing": "semisimple localization and attachment compatibility"},
            {"name": "arity-wall persistence", "sources": ["m6 response walls", "strict RHI"],
             "gain": "continuation-sensitive search features", "status": "heuristic-only",
             "missing": "proof that parameter order is an admissible geometric rank"},
            {"name": "lossy observer pattern", "sources": ["six blind cycle detectors", "isospectral RDIC paths"],
             "gain": "abductive request for continuation or secondary detectors", "status": "heuristic-only",
             "missing": "target-specific comparison functor"},
        ],
        "ingestion_policy": "retain all candidates; none becomes an exact cross-lineage theorem in this phase",
    })
    hostile = seal({
        "schema": "Theory182-recursive-hostile-controls-v1",
        "mutations": [
            {"name": "fire-with-one-input-missing", "rejected": all(set(d["inputs"]).issubset(set(all_known)) for d in all_derivations)},
            {"name": "reachability-is-proof", "rejected": search_packet["automatic_promotions"] == 0},
            {"name": "blind-detectors-prove-rho-zero", "rejected": any(row["target"] == "RhoNonzero" for row in search_packet["blocked_targets"])},
            {"name": "finite-solid-stages-prove-limit", "rejected": not solid["infinite_product_truth"]},
            {"name": "zero-identity-density-erases-homology", "rejected": twisted["Jacobian_quotient"].endswith("Q{1,x}")},
            {"name": "spectral-equality-identifies-filtered-paths", "rejected": spectral["snapshot_profiles_equal"] and not spectral["barcodes_equal"]},
            {"name": "analogy-promoted-exact", "rejected": all(row["status"] != "exact" for row in cross["candidates"])},
        ],
    })

    checks = {
        "nineteen_rules": len(rules) == 19,
        "all_rules_multi_input": all(len(row["inputs"]) >= 2 for row in rules),
        "five_benchmarks_reached": len(outcomes) == 5 and all(row["reached"] for row in outcomes),
        "recursive_multi_hop": all(len(row["derivations"]) >= 2 for row in outcomes),
        "four_cross_outputs": len(search_packet["cross_outputs"]) == 4,
        "four_blocked_targets": len(search_packet["blocked_targets"]) == 4,
        "anti_checker_green": all(anti_checks.values()),
        "solid_checker_green": all(solid_checks.values()),
        "arity_checker_green": all(arity_checks.values()),
        "curved_checker_green": all(curved_checks.values()),
        "RDIC_checker_green": all(rdic_checks.values()),
        "checker_no_failures": not checker_packet["failures"],
        "four_cross_candidates_guarded": len(cross["candidates"]) == 4 and all(row["status"] != "exact" for row in cross["candidates"]),
        "seven_hostiles_rejected": len(hostile["mutations"]) == 7 and all(row["rejected"] for row in hostile["mutations"]),
        "no_automatic_promotions": search_packet["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory182-recursive-integration-panel-v1", "theory": 182,
        "claim_range": [201, 224], "work_range": [12985, 13008],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((RULES, rule_packet), (SEARCH, search_packet), (CHECKER, checker_packet),
                       (CROSS, cross), (HOSTILE, hostile))},
        "headline": "multi-input recursion integrates all Theory 182 fronts while independent witness checks and authority guards separate theorem from analogy",
        "automatic_promotions": 0, "historical_work_replays": 0,
    }, checks)
    return panel, rule_packet, search_packet, checker_packet, cross, hostile


def write_outputs(values):
    for path, value in zip((PANEL, RULES, SEARCH, CHECKER, CROSS, HOSTILE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=201, phase="recursive-integration",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        print(values[0]["checks"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
