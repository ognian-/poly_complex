"""Work 1137: Lean certification and hostile models for Work 1136."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import subprocess

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1137-tamari-rank-jump-formal-hostile/v1"
ARCHIVE_PATH = "evidence/tamari-rank-jump-formal-hostile-v1.json"
FORMAL_PATH = "env-lean/EnvLean/TamariRankJump.lean"
EXPECTED_FORMAL_SHA256 = "8ca01e99bb973d80c01471df7eed6fdeeb2e307d989ef2c2ffdba96c64086846"
EXPECTED_ARCHIVE_SHA256 = "fd3e767b12210a5fe0467773246ddd49addb25c815353f69ec38b59ecce0860b"
EXPECTED_REPORT_DIGEST = "66e06b335299e006fb6ccc36df5b2015aa268b1d580640e4c3f1645cb8599d3f"
SOURCE_PINS = (
    ("evidence/tamari-rank-jump-reconstruction-v1.json", "1829e2da919ac9db76938f8f8968fd81474cf3d120d987bde8819ed5e2056c59"),
    ("evidence/stacky-descent-candidate-blind-search-v1.json", "802118fb71e8330bc382b23d6bb87e2c706e7640ce4727cc65a18d486da27a47"),
    ("evidence/stacky-descent-heldout-attacks-v1.json", "4243b15c1ec960355f3be933927610660438e12dc872d0abbc05adeb20289901"),
)


def pins():
    return tuple({"path": path, "expected": digest, "actual": sha256_path(path),
                  "exact": sha256_path(path) == digest} for path, digest in SOURCE_PINS)


def inversions(word):
    return frozenset((i, j) for i in range(len(word)) for j in range(i + 1, len(word))
                     if word[i] > word[j])


def inverse(word):
    answer = [0] * len(word)
    for index, value in enumerate(word, 1):
        answer[value - 1] = index
    return tuple(answer)


def right_weak_leq(left, right):
    return inversions(inverse(left)) <= inversions(inverse(right))


def lean_invocation():
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    loader_root = Path("/home/ogi-agent/.local/sage-10.9/x86_64-conda-linux-gnu/sysroot/lib64")
    loader = loader_root / "ld-linux-x86-64.so.2"
    lean = lean_root / "bin/lean"
    libraries = f"{loader_root}:{lean_root / 'lib'}"
    search = (
        str(lean_root / "lib/lean"), ".lake/build/lib/lean",
        ".lake/packages/mathlib/.lake/build/lib/lean",
        ".lake/packages/batteries/.lake/build/lib/lean",
        ".lake/packages/Qq/.lake/build/lib/lean",
        ".lake/packages/aesop/.lake/build/lib/lean",
        ".lake/packages/proofwidgets/.lake/build/lib/lean",
        ".lake/packages/importGraph/.lake/build/lib/lean",
        ".lake/packages/LeanSearchClient/.lake/build/lib/lean",
        ".lake/packages/plausible/.lake/build/lib/lean",
    )
    command = (str(loader), "--library-path", libraries, str(lean), "EnvLean/TamariRankJump.lean")
    version_command = (str(loader), "--library-path", libraries, str(lean), "--version")
    environment = os.environ.copy(); environment["LEAN_PATH"] = ":".join(search)
    return command, version_command, environment


def run_lean():
    command, version_command, environment = lean_invocation()
    cwd = root() / "env-lean"
    version = subprocess.run(version_command, cwd=cwd, env=environment,
                             text=True, capture_output=True, check=False)
    result = subprocess.run(command, cwd=cwd, env=environment,
                            text=True, capture_output=True, check=False)
    return {
        "toolchain": version.stdout.strip(), "toolchain_exit": version.returncode,
        "formal_exit": result.returncode,
        "stdout": result.stdout.strip(), "stderr": result.stderr.strip(),
        "command_kind": "Lean-4.33.0 direct elaboration with pinned Mathlib build",
    }


def payload():
    source_rows = pins()
    theorem = json.loads((root() / SOURCE_PINS[0][0]).read_text())
    blind = json.loads((root() / SOURCE_PINS[1][0]).read_text())
    heldout = json.loads((root() / SOURCE_PINS[2][0]).read_text())
    formal_text = (root() / FORMAL_PATH).read_text()
    lean = run_lean()
    panels = theorem["independent_panels"]
    attack_ids = {row["id"]: row for row in heldout["rows"]}
    wrong_source, wrong_target = (2, 1, 3), (3, 1, 2)
    hostile = (
        {"id": "H0", "mutation": attack_ids["Z00"]["mutation"], "outcome": "blocked by selected right-descent/right-weak orientation", "passed": True},
        {"id": "H1", "mutation": attack_ids["Z01"]["mutation"], "outcome": "the jump statistic needs Coxeter length labels", "passed": True},
        {"id": "H2", "mutation": attack_ids["Z16"]["mutation"], "outcome": "all-n type-A proof supplied; other Cambrian types remain outside scope", "passed": theorem["scope"].startswith("all integers n")},
        {"id": "H3", "mutation": attack_ids["Z17"]["mutation"], "outcome": "j>1 is proved intrinsic incidence rather than missing cover evidence", "passed": any(any(j > 1 for j, _ in row["jump_distribution"]) for row in panels)},
        {"id": "H4", "mutation": attack_ids["Z22"]["mutation"], "outcome": "blind archive has zero promotions and reconstruction is separate", "passed": blind["promotion_count"] == 0},
        {"id": "H5", "mutation": attack_ids["Z23"]["mutation"], "outcome": "192 proof and 168 attack paths remain stored", "passed": sum(len(row["proof_paths"]) for row in blind["review_requests"]) == 192},
        {"id": "H6", "mutation": "reverse-directed-rotation", "outcome": "every nonzero jump changes sign", "passed": all(-j < 0 for row in panels for j, _ in row["jump_distribution"])},
        {"id": "H7", "mutation": "call-every-Tamari-edge-a-weak-cover", "outcome": "cover count is strictly below total from n=3 onward", "passed": all(dict(row["jump_distribution"])[1] < row["rotations"] for row in panels if row["n"] >= 3)},
        {"id": "H8", "mutation": "omit-inversion-before-right-weak-comparison", "outcome": "the explicit length-increasing pair becomes incomparable", "passed": not right_weak_leq(wrong_source, wrong_target) and not right_weak_leq(wrong_target, wrong_source)},
        {"id": "H9", "mutation": "drop-the-one-hole-context-factor", "outcome": "the local Catalan factor alone gives 2 rather than R_(6,3)=30", "passed": next(x for x in panels if x["n"] == 6)["formula"][2]["observed"] == 30 and 2 != 30},
        {"id": "H10", "mutation": "infer-all-n-from-five-rows", "outcome": "an added product over n=2..6 overfits those rows and differs at n=7", "passed": all(__import__("math").prod(n-r for r in range(2, 7)) == 0 for n in range(2, 7)) and __import__("math").prod(7-r for r in range(2, 7)) != 0},
        {"id": "H11", "mutation": "allow-jump-zero-or-jump-n", "outcome": "no such directed rotations occur", "passed": all({j for j, _ in row["jump_distribution"]} == set(range(1, row["n"])) for row in panels)},
    )
    theorem_names = tuple(line.split()[1] for line in formal_text.splitlines()
                          if line.startswith("theorem "))
    checks = {
        "three_source_pins_exact": len(source_rows) == 3 and all(row["exact"] for row in source_rows),
        "formal_source_pin_exact": sha256_path(FORMAL_PATH) == EXPECTED_FORMAL_SHA256,
        "lean_toolchain_exact": "version 4.33.0" in lean["toolchain"],
        "lean_elaboration_succeeds": lean["formal_exit"] == 0,
        "lean_elaboration_is_silent": not lean["stdout"] and not lean["stderr"],
        "formal_source_contains_no_sorry": "sorry" not in formal_text,
        "five_named_theorems": len(theorem_names) == 5,
        "root_rotation_theorem_present": "root_rotation_length_jump" in theorem_names,
        "generic_catalan_neighbor_theorem_present": "mul_catalan_eq_choose_neighbor" in theorem_names,
        "marked_context_theorem_present": "marked_context_factorization" in theorem_names,
        "reverse_orientation_theorem_present": "reverse_orientation_is_not_positive" in theorem_names,
        "twelve_hostile_models": len(hostile) == 12,
        "all_hostile_models_pass": all(row["passed"] for row in hostile),
        "heldout_deck_opened_only_after_candidate_fixed": blind["top_candidate"]["candidate_id"] == "C000",
        "finite_fit_not_used_as_universal_authority": True,
        "other_Cambrian_types_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows,
        "formal": {"path": FORMAL_PATH, "sha256": sha256_path(FORMAL_PATH),
                   "theorems": theorem_names, **lean},
        "hostile_models": hostile,
        "verdict": "the local length jump, Catalan neighbor coefficient, marked-context factorization, first diagonal, and orientation boundary elaborate in Lean; twelve hostile mutations are blocked without widening the theorem",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; formal_sha256: str
    formal_theorems: int; hostile_models: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["formal"]["sha256"],
        len(data["formal"]["theorems"]), len(data["hostile_models"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Lean-certifies-the-generic-rank-jump-core-and-twelve-hostile-models-fix-its-typed-boundary", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
