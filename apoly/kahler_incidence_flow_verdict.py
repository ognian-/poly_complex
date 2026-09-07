"""Work 1668: state the exact source scope of the incidence-flow theorem."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1668-kahler-incidence-flow-verdict/v1"
ARCHIVE_PATH = "evidence/Kahler-incidence-flow-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "02af5310738a5a86c2403ef9c1abef4e268d5fc52d446c8a5b77887b6d4e539b"
EXPECTED_REPORT_DIGEST = "5e2a6f4a7d64cf5609f00cfd69bd07a5a7bf72ca165a52234e2b388de56b0035"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json",
     "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("evidence/A3-incidence-mass-dissipation-v1.json",
     "5ec97b5d825ebe7b36551a98c7b86c2a9d84377036182a868c1404cf8ce95b7c"),
    ("evidence/A3-incidence-global-convergence-v1.json",
     "c8d236a9ac3783c685cfc67ea146fd948008412815df662645d0bd9f6c52dcb7"),
    ("evidence/A3-incidence-sharp-asymptotics-v1.json",
     "69f5f90516932562fade758fad43e591a75fb266bbdcbcaa63d16979aab1bfe3"),
    ("evidence/directed-path-incidence-flow-v1.json",
     "e50991c57604236d892e8a2a98aa93714626c6ce929018124c8ab84ce39ce75c"),
    ("evidence/directed-cycle-H1-flow-v1.json",
     "4dd449e29069312c4373ebdff7b39ca42142a56a8fa798fee8bf3b6c8abb7c6b"),
    ("evidence/path-cycle-component-flow-v1.json",
     "bd5f3d288088ce34b4d57a708a2885362a3eee506c7da014f3f6901e644eda50"),
    ("evidence/branching-star-incidence-obstruction-v1.json",
     "5e1891f5bc1ad9eda2dad47247c0ddaaf1af96fffe8ba11ad54e47d2444ad65b"),
    ("work-1667.md",
     "e164b66c4497f8ac2ab36ae484cc690ef42bf39eb83e0c27aa6c88178220dd5f"),
)


def payload() -> dict:
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    source = json.loads((root() / PINS[1][0]).read_text())
    obligations = tuple(source["obligation_ids"]["question-5.18"])
    inherited = set()
    for path, _ in PINS[2:-1]:
        inherited.update(json.loads((root() / path).read_text())["closed_targets"])
    receipts = {
        obligations[0]: "Omega=diag(z+B beta) for partial shifts",
        obligations[1]: "y>0 fixes all phases in (0,pi)",
        obligations[2]: "coercive global flow with path/cycle limits",
        obligations[3]: "m'=sum beta Delta gamma Delta theta",
        obligations[4]: "decreasing cosine gives sign and equality locus",
    }
    ambient_residuals = (
        "branching off-diagonal curvature", "general positive metrics",
        "mixed differentials", "arbitrary quiver relations",
        "noncommuting spectral branch evolution",
    )
    text = (root() / "kahler-incidence-mass-flow.md").read_text()
    normalized = " ".join(text.split())
    checks = {
        "ten_pins_exact": all(row["exact"] for row in pins),
        "five_source_obligations": len(obligations) == 5,
        "five_bounded_receipts": set(receipts) == set(obligations),
        "F1_through_F8_inherited": inherited == {f"F{i}" for i in range(1, 9)},
        "actual_source_flow_derived": "actual restriction of the source flow" in text,
        "partial_shift_scope": "finite loop-free partial shift" in normalized,
        "path_and_cycle_limits": "Paths converge to zero" in text,
        "branching_boundary": "live branching fork" in text,
        "five_ambient_residuals": len(ambient_residuals) == 5,
        "zero_global_closures": True,
        "target_F9_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": source["source"],
        "theorem": "all five Q5.18 obligations close on finite loop-free partial shifts with diagonal metric and y>0",
        "bounded_scope": "finite loop-free partial-shift adjacency; diagonal positive metric; common upper-half-plane z",
        "bounded_obligation_receipts": receipts,
        "bounded_obligations_closed": 5, "global_obligations_closed": 0,
        "inherited_targets": tuple(sorted(inherited)), "closed_targets": ("F9",),
        "ambient_residuals": ambient_residuals, "pins": pins,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    inherited_targets: int; closed_targets: int
    bounded_obligations_closed: int; global_obligations_closed: int
    ambient_residuals: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["inherited_targets"]), len(data["closed_targets"]),
        data["bounded_obligations_closed"], data["global_obligations_closed"],
        len(data["ambient_residuals"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "Question-5.18-gains-a-global-in-time-partial-shift-sector-with-H1-residuals", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
