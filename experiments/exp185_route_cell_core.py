#!/usr/bin/env python3
"""Experiment 185: Work-170 tokenized route-cell release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp185 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import operation_fold as of  # noqa: E402
from apoly import route_cell_core as work  # noqa: E402
from apoly import route_cell_core_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/route_cell_core.py":
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
    "apoly/route_cell_core_review.py":
        "44b7addf376726c3fd8509bf7735e3b26b401f0354087121ad295a2d80d4227c",
    "env-lean/EnvLean/RouteCellCore.lean":
        "2fc5ccb61d332de9cc5693de4c823ec90ee4c430085196ac7aacc93a4a99e11c",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def git(*arguments: str) -> tuple[int, str]:
    result = subprocess.run(
        ("git", *arguments), cwd=ROOT, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=False,
    )
    return result.returncode, result.stdout.strip()


section("A. Frozen Work-170 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production report verifies", work.verify_work170_route_cell_core_report(report))
check("A identifier is exact", report.identifier == work.WORK170_IDENTIFIER)
check("A digest is frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A work report exists", (ROOT / "work-170.md").is_file())
code, _output = git(
    "merge-base", "--is-ancestor",
    "30bd97493b7350a175720f8e90bdfea7e151d064", "HEAD",
)
check("A HEAD descends from Work 169", code == 0)


section("B. Generic Boolean route laws")
check("B dimensions zero through four", tuple(row.dimension for row in report.generic_censuses)
      == (0, 1, 2, 3, 4))
check("B corner counts are powers of two", tuple(row.corner_count
      for row in report.generic_censuses) == (1, 2, 4, 8, 16))
check("B route counts are factorial", tuple(row.route_count
      for row in report.generic_censuses) == (1, 1, 2, 6, 24))
check("B route sections all invert", all(row.route_section_failures == 0
      for row in report.generic_censuses))
check("B all endpoints are full corners", all(row.endpoint_failures == 0
      for row in report.generic_censuses))
check("B all face restrictions agree", all(row.face_corner_failures == 0
      for row in report.generic_censuses))
check("B all axis reorderings transport routes", all(row.symmetry_route_failures == 0
      for row in report.generic_censuses))
check("B generic totals are exact", (report.generic_corner_count,
      report.generic_route_count) == (31, 34))
check("B permutation-route bijection is checked",
      report.permutation_route_bijection_checked)
check("B route-section law is checked", report.route_section_law_checked)
check("B endpoint law is checked", report.endpoint_law_checked)
check("B face law is checked", report.face_restriction_law_checked)
check("B symmetry law is checked", report.axis_symmetry_law_checked)


section("C. Literal Work-159 factor carrier")
factor = report.factor
check("C factor carrier is constructed", factor.actual_factor_carrier_constructed)
check("C Work-144 Q4 was not reused", not factor.work144_q4_reused_as_carrier)
check("C four seed defects are nonzero", factor.seed_defects == (1, 2, 1, 2))
check("C factor has sixteen distinct states", factor.corner_count
      == factor.distinct_state_count == 16)
check("C factor has twenty-four route tokens", factor.route_count
      == factor.distinct_route_token_count == 24)
check("C displayed factor routes remain distinct", factor.distinct_displayed_path_count == 24)
check("C one endpoint and one release", factor.endpoint_state_count
      == factor.endpoint_release_count == 1)
check("C every correction edge is literal", factor.correction_edge_checks == 32
      and factor.correction_edge_failures == 0)
check("C every correction preserves release", factor.release_preservation_checks == 32
      and factor.release_preservation_failures == 0)
check("C full endpoint is the zero section", factor.zero_section_checks == 4
      and factor.zero_section_failures == 0)
check("C all factor faces retain corners", factor.face_corner_checks == 64
      and factor.face_corner_failures == 0)
check("C all factor reorders transport routes", factor.symmetry_route_checks == 576
      and factor.symmetry_route_failures == 0)


section("D. Work-138 occurrence cells")
check("D arities one through four", tuple(row.m for row in report.occurrence)
      == (1, 2, 3, 4))
check("D chain ranks are retained", tuple(row.chain_ranks for row in report.occurrence)
      == ((1,), (2, 1), (5, 6, 3), (15, 31, 33, 16)))
check("D route-cell counts are exact", tuple(row.route_cell_count
      for row in report.occurrence) == (1, 3, 14, 95))
check("D corner occurrence counts are exact", tuple(row.corner_occurrence_count
      for row in report.occurrence) == (1, 4, 29, 337))
check("D route occurrence counts are exact", tuple(row.route_occurrence_count
      for row in report.occurrence) == (1, 3, 17, 208))
check("D all source cells are Boolean", all(row.boolean_source_cells_retained
      for row in report.occurrence))
check("D every source root token is retained", all(row.root_token_count
      == row.route_cell_count for row in report.occurrence))
check("D every route token is retained", all(row.route_token_count
      == row.route_occurrence_count for row in report.occurrence))
check("D every route section inverts", all(row.route_section_failures == 0
      for row in report.occurrence))
check("D every route has the native endpoint", all(row.endpoint_failures == 0
      for row in report.occurrence))
check("D 748 native face corners are checked", sum(row.native_face_corner_checks
      for row in report.occurrence) == 748)
check("D every native face corner agrees", all(row.native_face_corner_failures == 0
      for row in report.occurrence))
check("D aggregate source cells are exact", report.occurrence_cell_count == 113)
check("D aggregate corners are exact", report.occurrence_corner_occurrence_count == 371)
check("D aggregate routes are exact", report.occurrence_route_occurrence_count == 229)


section("E. Token control and frozen boundary")
token = report.token_control
check("E four corner tokens survive three states", (token.corner_occurrence_count,
      token.displayed_state_count) == (4, 3))
check("E two route tokens survive one displayed path", (token.route_token_count,
      token.displayed_path_count) == (2, 1))
check("E equal displayed paths remain distinct",
      token.equal_displayed_paths_retained_as_distinct_routes)
check("E equal displayed states remain distinct",
      token.equal_displayed_states_retained_as_distinct_corners)
check("E no permutohedral cell is supplied",
      report.supplied_permutohedral_comparison_cell_count == 0)
check("E no staircase chain is supplied", report.supplied_staircase_chain_count == 0)
check("E no predecessor experiment was replayed",
      report.predecessor_experiment_replay_count == 0)
check("E six scoped claims", len(report.promoted_claims) == 6)
check("E twelve nonclaims", len(report.retained_nonclaims) == 12)
check("E global law census is clean", report.total_law_checks == 3503
      and report.total_law_failures == 0)


section("F. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("F clean review verifies", review.verify_clean_room_review(clean))
check("F clean phase did not import production", not clean.production_imported)
check("F clean digest is frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("F combined review verifies", review.verify_work170_route_core_review(combined))
check("F twenty projections agree", combined.comparison_count == 20
      and combined.comparison_failures == 0)
check("F all production attacks replay", combined.production_attack_count == 12
      and combined.production_attack_failures == 0)
check("F public digest is frozen", combined.public_digest == review.EXPECTED_PUBLIC_DIGEST)
check("F combined digest is frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)
check("F clean face count is independent and exact", clean.occurrence_face_checks == 748)
check("F clean review claims no global ontology", not clean.global_route_ontology_claimed)


section("G. Focused formal compilation")
lean_path = ROOT / "env-lean/EnvLean/RouteCellCore.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G Lean source has no proof escape", not escape.search(lean_source))
check("G all twelve formal anchors are present", all(
      name.rsplit(".", 1)[-1] in lean_source for name in report.formal_declarations))
check("G root module imports the formal core",
      "import EnvLean.RouteCellCore" in (ROOT / "env-lean/EnvLean.lean").read_text())
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work170-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/RouteCellCore.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {
        **os.environ, "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )), str(lean_bin / "lean"), "-DwarningAsError=true", "-o",
        str(output), str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=False,
    )
    check("G Lean module compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)


section("H. No-replay and document boundary")
production_source = (ROOT / "apoly/route_cell_core.py").read_text()
review_source = (ROOT / "apoly/route_cell_core_review.py").read_text()
document = (ROOT / "work-170.md").read_text()
check("H production imports no experiment", "experiments" not in production_source)
check("H production executes no subprocess", "subprocess" not in production_source)
check("H review clean code imports no production at module scope",
      "from . import route_cell_core as work" not in review_source.split(
          "def review_public_artifacts", 1)[0])
check("H report names tokenized Boolean cells", "tokenized Boolean" in document)
check("H report names literal factor Q4", "literal factor-normalization" in document)
check("H report retains occurrence P4", r"\(P_4\)" in document)
check("H report states no predecessor replay", "No predecessor experiment is replayed" in document)
check("H report points to Work 171", "Work 171" in document)


section("I. Focused mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), start=1):
    attack(f"I production rejects attack {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"I review rejects {label}", rejected)
attack("I rejects corrupted report seal", not work.verify_work170_route_cell_core_report(
    replace(report, digest="0" * 64)))


section("J. Release summary")
check("J all focused attacks were rejected", ATTACK_PASS == 20, ATTACK_PASS)
check("J no check failed before summary", FAIL == 0, FAIL)
print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
raise SystemExit(1 if FAIL else 0)
