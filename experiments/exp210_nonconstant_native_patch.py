#!/usr/bin/env python3
"""Experiment 210: Work-195 nonconstant native-patch release gate."""

from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp210 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import integral_chain as ic  # noqa: E402
from apoly import nonconstant_native_patch as work  # noqa: E402


PARENT_COMMIT = "04662b3b0cfcaa571f793d361b54c3eb25e5a7db"
EXPECTED_SOURCE_HASH = "1bde5e47f7833ebe3004f58dbd037fd1b74c4eedca1ae8094da9a27b35246c71"
EXPECTED_SCOPE = {
    "apoly/nonconstant_native_patch.py",
    "experiments/exp210_nonconstant_native_patch.py",
    "work-195.md",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print("\n" + title + "\n" + "-" * len(title))


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def attack(label: str, condition: object) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def git(*arguments: str) -> str:
    result = subprocess.run(
        ("git", *arguments), cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.build_work195_nonconstant_native_patch_report()

section("A. Frozen native cut")
source_hash = hashlib.sha256((ROOT / "apoly/nonconstant_native_patch.py").read_bytes()).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A identifier", report.identifier == work.WORK195_IDENTIFIER)
check("A report verifies", work.verify_work195_nonconstant_native_patch_report(report))
check("A report digest", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A five source pins", len(report.source_pins) == 5)
for path, expected in report.source_pins:
    actual = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    check("A source pin " + path, actual == expected, actual)

section("B. Exact-incidence neighbor choice")
selection = report.selection
check("B anchor cell 23", selection.anchor_cell == 23)
check("B exact eligible neighbors", selection.eligible_cell_ids == (
    11, 12, 31, 32, 38, 39, 72, 73,
))
check("B contrast square 31", selection.selected_cell == 31)
check("B least rule candidate", selection.selected_by_rule_minimum_id)
check("B literal shared edge", (
    selection.shared_edge_id, selection.shared_vertex_ids,
    selection.shared_edge_is_literal_source_token,
) == (45, (20, 10), True))
check("B seven alternatives retained", len(selection.alternative_cell_ids) == 7)
check("B alternatives not frozen", not selection.alternatives_permanently_rejected)

section("C. Two supplied cells, two native shapes")
triangle, square = report.faces
check("C face ids", (triangle.cell_id, square.cell_id) == (23, 31))
check("C route shapes", (triangle.route_lengths, square.route_lengths) == ((2, 1), (2, 2)))
check("C boundary shapes", (triangle.boundary_edge_count, square.boundary_edge_count) == (3, 4))
check("C branching contrast", (triangle.branching_kind, square.branching_kind)
      == ("overlap", "disjoint"))
check("C both source supplied", triangle.supplied_source_cell and square.supplied_source_cell)
check("C both composable", triangle.forward_composable and square.forward_composable)
check("C regular tokenized boundaries", triangle.regular_polygonal_boundary
      and square.regular_polygonal_boundary)
check("C only square has independence witness", (
    triangle.boolean_independence_witness, square.boolean_independence_witness,
) == (False, True))

section("D. Integral patch and shared incidence")
patch = report.patch
check("D native token sets", (
    patch.vertex_ids, patch.edge_ids, patch.face_ids,
) == ((9, 10, 11, 19, 20), (25, 27, 29, 42, 43, 45), (23, 31)))
check("D chain ranks", patch.chain_ranks == (5, 6, 2))
check("D integral certificate", ic.integral_chain_certificate_valid(patch.certificate))
check("D square zero", patch.certificate.square_zero)
check("D boundary ranks", patch.certificate.boundary_ranks == (4, 2))
check("D shared face coefficients", patch.face_shared_edge_coefficients == (1, 1))
check("D opposite top orientation", patch.oriented_top_chain == (1, -1))
check("D shared edge cancels", patch.shared_edge_cancellation == 0)
check("D exact outer chain", patch.outer_boundary_chain == (1, 1, -1, -1, 1, 0))
check("D five outer edges", len(patch.outer_boundary_support) == 5)
check("D outer boundary closed", patch.outer_boundary_closed)
check("D Euler one", patch.euler_characteristic == 1)
check("D disk homology", patch.homology_free_ranks == (1, 0, 0))
check("D torsion free", patch.homology_torsion == ((), (), ()))
check("D literal integral disk", patch.patch_is_integral_disk)

section("E. Nonconstant polynomial carrier")
semantics = report.semantics
check("E coefficient object", (
    semantics.coefficient_ring, semantics.variable,
    semantics.semantic_polynomial, semantics.polynomial_degree,
) == ("ZZ[x]", "x", "x", 1))
check("E coefficient vector", semantics.coefficient_vector == (0, 1))
check("E exact and independent vertex checks", (
    semantics.exact_vertex_checks, semantics.exact_vertex_failures,
    semantics.independent_vertex_checks, semantics.independent_vertex_failures,
) == (5, 0, 5, 0))
check("E all edges preserve semantics", (
    semantics.edge_preservation_checks, semantics.edge_preservation_failures,
) == (6, 0))
check("E both faces preserve semantics", (
    semantics.face_preservation_checks, semantics.face_preservation_failures,
) == (2, 0))
check("E three distinguishing samples", (
    semantics.sample_inputs, semantics.sample_outputs, semantics.sample_output_count,
) == ((-2, 0, 3), (-2, 0, 3), 3))
check("E nonconstant in input", semantics.semantic_function_nonconstant)
check("E constant along rewrite carrier", semantics.carrier_direction_semantically_constant)
check("E factor left for Work 198", not semantics.factor_observable_claimed)
check("E COPY left for Work 198", not semantics.copy_structure_claimed)

section("F. Stokes and no Boolean recoding")
stokes = report.stokes
check("F integral Stokes", (
    stokes.coefficient_ring, stokes.cochain_test_count,
    stokes.cochain_failure_count, stokes.shared_coefficient_cancels,
) == ("Z", 7, 0, True))
check("F triangle remains triangle", not patch.triangle_forced_to_square)
check("F square earned from disjointness", patch.neighbor_boolean_from_supplied_independence)
check("F patch not Booleanized", not patch.whole_patch_booleanized)
admission = report.admission
check("F supplied census", (
    admission.supplied_vertex_count, admission.supplied_edge_count,
    admission.supplied_face_count,
) == (5, 6, 2))
check("F no inferred cells", (
    admission.inferred_vertex_count, admission.inferred_edge_count,
    admission.inferred_face_count, admission.inferred_three_cell_count,
) == (0, 0, 0, 0))
check("F no typed overreach", (
    admission.inferred_proof_cell_count, admission.inferred_branch_cell_count,
    admission.inferred_metric_count, admission.coerced_boolean_cell_count,
) == (0, 0, 0, 0))
check("F tokens retained", not admission.occurrence_tokens_quotiented)
check("F no filler from outer cycle", not admission.outer_cycle_used_to_infer_new_filler)
check("F faces retained separately", admission.source_faces_retained_separately)
for label, rejected in work.focused_attacks(report):
    attack("F rejects " + label, rejected)

section("G. Lineage and exact scope")
ancestor = subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0
check("G descends from Work 194", ancestor)
changed = set(filter(None, git("diff", "--name-only", PARENT_COMMIT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("G exact Work-195 scope", changed == EXPECTED_SCOPE, sorted(changed ^ EXPECTED_SCOPE))
check("G report present", (ROOT / "work-195.md").is_file())
check("G immutable predecessors absent", not {
    "theory-10.md", "theorem-ledger-10.json", "work-194.md",
} & changed)
check("G eleven attacks rejected", ATTACK_PASS == 11, ATTACK_PASS)
check("G no failures", FAIL == 0, FAIL)

print("\nResult: " + str(PASS) + " passed, " + str(FAIL)
      + " failed; " + str(ATTACK_PASS) + " attacks rejected")
if FAIL:
    raise SystemExit(1)
