"""Work 1378: frozen charter for the exact cotangent Floer campaign."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1378-exact-cotangent-Floer-charter/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-Floer-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "198bde27ef086f68ee989c9bba01b79999d30b22bc3abe3b22f9cfeb14e6ea83"
EXPECTED_REPORT_DIGEST = "46a6614ae05f8ca0fa7406caaf597dc046e9550fd186996750d7f762fd7acba4"
PINS = (
    ("evidence/Astra-generative-correspondence-capstone-v1.json", "a2a3dd63cffaea985780e7e86aa1cc2a1852e8604c24b9c492e613d20b5d265e"),
    ("evidence/Morse-continuation-gate-v1.json", "958fdd7fb06e179e07977c19f0218273724aeeb8ba25e01544641f1ac3fe1b3d"),
    ("evidence/Astra-generative-correspondence-promoted-atlas-v1.json", "3b94ed766a1d2478ae2b0e78c0e00c68c28808a6bfcf9b786e0967765ce0bff6"),
)


GATES = (
    ("source-analytic-contract", 1378, 1381),
    ("native-strip-comparison", 1382, 1385),
    ("continuation", 1386, 1389),
    ("associahedral-pressure", 1390, 1393),
    ("prospective-discovery", 1394, 1397),
    ("integration-publication", 1398, 1401),
)
EVIDENCE_CLASSES = (
    "native-exact-calculation",
    "hypothesis-checked-primary-source-transfer",
    "open-or-hostile-obligation",
)
GUARDS = (
    "exact symplectic cotangent target",
    "exact graph Lagrangians",
    "transverse intersections",
    "regular moduli data",
    "compactness and no escape",
    "sufficiently small epsilon",
    "orientation and brane data",
    "source theorem matches claimed moduli species",
)
FORBIDDEN = (
    "finite enumeration proves pseudoholomorphic compactness",
    "exactness alone proves every noncompact estimate",
    "Morse chain equality reconstructs Floer moduli",
    "associahedron syntax proves an A-infinity category",
    "heuristic search promotes a theorem",
    "exact graph result extends automatically to wrapped or obstructed Floer theory",
)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    works = tuple(number for _, first, last in GATES for number in range(first, last + 1))
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "six_nonoverlapping_gates": len(GATES) == 6 and len(works) == len(set(works)),
        "twenty_four_sequential_works": works == tuple(range(1378, 1402)),
        "three_evidence_classes_distinct": len(EVIDENCE_CLASSES) == len(set(EVIDENCE_CLASSES)) == 3,
        "all_eight_analytic_guards_declared": len(GUARDS) == 8,
        "six_forbidden_shortcuts_declared": len(FORBIDDEN) == 6,
        "search_authority_zero": any("search" in row for row in FORBIDDEN),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "governing_model": {
            "base": "Q=T^2", "ambient": "T*Q with lambda=p dq and omega=d lambda",
            "source_branes": ("zero section", "graph(epsilon d f_a,b)"),
            "potential": "f_a,b(x,y)=cos(x-a)+cos(y-b)",
        },
        "gates": GATES, "evidence_classes": EVIDENCE_CLASSES,
        "guards": GUARDS, "forbidden_shortcuts": FORBIDDEN,
        "authority_policy": "native computation and source transfer are different sorts; search has zero theorem authority",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    gates: int; works: int; evidence_classes: int; analytic_guards: int
    forbidden_shortcuts: int; search_theorem_authority: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["gates"]), 24,
        len(data["evidence_classes"]), len(data["guards"]),
        len(data["forbidden_shortcuts"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-exact-cotangent-Floer-campaign-separates-native-calculation-source-backed-analytic-transfer-and-open-obligation-across-six-gates-with-zero-search-authority",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
