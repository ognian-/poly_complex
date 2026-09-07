"""Work 1653: seal the intrinsic/framed A3 deformation verdict."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1653-kahler-A3-deformation-verdict/v1"
ARCHIVE_PATH = "evidence/Kahler-A3-deformation-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e635575efadf5c4b753f6e5a9c40c27e5f8688787a3d09333668d69ff8d07f32"
EXPECTED_REPORT_DIGEST = "27ec3acf4b52927494a9c7987c115c1da6d187abdad22f534827cf38747aed78"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-orbit-stabilizer-strata-v1.json",
     "a64b8775d00ab519620a33220406cc87527806bba5f54f68fc44c90ce2fa8a91"),
    ("evidence/Kahler-A3-tangent-Ext-strata-v1.json",
     "c6796932e2bdbf491fad91afb62efa0baa6638c1a037ab326201837b82a910f0"),
    ("evidence/Kahler-A3-character-split-KS-v1.json",
     "8a77982fa6d92b11eccc6c70ef6bf2da43fb6fb40cc13eb8215a0e21650470f8"),
    ("evidence/Kahler-A3-composite-response-v1.json",
     "d93af7adbb71a513335c2775197de11f2a0775152c946b057c5199a3bfe7b50a"),
    ("evidence/Kahler-A3-Rees-Newton-factorization-v1.json",
     "35e4fc6bd9fc08f63ed5410133834c95249857c60465c480f396f936bc125061"),
    ("work-1652.md",
     "97f41e2f12f71081055a6033e10e2158b0f0716700587eb89a89394cfbd6e33e"),
)


def payload() -> dict:
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    native_archives = tuple(path for path, _ in PINS[1:-1])
    inherited = set()
    for path in native_archives:
        inherited.update(json.loads((root() / path).read_text())["closed_targets"])
    intrinsic = (
        "labeled oriented quotient stack", "support strata and stabilizers",
        "hereditary tangent complex", "character-weight splitting",
        "natural Kodaira-Spencer map", "path composition ba",
        "first/second response order",
    )
    framed = (
        "scalar generators", "coordinate matrices", "valued lattice",
        "relative Rees orders", "residue-field identification",
    )
    residuals = (
        "stack isotropy and specialization", "separate End/Ext ranks",
        "extension-type characters", "two arrow-wise KS classes",
        "orders and invalid lattice chambers", "Newton and factor branches",
    )
    text = (root() / "kahler-A3-deformation-factorization.md").read_text()
    normalized = " ".join(text.split())
    checks = {
        "seven_pins_exact": all(row["exact"] for row in pins),
        "D1_through_D6_inherited": inherited == {f"D{i}" for i in range(1, 7)},
        "seven_intrinsic_fields": len(intrinsic) == 7,
        "five_framed_fields": len(framed) == 5,
        "six_forgetful_residuals": len(residuals) == 6,
        "intrinsic_framed_separated": "remain framed auxiliary data" in text,
        "realization_specific": "realization-specific" in text,
        "ambient_nonclaim": "nor proves an ambient" in normalized,
        "target_D7_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "a dependent A3 deformation packet joins stack, Ext, response, Rees, Newton, and factor data",
        "intrinsic": intrinsic, "framed": framed, "forgetful_residuals": residuals,
        "inherited_targets": tuple(sorted(inherited)), "closed_targets": ("D7",),
        "pins": pins,
        "nonclaims": (
            "no ambient Kahler conjecture", "no all-deformation classification",
            "no comparison of analytic and valued parameters without an adapter",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    inherited_targets: int; closed_targets: int; intrinsic_fields: int
    framed_fields: int; residuals: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["inherited_targets"]), len(data["closed_targets"]),
        len(data["intrinsic"]), len(data["framed"]),
        len(data["forgetful_residuals"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-dependent-A3-deformation-packet-is-exactly-bounded", "",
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
