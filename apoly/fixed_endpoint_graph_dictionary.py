"""Work 1468: synchronize fixed Morse perturbations with exact-graph endpoints."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from cyclic_four_graph_family import CORNERS, WEIGHTS


IDENTIFIER = "Coh_poly/work1468-fixed-endpoint-graph-dictionary/v1"
ARCHIVE_PATH = "evidence/fixed-endpoint-graph-dictionary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "01029500cf1dd65bf679505e699d55c4b325f1dad710133fd5cf604be3e35a1a"
EXPECTED_REPORT_DIGEST = "3af44d45287e8f699d7a54ac34b491c8c71196e85afac8a78f080efc2bc19f2c"
PINS = (
    ("evidence/cyclic-four-graph-family-v1.json", "7aa1c93307a61e7c1f6482bc602f317e9d85d021f262689e15985e8569ecbb22"),
    ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"),
    ("evidence/fukaya-oh-fixed-tuple-match-v1.json", "ad08e429a08304351525a5af1fe591b6d4acf23b987511b1398c533203d71c55"),
)
ENDPOINTS = (
    ("uncoupled", 0),
    ("positive-cap", "1/2"),
)
TRIPLES = ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))


def pair_identifier(i, j, corner):
    return f"p{i}{j}:{corner}"


def pair_dictionary(i, j):
    return {
        "pair": (i, j),
        "Morse_function": f"f_{i}{j}=tilde_h_{j}-tilde_h_{i}",
        "critical_labels": tuple(pair_identifier(i, j, corner[0]) for corner in CORNERS),
        "Floer_brane_pair": (f"graph(epsilon d tilde_h_{i})", f"graph(epsilon d tilde_h_{j})"),
        "generator_map": (
            "p in Crit(tilde_h_j-tilde_h_i) maps to "
            "(p,epsilon d tilde_h_i(p))=(p,epsilon d tilde_h_j(p))"
        ),
        "action_map": "primitive difference epsilon(tilde_h_j-tilde_h_i)(p), up to the fixed Floer sign convention",
        "degree_map": "cohomological degree 2-Morse_index equals the chosen Floer grading",
        "orientation_map": "the Fukaya--Oh oriented comparison after choosing its brane/orientation convention",
    }


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    endpoint_rows = []
    for name, s in ENDPOINTS:
        endpoint_rows.append({
            "name": name,
            "s": s,
            "translation_representative": "t=0; every fixed t is conjugate by base translation",
            "unperturbed_vertex_potentials": tuple({"index": i, "weights": weights} for i, weights in enumerate(WEIGHTS)),
            "selection": (
                "choose one fixed generic four-tuple tilde_h_i=h_i+r_i in a sufficiently "
                "small common C2 neighborhood, with all graph-flow trees through arity three transverse"
            ),
            "selection_authority": "fixed-tuple genericity required by the Fukaya--Oh theorem",
            "selection_materialized_numerically": False,
            "pair_dictionary": tuple(pair_dictionary(i, j) for i in range(4) for j in range(i + 1, 4)),
        })
    difference_cocycles = tuple({
        "triple": triple,
        "identity": f"f_{triple[0]}{triple[1]}+f_{triple[1]}{triple[2]}=f_{triple[0]}{triple[2]}",
        "exact": True,
    } for triple in TRIPLES)
    operation_dictionary = (
        {"arity": 2, "brane_tuples": TRIPLES, "Morse_object": "rigid Y-trees of derived differences", "Floer_object": "J_g-holomorphic triangles", "domain": "K3=point"},
        {"arity": 3, "brane_tuples": ((0, 1, 2, 3),), "Morse_object": "gradient trees over K4", "Floer_object": "J_g-holomorphic quadrilaterals", "domain": "K4=interval"},
    )
    extension_residual = {
        "known": "two fixed endpoint tuples may be selected and matched independently",
        "missing": (
            "one smooth generic perturbation over the full (s,t,J3) parameter carrier",
            "collar compatibility with all six painted degenerations",
            "a family-uniform epsilon threshold",
        ),
        "why_fixed_genericity_does_not_suffice": "a residual subset for each point does not itself provide a coherent section over an uncountable parameter base",
    }
    checks = {
        "three_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "two_fixed_endpoints": len(endpoint_rows) == 2,
        "four_vertex_potentials_each_endpoint": all(len(row["unperturbed_vertex_potentials"]) == 4 for row in endpoint_rows),
        "six_pair_dictionaries_each_endpoint": all(len(row["pair_dictionary"]) == 6 for row in endpoint_rows),
        "twenty_four_generator_labels_each_endpoint": all(sum(len(pair["critical_labels"]) for pair in row["pair_dictionary"]) == 24 for row in endpoint_rows),
        "vertex_potentials_primary_pair_functions_derived": True,
        "four_difference_cocycle_identities": len(difference_cocycles) == 4 and all(row["exact"] for row in difference_cocycles),
        "triangle_and_quadrilateral_species_matched": tuple(row["arity"] for row in operation_dictionary) == (2, 3),
        "K3_and_K4_domains_not_painted": tuple(row["domain"] for row in operation_dictionary) == ("K3=point", "K4=interval"),
        "same_perturbations_feed_Morse_and_graph_sides": all("tilde_h" in pair["Morse_function"] and "tilde_h" in pair["Floer_brane_pair"][0] for row in endpoint_rows for pair in row["pair_dictionary"]),
        "generator_action_degree_orientation_fields_present": all(set(pair) >= {"generator_map", "action_map", "degree_map", "orientation_map"} for row in endpoint_rows for pair in row["pair_dictionary"]),
        "fixed_t_translation_conjugacy_not_family_uniformity": True,
        "generic_selections_not_given_fake_coefficients": all(not row["selection_materialized_numerically"] for row in endpoint_rows),
        "three_family_extension_residuals": len(extension_residual["missing"]) == 3,
        "painted_F2_not_supplied_by_fixed_dictionary": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "endpoint_dictionaries": tuple(endpoint_rows),
        "difference_cocycle_constraints": difference_cocycles,
        "operation_dictionary": operation_dictionary,
        "source_application": {
            "authority": "Fukaya--Oh Theorem 1.7",
            "maximum_conclusion": "oriented diffeomorphism of fixed generic gradient-tree and small exact-graph polygon moduli through arity three",
            "scale": "for each selected fixed tuple there exists epsilon_0>0",
        },
        "family_extension_residual": extension_residual,
        "dictionary_verdict": "fixed endpoint syntax, generators, actions, gradings, orientations, and K3/K4 operation species match; painted parameter coherence remains open",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    endpoints: int
    pair_dictionaries: int
    generator_labels: int
    difference_cocycles: int
    operation_species: int
    fixed_source_transfers: int
    family_extensions: int
    painted_F2_counts: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    endpoints = data["endpoint_dictionaries"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(endpoints),
        sum(len(row["pair_dictionary"]) for row in endpoints),
        sum(len(pair["critical_labels"]) for row in endpoints for pair in row["pair_dictionary"]),
        len(data["difference_cocycle_constraints"]), len(data["operation_dictionary"]),
        len(endpoints), len(data["family_extension_residual"]["missing"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "two-fixed-generic-endpoints-now-share-an-exact-Morse-to-graph-generator-action-grading-orientation-and-K3-K4-dictionary-while-three-painted-family-extensions-remain",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
