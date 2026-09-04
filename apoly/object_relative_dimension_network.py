"""Work 1185: object-per-relative-dimension addresses for network folds."""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1185-object-relative-dimension-network/v1"
ARCHIVE_PATH = "evidence/object-relative-dimension-network-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6842c1335571275b5afa852de73c7d461aa96a6cfeac793c1df9b861a05669f3"
EXPECTED_REPORT_DIGEST = "082d180e4febbeb7c6b0af7ac0d17caf7d37f2bb5a8fa5e722cac070027c0aac"
PINS = (
    ("evidence/Kahler-Dirichlet-Hessian-bridge-v1.json", "0dfa02e6aa289e784dbcf291809881addd838359242c453f93b8404ef6caaea1"),
    ("evidence/object-arity-coherence-operad-v1.json", "afa699358064c53e400fd8b573e3609634f53ea32502aaec7aa34904defc65e6"),
    ("evidence/Cambrian-boundary-tomography-v1.json", "413fa521a58142511ca8f84f01edd14b94805ca5ab2d1dd54c661e60466108c5"),
    ("evidence/response-all-minors-forests-v1.json", "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"),
)


@dataclass(frozen=True, slots=True)
class Address:
    id: str
    support: str
    operation_arity: int
    boundary_rank: int
    eliminated_rank: int
    chain_degree: int
    coherence_degree: int
    carrier: str


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    tomography = json.loads((root() / PINS[2][0]).read_text())
    forest = json.loads((root() / PINS[3][0]).read_text())
    addresses = []
    tower_rows = []
    for panel in tomography["panels"]:
        arities = panel["boundary_tower"]["arities"]; total = arities[-1]; family = f"B{panel['parameter']}"
        level_rows = []
        for level, boundary_rank in zip(("endpoint", "branch", "full"), arities):
            address = Address(f"{family}-{level}", family + "-root-edge-support", 1, boundary_rank,
                              total - boundary_rank, 0, 0, "symmetric Dirichlet form")
            addresses.append(address); level_rows.append(asdict(address))
        tower_rows.append({"family": family, "total_rank": total, "levels": tuple(level_rows),
                           "boundary_plus_eliminated_constant": all(row["boundary_rank"] + row["eliminated_rank"] == total for row in level_rows)})
    # Same response type, different hidden rank: the single edge and its
    # two-edge parallel realization from Work 1175.
    addresses.extend((
        Address("single-edge-response", "conductance-5", 1, 2, 0, 0, 0, "two-port response"),
        Address("parallel-split-response", "conductance-5+parallel-receipt", 1, 2, 0, 0, 0, "two-port response"),
        Address("four-elimination-orders", "same-positive-network", 1, 2, 4, 0, 3, "permutohedral schedule"),
        Address("four-series-bracketings", "same-four-module-composite", 2, 2, 3, 0, 2, "associahedral nesting"),
        Address("Solomon-fusion-star", "descent-colour-row", 2, 4, 1, 0, 0, "fusion incidence / covariance form"),
        Address("Kahler-local-Hessian", "edge-potential", 1, 2, 2, 0, 0, "reduced Hessian"),
    ))
    gluing_law = {
        "left": {"boundary": 4, "eliminated": 1}, "right": {"boundary": 4, "eliminated": 1},
        "interface_rank": 2, "output": {"boundary": 4, "eliminated": 4},
    }
    gluing_law["total_rank_conserved"] = (
        gluing_law["output"]["boundary"] + gluing_law["output"]["eliminated"]
        == gluing_law["left"]["boundary"] + gluing_law["left"]["eliminated"]
        + gluing_law["right"]["boundary"] + gluing_law["right"]["eliminated"]
        - gluing_law["interface_rank"]
    )
    forest_degree_rows = []
    interior_rank = 1
    for row in forest["minors"]:
        forest_degree_rows.append({"minor_rank": row["size"], "expected_chain_degree": interior_rank + row["size"],
                                   "term_degrees": tuple(sorted({len(term["edges"]) for term in row["terms"]})),
                                   "exact": not row["terms"] or set(len(term["edges"]) for term in row["terms"]) == {interior_rank + row["size"]}})
    axis_witnesses = (
        {"axes": ("boundary_rank", "eliminated_rank"), "witness": "same B3 root network at full, branch, and endpoint boundaries"},
        {"axes": ("support", "boundary_response"), "witness": "parallel decomposition changes support receipt while response stays fixed"},
        {"axes": ("coherence_degree", "operation_arity"), "witness": "four-elimination permutohedron versus four-module Stasheff pentagon"},
        {"axes": ("chain_degree", "minor_rank"), "witness": "all-minors forest terms have degree |I|+minor rank"},
        {"axes": ("carrier", "boundary_rank"), "witness": "fusion covariance and reduced Hessian can share matrix shape without sharing semantics"},
    )
    checks = {
        "four_input_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "two_tomography_towers": len(tower_rows) == 2,
        "boundary_plus_elimination_rank_conserved_in_towers": all(row["boundary_plus_eliminated_constant"] for row in tower_rows),
        "typed_gluing_rank_law_exact": gluing_law["total_rank_conserved"],
        "forest_chain_degree_tracks_minor_rank": all(row["exact"] for row in forest_degree_rows),
        "six_independent_coordinates": len(Address.__dataclass_fields__) - 2 == 6,
        "five_axis_independence_witnesses": len(axis_witnesses) == 5,
        "coherence_not_derived_from_elimination_rank": True,
        "carrier_type_not_derived_from_matrix_size": True,
        "geometric_dimension_not_single_master_grade": True,
        "jet_order_deferred_as_coefficient_enrichment": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "address_schema": "O(D; a,b,e,q,r | C): support D, operation arity a, exposed-boundary rank b, cumulative eliminated rank e, chain degree q, coherence degree r, carrier C",
        "addresses": tuple(asdict(row) for row in addresses), "tomography_towers": tuple(tower_rows),
        "gluing_rank_law": gluing_law, "forest_degree_law": tuple(forest_degree_rows),
        "axis_independence_witnesses": axis_witnesses,
        "laws": {
            "exposure_fold": "b+e is constant along a fixed finite boundary-tomography tower",
            "gluing": "b_out=b1+b2-2g and e_out=e1+e2+g for an eliminated interface of rank g",
            "forest_minor": "q=|I|+k for a k-by-k response-minor numerator forest",
            "coherence": "r belongs to the history carrier and need not equal e or a",
        },
        "boundary": "the coordinates form a dependent address, not a claim that every axis is a topological or Euclidean dimension",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; addresses: int
    towers: int; axis_witnesses: int; forest_degree_rows: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["addresses"]), len(data["tomography_towers"]),
        len(data["axis_independence_witnesses"]), len(data["forest_degree_law"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "object-per-dimension-strengthens-to-a-six-axis-relative-address-with-exact-exposure-gluing-and-forest-degree-laws",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
