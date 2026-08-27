#!/usr/bin/env python3
"""Experiment 158: Work-143 literal representation-distortion gate."""

from __future__ import annotations

from dataclasses import replace
from collections import Counter
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp158 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP158_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP158_REEXEC"] = "1"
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

from apoly import operation_fold as core  # noqa: E402
from apoly import representation_distortion as work  # noqa: E402
from apoly import representation_distortion_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/representation_distortion.py":
        "f0bc351919b2b12de7ec57fde31e241572cc124f67214c221b357be250c6ca6f",
    "apoly/representation_distortion_review.py":
        "9c4b3177e7736652f5177fcc8f5a787ed6a67f365754d82a1e14ff99d674a25c",
    "env-lean/EnvLean/RepresentationDistortion.lean":
        "b7f5aee1e9456fbaa0cef258746bcd1758790b3680f80556102417545301de30",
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


section("A. Frozen Work-143 cut")

for relative, expected in EXPECTED_HASHES.items():
    check(f"A hash {relative}", file_sha(relative) == expected,
          file_sha(relative))
report = work.self_check(replay_sources=True)
check("A production validates on the direct changed cone",
      work.verify_work143_representation_distortion_report(
          report, replay_sources=True,
      ))
check("A production report digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A focused attack count is declared", report.focused_attack_count == 12)


section("B. Shared-square literal span")

shared = report.shared_square
tree = shared.tree
quotient = shared.quotient
copy = shared.explicit_copy_dag
check("B fixture is g and remains distinct from f",
      shared.expression == "(log(x)+y)^2"
      and shared.fixtures_not_named_pilot)
check("B tree metric is exact",
      (tree.vertex_count, tree.edge_token_count, tree.simple_edge_count,
       tree.diameter) == (9, 8, 8, 6))
check("B witnessed quotient retains parallel ports",
      (quotient.vertex_count, quotient.edge_token_count,
       quotient.simple_edge_count, quotient.diameter) == (5, 5, 4, 3))
check("B explicit-copy graph stays a separate carrier",
      (copy.vertex_count, copy.edge_token_count, copy.simple_edge_count,
       copy.diameter) == (6, 6, 5, 4))
qg = shared.tree_to_quotient
check("B literal Work135 quotient is exact",
      shared.existing_fold_map_literal and qg.total_function
      and qg.surjective and qg.target_edge_image_exact
      and qg.edge_image_length_census == ((1, 8),))
check("B additive loss and identified pairs are distinct",
      (qg.maximum_additive_distance_decrease,
       qg.identified_unordered_pair_count,
       qg.maximum_fiber_diameter) == (6, 4, 6))
check("B four semantic pairs have exact fiber diameters",
      Counter((len(row.source_members), row.diameter) for row in qg.fibers)
          == Counter({(1, 0): 1, (2, 2): 1, (2, 4): 2, (2, 6): 1}))
check("B copy collapse contracts exactly one edge",
      shared.copy_collapse.edge_image_length_census == ((0, 1), (1, 5))
      and shared.copy_collapse.identified_unordered_pair_count == 1
      and shared.copy_collapse.maximum_fiber_diameter == 1)
check("B copy section subdivides exactly two port edges",
      shared.copy_section.edge_image_length_census == ((1, 3), (2, 2))
      and shared.copy_section.lipschitz_numerator == 2)
check("B section/retraction does not imply isometry",
      shared.collapse_after_section_is_identity
      and not shared.section_after_collapse_is_identity)


section("C. Named compiler carriers")

named = report.named_pilot
check("C named fixture is f, not the sharing square",
      named.expression == "exp(log(x)+y)")
carrier_rows = (
    (named.source_syntax, (5, 4, 4, 3, 4)),
    (named.source_operation_spine, (3, 2, 2, 2, 3)),
    (named.exp_minus_log_tree, (27, 26, 26, 20, 15)),
    (named.exp_minus_log_hash_dag, (16, 17, 17, 9, 15)),
    (named.exp_minus_log_copy_dag, (18, 19, 19, 10, 17)),
    (named.direct_five_tree, (7, 6, 6, 4, 4)),
)
for carrier, expected in carrier_rows:
    check(f"C carrier {carrier.carrier_kind} is exact",
          (carrier.vertex_count, carrier.edge_token_count,
           carrier.simple_edge_count, carrier.diameter,
           carrier.critical_path_vertices) == expected)
check("C gate-only leaf policy is explicit",
      named.leaves_excluded_from_gate_hash_policy
      and named.hash_policy.startswith("exact E-root digest"))
check("C exactly two computed outputs receive copy nodes",
      named.copied_computed_gate_outputs == 2)


section("D. Hash quotient and copy refinement")

qe = named.exp_minus_log_hash_quotient
check("D ordered structural hash quotient is total and exact",
      qe.total_function and qe.surjective and qe.target_edge_image_exact
      and qe.edge_image_length_census == ((1, 26),))
check("D EML hash fibers have exact cardinality census",
      Counter(len(row.source_members) for row in qe.fibers)
          == Counter({1: 9, 2: 3, 3: 4}))
check("D EML additive loss and identified pairs are distinct",
      (qe.maximum_additive_distance_decrease,
       qe.identified_unordered_pair_count,
       qe.maximum_fiber_diameter) == (20, 15, 20))
edge_preimages = Counter(
    target_edge
    for row in qe.edge_images for target_edge in row.target_path_edges
)
check("D all 17 ordered DAG incidences have exact preimage census",
      Counter(edge_preimages.values()) == Counter({1: 11, 2: 3, 3: 3}))
ce = named.exp_minus_log_copy_collapse
ie = named.exp_minus_log_copy_section
check("D copy collapse contracts only two input edges",
      ce.edge_image_length_census == ((0, 2), (1, 17))
      and (ce.maximum_additive_distance_decrease,
           ce.identified_unordered_pair_count,
           ce.maximum_fiber_diameter) == (2, 2, 1))
check("D copy section subdivides four fan-out edges",
      ie.edge_image_length_census == ((1, 13), (2, 4))
      and ie.lipschitz_numerator == 2)
check("D tree-to-copy composite is exact",
      named.exp_minus_log_tree_to_copy.edge_image_length_census
          == ((1, 21), (2, 5))
      and named.exp_minus_log_tree_to_copy.maximum_fiber_diameter == 20)


section("E. Instrumented compiler provenance")

etp = named.exp_minus_log_tree_provenance
ehp = named.exp_minus_log_hash_provenance
d5p = named.direct_five_tree_provenance
check("E EML tree provenance fibers are exact",
      tuple((row.target_vertex, len(row.source_members), row.diameter)
            for row in etp.fibers) == (
          ("add", 17, 14), ("exp", 1, 0), ("log", 9, 20),
      ) and etp.edge_image_length_census == ((0, 22), (1, 4)))
check("E provenance descends through structural hash",
      named.hash_classes_provenance_homogeneous
      and tuple((row.target_vertex, len(row.source_members), row.diameter)
                for row in ehp.fibers) == (
          ("add", 12, 6), ("exp", 1, 0), ("log", 3, 2),
      ) and ehp.edge_image_length_census == ((0, 15), (1, 2)))
check("E direct-five provenance is exact",
      tuple((row.target_vertex, len(row.source_members), row.diameter)
            for row in d5p.fibers) == (
          ("add", 3, 2), ("exp", 2, 1), ("log", 2, 1),
      ) and d5p.edge_image_length_census == ((0, 4), (1, 2)))
check("E provenance collapse statistics remain separately named",
      (etp.maximum_additive_distance_decrease,
       etp.identified_unordered_pair_count,
       ehp.maximum_additive_distance_decrease,
       ehp.identified_unordered_pair_count,
       d5p.maximum_additive_distance_decrease,
       d5p.identified_unordered_pair_count) == (20, 172, 8, 69, 3, 5))


section("F. Semantic cospan, macro span, and cell boundary")

cospan = named.semantic_cospan
macro = named.macro_span
check("F exact maximal safe-real domain is retained",
      cospan.source_domain == cospan.exp_minus_log_domain
          == cospan.direct_five_domain == ("x>0",))
check("F values and universal first jets commute",
      cospan.value_domain_jvp_agree
      and cospan.source_value == cospan.exp_minus_log_value
          == cospan.direct_five_value == "x*exp(y)"
      and cospan.source_tangent == cospan.exp_minus_log_tangent
          == cospan.direct_five_tangent == "(dx + dy*x)*exp(y)")
check("F semantic equality creates no target-to-target arrow",
      cospan.exp_minus_log_to_direct_five_syntax_arrow is None
      and cospan.exp_minus_log_to_direct_five_representation_arrow is None
      and cospan.geometric_carrier_from_semantic_square is None)
check("F opaque macro refinement remains relation-valued",
      macro.source_macro_cells == 1
      and macro.point_map is None and macro.lipschitz_constant is None
      and macro.avoids_large_materialization)
check("F macro summaries retain expansion and critical-path costs",
      tuple((row.semantic_cell_count, row.total_syntax_nodes,
             row.unit_cost_critical_path) for row in macro.refinements) == (
          (3, 5, 3), (27, 55, 15), (16, None, 15),
          (18, None, 17), (7, 15, 4),
      ))
check("F safe-real scope admits no branch crossing",
      not cospan.safe_real_branch_crossing_admitted
      and not cospan.global_complex_log_claimed)
check("F gate carriers remain 0/1-dimensional",
      (report.cell_policy.maximum_native_dimension,
       report.cell_policy.square_count,
       report.cell_policy.cube_count) == (1, 0, 0)
      and report.cell_policy.semantic_operations_and_copy_separate)


section("G. Independent reconstruction and attacks")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts()
check("G clean reconstruction verifies",
      review.verify_clean_room_review(clean))
check("G clean digest is frozen",
      clean.digest == review.EXPECTED_CLEAN_DIGEST, clean.digest)
check("G public comparison verifies",
      review.verify_representation_distortion_review(combined))
check("G full independent self-check succeeds", review.self_check())
production_attacks = work.focused_attacks(report)
for label, result in production_attacks:
    attack(f"G production rejects: {label}", result)
review_attacks = review.focused_attack_check()
for label, result in review_attacks:
    attack(f"G reviewer rejects: {label}", result)

bad_cell = core._seal(replace(
    report.cell_policy, maximum_native_dimension=2, square_count=1, digest="",
))
bad_report = core._seal(replace(report, cell_policy=bad_cell, digest=""))
attack("G semantic square cannot manufacture a native square",
       not work.verify_work143_representation_distortion_report(
           bad_report, replay_sources=False,
       ))


section("H. Focused formal compilation")

formal_rows = (
    ("CarrierMetricControls", ROOT / "env-lean/EnvLean/CarrierMetricControls.lean"),
    ("RepresentationDistortion", ROOT / "env-lean/EnvLean/RepresentationDistortion.lean"),
)
lean_source = formal_rows[-1][1].read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("H Lean source contains no proof escape", not escape.search(lean_source))
check("H generic map and obstruction surfaces are present",
      all(name in lean_source for name in (
          "mapWalk_length_le", "mapWalk_nonexpansive",
          "comp_mapWalk_length_le",
          "identifiedFiber_noPositiveNatCoLipschitz",
          "factorsThrough_iff_fiberConstant",
          "subdivisionSection_not_distancePreserving",
          "edgeSubdivisionSection_walk_bound",
          "edgeSubdivisionCollapse_walk_bound",
      )))
axiom_targets = re.findall(
    r"^#print axioms\s+([A-Za-z0-9_.]+)", lean_source, re.MULTILINE,
)
check("H eight axiom queries are retained", len(axiom_targets) == 8,
      axiom_targets)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work143-lean-") as temporary:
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
check("H focused two-module Lean compilation succeeds",
      all(outputs), compile_log[-3000:])
check("H formal footprint has no custom proof axiom",
      "sorryAx" not in compile_log
      and "declaration uses 'sorry'" not in compile_log,
      compile_log[-1500:])


section("I. Gate")

check("I fixture separation survives release",
      shared.expression != named.expression and shared.fixtures_not_named_pilot)
check("I quotients receive no inverse-dependent distortion",
      not qg.inverse_claimed and not qg.bilipschitz_distortion_claimed
      and not qe.inverse_claimed and not qe.bilipschitz_distortion_claimed)
check("I no semantic or higher-cell ontology is imported",
      cospan.exp_minus_log_to_direct_five_representation_arrow is None
      and macro.point_map is None and report.cell_policy.square_count == 0)
check("I all named attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 1,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
