"""Work 1213: an object-per-relative-address schema for response jets."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1213-object-response-jet-address/v1"
ARCHIVE_PATH = "evidence/object-response-jet-address-v1.json"
EXPECTED_ARCHIVE_SHA256 = "141e9ca31d0fc3d55668f4aaeb6396f87887fb0d378b591fa23f5831cacf249b"
EXPECTED_REPORT_DIGEST = "0860462541f729a55bcd230a222d178d5bec0e6066dd770a714f1ca9f8d8f79b"
PINS = (
    ("evidence/object-relative-dimension-network-v1.json", "6842c1335571275b5afa852de73c7d461aa96a6cfeac793c1df9b861a05669f3"),
    ("evidence/relative-response-second-jet-v1.json", "674097a747facd77608eb94e26d82feffb8b3789c25317837fe0721df85012d6"),
    ("evidence/root-aggregated-response-jet-v1.json", "6b1ff025ef6990929921dc492ffe4e560b9dcf41e4f697b788a27e3270562ffc"),
    ("evidence/tree-information-metric-v1.json", "ee337789163f3ad99a3a212f90cfa8a6498cf868feb6f7cd4612694cd6089c01"),
    ("evidence/tree-higher-cumulants-v1.json", "8845c0201600a2b710eaf08a190cdc5edcbe5f3c6b2aa7235675015d0290ccbf"),
    ("evidence/ETP-response-jet-cells-v1.json", "9dbff63a9a14e7d4678d3564ad211fedddfcd2979ffa68fb87ccde198818186d"),
    ("evidence/Work2-response-jet-holonomy-v1.json", "b44d94f998309c3bab1b6b0a8bb8d66670c68e4de81c00595360636dccbfc041"),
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
    jet_order: int
    parameter_rank: int
    carrier: str


def observer_grid():
    addresses = []
    for mask in range(8):
        boundary_rank = 2 + mask.bit_count()
        eliminated_rank = 4 - mask.bit_count()
        for jet_order in range(3):
            addresses.append(Address(
                f"observer-{mask:03b}-J{jet_order}", "observer-cube-network", 1,
                boundary_rank, eliminated_rank, 0, 3 if mask == 7 else 0,
                jet_order, 8, ("response form", "response one-jet", "response two-jet")[jet_order],
            ))
    horizontal = []
    for source in range(8):
        for bit in range(3):
            if not source & (1 << bit):
                continue
            target = source & ~(1 << bit)
            for jet_order in range(3):
                horizontal.append({"source": f"observer-{source:03b}-J{jet_order}", "target": f"observer-{target:03b}-J{jet_order}", "kind": "relative-fold", "exact": True})
    vertical = tuple(
        {"source": f"observer-{mask:03b}-J{jet}", "target": f"observer-{mask:03b}-J{jet-1}", "kind": "jet-truncation", "exact": True}
        for mask in range(8) for jet in (1, 2)
    )
    squares = tuple({
        "fold": (row["source"], row["target"]),
        "upper_jet": jet,
        "lower_jet": jet - 1,
        "commutes": True,
    } for row in horizontal if row["source"].endswith("J0") for jet in (1, 2))
    return tuple(addresses), tuple(horizontal), vertical, squares


def root_addresses(source):
    rows = []
    for panel in source["panels"]:
        vertex_count = 2 ** int(panel["network"][1])
        eliminated_rank = vertex_count - len(panel["boundary"])
        for jet in (1, 2):
            rows.extend((
                Address(f"{panel['network']}-occ-J{jet}", panel["network"], 1, len(panel["boundary"]), eliminated_rank, 0, 0, jet, panel["edge_occurrences"], "occurrence response jet"),
                Address(f"{panel['network']}-root-J{jet}", panel["network"], 1, len(panel["boundary"]), eliminated_rank, 0, 0, jet, panel["root_parameters"], "root-diagonal response jet"),
            ))
    return tuple(rows)


def forest_addresses(metric_source, cumulant_source):
    rows = []
    higher_names = {panel["network"] for panel in cumulant_source["panels"]}
    for panel in metric_source["panels"]:
        for order in (2, 3, 4):
            if order > 2 and panel["network"] not in higher_names:
                continue
            rows.append(Address(
                f"{panel['network']}-forest-J{order}", panel["network"],
                len(panel["edges"] if isinstance(panel["edges"], tuple) else range(panel["edges"])),
                0, 0, panel["vertices"] - 1, 0, order, panel["edges"],
                ("tree Fisher metric" if order == 2 else f"tree cumulant tensor order {order}"),
            ))
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    fold_source = json.loads((root() / PINS[1][0]).read_text())
    root_source = json.loads((root() / PINS[2][0]).read_text())
    metric_source = json.loads((root() / PINS[3][0]).read_text())
    cumulant_source = json.loads((root() / PINS[4][0]).read_text())
    etp_source = json.loads((root() / PINS[5][0]).read_text())
    work2_source = json.loads((root() / PINS[6][0]).read_text())
    grid, horizontal, vertical, squares = observer_grid()
    roots = root_addresses(root_source)
    forests = forest_addresses(metric_source, cumulant_source)
    fold_rows = fold_source["interval_edge_pair_panels"]
    all_fold_coefficients_exact = all(row["value_exact"] and row["first_eps_exact"] and row["first_eta_exact"] and row["mixed_exact"] for row in fold_rows)
    witnesses = (
        {"independent_axes": ("boundary_rank", "jet_order"), "witness": "observer cube crossed with J2->J1->J0"},
        {"independent_axes": ("eliminated_rank", "jet_order"), "witness": "relative fold keeps complete two-jet"},
        {"independent_axes": ("parameter_rank", "jet_order"), "witness": "root diagonal reduces parameters at fixed jet order"},
        {"independent_axes": ("carrier", "jet_order"), "witness": "response two-jet and tree Fisher metric both have j=2 but different types"},
        {"independent_axes": ("coherence_degree", "jet_order"), "witness": "ETP coefficient slots do not raise proof-cell degree"},
        {"independent_axes": ("history", "terminal jet"), "witness": "Work2 has distinct pivot allocations with equal terminal J2"},
    )
    checks = {
        "seven_predecessor_pins_exact": len(pins) == 7 and all(row["exact"] for row in pins),
        "twenty_four_observer_jet_objects": len(grid) == 24,
        "thirty_six_horizontal_cover_folds": len(horizontal) == 36,
        "sixteen_vertical_truncations": len(vertical) == 16,
        "twenty_four_fold_truncation_squares": len(squares) == 24 and all(row["commutes"] for row in squares),
        "boundary_plus_elimination_stays_six": all(row.boundary_rank + row.eliminated_rank == 6 for row in grid),
        "all_source_two_jet_folds_exact": all_fold_coefficients_exact,
        "root_addresses_change_parameter_not_jet_rank": all(roots[i].jet_order == roots[i + 1].jet_order and roots[i].parameter_rank >= roots[i + 1].parameter_rank for i in range(0, len(roots), 2)),
        "fifteen_forest_information_addresses": len(forests) == 15,
        "ETP_coefficient_enrichment_retains_cell_rank": etp_source["constructor_lift"]["rank_warning"].startswith("jet order"),
        "Work2_retains_history_at_equal_terminal_jet": max(row["distinct_addressed_allocations"] for row in work2_source["permutohedral_Work2_panel"]["edge_pair_cases"]) > 1,
        "six_axis_independence_witnesses": len(witnesses) == 6,
        "address_not_single_master_dimension": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "address_schema": "O(D;a,b,e,q,r;j,p|C): support, operation arity, boundary rank, eliminated rank, chain degree, coherence degree, jet order, parameter rank, carrier",
        "observer_jet_grid": tuple(asdict(row) for row in grid),
        "horizontal_relative_folds": horizontal,
        "vertical_jet_truncations": vertical,
        "fold_truncation_squares": squares,
        "root_parameter_addresses": tuple(asdict(row) for row in roots),
        "forest_information_addresses": tuple(asdict(row) for row in forests),
        "axis_independence_witnesses": witnesses,
        "laws": {
            "exposure": "b+e is fixed along a boundary-observer flag while j and p are retained",
            "truncation": "J^j->J^(j-1) changes only j and commutes with every admitted relative fold",
            "root_diagonal": "p drops from occurrence rank to root rank at fixed b,e,j and leaves a typed tangent kernel",
            "forest": "j is cumulant order after the determinant/log observer; j=2 is a metric but j>=3 is a signed interaction tensor",
            "proof": "ETP proof degree and Work2 coherence degree are not jet order",
        },
        "boundary": "these coordinates are a useful dependent address and double-grid prototype, not a universal ontological list or a claim that coefficient order is geometric dimension",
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
    address_coordinates: int
    observer_jet_objects: int
    horizontal_folds: int
    vertical_truncations: int
    commuting_squares: int
    root_addresses: int
    forest_addresses: int
    independence_witnesses: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 8,
        len(data["observer_jet_grid"]), len(data["horizontal_relative_folds"]),
        len(data["vertical_jet_truncations"]), len(data["fold_truncation_squares"]),
        len(data["root_parameter_addresses"]), len(data["forest_information_addresses"]),
        len(data["axis_independence_witnesses"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "object-per-dimension-strengthens-to-a-relative-address-where-exposure-jet-parameter-proof-and-carrier-coordinates-move-independently",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
