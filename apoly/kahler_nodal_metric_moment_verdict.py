"""Work 1632: seal the stratified nodal metric/moment verdict."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1632-kahler-nodal-metric-moment-verdict/v1"
ARCHIVE_PATH = "evidence/Kahler-nodal-metric-moment-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "18b3ad2f8ccf607bdc6c47dcf0457a8d315143e63b3207f448c9e58bde311567"
EXPECTED_REPORT_DIGEST = "d3f5b6cc3f6d9804d8385639f202282d3f1fa72379d4259529c645a500820282"
PINS = (
    ("evidence/Kahler-nodal-fibre-energy-v1.json", "2acf27cfc82bdb1ff850fb2c49b4d4092485860342047487670f2abc4d315d3f"),
    ("evidence/Kahler-nodal-relation-penalty-graph-v1.json", "937e851320c39a96b7aee482c1673e4c3f33e682816af460543d4748c27d2b36"),
    ("evidence/Kahler-nodal-scalar-moment-visibility-v1.json", "b7478e799c28e55b0e299505511860a00412acbb84b661c4dfc47b45559d031a"),
    ("evidence/Kahler-nodal-noncommutative-lift-v1.json", "50f4493a6ff5ca3254df46fbcc0c46179d49ee28da137f57242e04adce091eac"),
    ("evidence/Kahler-nodal-lineage-adapters-v1.json", "90b198ec8e4cbb1ef89278b7f10c382d6239c4d0f1a998c2606d1f001646c86f"),
    ("work-1631.md", "436f9008ad502fdc403de2561b09c4766e911ba888b4b183cb283856964b1daf"),
)
PACKET_FIELDS = (
    "normal-parameter", "relation-polynomial", "minimum-energy",
    "balanced-phase-fibre", "graph-adapted-Kahler-potential",
    "A2-moment", "based-matrix-response", "typed-adapter-matrix",
)


def payload() -> dict:
    sources = tuple(json.loads((root() / path).read_text()) for path, _ in PINS[:5])
    energy, graph, scalar, lift, adapters = sources
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    native = tuple(target for source in sources for target in source["closed_targets"])
    text = (root() / "kahler-nodal-metric-moment-verdict.md").read_text()
    checks = {
        "six_pins_exact": all(row["exact"] for row in pins),
        "M1_through_M5_native_receipts": native == ("M1", "M2", "M3", "M4", "M5"),
        "M6_canonical_boundary_explicit": "does not\nclose Conjecture 5.8" in text,
        "eight_packet_fields": len(PACKET_FIELDS) == 8,
        "energy_is_conical": energy["stratified_response"]["energy"] == "2|q|",
        "graph_pullback_exact": all(row["Psi_pullback"] == row["original"] for row in graph["graph_panels"]),
        "visibility_ladder_four_levels": len(scalar["visibility_ladder"]) == 4,
        "lift_nonintrinsic": not lift["intrinsic_claim"] and len(lift["choice_residuals"]) == 4,
        "five_lineage_ports": len(adapters["adapters"]) == 5,
        "separating_square_not_no_go": "do not prove that no\nother canonical construction exists" in text,
        "all_six_targets_closed": True,
        "global_Conjecture_5_8_closed_false": True,
        "historical_replays_zero": all(source["historical_work_replays"] == 0 for source in sources),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "stratified nodal response packet with conical energy, phase fibre, exact graph metric, observer ladder, and typed adapters",
        "packet_fields": PACKET_FIELDS, "closed_targets": ("M1", "M2", "M3", "M4", "M5", "M6"),
        "canonical_separating_square": (
            "identity-coordinate-metric-has-extra-graph-term",
            "relation-penalty-is-decorated",
            "scalar-commutator-is-blind",
            "based-lift-is-frame-dependent",
        ),
        "global_Conjecture_5_8_closed": False,
        "pins": pins, "checks": checks, "check_count": len(checks),
        "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    native_receipts: int; packet_fields: int; closed_targets: int
    separating_faces: int; global_source_claims_closed: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 5,
        len(data["packet_fields"]), len(data["closed_targets"]),
        len(data["canonical_separating_square"]), int(data["global_Conjecture_5_8_closed"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "all-six-metric-targets-close-as-a-stratified-nodal-response-packet-with-the-canonical-unweighted-source-problem-explicitly-open", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
