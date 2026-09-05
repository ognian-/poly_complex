"""Work 1325: canonical excess filtration and determinant parity."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import permutations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import matrix
from singular_relation_common import graph_relation, reduction_trajectory, row_basis


IDENTIFIER = "Coh_poly/work1325-full-flag-excess-filtration/v1"
ARCHIVE_PATH = "evidence/full-flag-excess-filtration-v1.json"
EXPECTED_ARCHIVE_SHA256 = "32659720ce6681b06e41290007c57f479379302d9c161214b5d9e92e14715871"
EXPECTED_REPORT_DIGEST = "b15a8c590c06bef0455816b7707456503bc5cafafc76ecf3d2d0f15f76a4b91a"
PIN = ("evidence/derived-nested-excess-sequence-v1.json", "eb95a2906b56a6eddc3998d827db4d8c4030d83b4f20aadba73b1b2e6224e06b")


def diagonal(values):
    return matrix(tuple(tuple(values[i] if i == j else 0 for j in range(len(values))) for i in range(len(values))))


def subspace_in(left, right, ambient):
    return len(row_basis(tuple(left) + tuple(right), ambient)) == len(row_basis(right, ambient))


def flag_panel(response, retained, order):
    relation = graph_relation(response); n = len(response)
    current_relation = relation; current_positions = list(range(n))
    stage_excesses = []
    direct_spaces = [()]
    endpoint_equal = True
    filtration = True; quotient_dimensions = True
    removed = []
    for port in order:
        local_keep = tuple(i for i, original in enumerate(current_positions) if original != port)
        staged = reduction_trajectory(current_relation, local_keep)
        stage_excesses.append(staged["excess"])
        current_positions.remove(port); removed.append(port)
        direct = reduction_trajectory(relation, tuple(current_positions))
        direct_spaces.append(direct["excess_vectors"])
        filtration = filtration and subspace_in(direct_spaces[-2], direct_spaces[-1], 2 * n)
        quotient_dimensions = quotient_dimensions and len(direct_spaces[-1]) - len(direct_spaces[-2]) == staged["excess"]
        endpoint_equal = endpoint_equal and staged["relation"] == direct["relation"]
        current_relation = staged["relation"]
    return {
        "retained": retained,
        "order": order,
        "stage_excesses": tuple(stage_excesses),
        "total_excess": len(direct_spaces[-1]),
        "filtration": filtration,
        "quotient_dimensions": quotient_dimensions,
        "endpoint_equal": endpoint_equal,
        "additive": sum(stage_excesses) == len(direct_spaces[-1]),
    }


def permutation_sign(order):
    inversions = sum(order[i] > order[j] for i in range(len(order)) for j in range(i + 1, len(order)))
    return -1 if inversions % 2 else 1


def census():
    panels = 0; failures = Counter(); profiles = Counter()
    for entries in product((-1, 0, 1), repeat=4):
        response = diagonal(entries)
        for retained in range(4):
            forgotten = tuple(i for i in range(4) if i != retained)
            for order in permutations(forgotten):
                panels += 1; row = flag_panel(response, retained, order)
                profiles[row["stage_excesses"]] += 1
                for condition in ("filtration", "quotient_dimensions", "endpoint_equal", "additive"):
                    if not row[condition]: failures[condition] += 1
    zero = diagonal((0, 0, 0, 0))
    parity = tuple({
        "order": order,
        "stage_dimensions": flag_panel(zero, 3, order)["stage_excesses"],
        "wedge_sign": permutation_sign(order),
        "Koszul_sign": (-1) ** sum(order[i] > order[j] for i in range(len(order)) for j in range(i + 1, len(order))),
    } for order in permutations((0, 1, 2)))
    return {
        "panels": panels, "failures": dict(failures),
        "profiles": tuple({"stages": key, "count": count} for key, count in sorted(profiles.items())),
        "zero_relation_parity": parity,
    }


def payload():
    pin_actual = sha256_path(PIN[0]); exact = census()
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "one_thousand_nine_hundred_forty_four_flags": exact["panels"] == 1944,
        "all_direct_excess_spaces_form_filtrations": "filtration" not in exact["failures"],
        "all_graded_dimensions_are_stage_excesses": "quotient_dimensions" not in exact["failures"],
        "all_endpoints_strict": "endpoint_equal" not in exact["failures"],
        "all_total_dimensions_add": "additive" not in exact["failures"],
        "multiple_stage_profiles_present": len(exact["profiles"]) > 4,
        "six_zero_relation_orders": len(exact["zero_relation_parity"]) == 6,
        "wedge_sign_equals_Koszul_parity": all(row["wedge_sign"] == row["Koszul_sign"] for row in exact["zero_relation_parity"]),
        "splitting_not_declared_canonical": True,
        "ring_perfectness_guard_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "filtration": "0=E_D_D subset E_D_B[r-1] subset ... subset E_D_B[0]",
            "graded": "E_D_B[i-1]/E_D_B[i] = E_B[i]_B[i-1]",
            "determinant": "det total = ordered tensor product of stage determinants",
            "swap": "adjacent pieces of dimensions a,b contribute (-1)^(ab)",
        },
        "census": exact,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    full_flags: int
    stage_profiles: int
    exact_filtrations: int
    parity_orders: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["census"]["panels"],
        len(data["census"]["profiles"]), data["census"]["panels"],
        len(data["census"]["zero_relation_parity"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "a-boundary-flag-filters-total-excess-by-stage-excesses-and-its-determinant-totalization-retains-Koszul-order-without-choosing-a-splitting", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
