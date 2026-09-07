"""Work 1774: publish Theory 90 and seal the 46-Work campaign."""
from __future__ import annotations

import argparse
import json
import re

from cotangent_ramification_common import root, sha256_path
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1774-controlled-decomposition-campaign-capstone/v1"
ARCHIVE = "evidence/controlled-decomposition-campaign-capstone-v1.json"

PINS = (
    ("evidence/controlled-decomposition-campaign-charter-v1.json", "68e0237be2b28e9a9bad638804ed57cd4908900f2d7bbc23e585b2c88a7c1e70"),
    ("evidence/bing-shrinkability-source-contract-v1.json", "ffb4ffea9b07beb9af2d5f183d25eb66829add40c6cd133b37c59829897538ab"),
    ("evidence/finite-pl-shrink-certificate-v1.json", "0db41d37e17fd2eda8f61b1ad0c107ce0bbb4de0bfacdb5834b8056d37a0c85f"),
    ("evidence/hostile-decomposition-controls-v1.json", "3b04e6233a36b408430b5c73af859aa6bb2ee2a9148f2e9be10174ea9121a023"),
    ("evidence/shrink-packet-composition-v1.json", "2c2b12e9eaab4475f82556939ee3adf477c181a77f639b9ee2e82fed9f04907c"),
    ("evidence/decomposition-shrinkability-atlas-v1.json", "e5151fb58086d8fb8556ae231de76edd82335723cfd32fcd2dd60b9dd6e53d28"),
    ("evidence/noncommuting-source-star-lyapunov-v1.json", "fca52dcd51556ccdfb5929ff9c43cc970f1e312c88fc582cc0a43c1ab6834c57"),
    ("evidence/endpoint-bgp-dynamic-boundary-v1.json", "9044790f3da0a10b99b7a20aa4e5c7771bfce12a2e604cce0f05db961b095e19"),
    ("evidence/residue-aware-tropical-spectrum-v1.json", "69c43aa494f0c61bb4906cb7f16d5421439bed90e54e4474de9322d95f0f3638"),
    ("evidence/response-fibre-shrinkability-verdict-v1.json", "1f3b910e129239c9c011fae46baaa23225d135721dee7c5e5c52cb324fbd0b84"),
    ("evidence/higher-rank-response-receiver-atlas-v1.json", "7689010432fb91d5eda797cfd2b0c01285f19092d84f566b8cbb7b46168d7a9e"),
    ("evidence/normalized-reflective-grammar-v1.json", "00f97de52f1a77437c011e7c83fe7d07bb1bab3ae62c5a1deaf22f92105853ee"),
    ("evidence/derivation-fibre-complex-v1.json", "8f9aea54ec2f4a334c166c1fb4e689470df7e1e8b8953cbd1db43dfc3ad9ff24"),
    ("evidence/generated-meta-productions-v1.json", "c5c8ffd304b89a55e7f9f71dc7a64f68a9208006d7b37cd6eddffac5b2a68dc3"),
    ("evidence/pareto-meta-search-v1.json", "59d03b9da17cf48e43074ca0def740a7dca9642375a5fa4df7fd9d49a0466ab9"),
    ("evidence/controlled-response-blind-heldout-v1.json", "396b0c043126c6dde78f98c01ebd5fdc02a173266b69da488f5682ad681607dd"),
    ("evidence/controlled-response-cleanroom-v1.json", "4deec40292eb4494136ae398f59497423527f62e8187f932c51abf48d988d5ef"),
    ("evidence/controlled-decomposition-promoted-grammar-v1.json", "5707867973a20e37c1e5ae0929a9dd3113362e1c0687688dc86e1b45bd68c24f"),
    ("evidence/controlled-decomposition-second-reflection-v1.json", "1d567b3c4ea123377392dfc4b5f0764bbef1f2162704c715ea17924c92f22588"),
    ("evidence/controlled-decomposition-formal-spine-v1.json", "58499915a397945326a94c38aa8ebe140b414f402b8462f96744f39d0d24baf3"),
    ("evidence/controlled-decomposition-promoted-atlas-v1.json", "9b63cabcb5be4a4455bd731c28a2373f7ce974cf6eec455174ebe3ac43b20e71"),
    ("evidence/controlled-decomposition-global-integration-v1.json", "7f8c04ecc6ef4992ac4b698e9bcad2256fb8f6d1ca6a392c1765ea419f5ab268"),
    ("work-1773.md", "760fb4c32f66c4789f68110f14bea2d01b12506240a26df2d40868fdc21bb89c"),
)

DOCUMENTS = (
    ("theory-90.md", "# Theory 90 — controlled decomposition and reflective response geometry"),
    ("controlled-decomposition-reflective-rule-capstone.md", "Status: complete."),
    ("controlled-decomposition-reflective-rule-campaign-ledger.md", "Status: all 46 Works complete."),
    ("controlled-decomposition-reflective-rule-campaign.md", "Status: complete at Work 1774"),
    ("controlled-decomposition-global-integration.md", "## 1. The common object is a controlled quotient with a typed fibre"),
    ("typed-complex.md", "## Theory 90 — controlled decomposition and reflective response geometry"),
    ("global-relation-complex-roadmap.md", "## 43. Feedback from controlled decomposition and reflective rule geometry"),
    ("work-1774.md", "# Work 1774 — Theory 90 publishes controlled reflective geometry"),
)


def load(path):
    return json.loads((root() / path).read_text())


def build(write=False):
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    evidence_sources = tuple(load(path) for path, _ in PINS if path.startswith("evidence/"))
    documents = tuple({
        "path": path, "required_text": required,
        "present": (root() / path).exists() and required in (root() / path).read_text(),
        "sha256": sha256_path(path),
    } for path, required in DOCUMENTS)
    works = tuple(f"work-{number}.md" for number in range(1729, 1775))
    gates = (
        ("source-accurate-decomposition-interface", 1729, 1736),
        ("constructive-and-hostile-shrinking", 1737, 1744),
        ("higher-rank-response-frontier", 1745, 1758),
        ("reflective-rule-complex", 1759, 1769),
        ("blinded-feedback-and-publication", 1770, 1774),
    )
    ledger_lines = (root() / "controlled-decomposition-reflective-rule-campaign-ledger.md").read_text().splitlines()
    ledger_numbers = tuple(int(match.group(1)) for line in ledger_lines if (match := re.match(r"\| (\d{4}) \|", line)))

    source = load(PINS[1][0])
    finite_pl = load(PINS[2][0])
    hostile = load(PINS[3][0])
    composition = load(PINS[4][0])
    decomposition = load(PINS[5][0])
    flow = load(PINS[6][0])
    bgp = load(PINS[7][0])
    spectrum = load(PINS[8][0])
    fibre = load(PINS[9][0])
    receiver = load(PINS[10][0])
    normalized = load(PINS[11][0])
    derivation = load(PINS[12][0])
    generated = load(PINS[13][0])
    pareto = load(PINS[14][0])
    blind = load(PINS[15][0])
    independent = load(PINS[16][0])
    grammar = load(PINS[17][0])
    reflection = load(PINS[18][0])
    formal = load(PINS[19][0])
    atlas = load(PINS[20][0])
    integration = load(PINS[21][0])

    new_rules = tuple(row for row in grammar["productions"] if 608 <= int(row["id"][1:]) <= 649)
    counts = {
        "nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
        "higher_cells": len(atlas["higher_cells"]),
        "residuals": len(atlas["residual_signatures"]),
        "productions": len(grammar["productions"]),
        "second_round_candidates": reflection["generated_macro_count"],
    }
    completion = {
        "sourced_decomposition_contract": source["authority"] == "sourced theorem transport with every hypothesis retained",
        "positive_shrink_certificate": finite_pl["failures"] == 0 and all(slope > 0 for slope in [item["numerator"] / item["denominator"] for item in finite_pl["slopes"]]),
        "genuine_hostile_obstruction": len(hostile["controls"]) >= 2 and hostile["failures"] == 0,
        "compositional_metric_law": composition["failures"] == 0 and decomposition["gate"] == "constructive-and-hostile-shrinking-complete",
        "higher_rank_Lyapunov_theorem": "d-dimensional source" in flow["theorem"] and flow["failures"] == 0,
        "BGP_dynamic_boundary": "fails once the second arm is live" in bgp["dynamic_verdict"],
        "residue_HN_response_packet": len(spectrum["spectral_packet"]) == 5 and receiver["gate"] == "higher-rank-response-frontier-complete",
        "factor_fibre_topology_and_obstruction": {row["fibre"] for row in fibre["verdicts"]} >= {"S2", "S1", "point"},
        "executable_rule_overlap_complex": len(derivation["length_two_paths"]) == 810 and len(derivation["parallel_fibres"]) == 72,
        "generated_meta_rule_search": generated["candidate_count"] == 609 and len(pareto["pareto_frontier"]) == 14,
        "independent_adjudication": len(independent["adjudication"]) == 16 and all(row["match"] for row in independent["adjudication"]),
        "attributed_second_reflection": len(reflection["extra_reachable_outputs"]) == 42 and all(row["independent_step"] for row in reflection["second_reflection_routes"]),
        "formal_spine": len(formal["theorem_names"]) == 19 and formal["Lean_compilation"]["exit_code"] == 0,
        "global_integration": integration["global_counts"] == {"nodes": 631, "edges": 1300, "higher_cells": 412, "residuals": 327, "productions": 649},
    }
    allowed_statuses = {
        "source-transport-certified", "proof-backed-certified", "residual-refinement-certified",
        "obstruction-certified", "search-infrastructure-certified", "independently-adjudicated",
    }
    theory_text = (root() / "theory-90.md").read_text()
    checks = {
        "twenty_three_source_pins_exact": len(pins) == 23 and all(row["exact"] for row in pins),
        "forty_six_work_files_present_and_complete": len(works) == 46 and all((root() / path).exists() and "Status: complete." in (root() / path).read_text() for path in works),
        "five_gates_cover_full_range": gates[0][1] == 1729 and gates[-1][2] == 1774 and all(left[2] + 1 == right[1] for left, right in zip(gates, gates[1:])),
        "ledger_exact_work_range": ledger_numbers == tuple(range(1729, 1775)),
        "eight_publication_documents_present": len(documents) == 8 and all(row["present"] for row in documents),
        "campaign_marked_complete": "Status: complete at Work 1774" in (root() / "controlled-decomposition-reflective-rule-campaign.md").read_text(),
        "all_fourteen_completion_checks_pass": len(completion) == 14 and all(completion.values()),
        "source_contract_retains_nonimplications": len(source["non_implications"]) >= 5,
        "PL_certificate_and_hostiles_coexist": finite_pl["failures"] == hostile["failures"] == 0,
        "noncommuting_theorem_strict_on_nine_panels": len(flow["panels"]) == 9 and all(row["mass_derivative"] < 0 for row in flow["panels"]),
        "response_fibre_has_S2_S1_interval_point": {row["fibre"] for row in fibre["verdicts"]} >= {"S2", "S1", "closed-interval", "point"},
        "normalized_grammar_counts_607_559_48": (normalized["counts"]["all"], normalized["counts"]["ground"], normalized["counts"]["schemas"]) == (607, 559, 48),
        "first_reflection_609_542_14": generated["candidate_count"] == 609 and len(load("evidence/proof-shrinkability-packet-v1.json")["packets"]) == 609 and len(pareto["pareto_frontier"]) == 14,
        "blind_predictions_all_awaited_adjudication": len(blind["heldout_predictions"]) == 16 and all(row["status"] == "awaiting-independent-adjudication" for row in blind["heldout_predictions"]),
        "independent_attacks_all_reject": len(independent["attack_suite"]) == 15 and all(row["outcome"] == "rejected" for row in independent["attack_suite"]),
        "grammar_has_exactly_forty_two_new_rules": len(new_rules) == 42 and tuple(row["id"] for row in new_rules) == tuple(f"P{i}" for i in range(608, 650)),
        "new_rule_authorities_typed": all(row["status"] in allowed_statuses for row in new_rules),
        "all_new_rule_receipts_pass": len(grammar["ingestion_receipts"]) == 42 and all(row["passes"] for row in grammar["ingestion_receipts"]),
        "second_reflection_42_60_8": (len(reflection["extra_reachable_outputs"]), reflection["generated_macro_count"], len(reflection["second_reflection_routes"])) == (42, 60, 8),
        "second_round_candidates_visibility_only": all(row["status"] == "visibility-only" for row in reflection["top_generated_macros"]),
        "formal_Lean_19_six_groups": len(formal["theorem_names"]) == 19 and len(formal["theorem_groups"]) == 6 and formal["Lean_compilation"]["exit_code"] == 0,
        "atlas_counts_631_1300_412_327": tuple(counts[key] for key in ("nodes", "edges", "higher_cells", "residuals")) == (631, 1300, 412, 327),
        "grammar_has_649": counts["productions"] == 649,
        "theory_states_scoped_nonuniversal_boundary": "not a universal mutually exclusive" in theory_text and "Its universal form remains open" in theory_text,
        "Kahler_perfectoid_condensed_frontiers_retained": "no new global theorem" in (root() / "controlled-decomposition-reflective-rule-capstone.md").read_text(),
        "heuristic_theorem_promotions_zero": all("candidate" not in row["status"] for row in new_rules),
        "all_native_sources_pass": all(source_row.get("failures", 1) == 0 for source_row in evidence_sources),
        "historical_work_replays_zero": all(source_row.get("historical_work_replays", 0) == 0 for source_row in evidence_sources),
    }
    body = {
        "pins": pins, "works": works, "gates": gates, "documents": documents,
        "theory": "Theory 90 -- controlled decomposition and reflective response geometry",
        "completion_gate_results": completion, "global_counts": counts,
        "fibre_roles": ("ambiently shrinkable", "residual-reconstructible", "intrinsic semantic moduli"),
        "bounded_discoveries": (
            "tame finite and null interval decompositions admit explicit strong shrinking",
            "arbitrary-rank source stars with scalar sinks strictly dissipate mass without Gram commutativity",
            "endpoint BGP complement is static-exact but live-arm same-z dynamics has a state shift",
            "rank-two response fibres stratify as S2, S1, interval, and point",
            "residue, gap, projector, response, HN, and building layers form a strict information tower",
            "proof derivations form controlled fibres whose reversible abbreviations retain boundary history",
            "proof-only promotion is self-catalytic: 42 admitted rules create 60 new candidate macros",
        ),
        "strict_frontiers": tuple(grammar["retained_global_frontiers"][-4:]),
        "next_intersection": "controlled residual fibration with wild complement, spectral blocks, guarded BGP flow, and homological proof-sieve faces",
        "search_contract": "heuristics expose candidates; native mathematics and independent reconstruction alone authorize promotion",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
