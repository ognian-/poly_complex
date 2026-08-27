#!/usr/bin/env python3
"""Experiment 161: Work-146 typed-defect-ladder release gate."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp161 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP161_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP161_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(scientific_root / "lib"),
        )), str(python), str(Path(__file__).resolve())),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import typed_defect_ladder as work  # noqa: E402
from apoly import typed_defect_ladder_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/typed_defect_ladder.py":
        "6239d7922790487868bcf66b1785f2adf509a0670ac22f7b8d388a187a0c5582",
    "apoly/typed_defect_ladder_review.py":
        "b3959ab67c5c69697d8e53ea61b9bd3b4fbf541ae1ec717cb532047534d17656",
    "env-lean/EnvLean/TypedDefectLadder.lean":
        "d0346b2bc1c633e99915674bf4c665eabcbb92ef826a2d555f9e195748296759",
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


section("A. Frozen Work-146 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production verifies with direct source pins",
      work.verify_work146_typed_defect_ladder_report(
          report, replay_sources=True, require_frozen_digest=True,
      ))
check("A report digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST
          == "432fc251102ebc94b67932ed1a5ce8b0f22a9a14f60f0159f0fecaf118b58549",
      report.digest)
check("A Work132 and Works135--145 are pinned",
      tuple(row.work for row in report.source_pins)
          == (132, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145))
check("A twelve focused production attacks are declared",
      len(work.focused_attacks(report)) == 12)


section("B. Branched typed screen")

check("B screen is not promoted to a rank or ontology",
      not report.screen_is_rank and not report.global_cocycle_claimed)
check("B no common statistical population is invented",
      not report.common_population and not report.correlation_computed)
check("B six type signatures stay separate",
      tuple(row.identifier for row in report.type_signatures) == (
          "integral-chain", "work2-xor", "v4-additive", "safe-real-eml",
          "direct-five", "etp-one-magma",
      ))
status_census = Counter(row.status.value for row in report.coefficient_compatibilities)
check("B compatibility statuses retain maps, cospans, and absences",
      status_census == Counter({
          "identity-map": 1, "explicit-map": 1,
          "semantic-cospan-only": 1, "absent": 2,
      }), status_census)
compatibility = {row.identifier: row for row in report.coefficient_compatibilities}
check("B Work2/v4 and ETP/circuit maps remain absent",
      compatibility["work2-v4-absent"].map_name is None
      and compatibility["etp-circuit-absent"].map_name is None)
check("B EML/direct-five is only a semantic cospan",
      compatibility["eml-direct5-semantic-cospan"].map_name is None)
check("B structural spine has six evidence-bearing stages",
      report.structural_spine == (
          "typed occurrence", "history/path", "joint display",
          "supplied filler", "integral chain data",
          "comparison-map kernel/cokernel",
      ))
check("B four side branches remain orthogonal",
      report.orthogonal_branches == (
          "factorization/representation", "jet/domain",
          "Hodge/metric/curvature", "coefficient compatibility",
      ))
branch_census = Counter(row.branch.value for row in report.rungs)
check("B ten diagnostic rungs have a branched census",
      tuple(row.number for row in report.rungs) == tuple(range(1, 11))
      and branch_census == Counter({
          "structural-spine": 4, "representation": 2,
          "differential": 2, "metric": 1, "type-gate": 1,
      }), branch_census)
check("B nonclaims are first-class release data",
      len(report.retained_nonclaims) == 15)


section("C. Exact colored-to-neutral connecting obstruction")

literal = report.literal_maps[0]
witness = report.connecting_witnesses[0]
check("C literal degree maps are a surjective chain map",
      literal.identifier == "work144-colored-to-neutral"
      and literal.is_chain_map and literal.degreewise_surjective)
check("C the map is neither injective nor cycle-reflecting",
      not literal.degreewise_injective and not literal.cycle_reflecting
      and literal.homology_kernel_ranks == (0, 2, 0))
check("C degree matrix shapes are exact",
      tuple((len(matrix), len(matrix[0])) for matrix in literal.degree_matrices)
          == ((5, 5), (6, 9), (3, 3)))
check("C neutral top cycle and chosen lift are q=(1,-1,1)",
      witness.target_cycle == witness.chosen_lift == (1, -1, 1))
check("C q has a nonzero colored boundary",
      witness.lift_boundary
          == (1, -1, -1, 1, 1, -1, 0, 0, 0))
check("C forgetting kills precisely that boundary",
      witness.target_boundary == (0,) * 6
      and witness.forgotten_lift_boundary == (0,) * 6)
check("C kernel is saturated on A,B,C",
      witness.kernel_chain_ranks == (0, 3, 0)
      and witness.kernel_homology_free_ranks == (0, 3, 0)
      and witness.kernel_basis_coordinates == (1, -1, 1))
check("C connecting map is primitive and injective",
      witness.connecting_smith == (1,)
      and witness.connecting_injective
      and witness.connecting_cokernel_free_rank == 2)
check("C source and target H2 expose failure to lift",
      (witness.source_h2_free_rank, witness.target_h2_free_rank) == (0, 1)
      and literal.homology_cokernel_ranks == (0, 0, 1))
control = {row.identifier: row for row in report.controls}[
    "colored-neutral-short-exact-control"
]
check("C all eight literal matrix checks pass",
      len(control.exact_checks) == 8
      and all(value for _label, value in control.exact_checks))
check("C exact rank and homology profile is retained",
      control.matrix_ranks == (4, 3, 4, 2, 5, 6, 3)
      and control.homology_free_ranks == (1, 2, 0, 1, 0, 1))


section("D. Integral saturation and opposite map defects")

saturations = {row.identifier: row for row in report.saturation_witnesses}
check("D zero, unit, and doubled attachments have exact Smith data",
      tuple((saturations[name].rational_rank,
             saturations[name].smith_factors,
             saturations[name].cokernel_free_rank,
             saturations[name].cokernel_torsion,
             saturations[name].primitive)
            for name in ("zero-shell", "unit-shell", "doubled-shell")) == (
          (0, (), 1, (), False),
          (1, (1,), 0, (), True),
          (1, (2,), 0, (2,), False),
      ))
check("D Work144 connecting column is primitive",
      saturations["work144-connecting-vector"].matrix
          == ((1,), (-1,), (1,))
      and saturations["work144-connecting-vector"].smith_factors == (1,)
      and saturations["work144-connecting-vector"].cokernel_free_rank == 2
      and saturations["work144-connecting-vector"].primitive)
profiles = {row.identifier: row for row in report.homology_profiles}
check("D Work139 records source-H2 annihilation",
      profiles["work139-native-to-cech"].homology_free_ranks == (1, 0, 21)
      and profiles["work139-native-to-cech"].defect_direction
          == "source-H2-annihilated")
check("D Work144 records target-H2 failure to lift",
      profiles["work144-colored-to-neutral"].homology_free_ranks == (1, 2, 0)
      and profiles["work144-colored-to-neutral"].defect_direction
          == "target-H2-not-lifted")


section("E. Supplied filler and matched counterpairs")

open_diamond = {row.identifier: row for row in report.controls}[
    "open-operation-diamond"
]
filled_diamond = {row.identifier: row for row in report.controls}[
    "filled-operation-diamond"
]
check("E open square carries H1=Z",
      open_diamond.chain_ranks == (4, 4)
      and open_diamond.boundary_ranks == (3,)
      and open_diamond.homology_free_ranks == (1, 1))
check("E one primitive supplied cell kills the square class",
      filled_diamond.chain_ranks == (4, 4, 1)
      and filled_diamond.boundary_ranks == (3, 1)
      and filled_diamond.homology_free_ranks == (1, 0, 0))
check("E eleven counterpairs span all ten rungs",
      len(report.counterpairs) == 11
      and tuple(row.rung for row in report.counterpairs)
          == (1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10))
check("E each counterpair records a forbidden promotion",
      all(row.matched_fields and row.differing_fields
              and row.forbidden_promotion for row in report.counterpairs))
check("E no availability row supplies a common population",
      all(sum(value is not None for value in (
          row.curvature, row.hodge, row.torsion,
          row.compiler_distortion, row.semantic_defect,
      )) < 5 for row in report.availability_rows))


section("F. Independent reconstruction and attacks")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts()
check("F clean reconstruction verifies", review.verify_clean_room_review(clean))
check("F clean digest is frozen",
      clean.digest == review.EXPECTED_CLEAN_DIGEST
          == "e1b4e7032b9d786545c675370ea7b960191e32ac1b4bd71129ffa8edc87bf273")
check("F lazy public comparison verifies",
      review.verify_typed_defect_ladder_review(combined))
check("F all public projections agree",
      all(passed for _label, passed in combined.public.comparison_rows))
check("F public comparison digest is frozen",
      combined.public.digest
          == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
          == "8ae258b4c8470c1f45effee4e9ea7df644a5ae7570d5db14fd4cf856568c3994")
check("F combined reviewer digest is frozen",
      combined.digest == review.EXPECTED_COMBINED_DIGEST
          == "08dee448f6ebd6e5fd642eacddd9496d88737e5778dbb7c9541cff9e3ae107ad")
check("F independent full self-check succeeds", review.self_check())

production_attacks = work.focused_attacks(report)
for label, result in production_attacks:
    attack(f"F production rejects: {label}", result)
review_attacks = review.focused_attacks()
for label, result in review_attacks:
    attack(f"F reviewer rejects: {label}", result)

bad_flags = work._seal(replace(
    report, common_population=True, correlation_computed=True, digest="",
))
attack("F correlation cannot be invented by resealing",
       not work.verify_work146_typed_defect_ladder_report(
           bad_flags, replay_sources=False, require_frozen_digest=False,
       ))


section("G. Formal connecting theorem")

formal_rows = (
    ("ColoredFactorizationFibers",
     ROOT / "env-lean/EnvLean/ColoredFactorizationFibers.lean"),
    ("TypedDefectLadder",
     ROOT / "env-lean/EnvLean/TypedDefectLadder.lean"),
)
lean_source = formal_rows[-1][1].read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G Lean source contains no proof escape", not escape.search(lean_source))
check("G generic lift/defect theorem surface is present",
      all(name in lean_source for name in (
          "boundaryDefect", "boundaryDefect_sub_of_two_lifts",
          "boundaryDefect_vanishes_iff_cycleLift",
          "kernelOne_sourceClosed_of_forget0_injective",
          "sourceCycle_reducesToKernel",
      )))
check("G exact Work144 theorem surface is present",
      all(name in lean_source for name in (
          "neutral_top_generator_closed",
          "triangle_connecting_defect_exact",
          "quotient_kernel_eq_connecting_image",
          "kernelCombination_is_boundary_iff_quotient_zero",
          "connectingColumn_primitive",
          "doubledConnectingColumn_not_primitive",
      )))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work146-lean-") as temporary:
    temporary_path = Path(temporary)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    outputs = []
    logs = []
    for name, source in formal_rows:
        output = temporary_path / "EnvLean" / f"{name}.olean"
        output.parent.mkdir(parents=True, exist_ok=True)
        command = [
            str(loader), "--library-path", ":".join((
                str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
                str(lean_root / "lib/lean"),
            )), str(lean_bin / "lean"), "-DwarningAsError=true",
            "-o", str(output), str(source),
        ]
        compiled = subprocess.run(
            command, cwd=ROOT, env=environment, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
        )
        outputs.append(compiled.returncode == 0 and output.is_file())
        logs.append(compiled.stdout)
compile_log = "\n".join(logs)
check("G focused formal changed cone compiles",
      all(outputs), compile_log[-3000:])
check("G formal footprint has no custom proof axiom",
      "sorryAx" not in compile_log
      and "declaration uses 'sorry'" not in compile_log,
      compile_log[-1500:])


section("H. Synthesis surfaces")

theory = (ROOT / "theory-6.md").read_text()
charter = (ROOT / "operation-fold-geometry.md").read_text()
typed = (ROOT / "typed-complex.md").read_text()
ledger = json.loads((ROOT / "theorem-ledger-6.json").read_text())
check("H theory retains the connecting obstruction",
      "(1,-1,1)" in theory
      and "freeze evidence, not ontology" in theory.lower())
check("H charter closes OFG12 and OFG13 without a correlation",
      "OFG12" in charter and "OFG13" in charter
      and "correlation_computed" in charter)
check("H typed-complex records the branched screen",
      "typed defect screen" in typed.lower()
      and "prerequisite spine" in typed.lower())
check("H ledger freezes theorem-ledger-5 as predecessor",
      "c6f57751fbc5172523bc0cba50372f379eb69e76c28a1dedbef4215157ad1796"
          in json.dumps(ledger, sort_keys=True))
ledger_text = json.dumps(ledger, sort_keys=True)
check("H six promoted capstone records are present",
      all(identifier in ledger_text for identifier in (
          "integration.typed-defect-ladder-v1",
          "homology.chain-map-cycle-obstruction-v1",
          "homology.kernel-connecting-witness-v1",
          "homology.integral-saturation-screen-v1",
          "semantics.coefficient-compatibility-boundary-v1",
          "geometry.curvature-semantics-screen-v1",
      )))


section("I. Gate")

check("I positive theorem is local and exact",
      witness.identifier == "work144-short-exact-connecting-obstruction"
      and witness.kernel_basis_coordinates == (1, -1, 1))
check("I branched sectors are not collapsed",
      len({row.defect_kind for row in report.rungs}) == 10
      and not report.screen_is_rank)
check("I exact negative outcomes survive release",
      not literal.cycle_reflecting
      and not report.global_cocycle_claimed
      and not report.correlation_computed)
check("I all named attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 1,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
