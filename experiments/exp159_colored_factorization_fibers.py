#!/usr/bin/env python3
"""Experiment 159: Work-144 colored occurrence/factorization release gate."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp159 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP159_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP159_REEXEC"] = "1"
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

from apoly import colored_factorization_fibers as work  # noqa: E402
from apoly import colored_factorization_fibers_review as review  # noqa: E402
from apoly import operation_fold as core  # noqa: E402


EXPECTED_HASHES = {
    "apoly/colored_factorization_fibers.py":
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
    "apoly/colored_factorization_fibers_review.py":
        "10d35c6e1934ab383981c34f7274c03f8908dca1538cc3028d6734ea65a0a48e",
    "env-lean/EnvLean/ColoredFactorizationFibers.lean":
        "b3cd11573bde9c4c97acbc22a856470e580e8288fa37bf00142d3afded3d916e",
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


def homology(chain: object) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((row.free_rank, tuple(row.torsion)) for row in chain.homology)


section("A. Frozen Work-144 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production report verifies",
      work.verify_work144_colored_factorization_report(
          report, replay_sources=True,
      ))
check("A report digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST
      == "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505",
      report.digest)
check("A direct changed cone is exact", report.source_pins == work.SOURCE_PINS)
check("A six-panel scope is retained", len(report.etp_boundaries) == 6)


section("B. Distributivity and sharing")

d = report.distributivity
check("B one typed distributivity step preserves value",
      d.one_distributivity_step and d.all_values_equal)
check("B shared and fresh syntax unfold equally",
      d.shared_and_fresh_unfold_equal
      and d.shared_and_fresh_raw_graphs_distinct)
check("B factored circuit is exact",
      (d.factored.reachable_node_count, d.factored.variable_occurrence_count,
       d.factored.operation_size, d.factored.multiplication_complexity,
       d.factored.depth) == (5, 3, 2, 1, 2))
check("B shared distribution retains fanout",
      (d.distributed_shared.reachable_node_count,
       d.distributed_shared.variable_occurrence_count,
       d.distributed_shared.maximum_fanout) == (6, 3, 2))
check("B fresh distribution duplicates one occurrence",
      (d.distributed_fresh.reachable_node_count,
       d.distributed_fresh.variable_occurrence_count,
       d.distributed_fresh.maximum_fanout) == (7, 4, 1))
check("B explicit copying is inserted only after pruning",
      d.pruned_before_copy_insertion
      and d.explicit_copy.operation_census
          == (("add", 1), ("copy", 1), ("mul", 2))
      and d.explicit_copy.reachable_node_count == 7)
check("B genuine ZMod3 arithmetic distributes",
      (d.intended_zmod3_checks, d.intended_zmod3_failures) == (27, 0))
check("B collapsed one-operation control fails sharply",
      (d.collapsed_one_operation_checks,
       d.collapsed_one_operation_failures) == (27, 18)
      and not d.etp_semantic_interpretation_exists)


section("C. Finite AC/bracketing graph")

ac = report.ac_bracketing
check("C twelve planar terms are distinct",
      len(ac.vertices) == 12
      and len({repr(row.term) for row in ac.vertices}) == 12)
check("C E43 and E4512 edge census is exact",
      len(ac.edges) == 18
      and ac.law_edge_census == (("E43", 12), ("E4512", 6)))
check("C combined graph is connected 3-regular",
      ac.combined_component_sizes == (12,)
      and ac.degree_census == ((3, 12),))
check("C law subgraphs remain different",
      ac.commutativity_component_sizes == (4, 4, 4)
      and ac.associativity_component_sizes == (2, 2, 2, 2, 2, 2))
check("C exact metric is diameter three",
      ac.diameter == 3
      and ac.pair_distance_census == ((1, 18), (2, 30), (3, 18)))
check("C graph homology is Z plus Z^7",
      ac.chain_certificate.chain_ranks == (12, 18)
      and ac.chain_certificate.boundary_ranks == (11,)
      and homology(ac.chain_certificate) == ((1, ()), (7, ())))
check("C C3 profile validates all selected edges",
      (ac.c3_semantic_edge_checks, ac.c3_semantic_failures) == (486, 0))
check("C S3 separates commutativity from associativity",
      (ac.s3_commutativity_checks, ac.s3_commutativity_failures) == (36, 18)
      and (ac.s3_associativity_checks,
           ac.s3_associativity_failures) == (216, 0))
check("C no comparison cell is inferred",
      ac.declared_comparison_cell_count == 0)


section("D. Independent four-color quotient-state cube")

cube = report.disjoint_product
cc = cube.colored_complex
check("D four typed axes and one unpaired root survive",
      cube.axis_order == ("x", "log", "y", "add")
      and cube.unpaired_occurrences == ("mul-root",))
check("D all sixteen source-lifted states rebuild",
      len(cube.vertices) == 16 and cube.all_subset_folds_valid)
check("D quotient class census is exact",
      cube.class_count_census == ((5, 1), (6, 4), (7, 6), (8, 4), (9, 1)))
check("D incidence census is exact",
      cube.incidence_count_census == ((10, 1), (11, 2), (12, 5), (13, 8)))
check("D every order and face has a common endpoint",
      cube.all_face_endpoints_match and cube.all_execution_orders_commute)
check("D all 81 candidates are admitted",
      (cc.candidate_family_count, cc.admitted_cell_count,
       cc.rejected_family_count) == (81, 81, 0))
check("D chain ranks and nonzeros are cubical",
      cc.chain_ranks == (16, 32, 24, 8, 1)
      and cc.boundary_nonzeros == (64, 96, 48, 8))
check("D Smith data gives a contractible integral complex",
      cc.boundary_ranks == (15, 17, 7, 1)
      and homology(cc.chain_certificate)
          == ((1, ()), (0, ()), (0, ()), (0, ()), (0, ())))
check("D occurrence degree is not a dimensional rank",
      all(axis.occurrence_degree.kind.value == "occurrence-fold"
              and axis.source_rank is None
              and axis.source_rank_absence_reason
          for axis in cc.axes))
check("D new state cube is not retroactive Work135 data",
      not cube.native_work135_cell_registry_claimed)


section("E. Coupled colors and the forgetful map")

coupled = report.coupled_triangle
ct = coupled.colored_complex
check("E coupled family rejects four candidates",
      (ct.candidate_family_count, ct.admitted_cell_count,
       ct.rejected_family_count) == (21, 17, 4))
check("E colored chain ranks and boundary ranks are exact",
      ct.chain_ranks == (5, 9, 3)
      and ct.boundary_nonzeros == (18, 12)
      and ct.boundary_ranks == (4, 3))
check("E coupled homology is Z plus two H1 generators",
      homology(ct.chain_certificate) == ((1, ()), (2, ()), (0, ())))
check("E neutral target is P3",
      coupled.neutral_chain_ranks == (5, 6, 3))
check("E forgetting is degreewise surjective",
      tuple((row.source_rank, row.target_rank, row.matrix_rank)
            for row in coupled.forgetful_degrees)
          == ((5, 5, 5), (9, 6, 6), (3, 3, 3)))
check("E forgetting is a signed chain map",
      coupled.forgetful_chain_map_checked
      and all(row.signed_basis_map for row in coupled.forgetful_degrees))
check("E eight subsets have only five outcomes",
      (coupled.triangle_subset_count, coupled.triangle_outcome_count) == (8, 5)
      and coupled.rejected_triangle_three_cell)
check("E three terminal parallel families remain colored",
      coupled.rejected_parallel_pair_count == 3)
check("E colored top boundary is killed only after forgetting",
      coupled.top_combination == ((0, 1), (1, -1), (2, 1))
      and len(coupled.colored_top_boundary) == 6
      and coupled.forgotten_top_boundary == ())
check("E color forgetting is not an equivalence",
      coupled.colored_h1_relation == (1, -1, 1)
      and not coupled.color_forgetting_is_chain_equivalence
      and not coupled.product_p2_cubed_claimed)


section("F. Representation and ordered-root relations")

rf = report.representation_factorization
check("F Work127 MUL factorization has exactly three layers",
      rf.operation == "mul"
      and rf.layers == ("R0-source", "R1-guarded", "R2-eml"))
check("F direct and factored targets agree syntactically",
      rf.direct_equals_factorized_syntactically
      and rf.direct_target_digest == rf.factorized_target_digest)
check("F representation cost remains separately typed",
      rf.cost == (361, 723, 31, 79)
      and rf.representation_rank.kind.value == "representation"
      and rf.rank_skip_cost is rf.chain_cost is rf.geometric_cost is None)
check("F factorization creates no target-to-target arrow",
      not rf.target_to_target_compiler_exists
      and not rf.etp_semantic_interpretation_exists)

q = report.quadratic_cover
check("F quadratic relation has the exact 3/3/3 fiber census",
      (q.base_count, q.ordered_root_count, q.image_count) == (9, 9, 6)
      and q.fiber_size_census == ((0, 3), (1, 3), (2, 3)))
check("F diagonal/simple/nonsplit loci are balanced",
      (q.diagonal_fiber_count, q.simple_split_base_count,
       q.nonsplit_base_count) == (3, 3, 3))
check("F factor identity holds on all 27 valuations",
      (q.factor_identity_checks, q.factor_identity_failures) == (27, 0))
check("F incidence graph is a forest with nine components",
      q.incidence_chain.chain_ranks == (18, 9)
      and q.incidence_chain.boundary_ranks == (9,)
      and homology(q.incidence_chain) == ((9, ()), (0, ())))
check("F relation chooses no roots or geometric cover",
      q.relation_valued and not q.selected_root_function_exists
      and not q.scheme_cover_claimed and not q.etale_claimed
      and not q.braid_monodromy_claimed)
check("F only the AC panel has a literal ETP interpretation",
      tuple(row.interpretation_exists for row in report.etp_boundaries)
          == (False, True, False, False, False, False))


section("G. Independent reconstruction and attacks")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts()
check("G clean reconstruction verifies", review.verify_clean_room_review(clean))
check("G clean digest is frozen",
      clean.digest == review.EXPECTED_CLEAN_DIGEST
      == "246d39abbe28d73d7f2408aa1d548886a863c1471310c1a5cc622690e77e9c04",
      clean.digest)
check("G lazy public comparison verifies",
      review.verify_colored_factorization_fibers_review(combined))
check("G public comparison digest is exact",
      combined.public_comparison.digest
          == "b6f23a3b34db3563279718280d76e9ba1f43a3a2b1f206d30eda82d3ff72428a")
check("G combined review digest is exact",
      combined.digest
          == "c7c1343f3459fa0a55d54a1aff628857fd8e30b3b0dde9365111411114f63b2c")
check("G all six public panels match independently",
      combined.public_comparison.all_public_artifacts_match)
check("G independent full self-check succeeds", review.self_check())

production_attacks = work.focused_attacks(report)
for label, result in production_attacks:
    attack(f"G production rejects: {label}", result)
review_attacks = review.focused_attack_check()
for label, result in review_attacks:
    attack(f"G reviewer rejects: {label}", result)

bad_etp = core._seal(replace(
    report.etp_boundaries[0], interpretation_exists=True, digest="",
))
bad_report = core._seal(replace(
    report, etp_boundaries=(bad_etp,) + report.etp_boundaries[1:], digest="",
))
attack("G a structural panel cannot acquire ETP semantics by resealing",
       not work.verify_work144_colored_factorization_report(
           bad_report, replay_sources=False,
       ))


section("H. Focused formal compilation")

formal_rows = (
    ("CarrierMetricControls",
     ROOT / "env-lean/EnvLean/CarrierMetricControls.lean"),
    ("RepresentationDistortion",
     ROOT / "env-lean/EnvLean/RepresentationDistortion.lean"),
    ("ColoredFactorizationFibers",
     ROOT / "env-lean/EnvLean/ColoredFactorizationFibers.lean"),
)
lean_source = formal_rows[-1][1].read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("H Lean source contains no proof escape", not escape.search(lean_source))
check("H grading, color, factorization, and root surfaces are present",
      all(name in lean_source for name in (
          "occurrenceDegree_ne_rankRef",
          "f3_collapsed_addition_not_distributive",
          "disjointOutcome_injective",
          "triangleOutcome_not_injective",
          "forgetTriangleOne_commutes_d2",
          "coloredTopBoundary_nonzero",
          "forgottenTopBoundary_zero",
          "ordered_quadratic_identity",
          "no_global_selected_root",
      )))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work144-lean-") as temporary:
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
check("H focused changed-cone Lean compilation succeeds",
      all(outputs), compile_log[-3000:])
check("H formal footprint has no custom proof axiom",
      "sorryAx" not in compile_log
      and "declaration uses 'sorry'" not in compile_log,
      compile_log[-1500:])


section("I. Gate")

check("I six panels remain separately typed",
      len({row.panel for row in report.etp_boundaries}) == 6
      and not report.global_factorization_ontology_claimed)
check("I no all-arity theorem is imported",
      not report.all_arity_colored_theorem_claimed)
check("I relation-valued outputs remain unselected",
      not q.selected_root_function_exists
      and not rf.target_to_target_compiler_exists)
check("I all named attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 1,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
