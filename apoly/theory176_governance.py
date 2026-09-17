#!/usr/bin/env python3
"""Theory 176, Claims 1--16: prospective successor commitments."""
from __future__ import annotations

import argparse
import json

from theory176_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory176-governance-panel.json"
BASELINE = ROOT / "theory176-baseline-commitment.json"
K8 = ROOT / "theory176-K8-contract.json"
PREDICTOR = ROOT / "theory176-path-predictor-contract.json"
CLIENT = ROOT / "theory176-projective-client-contract.json"
ISOTROPY = ROOT / "theory176-isotropy-history-contract.json"

ROWS = (
    (11249, "campaign-charter", "Theory 176 campaign charter", "Theory 176 tests whether Theory 175 adapters generalize beyond the original K7 and affine source-client substrate."),
    (11250, "phase-map", "Ten-phase successor map", "Ten disjoint phases cover 224 consecutive claims from Work 11249 through Work 11472."),
    (11251, "temporal-baseline", "Theory 175 temporal baseline", "The Theory 175 closure, atlas, grammar, recursive fixed point, and successor handoff are digest-frozen prospectively."),
    (11252, "cross-pole-contract", "Cross-pole comparison contract", "The t=0 problem must distinguish extension of cohomology classes from extension of the chosen contraction gauge."),
    (11253, "cohomology-lattice-contract", "Global cohomology-lattice contract", "Polynomial cocycles, transition determinants, saturated lattices, and special-fibre bases must be computed exactly rather than inferred from rank constancy."),
    (11254, "K8-generalization-contract", "K8 generalization contract", "Arity-eight coherence must use all twenty-seven addressed K8 facets and operations m2 through m7 without reusing a K7 verdict."),
    (11255, "K8-incidence-contract", "Complete K8 incidence contract", "The full noncrossing face lattice, orientations, support nerves, and top filler are reconstructed independently for K8."),
    (11256, "path-predictor-contract", "Path-sensitive predictor contract", "Pre-summation valued composition paths replace coarse Catalan and depth counts as the new mechanistic feature family."),
    (11257, "cross-arity-holdout", "Cross-arity holdout firewall", "K7 may fit and calibrate the predictor, but every K8 label remains unopened until the model digest freezes."),
    (11258, "projective-client-contract", "Projective source-client contract", "The second relative Du Bois client is P1 over A1 and must retain its two affine charts, overlap, Cech class, filtration, duality, and fibres."),
    (11259, "gluing-not-global-sections", "Gluing firewall", "The projective client cannot be reduced to the affine global-section calculation because its relative canonical form has nontrivial Cech cohomology."),
    (11260, "isotropy-history-contract", "Isotropy/history adapter contract", "A certified adapter must construct parented chains, winding substitution, coefficient convolution, and cyclic-sector action, not merely match indices."),
    (11261, "recursive-client-contract", "Recursive client-synthesis contract", "Later search must nominate a genuinely new client or adapter and wait for exact adjudication before grammar release."),
    (11262, "authority-firewall", "Theory 176 authority firewall", "Prediction, search rank, schema frequency, and source analogy never substitute for an exact checker or scoped source theorem."),
    (11263, "negative-evidence-contract", "Negative-evidence contract", "Cross-pole torsion, K8 computation limits, predictor errors, failed gluing, and incoherent histories remain publishable results."),
    (11264, "governance-synthesis", "Theory 176 governance synthesis", "The successor freezes all experimental boundaries before inspecting outcomes while leaving its ontology revisable."),
)

PHASES = (
    ("governance", 11249, 11264),
    ("cross-pole-relift", 11265, 11300),
    ("K8-certificate", 11301, 11336),
    ("path-sensitive-predictor", 11337, 11368),
    ("projective-source-client", 11369, 11400),
    ("isotropy-history-adapter", 11401, 11424),
    ("recursive-client-foundry", 11425, 11448),
    ("integration", 11449, 11456),
    ("publication", 11457, 11464),
    ("closure", 11465, 11472),
)

BASELINE_PATHS = (
    "theory175-actual-closure-panel.json", "theory175-integrated-theorem.json",
    "theory175-successor-handoff.json", "theory175-recursive-atlas-rounds.json",
    "theory175-recursive-theorem-yield.json", "theory175-differential-chart-atlas.json",
    "theory175-rational-transfer-summary.json", "theory175-certified-adapter-schemas.json",
    "atlas-deltas/theory175/atlas/manifest.json", "atlas-deltas/theory175/grammar-manifest.json",
)


def build():
    baseline = {
        "schema": "Theory176-baseline-commitment-v1", "parent_theory": 175,
        "commit": "7690dbb01", "files": [{"path": path, "sha256": file_digest(ROOT / path)} for path in BASELINE_PATHS],
        "frozen_metrics": {"round_two_new_visibility": 105, "round_three_new_visibility": 150, "search_discovered_scoped_theorems": 3, "recursive_fixed_point": True},
        "purpose": "prospective Theory176 comparison root; no historical work replay",
    }
    baseline["digest"] = digest(baseline)
    k8 = {
        "schema": "Theory176-K8-prospective-contract-v1", "arity": 8,
        "required_facets": 27, "required_operation_arities": list(range(2, 8)),
        "required_geometry": ["rooted nonagon diagonals", "all noncrossing faces", "integral orientation", "boundary sphere", "native top cell"],
        "required_certificate": ["signed all-word identity", "unsigned control", "deleted-facet control", "algebraic kernels", "support nerves", "wall exit maps"],
        "success": "full exact K8 certificate object over every exact rational coefficient wall",
        "honest_fallback": "freeze the first exact resource or mathematical obstruction with all completed lower layers",
        "forbidden_shortcut": "rename the K7 carrier or infer arity eight from arity seven",
    }
    k8["digest"] = digest(k8)
    predictor = {
        "schema": "Theory176-path-sensitive-predictor-contract-v1",
        "training_domain": "exact K7 facet/equation rows of the rational differential family",
        "calibration_domain": "deterministic equation-group split within K7",
        "holdout_domain": "every exact K8 facet/equation row",
        "pre_sum_features": ["addressed intermediate-channel count", "path valuation minimum", "minimum-valuation tie count", "signed leading-balance", "outer/inner path asymmetry", "slot and root geometry"],
        "forbidden_features": ["post-sum gcd", "K8 loss count", "K8 positivity label", "support-complex outcome"],
        "baseline": "Theory175 coarse local predictor and geometry-only predictor",
        "model_selection": "K7 only; deterministic shallow trees",
        "holdout_opening": "after complete model and feature digest freeze",
        "prediction_never_proves": True,
    }
    predictor["digest"] = digest(predictor)
    client = {
        "schema": "Theory176-projective-relative-DuBois-client-contract-v1",
        "morphism": "P1_x times A1_t -> A1_t",
        "source_receiver": "RelativeDuBoisReceiver",
        "required_ports": ["smooth connected base", "smooth projective total family", "constant mixed Hodge module", "smooth factorization", "two-chart Cech gluing", "relative Kahler recovery", "absolute-relative filtration", "Grothendieck/Serre duality", "derived fibre base change", "nontrivial projective cohomology"],
        "success": "all ports and comparison faces constructed with a non-affine Cech witness",
        "forbidden_shortcut": "reuse affine A1_x global sections as P1_x",
    }
    client["digest"] = digest(client)
    isotropy = {
        "schema": "Theory176-isotropy-history-adapter-contract-v1",
        "source": "Ind_Cm(T_z^w tensor R)=-w[R]",
        "target": "occurrence-parented oriented winding histories by character sector",
        "required_laws": ["chain boundary", "index observer", "winding concatenation and cancellation", "associative substitution", "representation convolution", "cyclic character shift action", "forgetful augmentation"],
        "quantifiers": "all integers w and finite nonnegative character multiplicity vectors for every m>=1",
        "success": "symbolic laws plus hostile finite tests",
        "scope_stop": "not a general Kasparov product or discrete-lattice theorem",
    }
    isotropy["digest"] = digest(isotropy)
    panel = {
        "schema": "Theory176-governance-panel-v1", "theory": 176,
        "work_range": [11249, 11472], "claim_count": 224,
        "governing_rule": "freeze evidence, not ontology",
        "phases": [{"name": name, "works": [first, last]} for name, first, last in PHASES],
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "K8_contract": {"path": K8.name, "digest": k8["digest"]},
        "predictor_contract": {"path": PREDICTOR.name, "digest": predictor["digest"]},
        "client_contract": {"path": CLIENT.name, "digest": client["digest"]},
        "isotropy_contract": {"path": ISOTROPY.name, "digest": isotropy["digest"]},
        "scope_stops": ["cohomology extension is not contraction extension", "K8 is not inferred from K7", "prediction is not proof", "smooth projective is not singular", "one history adapter is not all equivariant KK theory", "recursive visibility is not authority", "classic Hodge remains open", "condensed-perfectoid descent remains guarded"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "two_hundred_twenty_four_claims": panel["claim_count"] == 224,
        "ten_disjoint_phases": len(PHASES) == 10 and all(PHASES[i][2] < PHASES[i + 1][1] for i in range(9)),
        "exact_range": PHASES[0][1] == 11249 and PHASES[-1][2] == 11472,
        "phase_counts_sum": sum(last - first + 1 for _name, first, last in PHASES) == 224,
        "ten_baseline_files": len(baseline["files"]) == 10 and all(len(row["sha256"]) == 64 for row in baseline["files"]),
        "K8_twenty_seven_facets": k8["required_facets"] == 27,
        "K8_requires_m2_m7": k8["required_operation_arities"] == list(range(2, 8)),
        "cross_arity_holdout": predictor["holdout_domain"].startswith("every exact K8"),
        "six_path_feature_groups": len(predictor["pre_sum_features"]) == 6,
        "four_forbidden_label_features": len(predictor["forbidden_features"]) == 4,
        "ten_projective_ports": len(client["required_ports"]) == 10,
        "seven_isotropy_laws": len(isotropy["required_laws"]) == 7,
        "eight_scope_stops": len(panel["scope_stops"]) == 8,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), baseline, k8, predictor, client, isotropy


def write_outputs(panel, baseline, k8, predictor, client, isotropy):
    for path, value in ((PANEL, panel), (BASELINE, baseline), (K8, k8), (PREDICTOR, predictor), (CLIENT, client), (ISOTROPY, isotropy)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build()
    if args.write: write_outputs(*values)
    else:
        for path, value in zip((PANEL, BASELINE, K8, PREDICTOR, CLIENT, ISOTROPY), values):
            assert json.loads(path.read_text()) == value
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
