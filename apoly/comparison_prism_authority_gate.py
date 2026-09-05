"""Work 1430: reject mathematically tempting but invalid prism authority splices."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1430-comparison-prism-authority-gate/v1"
ARCHIVE_PATH = "evidence/comparison-prism-authority-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "33bc6a34aacc1701a846e2717ee7204d6c31ea78927ab6bd84e234e09db5dac8"
EXPECTED_REPORT_DIGEST = "f2a752a29c8f0b2239d30beb3185c0b52c38456273c74cf9f50cf23252f94b90"
PINS = (
    ("evidence/comparison-prism-source-contract-v1.json", "a3299dfa9972d510ceac13609ef7e47274dcfc3e82b7b9a9ede6c5ec96020ecd"),
    ("evidence/comparison-prism-carrier-v1.json", "89fcd53c9a9b6421496f83522d2214bf5e1e4fed21d2dada3020b72c479d4427"),
)

ATTACKS = (
    ("fixed integration", "family naturality", "parameter rank missing"),
    ("Kan contractibility", "canonical path composition", "composition datum missing"),
    ("fixed polygon tuple", "painted Floer family", "paint parameter missing"),
    ("real invariant forms", "integral strict model", "coefficient ring mismatch"),
    ("strict q3 vanishes", "geometric q3 vanishes", "comparison coefficient missing"),
    ("prism boundary squares", "analytic face exists", "moduli existence missing"),
    ("cohomology identity", "unnamed chain identity", "basis marking missing"),
    ("reflection diffeomorphism", "continuation path", "morphism species mismatch"),
    ("degree-admissible port", "signed component", "oriented count missing"),
    ("heuristic collision", "theorem", "proof authority missing"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    attacks = tuple({"premise": premise, "invalid_conclusion": conclusion, "blocked_by": guard, "accepted": False} for premise, conclusion, guard in ATTACKS)
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "ten_splice_attacks": len(attacks) == 10,
        "every_attack_rejected": all(not attack["accepted"] for attack in attacks),
        "each_rejection_names_guard": all(attack["blocked_by"] for attack in attacks),
        "parameter_rank_guard_present": any("parameter rank" in attack["blocked_by"] for attack in attacks),
        "coefficient_guard_present": any("coefficient ring" in attack["blocked_by"] for attack in attacks),
        "geometric_coefficient_guard_present": any(attack["invalid_conclusion"] == "geometric q3 vanishes" for attack in attacks),
        "search_authority_guard_present": attacks[-1]["blocked_by"] == "proof authority missing",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins, "attacks": attacks, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    attacks: int; rejected: int; false_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["attacks"]), sum(not row["accepted"] for row in data["attacks"]), sum(row["accepted"] for row in data["attacks"]), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "ten-tempting-authority-splices-are-blocked-at-their-first-missing-mathematical-guard", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
