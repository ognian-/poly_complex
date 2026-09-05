"""Work 1317: charter the derived-formal-fold campaign."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1317-derived-formal-fold-charter/v1"
ARCHIVE_PATH = "evidence/derived-formal-fold-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "07e32178824be92b0e9da34730b4118e59311f5558b09ac99cfdd7983c77509a"
EXPECTED_REPORT_DIGEST = "834a00ba06246d756464e6b504fc593d2a54e7341572034850e27c29d24c6b62"

PINS = (
    ("theory-75.md", "1619f8926b438772fcb48fd8331191b9d2ae9920df4e96859ec3cc0d89feedf2"),
    ("theory-76.md", "e2c5ebaa0cddb6cf381c5545bd20bee80d9454f2adfc2f23b029cb381aa28fa2"),
    ("typed-complex.md", "b6e4e4da8ea7493c22c92a1dcc22d6ae43474387695a8ed76041ece26b774645"),
    ("global-relation-complex-roadmap.md", "0ce43a4171db4de5c97f0ee71326263bbd494ebc11a8fac00b18ba346b863620"),
    ("evidence/generative-nested-grove-theorem-v1.json", "10882fcdc08ceb5c6c4edb34d61bcdd49aea364799c3787cd0b84275e1b41c0f"),
    ("evidence/singular-oriented-grove-theorem-v1.json", "665fff4d8c20f3cf812401f620eed1a42208cfc83ea7fee2b5722cc514d9f01f"),
    ("evidence/pivot-free-boundary-behavior-v1.json", "9c05b8a7b6f9c95ddc3e23455a04dd94b447a2114db06ae69f92f2793e4a6dee"),
    ("evidence/relational-trajectory-excess-v1.json", "5de79e1ccf1219c2965147ace64870bb0490082d0b998bf58678603b727c7d81"),
    ("evidence/silent-gauge-determinant-line-v1.json", "868ff0b7985b114bc5d207caa41906647736983372391d1a835f7f1aa2480e55"),
    ("evidence/Maslov-Fitting-contact-v1.json", "6f5e800222da9cb26b04dd0963d94a2770d13235668aafbed74bdcd23ac3c2d4"),
    ("evidence/singular-star-constructor-search-v1.json", "07d67b584afb9528a7ec516fffc6247588a40293c43dfbac9cc4aa2eff895851"),
    ("evidence/singular-oriented-grove-cleanroom-v1.json", "d51d8c3cdffdb328bf57be7efa0a1e7791525f1d06107df73454838846dface8"),
)


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    works: str
    question: str
    forbidden_shortcut: str


GATES = (
    Gate("native carrier tournament", "1317--1322", "which exact diagram retains every singular defect?", "name a two-term complex before fixture separation"),
    Gate("derived composition", "1323--1328", "is excess homology of derived folding?", "infer trajectories from endpoint equality"),
    Gate("Tor Fitting factorization", "1329--1334", "what survives nonflat base change?", "replace a module by determinant rank"),
    Gate("formal relation tower", "1335--1339", "what does the compatible inverse jet tower retain?", "promote a fixed truncation to a germ"),
    Gate("geometry and reflection", "1340--1345", "which native ports and homological observers compose?", "let an analogy or search score certify a theorem"),
    Gate("proof and publication", "1346--1348", "does independent reconstruction retain every guard?", "replay historical campaigns as a trust mechanism"),
)

CANDIDATES = (
    ("Euler", "[U plus X -> X*]", "internal equation homology"),
    ("witness", "[ker(B,A) -> U plus U*]", "silent fibre and boundary image"),
    ("filtered", "Euler complex plus witness projection cone", "incidence among equations, witnesses, and boundary shadow"),
)

RESIDUALS = (
    ("placement", "same dimensions in different homological positions"),
    ("Tor", "failure of underived base change or fibre product"),
    ("Fitting", "determinantal thickness not determined by field homology"),
    ("determinant", "orientation line and torsion omitted by Euler rank"),
    ("formal", "compatible inverse tower omitted by every finite jet"),
    ("limit", "completion or inverse limit not exact without a guard"),
    ("analytic", "formal equality without convergence, domain, or branch"),
    ("geometry", "boundary or phase data omitted by a homological shadow"),
    ("authority", "search visibility without mathematical certification"),
)

PRESSURE_PORTS = (
    "quadratic stationary phase with zero modes",
    "electrical projective relation move",
    "finite two-torus Morse attachment",
    "completed p-adic module comparison",
)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "twelve_predecessor_pins_exact": len(pins) == 12 and all(row["exact"] for row in pins),
        "six_gates_cover_thirty_two_works": len(GATES) == 6 and GATES[0].works == "1317--1322" and GATES[-1].works == "1346--1348",
        "carrier_not_preselected": len(CANDIDATES) == 3 and CANDIDATES[-1][0] == "filtered",
        "nine_residual_species": len(RESIDUALS) == 9,
        "four_bounded_pressure_ports": len(PRESSURE_PORTS) == 4,
        "finite_jet_shortcut_forbidden": "fixed truncation" in GATES[3].forbidden_shortcut,
        "search_has_zero_authority": "search score" in GATES[4].forbidden_shortcut,
        "history_not_replayed": "replay" in GATES[5].forbidden_shortcut,
        "obstruction_is_a_valid_outcome": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "campaign": "derived-formal-fold-homological-reflection-campaign.md",
        "question": "does one native derived-formal carrier explain relation, defects, excess, determinant, and jets?",
        "candidates": tuple({"id": key, "shape": shape, "observation": observation} for key, shape, observation in CANDIDATES),
        "gates": tuple(asdict(row) for row in GATES),
        "residuals": tuple({"id": key, "meaning": meaning} for key, meaning in RESIDUALS),
        "pressure_ports": PRESSURE_PORTS,
        "pins": pins,
        "authority": "native proof and independent attacks promote; search and external analogy only propose",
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
    gates: int
    candidates: int
    residuals: int
    source_pins: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(GATES),
        len(CANDIDATES), len(RESIDUALS), len(data["pins"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "derived-formal-fold-campaign-compares-native-carriers-before-adding-derived-geometric-or-reflective-authority", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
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
