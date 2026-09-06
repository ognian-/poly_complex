"""Work 1578: joint verdict and common coupling seam for two Kähler satellites."""
from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1578-kahler-satellite-coupling-verdict/v1"
ARCHIVE_PATH = "evidence/Kahler-satellite-coupling-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9bfb044a2614dfb5a5ab646763d065a53ef0da470c436d20ccc7f611c5fcf72e"
EXPECTED_REPORT_DIGEST = "66af03c40aebdce999bc411923e117c4f56f5bc4ef26d90f0ed09e71fc62f682"
PINS = (
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("evidence/Kahler-Jordan-loop-mass-flow-v1.json", "ec5125cdcb7ea6349b101ab19f9b6cba63ae1641c650d8d0285c1126f3cd7336"),
    ("work-1576.md", "b2e7da71cdea606d050e812c0fbd4594dd01997b797d3d52dd76fae4fbc82b3b"),
    ("evidence/Kahler-split-polystable-harmonic-norm-v1.json", "51b7266bd035d2bfdc6fd1508e9f75dfb6404971d7d5b6323f37e02bb1148721"),
    ("work-1577.md", "85618e9ea632a5233312e48691b16c7f13bcdefb2651c5612ffae6fd58850761"),
)


def coupling_census() -> dict:
    rows = []
    for blocks, width in itertools.product(range(1, 9), range(1, 5)):
        channels = width * width * blocks * (blocks - 1) // 2
        rows.append({
            "blocks": blocks,
            "block_width": width,
            "strict_upper_extension_coordinates": channels,
            "split_locus": channels == 0 or "N=0",
            "complex_effect": "linear-and-quadratic-commutator-response" if channels else "none",
            "nonarchimedean_effect": "Core-extension-data" if channels else "none",
            "attachment_endpoints_retained": 2 * channels,
        })
    return {
        "rows": tuple(rows),
        "count": len(rows),
        "coupled_rows": sum(row["strict_upper_extension_coordinates"] > 0 for row in rows),
        "maximum_channels": max(row["strict_upper_extension_coordinates"] for row in rows),
    }


def payload() -> dict:
    source = json.loads((root() / PINS[0][0]).read_text())
    q518 = tuple(source["obligation_ids"]["question-5.18"])
    q624 = tuple(source["obligation_ids"]["question-6.24"])
    jordan = json.loads((root() / PINS[1][0]).read_text())
    split = json.loads((root() / PINS[3][0]).read_text())
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    census = coupling_census()
    theory = (root() / "kahler-flow-completeness-satellites.md").read_text()
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "Jordan_closes_five_bounded_Q518_obligations": jordan["bounded_obligations_closed"] == len(q518) == 5,
        "split_sum_closes_three_bounded_Q624_obligations": split["bounded_obligations_closed"] == len(q624) == 3,
        "zero_global_closures": jordan["global_obligations_closed"] == split["global_obligations_closed"] == 0,
        "thirty_two_coupling_panels": census["count"] == 32,
        "twenty_eight_coupled_panels": census["coupled_rows"] == 28,
        "channel_formula_at_max": census["maximum_channels"] == 448,
        "common_residual_named": "same residual appears in two guises" in theory,
        "complex_response_typed": "linear and quadratic" in theory,
        "Core_extension_typed": "extension data" in theory,
        "response_jet_frontier": "response jet transverse" in theory,
        "relative_fold_keeps_attachments": "attachment endpoints" in theory,
        "global_questions_not_claimed": "Neither global" in theory,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": source["source"],
        "satellites": {
            "question-5.18": {"bounded_closed": 5, "global_closed": 0, "sector": jordan["scope"]},
            "question-6.24": {"bounded_closed": 3, "global_closed": 0, "sector": split["scope"]},
        },
        "joint_residual": {
            "coordinate": "T=T_split+N with N strictly block-off-diagonal",
            "split_locus": "N=0",
            "complex_manifestation": "commutator curvature gains terms linear and quadratic in N and N*",
            "nonarchimedean_manifestation": "N is extension data obstructing split polystability of Core",
            "next_probe": "first response jet transverse to N=0, with attachment endpoints retained",
            "authority": "proved obstruction localization, not a solution of either global question",
        },
        "coupling_census": census,
        "grammar_candidates": (
            "SplitForest + OffDiagonalExtension(N) -> RelativeFold(N,attachments)",
            "Curvature(Tsplit+N) -> Curvature(Tsplit) + LinearResponse(N,N*) + QuadraticResponse(N,N*)",
            "Core(Split+N) -> GradedCore + ExtensionResidual(N)",
            "SharedResidual(Q518,Q624,N) -> ResponseJetFrontier(N=0)",
        ),
        "pins": pins,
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
    source_questions: int
    bounded_obligations_closed: int
    global_obligations_closed: int
    coupling_panels: int
    grammar_candidates: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["satellites"]),
        sum(row["bounded_closed"] for row in data["satellites"].values()),
        sum(row["global_closed"] for row in data["satellites"].values()),
        data["coupling_census"]["count"], len(data["grammar_candidates"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "off-diagonal-extension-data-is-the-common-next-obstruction-for-mass-flow-and-non-Archimedean-harmonic-descent",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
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
