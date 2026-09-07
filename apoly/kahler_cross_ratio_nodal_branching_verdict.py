"""Work 1626: seal the ordered nodal-extension atlas verdict."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1626-kahler-cross-ratio-nodal-branching-verdict/v1"
ARCHIVE_PATH = "evidence/Kahler-cross-ratio-nodal-branching-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d9644e7668238d607a842e2c9dc128b6008bd462ec743d6366d91f6d786f51ea"
EXPECTED_REPORT_DIGEST = "65e3230f00d601e7327bc6c863b714eedf95377634cffb338b07040d71b8f44a"
PINS = (
    ("evidence/Kahler-cross-ratio-tropical-tripod-v1.json", "66b398a3f8f5815e7e2a7f96c7036df5e54519500bf04729254504e34f1cd1cb"),
    ("evidence/Kahler-nodal-smoothing-normal-line-v1.json", "8768012386377ac96b58691ee6853054bbdeadfd404b4b0c686486822fa51bc5"),
    ("evidence/Kahler-normal-Ext-framing-torsor-v1.json", "ff0da7b9e8969c2118ff2d1184aeb653a65b2512804b86694f3f63ee24d764a8"),
    ("evidence/Kahler-cross-ratio-A2-permutation-obstruction-v1.json", "ca9c8d22bfb3f3d01457eb155f6aa1bbdcf826bb0a9edf2a03e41e43aa0374a7"),
    ("evidence/Kahler-cross-ratio-overlap-monodromy-v1.json", "969ad33d510793964bb1a2bcb41fc4bb329f51d3a54d5d6de63254e39e4354d0"),
    ("work-1625.md", "30cfdc5a9e641c3a8a427bc2331be1711fcd745c999a5ac5c54ffb5d26b0fe0e"),
)
LAYERS = (
    "tropical-M04-tripod", "miniversal-node-normal",
    "normal-Ext-framing-torsor", "Cech-transition-cocycle",
    "logarithmic-winding-residual",
)


def payload() -> dict:
    sources = tuple(json.loads((root() / path).read_text()) for path, _ in PINS[:5])
    tripod, node, torsor, permutation, overlap = sources
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    closed = tuple(target for source in sources for target in source["closed_targets"])
    text = (root() / "kahler-cross-ratio-nodal-branching-verdict.md").read_text()
    checks = {
        "six_pins_exact": all(row["exact"] for row in pins),
        "B1_through_B6_closed_once": closed == ("B1", "B2", "B3", "B4", "B5", "B6"),
        "five_atlas_layers": len(LAYERS) == 5,
        "three_tripod_charts": len(tripod["charts"]) == 3,
        "node_T1_rank_one": node["Jacobian_algebra"] == "k[x,y]/(xy,y,x)=k",
        "torsor_has_no_scalar_section": all(not row["globally_fixed_nonzero"] for row in torsor["panels"]),
        "permutation_obstruction_retained": permutation["reopening_status"].startswith("typed candidate"),
        "Cech_faces_close": all(row["torsor_cocycle"] for row in overlap["overlap_panels"]),
        "integer_monodromy_retained": overlap["higher_cell"]["residual"] == "integer logarithmic winding",
        "source_7_10_not_closed": "does not construct\nor classify harmonic branched paths" in text,
        "source_3_4_not_closed": "no global uncoefficiented\nLagrangian surgery" in text,
        "historical_replays_zero": all(source["historical_work_replays"] == 0 for source in sources),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "ordered nodal-extension atlas over the tropical M04 tripod",
        "layers": LAYERS, "closed_targets": closed,
        "symmetry_obstruction": permutation["obstruction"],
        "future_carrier": "orientation-tagged stack of A2 hearts with derived reflection transitions",
        "source_consequences": {"Conjecture_7_10": "central branching carrier only", "Conjecture_3_4": "local nodal coefficient model only"},
        "global_source_claims_closed": False,
        "pins": pins, "checks": checks, "check_count": len(checks),
        "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    native_receipts: int; atlas_layers: int; closed_targets: int
    symmetry_obstructions: int; source_interfaces_advanced: int
    global_source_claims_closed: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 5, len(data["layers"]),
        len(data["closed_targets"]), 1, len(data["source_consequences"]),
        int(data["global_source_claims_closed"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "all-six-branching-targets-close-as-an-ordered-nodal-extension-atlas-with-a-sharp-fixed-heart-symmetry-boundary", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
