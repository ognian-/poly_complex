#!/usr/bin/env python3
"""Experiment 203: Work-188 non-Boolean triangle geometry release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp203 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import integral_chain as ic  # noqa: E402
from apoly import nonboolean_triangle_geometry as work  # noqa: E402


ROOT_COMMIT = "9acd31d"
EXPECTED_SOURCE_HASH = "a0414735580ffa2c7767667cb87d81e4e8d3f88912f41cb92cc4d259df9d87c1"
EXPECTED_SCOPE = {
    "apoly/nonboolean_triangle_geometry.py",
    "experiments/exp203_nonboolean_triangle_geometry.py",
    "work-188.md",
}
PASS = FAIL = ATTACK_PASS = 0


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
    global ATTACK_PASS, FAIL
    if condition is True:
        ATTACK_PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def git(*args: str) -> str:
    return subprocess.run(("git", *args), cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout.strip()


report = work.build_work188_nonboolean_triangle_geometry_report()

section("A. Frozen construction surface")
source_hash = hashlib.sha256(
    (ROOT / "apoly/nonboolean_triangle_geometry.py").read_bytes()
).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A report verifies", work.verify_work188_nonboolean_triangle_geometry_report(report))
check("A identifier exact", report.identifier == work.WORK188_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A three narrow source pins", len(report.source_pins) == 3)

section("B. Directed route tokens")
left, right = work.build_directed_routes()
check("B routes reconstruct literally", (left, right) == report.routes)
check("B two-versus-one lengths", (left.length, right.length) == (2, 1))
check("B edge ids exact", (left.edge_ids, right.edge_ids) == ((27, 45), (29,)))
check("B boundary signs opposite", (left.boundary_coefficient,
      right.boundary_coefficient) == (1, -1))
check("B state routes exact", left.state_vertices == (11, 20, 10)
      and right.state_vertices == (11, 10))
check("B occurrence labels retained", left.redex_tokens == (
    "add-zero@0.0[0]", "mul-zero@0[0]",
) and right.redex_tokens == ("mul-zero@0[1]",))
check("B semantic traces constant x", left.semantic_trace == ("x", "x", "x")
      and right.semantic_trace == ("x", "x"))
check("B all native and composable", all(row.forward_composable
      and row.supplied_native_edges for row in report.routes))

section("C. Oriented cone subdivision")
sub = work.build_triangle_subdivision()
check("C subdivision reconstructs literally", sub == report.subdivision)
check("C native ranks", sub.native_chain_ranks == (3, 3, 1))
check("C subdivision ranks", sub.subdivided_chain_ranks == (4, 6, 3))
check("C one interior carrier token", sub.interior_vertex_token == "b23")
check("C boundary tokens unchanged", sub.boundary_edge_tokens
      == ("e27", "e45", "e29"))
check("C three radial tokens", sub.radial_edge_tokens == ("r11", "r20", "r10"))
check("C three oriented top simplices", len(sub.oriented_top_simplices) == 3)
check("C boundary multiplicities", sub.boundary_token_multiplicities == (1, 1, -1))
check("C radial cancellation", sub.radial_signed_multiplicities == (0, 0, 0))
check("C both chain-map squares", sub.subdivision_chain_map_checks == (True, True))
check("C no Delta workaround needed", not sub.delta_complex_required)
check("C no metric needed", not sub.metric_realization_required)

section("D. Exact integral certificates")
check("D native certificate valid", ic.integral_chain_certificate_valid(
    sub.native_certificate))
check("D subdivided certificate valid", ic.integral_chain_certificate_valid(
    sub.subdivided_certificate))
check("D native square zero", sub.native_certificate.square_zero)
check("D subdivided square zero", sub.subdivided_certificate.square_zero)
check("D native disk homology", tuple(row.free_rank
      for row in sub.native_certificate.homology) == (1, 0, 0))
check("D subdivided disk homology", tuple(row.free_rank
      for row in sub.subdivided_certificate.homology) == (1, 0, 0))
check("D no native torsion", not sub.native_certificate.torsion_witnesses)
check("D no subdivided torsion", not sub.subdivided_certificate.torsion_witnesses)

section("E. Supported internal dual")
dual = work.build_internal_dual(sub)
check("E dual reconstructs literally", dual == report.internal_dual)
check("E three dual vertices and edges", len(dual.dual_vertex_tokens) == 3
      and len(dual.dual_edge_tokens) == 3)
check("E radial incidence signs oppose", dual.opposite_primal_incidence_signs
      == (True, True, True))
check("E dual chain valid", ic.integral_chain_certificate_valid(
    dual.dual_certificate))
check("E dual disk homology", tuple(row.free_rank
      for row in dual.dual_certificate.homology) == (1, 0, 0))
check("E source filler required and present", dual.supplied_source_filler_required
      and dual.supplied_source_filler_present)
check("E no filler inferred from cycle", not dual.inferred_from_closed_dual_cycle)
check("E no metric dual claimed", not dual.metric_dual_claimed)

section("F. Semantic image")
semantic = report.semantic_image
check("F native states map to x", semantic.native_state_values == (
    ("v11", "x"), ("v20", "x"), ("v10", "x"),
))
check("F interior carrier maps to x", semantic.interior_carrier_value == ("b23", "x"))
check("F constant extension exact", semantic.constant_extension_exact)
check("F center not a rewrite state", not semantic.interior_token_is_rewrite_state)
check("F radial edges not rewrite events", not semantic.radial_tokens_are_rewrite_events)
check("F routes not quotiented", not semantic.route_tokens_quotiented)
check("F no proof role", not semantic.proof_role_claimed)
check("F no branch data invented", not semantic.branch_or_domain_data_added)

section("G. Local integral Stokes identity")
identity = report.integral_identity
check("G native top chain", identity.native_top_chain == (1,))
check("G subdivided top chain", identity.subdivided_top_chain == (1, 1, 1))
check("G native boundary", identity.native_boundary_chain == (1, 1, -1))
check("G subdivision boundary", identity.subdivided_boundary_chain
      == (1, 1, -1, 0, 0, 0))
check("G boundary inclusion exact", identity.subdivided_boundary_chain
      == identity.included_native_boundary_chain)
check("G radial terms cancel", identity.radial_cancellation == (0, 0, 0))
check("G chain identity exact", identity.subdivision_commutes_with_boundary)
check("G eight Stokes probes", (identity.stokes_test_count,
      identity.stokes_failure_count) == (8, 0))
check("G integral coefficients", identity.coefficient_ring == "Z")

section("H. No ontology inflation")
check("H no boundary token loss", report.boundary_token_loss_count == 0)
check("H no native state invented", report.invented_native_state_count == 0)
check("H no rewrite edge invented", report.invented_rewrite_edge_count == 0)
check("H no proof cell inferred", report.inferred_proof_cell_count == 0)
check("H no metric inferred", report.inferred_metric_count == 0)
check("H eight explicit nonclaims", len(report.nonclaims) == 8)

section("I. Focused mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"I rejects {label}", rejected)
attack("I corrupt seal rejected", not work.verify_work188_nonboolean_triangle_geometry_report(
    replace(report, digest="0" * 64), check_files=False,
))

section("J. Lineage and scope")
check("J rooted at Work 187", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("J exact Work-188 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("J Work report present", (ROOT / "work-188.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
