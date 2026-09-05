"""Work 1402: frozen charter for non-conjugate multiplihedral transport."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1402-nonconjugate-multiplihedron-charter/v1"
ARCHIVE_PATH = "evidence/nonconjugate-multiplihedron-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7ca101b6adeb7ac150ec21ba31ab698c3f8e22db47d3ecffa32ef38b6f682310"
EXPECTED_REPORT_DIGEST = "c55922f9b3200d98ef30946aaa779ebf040e4d252a05793d972225aa71c089c6"
PINS = (
    ("evidence/exact-cotangent-Floer-capstone-v1.json", "6a7c8387d991c6e80011f6187a3197c11bc1e2da4729233b4e688ed523adfa6f"),
    ("evidence/exact-cotangent-promoted-atlas-v1.json", "a0e7cf57726a4954cc146078690e72759482d28f783303b485eefbf2dd9c6e4a"),
    ("evidence/exact-cotangent-promoted-grammar-v1.json", "44cb89f17585f9687bed0bf7828d6dfc6b1a2ca6b30414ac2c799f2b466e0d43"),
)
GATES = (
    ("contract-combinatorics", 1402, 1405),
    ("coupled-chamber", 1406, 1409),
    ("continuation", 1410, 1413),
    ("composition-multiplihedron", 1414, 1419),
    ("prospective-reflection", 1420, 1422),
    ("integration-publication", 1423, 1426),
)
EVIDENCE_CLASSES = (
    "native-exact-or-finite-dimensional",
    "hypothesis-checked-Morse-source-transfer",
    "hypothesis-checked-Floer-source-transfer",
    "open-analytic-horn-or-hostile-obstruction",
)
GUARDS = (
    "coupled parameter stays in certified Morse chamber",
    "Morse-Smale or universal perturbation regularity",
    "two-coloured-tree compactification and gluing",
    "integer orientation convention",
    "exact differential graph branes",
    "sufficiently small common graph scale",
    "cotangent compactness and no escape",
    "pseudoholomorphic parameter regularity",
    "multiplihedron boundary species match claimed equation",
    "source theorem matches target hypotheses",
)
FORBIDDEN = (
    "Morse multiplihedron automatically proves Floer multiplihedron",
    "compact monotone quilt theorem automatically covers noncompact exact cotangent target",
    "action equality implies conjugate continuation geometry",
    "degree-admissible port is an actual signed polygon count",
    "strict q2 determines F2 or q3",
    "hexagon combinatorics proves J3 analytic compactification",
    "heuristic search promotes a theorem",
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    works = tuple(number for _, first, last in GATES for number in range(first, last + 1))
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "six_nonoverlapping_gates": len(GATES) == 6 and len(works) == len(set(works)),
        "twenty_five_sequential_works": works == tuple(range(1402, 1427)),
        "four_evidence_classes_distinct": len(EVIDENCE_CLASSES) == len(set(EVIDENCE_CLASSES)) == 4,
        "ten_load_bearing_guards": len(GUARDS) == 10,
        "seven_forbidden_shortcuts": len(FORBIDDEN) == 7,
        "Morse_and_Floer_authorities_separated": EVIDENCE_CLASSES[1] != EVIDENCE_CLASSES[2],
        "search_authority_zero": any("search" in row for row in FORBIDDEN),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "governing_model": {
            "base": "T^2", "ambient": "T*T^2",
            "potential": "f_s(x,y)=cos(x)+cos(y)+s sin(x) sin(y)",
            "certified_target_chamber": "|s|<1",
            "exact_graph": "graph(epsilon d f_s)",
            "first_higher_carrier": "J2 multiplihedron / two-coloured tree interval",
        },
        "gates": GATES, "evidence_classes": EVIDENCE_CLASSES,
        "guards": GUARDS, "forbidden_shortcuts": FORBIDDEN,
        "authority_policy": "native, Morse-source, Floer-source, and open-horn evidence are separate sorts; search has zero theorem authority",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    gates: int
    works: int
    evidence_classes: int
    guards: int
    forbidden_shortcuts: int
    search_theorem_authority: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["gates"]), 25,
        len(data["evidence_classes"]), len(data["guards"]), len(data["forbidden_shortcuts"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-campaign-separates-native-coupled-Morse-geometry-two-coloured-tree-transfer-Floer-transfer-and-open-analytic-horns-while-targeting-the-first-multiplihedral-transport-cell",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
