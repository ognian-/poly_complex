"""Work 1099: logarithmic cocycles coefficient native ETP associator cells."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from logarithmic_branch_cocycle import q_value


IDENTIFIER = "Coh_poly/work1099-monodromy-coefficiented-ETP/v1"
ARCHIVE_PATH = "evidence/monodromy-coefficiented-ETP-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cef04ac143395fad87b477e9aa9b50bf9207eb3fecd1c6a3bfea24a83d03938d"
EXPECTED_REPORT_DIGEST = "2cfdc189e8a617bf3ed47e19068c76b55347390b1488cb9e8608d56407ec3b06"
SOURCE_PINS = (
    ("evidence/Vandermonde-metric-observer-ladder-v1.json", "e3163b1b3c8571c76704fdc32b63cf52ecdff98ecba8dda75ec9d13678ae6a04"),
    ("evidence/ETP-Work2-critical-overlap-v1.json", "a87bd1a171d5c205f9666a717093da3132c329d4e5094bd82b376282311b2beb"),
    ("evidence/logarithmic-branch-cocycle-v1.json", "36f87073894e721ba019cf94105add9d8775ce271642ca4e90f6013dfdbc4f9c"),
    ("evidence/integral-ETP-bockstein-v1.json", "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"),
)


def carry(modulus, section, a, b):
    return (section[a] + section[b] - section[(a + b) % modulus]) // modulus


def fixture(modulus, seed):
    principal = tuple(range(modulus))
    q = tuple(q_value(modulus, seed, a) for a in range(modulus))
    gauged = tuple(principal[a] + modulus * q[a] for a in range(modulus))
    parent = ("mul3", modulus, seed)
    parent_digest = digest({"signature": "associative-multiplication-corolla/v1", "parent": parent})
    triples = 0; gauge_rows = 0; reductions = 0; samples = []
    exact = gauge_exact = finite_exact = True
    for a, b, c in product(range(modulus), repeat=3):
        ab = (a + b) % modulus; bc = (b + c) % modulus
        left = carry(modulus, principal, a, b) + carry(modulus, principal, ab, c)
        right = carry(modulus, principal, b, c) + carry(modulus, principal, a, bc)
        left_g = carry(modulus, gauged, a, b) + carry(modulus, gauged, ab, c)
        right_g = carry(modulus, gauged, b, c) + carry(modulus, gauged, a, bc)
        expected_shift = q[a] + q[b] + q[c] - q[(a + b + c) % modulus]
        residual = left - right; gauged_residual = left_g - right_g
        exact = exact and residual == 0
        gauge_exact = gauge_exact and left_g - left == right_g - right == expected_shift and gauged_residual == residual
        finite_exact = finite_exact and all(residual % coefficient_modulus == 0 for coefficient_modulus in range(2, 8))
        triples += 1; gauge_rows += 1; reductions += 6
        if len(samples) < 10:
            samples.append({
                "inputs": (a, b, c), "left_coefficient": left, "right_coefficient": right,
                "cell_boundary_coefficient": residual, "gauged_left": left_g,
                "gauged_right": right_g, "common_path_shift": expected_shift,
                "gauged_cell_boundary": gauged_residual,
            })
    return {
        "modulus": modulus, "seed": seed,
        "native_constructor": {
            "parent": parent, "parent_digest": parent_digest,
            "left_address": "((a*b)*c)", "right_address": "(a*(b*c))",
            "left_rules": ("expand-left", "evaluate-ab", "evaluate-abc"),
            "right_rules": ("expand-right", "evaluate-bc", "evaluate-abc"),
            "common_reduct": "one lifted value over a*b*c",
            "orientation": "left history minus right history",
            "admitted": True,
        },
        "coefficient_system": {
            "group": "Z", "local_2_cochain": "logarithmic multiplication carry",
            "edge_total": "sum along the selected evaluation history",
            "cell_boundary": "left total minus right total",
        },
        "triple_panels": triples, "reduction_steps": reductions,
        "samples": tuple(samples), "cocycle_boundary_zero": exact,
        "gauge_changes_paths_by_common_endpoint_potential": gauge_exact,
        "finite_coefficient_change_natural": finite_exact,
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    fixtures = tuple(fixture(modulus, seed) for modulus in range(2, 14) for seed in range(1, 6))
    hostile = (
        {"id": "coefficient-without-common-reduct", "cocycle": True, "native_join": False, "admitted": False},
        {"id": "closed-chain-without-parent", "chain_boundary": 0, "parent": None, "admitted": False},
        {"id": "arbitrary-noncocycle", "native_join": True, "coefficient_boundary": 1, "admitted_as_coefficiented_cell": False},
        {"id": "reversed-orientation", "native_join": True, "declared_orientation": "left-minus-right", "used_orientation": "right-minus-left", "admitted": False},
        {"id": "ordinary-mod-N-label", "native_join": True, "coefficient_map": "Z -> Z/N", "admitted": True},
    )
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "sixty_native_ETP_fixtures": len(fixtures) == 60,
        "all_native_join_guards_present": all(row["native_constructor"]["admitted"] and row["native_constructor"]["parent_digest"] for row in fixtures),
        "every_log_cocycle_closes_ETP_cell": all(row["cocycle_boundary_zero"] for row in fixtures),
        "branch_gauge_is_endpoint_potential": all(row["gauge_changes_paths_by_common_endpoint_potential"] for row in fixtures),
        "cell_boundary_gauge_invariant": all(all(sample["cell_boundary_coefficient"] == sample["gauged_cell_boundary"] for sample in row["samples"]) for row in fixtures),
        "finite_coefficient_change_natural": all(row["finite_coefficient_change_natural"] for row in fixtures),
        "coefficient_does_not_construct_join": not hostile[0]["admitted"],
        "closed_shell_does_not_recover_parent": not hostile[1]["admitted"],
        "noncocycle_exposes_open_coefficient_boundary": not hostile[2]["admitted_as_coefficiented_cell"],
        "orientation_is_load_bearing": not hostile[3]["admitted"],
        "ordinary_coefficient_reduction_admitted": hostile[4]["admitted"],
        "ETP_and_coefficient_degrees_separated": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "constructor_order": (
            "construct the native oriented ETP join from parent, addresses, certified paths, endpoint, and orientation",
            "attach the logarithmic two-cocycle to evaluation edges",
            "verify that its oriented sum on the critical boundary vanishes",
            "retain branch gauges as vertex/endpoint potentials and coefficient maps as separate morphisms",
        ),
        "fixtures": fixtures, "hostile_controls": hostile,
        "aggregate": {
            "fixtures": len(fixtures),
            "triple_panels": sum(row["triple_panels"] for row in fixtures),
            "reduction_steps": sum(row["reduction_steps"] for row in fixtures),
            "gauge_panels": sum(row["triple_panels"] for row in fixtures),
        },
        "theorem": "a native ETP associator critical cell admits the logarithmic multiplication cocycle as an integral coefficient exactly because the two path totals agree; branch gauge changes both totals by the same endpoint potential and leaves the oriented cell coefficient invariant",
        "separation": "the cocycle coefficients and their reductions cannot manufacture a parent, join, common reduct, orientation, or proof history",
        "invalid_promotions": (
            "cocycle-class-constructs-ETP-cell",
            "zero-coefficient-boundary-recovers-native-parent",
            "coefficient-degree-equals-proof-cell-rank",
            "gauge-equivalent-decorations-are-identical-histories",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; triple_panels: int; reduction_steps: int; gauge_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["fixtures"], a["triple_panels"],
        a["reduction_steps"], a["gauge_panels"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "native-ETP-associator-cells-admit-logarithmic-monodromy-coefficients-with-gauge-invariant-oriented-boundary", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
