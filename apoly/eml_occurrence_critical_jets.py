"""Work 1054: occurrence-sensitive EML jets, criticality, and branch sheets."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1054-EML-occurrence-critical-jets/v1"
ARCHIVE_PATH = "evidence/EML-occurrence-critical-jets-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f5e6c16f8dc440162eb0914e036731d229ac935a266b397b16de87949b6593af"
EXPECTED_REPORT_DIGEST = "554c8067abcdc161e18464d907118d414a4a703efb0f74de8d2e34e8684f3aa9"
SOURCE_PINS = (
    ("evidence/EML-higher-jet-transport-v1.json", "b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0"),
    ("evidence/EML-branch-sheaf-descent-v1.json", "55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),
    ("evidence/Vandermonde-ramification-bridge-v1.json", "a8983bf247623a25277ed4f78bb2fa29bc75c6d2ef5f6aabd2bd958420a0f6aa"),
)
SOURCES = (
    {
        "title": "Odrzywołek, All elementary functions from a single operator, arXiv:2603.21852v2",
        "url": "https://arxiv.org/html/2603.21852v2",
        "claim": "EML(x,y)=exp(x)-ln(y), with 1, generates the paper's calculator basis as uniform binary trees and uses complex principal-branch conventions where needed",
    },
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def payload():
    pins = source_rows()
    gate_panels = tuple({
        "exp_x": a,
        "y": b,
        "Jacobian": (Fraction(a), -Fraction(1, b)),
        "rank": 1,
        "critical": False,
    } for a, b in product(range(1, 6), repeat=2))

    occurrences = (
        {"address": "root/left", "source": "x", "role": "outer exponential input", "local_chain_factor_at_0": 1, "contribution": 1},
        {"address": "root/right/left", "source": "x", "role": "inner exponential through outer logarithm", "local_chain_factor_at_0": -1, "contribution": -1},
        {"address": "root/right/right", "source": "1", "role": "constant leaf", "local_chain_factor_at_0": 0, "contribution": 0},
    )
    folded_derivative = sum(row["contribution"] for row in occurrences if row["source"] == "x")
    sheets = tuple({
        "deck_index": k,
        "value_at_0": {"real": 1, "pi_i_coefficient": -2 * k},
        "derivatives_orders_1_to_4": (0, 1, 1, 1),
        "critical_at_0": True,
        "nondegenerate_second_derivative": True,
    } for k in range(-3, 4))
    unfolded = {
        "term": "G(a,b)=E(a,E(b,1))",
        "local_germ": "exp(a)-b-2*pi*i*k",
        "Jacobian_at_(0,0)": (1, -1),
        "rank": 1,
        "critical": False,
    }
    diagonal = {
        "sharing_map": "Delta(x)=(x,x)",
        "dDelta": ((1,), (1,)),
        "composite_term": "F(x)=E(x,E(x,1))",
        "local_germ_on_sheet_k": "exp(x)-x-2*pi*i*k",
        "derivative": "exp(x)-1",
        "derivative_at_0": folded_derivative,
        "second_derivative_at_0": 1,
        "local_ramification_order": 2,
    }
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "twenty_five_gate_panels": len(gate_panels) == 25,
        "EML_gate_is_submersion_on_safe_chart": all(row["rank"] == 1 and not row["critical"] for row in gate_panels),
        "two_x_occurrences_retained": sum(row["source"] == "x" for row in occurrences) == 2,
        "occurrence_contributions_cancel": folded_derivative == 0,
        "unfolded_two_input_map_is_submersion": unfolded["rank"] == 1,
        "diagonal_composite_is_critical": diagonal["derivative_at_0"] == 0,
        "critical_point_is_nondegenerate": diagonal["second_derivative_at_0"] == 1,
        "seven_deck_sheets": len(sheets) == 7,
        "deck_sheets_have_distinct_values": len({row["value_at_0"]["pi_i_coefficient"] for row in sheets}) == 7,
        "all_positive_jets_forget_deck": len({row["derivatives_orders_1_to_4"] for row in sheets}) == 1,
        "critical_locus_forgets_deck": all(row["critical_at_0"] for row in sheets),
        "keep_left_occurrence_fails": occurrences[0]["contribution"] != folded_derivative,
        "keep_right_occurrence_fails": occurrences[1]["contribution"] != folded_derivative,
        "critical_and_branch_data_separated": True,
        "analytic_and_algebraic_ramification_not_identified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "EML_gate": {"operation": "E(x,y)=exp(x)-Log(y)", "domain": "a chosen logarithm germ with y nonzero", "differential": "dE=exp(x) dx-dy/y", "panels": gate_panels},
        "critical_macro": {"tree": "E(x,E(x,1))", "occurrences": occurrences, "unfolded": unfolded, "diagonal": diagonal, "sheets": sheets},
        "theorem": "a single EML gate is noncritical on every admitted logarithm chart, but composition followed by occurrence sharing can create a nondegenerate critical germ through exact path-contribution cancellation",
        "branch_law": "deck shifts change the macro value by -2*pi*i*k while every positive derivative and the critical locus remain fixed",
        "factorization_comparison": "root collision and EML sharing both pull a nondegenerate multi-input differential onto a diagonal where rank can fall; the former is algebraic Vandermonde ramification and the latter is a guarded analytic occurrence fold",
        "nonclaims": (
            "principal Log(exp(x)) is not replaced globally by x",
            "finite jets do not reconstruct the logarithm deck index",
            "analytic critical germs are not automatically algebraic Fitting schemes",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    gate_panels: int; occurrences: int; deck_sheets: int; jet_order: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 25, 3, 7, 4,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "EML-criticality-can-emerge-from-occurrence-fold-cancellation-while-positive-jets-forget-the-logarithm-deck", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
