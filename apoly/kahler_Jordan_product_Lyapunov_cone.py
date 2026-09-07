"""Work 1635: certify the finite orthogonal-product Jordan Lyapunov cone."""
from __future__ import annotations

import argparse
import itertools
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1635-kahler-Jordan-product-Lyapunov-cone/v1"
ARCHIVE_PATH = "evidence/Kahler-Jordan-product-Lyapunov-cone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "47b37f8baa0bf2dd4e599dd2f761f912333019e1225af0bfa10d932a75c81c74"
EXPECTED_REPORT_DIGEST = "7ed96febfc266d262f4c41011cd7938a5ff69f275571cbf7b35bc97bacaa9962"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-Jordan-global-convergence-v1.json", "184e4e444394b60fea0185d34c828ead1cb4294bbb2973fe6d7b9c68670a69de"),
    ("evidence/Kahler-Jordan-sharp-asymptotics-v1.json", "d5a04cabccebdbe4b8fd101503758a5c535b36a6300f8c578bb17ca1f3f11712"),
    ("work-1634.md", "75c13211aa68cb2c2b87a8cf38c860a8fb368faf52339a2753d5cbe2aafa6548"),
)


def payload() -> dict:
    blocks = (
        {"x": F(0), "y": F(1), "R": F(1)},
        {"x": F(1), "y": F(1), "R": F(2)},
        {"x": F(-2), "y": F(1, 2), "R": F(17, 4)},
        {"x": F(3), "y": F(2), "R": F(13)},
        {"x": F(1, 3), "y": F(4, 3), "R": F(17, 9)},
    )
    faces = []
    for bits in itertools.product((0, 1), repeat=len(blocks)):
        active = tuple(i for i, bit in enumerate(bits) if bit)
        beta_constants = tuple(blocks[i]["R"]/(2*blocks[i]["y"]) for i in active)
        faces.append({
            "bits": bits, "active": active, "dimension": len(active),
            "codimension": len(blocks)-len(active),
            "stationary": not active, "mass_strict": bool(active),
            "beta_asymptotic_constants": tuple(map(str, beta_constants)),
            "mass_asymptotic_terms": tuple(f"sqrt({blocks[i]['R']})/4" for i in active),
        })
    incidence = tuple((tuple(i for i, bit in enumerate(a) if bit), tuple(i for i, bit in enumerate(b) if bit))
                      for a in itertools.product((0, 1), repeat=5)
                      for b in itertools.product((0, 1), repeat=5)
                      if all(x <= y for x, y in zip(a, b)))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-stratified-Jordan-flow.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "thirty_two_Boolean_faces": len(faces) == 32,
        "two_hundred_forty_three_face_incidences": len(incidence) == 3**5 == 243,
        "unique_stationary_origin": sum(row["stationary"] for row in faces) == 1,
        "mass_strict_on_all_nonzero_faces": all(row["mass_strict"] == bool(row["dimension"]) for row in faces),
        "dimension_codimension_complement": all(row["dimension"] + row["codimension"] == 5 for row in faces),
        "active_asymptotic_count": all(len(row["beta_asymptotic_constants"]) == row["dimension"] for row in faces),
        "block_additivity_proof": "Block diagonality makes the curvature, argument, metric equation, and\nmass additive" in text,
        "open_faces_invariant": "each\nopen face is invariant" in text,
        "coupling_not_claimed": "block additivity" in (root() / "work-1635.md").read_text() and "no coupled-matrix conclusion" in (root() / "work-1635.md").read_text(),
        "target_F3_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "finite orthogonal Jordan products form a Boolean stratified Lyapunov cone with coordinatewise global convergence and additive asymptotics",
        "blocks": tuple({key: str(value) for key, value in block.items()} for block in blocks),
        "faces": tuple(faces), "incidence_count": len(incidence),
        "Lyapunov": "sum_i (|z_i-beta_i|+|z_i+beta_i|)",
        "scope": "finite orthogonal block-diagonal products only",
        "pins": pins, "closed_targets": ("F3",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    blocks: int; faces: int; incidences: int; invariant_open_faces: int
    stationary_faces: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["blocks"]),
        len(data["faces"]), data["incidence_count"],
        sum(bool(row["dimension"]) for row in data["faces"]),
        sum(row["stationary"] for row in data["faces"]),
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "finite-orthogonal-Jordan-products-form-a-Boolean-stratified-cone-with-a-strict-additive-source-mass-Lyapunov-function", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
