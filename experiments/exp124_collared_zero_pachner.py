#!/usr/bin/env python3
"""Work-109 gate for the collared zero-Pachner v3 presentation."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import collared_zero_pachner as cz  # noqa: E402
from apoly import global_completion_contracts as gc  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402
from apoly import versioned_kernel_classification as vk  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp124 accepts no arguments")


# Filled after the production source is stable.  The commitment is external
# to the source being hashed and is therefore non-circular.
WORK109_SOURCE_SHA256 = (
    "6d974e733d098ec38581544130e269a022e3ba67a2cfc1260ea2eb4350245a50"
)
WORK109_LEAN_SHA256 = (
    "81d5339058e555bd58383b52477abc0c100127d386999a37aa5a546d8256966d"
)

PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(callable_) -> bool:
    try:
        callable_()
    except (TypeError, ValueError):
        return True
    return False


def reseal_schema(value: cz.CollaredSchemaCell) -> cz.CollaredSchemaCell:
    return replace(value, schema_digest=cz._sha256(value.canonical_payload))


def reseal_guard(value: cz.SourceStructuralGuard) -> cz.SourceStructuralGuard:
    return replace(value, guard_digest=cz._sha256(value.canonical_payload))


def reseal_occurrence(
    value: cz.GroundZeroPachnerOccurrence,
) -> cz.GroundZeroPachnerOccurrence:
    return replace(value, occurrence_digest=cz._sha256(value.canonical_payload))


def reseal_lift(value: cz.CanonicalConeSectorLift) -> cz.CanonicalConeSectorLift:
    return replace(value, lift_digest=cz._sha256(value.canonical_payload))


def reseal_step(value: cz.CertifiedZeroPachnerStep) -> cz.CertifiedZeroPachnerStep:
    return replace(value, step_digest=cz._sha256(value.canonical_payload))


def reseal_minimality(
    value: cz.BipyramidMinimalityCertificate,
) -> cz.BipyramidMinimalityCertificate:
    return replace(value, certificate_digest=cz._sha256(value.canonical_payload))


def reseal_reindex(
    value: cz.TetrahedralReindexCertificate,
) -> cz.TetrahedralReindexCertificate:
    return replace(value, certificate_digest=cz._sha256(value.canonical_payload))


def reseal_path(
    value: cz.BipyramidNormalizationPath,
) -> cz.BipyramidNormalizationPath:
    return replace(value, path_digest=cz._sha256(value.canonical_payload))


def reseal_report(value: cz.Work109Report) -> cz.Work109Report:
    return replace(value, report_digest=cz._sha256(value.canonical_payload))


print("Experiment 124 -- Work-109 collared zero-Pachner calculus", flush=True)

contract = gc.build_global_completion_contract()
report = cz.build_work109_report()
presentation = report.presentation
theorem = report.bipyramid_theorem
z22, z13, z31 = report.arbitrary_context_samples


section("A. Version boundary and campaign contract")

check("A1 the Audit-6 contract verifies", contract.verifies())
check("A2 the predecessor is exact Work 108",
      contract.predecessor.commit == "ec17ef5"
      and contract.predecessor.presentation_identifier
      == gc.PREDECESSOR_PRESENTATION)
check("A3 all eight Work-108 frontier files remain byte exact",
      len(contract.predecessor.artifacts) == 8
      and all(row.verifies(ROOT) for row in contract.predecessor.artifacts))
check("A4 the stage vector is exactly Work 109 through 116",
      tuple(row.work for row in contract.stages) == tuple(range(109, 117)))
check("A5 experiment numbering remains Work plus fifteen",
      tuple(row.experiment for row in contract.stages) == tuple(range(124, 132)))
check("A6 literal and Morse-localized branches remain separately typed",
      {row.branch for row in contract.stages}
      == {gc.CampaignBranch.SHARED, gc.CampaignBranch.LITERAL_GEOMETRIC,
          gc.CampaignBranch.MORSE_LOCALIZED, gc.CampaignBranch.INTEGRATION})
check("A7 the fresh v3 identifier is exact",
      presentation.identifier
      == "M_total/post-audit5/collared-zero-pachner/v3")
check("A8 the selected v2 identifier and digest are retained as predecessor",
      presentation.predecessor_identifier == gc.PREDECESSOR_PRESENTATION
      and presentation.predecessor_digest == gc.PREDECESSOR_PRESENTATION_DIGEST)
check("A9 the complete v3 presentation verifies", presentation.verifies())
check("A10 the complete Work-109 report verifies", report.verifies())


section("B. Full-edge finite schema presentation")

check("B1 exactly four directed schema cells are present",
      len(presentation.schema_cells) == 4
      and tuple(row.kind for row in presentation.schema_cells)
      == tuple(cz.ZeroPachnerKind))
check("B2 they form exactly two reversible families",
      presentation.reversible_family_ids
      == ("Mh/v3/collared-zero/Z22", "Mh/v3/collared-zero/Z13-Z31"))
check("B3 every schema self-verifies",
      all(row.verifies() for row in presentation.schema_cells))
check("B4 every inverse pointer is involutive",
      all(next(other for other in presentation.schema_cells
                   if other.local_schema.identifier == row.inverse_identifier)
              .inverse_identifier == row.local_schema.identifier
              for row in presentation.schema_cells))
check("B5 Z22 carries four actual frontier edge nodes",
      all(row.interface_edge_nodes == ("eab", "ebc", "ecd", "eda")
          for row in presentation.schema_cells
          if "Z22" in row.kind.value))
check("B6 Z13 and Z31 carry three actual frontier edge nodes",
      all(row.interface_edge_nodes == ("eab", "ebc", "eca")
          for row in presentation.schema_cells
          if "Z22" not in row.kind.value))
check("B7 interface order alternates vertices and edges",
      all(all(
          ({node.identifier: node for node in row.local_schema.before.nodes}
           [identifier].sort.value ==
           ("semantic-vertex" if index % 2 == 0 else "edge"))
          for index, identifier in enumerate(
              row.local_schema.before.interface_nodes))
          for row in presentation.schema_cells))
check("B8 every interface node is literally unchanged across endpoints",
      all(row.local_schema.before.interface_nodes
          == row.local_schema.after.interface_nodes
          for row in presentation.schema_cells))
check("B9 locality bounds are finite and per schema",
      all(row.local_schema.bound.policy.value == "per-schema-uniform-finite"
          and row.local_schema.bound.changed_incidence_bound > 0
          for row in presentation.schema_cells))
check("B10 the interface bounds count vertices plus actual edges",
      tuple(row.local_schema.bound.outer_interface_bound
            for row in presentation.schema_cells) == (8, 8, 6, 6))
check("B11 matching permits an arbitrary literal unchanged complement",
      presentation.permitted_whiskering
      == ("arbitrary literal unchanged semantic complement",))
check("B12 no source guard admits a requested target or evaluator oracle",
      all("target" not in " ".join(row.source_structural_guards).lower()
              or row.kind is cz.ZeroPachnerKind.Z13
          for row in presentation.schema_cells))
check("B13 all four inherited v2 directed cells remain named by their digest",
      presentation.retained_v2_directed_count == 4
      and len(presentation.retained_v2_horizontal_digest) == 64)
check("B14 the four exact nonclaims remain explicit",
      len(presentation.nonclaims) == 4
      and all(type(row) is str and row for row in presentation.nonclaims))
check("B15 the bounded all-zero tetrahedral reindex family is registered",
      presentation.tetrahedral_reindex_family.verifies()
      and presentation.tetrahedral_reindex_family.identifier
      == cz.TETRAHEDRAL_REINDEX_FAMILY_IDENTIFIER)
check("B16 v3 retains two v2 ground equations and adds a zero-cost schema family",
      presentation.retained_v2_structural_count == 2
      and presentation.tetrahedral_reindex_family.structural_cost == 0)


section("C. Source-determined arbitrary-context occurrences")

context_source = cz._contextual_bipyramid_sample()
check("C1 the sample really has a nonzero atom in unchanged context",
      context_source.semantic.label_map[4] == am.AtomicLabel.atom(0))
check("C2 all three declared occurrence kinds verify in that context",
      z22.verifies() and z13.verifies() and z31.verifies())
check("C3 the Z22 occurrence has a nonempty unchanged complement",
      len(z22.occurrence.unchanged_face_ids) == 8)
check("C4 the Z13 occurrence has a nonempty unchanged complement",
      len(z13.occurrence.unchanged_face_ids) == 9)
check("C5 the inverse Z31 occurrence has the same nonempty context",
      len(z31.occurrence.unchanged_face_ids) == 9)
check("C6 every guard is source-bound and self-verifying",
      all(row.occurrence.guard.verifies(row.source) for row in (z22, z13, z31)))
check("C7 no guard uses a requested target",
      all(not row.occurrence.guard.uses_requested_target for row in (z22, z13, z31)))
check("C8 no guard uses Phi",
      all(not row.occurrence.guard.uses_phi_oracle for row in (z22, z13, z31)))
check("C9 no guard carries an unbounded star metavariable",
      all(not row.occurrence.guard.uses_unbounded_star_metavariable
          for row in (z22, z13, z31)))
check("C10 every changed disk is literally all zero",
      all(row.occurrence.source_disk.all_vertices_zero
          and row.occurrence.target_disk.all_vertices_zero
          for row in (z22, z13, z31)))
check("C11 each source and target disk has the same oriented frontier",
      all(row.occurrence.source_disk.boundary_cycle
          == row.occurrence.target_disk.boundary_cycle
          for row in (z22, z13, z31)))
check("C12 all unchanged faces agree literally",
      all(row.lift.source_complement == row.lift.target_complement
          for row in (z22, z13, z31)))
check("C13 the contextual atom survives every endpoint where it is in scope",
      all(row.target.rebuild().semantic.label_map[4] == am.AtomicLabel.atom(0)
          for row in (z22, z13, z31)))
inverse_steps = tuple(cz.instantiate_inverse(row) for row in (z22, z13, z31))
check("C14 every occurrence builds a verifying declared inverse occurrence",
      all(row.occurrence.exact_inverse_replay
          and inverse.verifies()
          for row, inverse in zip((z22, z13, z31), inverse_steps)))
check("C15 all three declared inverses restore the literal source snapshot",
      all(inverse.source == row.target and inverse.target == row.source
          for row, inverse in zip((z22, z13, z31), inverse_steps)))
check("C16 exact semantic Phi is equal at every occurrence endpoint",
      all(row.occurrence.source_phi_srepr == row.occurrence.target_phi_srepr
          for row in (z22, z13, z31)))


section("D. Literal canonical cone-sector lifts")

check("D1 every cone-sector lift self-verifies",
      all(row.lift.verifies(row.occurrence) for row in (z22, z13, z31)))
check("D2 source sectors are certified cones on triangulated disks",
      all(row.lift.source_sector_is_certified_ball for row in (z22, z13, z31)))
check("D3 target sectors are certified cones on triangulated disks",
      all(row.lift.target_sector_is_certified_ball for row in (z22, z13, z31)))
check("D4 source intersections equal the complete frontier cones",
      all(row.lift.source_intersection == row.lift.common_frontier_cone
          for row in (z22, z13, z31)))
check("D5 target intersections equal the complete frontier cones",
      all(row.lift.target_intersection == row.lift.common_frontier_cone
          for row in (z22, z13, z31)))
check("D6 unchanged complements are literal, not reconstructed",
      all(row.lift.unchanged_complement_literal for row in (z22, z13, z31)))
check("D7 sector replacement gives the exact target canonical carrier",
      all(row.lift.exact_carrier_replacement for row in (z22, z13, z31)))
check("D8 Z22 replaces six cone tetrahedra by six",
      (len(z22.lift.source_sector), len(z22.lift.target_sector)) == (6, 6))
check("D9 Z13 replaces three cone tetrahedra by nine",
      (len(z13.lift.source_sector), len(z13.lift.target_sector)) == (3, 9))
check("D10 Z31 replaces nine cone tetrahedra by three",
      (len(z31.lift.source_sector), len(z31.lift.target_sector)) == (9, 3))
check("D11 every lift names the finite cone-on-disk construction theorem",
      all(row.lift.construction_theorem
          == "finite-simplicial-cone-on-certified-disk-is-B3"
          for row in (z22, z13, z31)))
check("D12 every lift binds the conditional Lean replacement theorem",
      all(row.lift.formal_relative_theorem.endswith(
          ".relativeDiskConeReplacement") for row in (z22, z13, z31)))


section("E. Exact all-n bipyramid normalization")

check("E1 the all-n theorem object verifies", theorem.verifies())
check("E2 its universal domain begins at n=3",
      theorem.minimum_equator_size == 3 and theorem.universally_compiled)
check("E3 the exact total-length formulas are frozen",
      theorem.path_length_formula == ("L(3)=3", "L(n)=n+1 for n>=4"))
check("E4 the exact topology-length formulas are frozen",
      theorem.topology_length_formula == ("L0(3)=1", "L0(n)=n-1 for n>=4"))
check("E5 the maximum carrier formula is six n",
      theorem.maximum_carrier_formula == "max_tetrahedra(n)=6*n")
check("E6 all five source shape formulas are retained",
      theorem.shape_formula
      == ("vertices=n+2", "edges=3*n", "faces=2*n",
          "tau_triangles=6*n", "carrier_tetrahedra=6*n"))
check("E7 every panel path verifies",
      all(path.verifies() for path in theorem.panel_paths))
check("E8 panel total lengths are exact",
      tuple(path.total_length for path in theorem.panel_paths)
      == (3, 5, 6, 9, 17))
check("E9 panel topology lengths are exact",
      tuple(path.topology_length for path in theorem.panel_paths)
      == (1, 3, 4, 7, 15))
check("E10 panel maxima are exact",
      tuple(path.maximum_carrier_tetrahedra for path in theorem.panel_paths)
      == (18, 24, 30, 48, 96))
check("E11 every terminal is an all-zero tetrahedral sphere",
      all(len(path.terminal.semantic_vertices) == 4
          and len(path.terminal.semantic_faces) == 4
          for path in theorem.panel_paths))
check("E12 every terminal has an explicit oriented reindex to exact K0",
      all(path.terminal_reindex.verifies()
          and path.terminal_reindex.target == path.v2_suffix.source
          for path in theorem.panel_paths))
check("E13 every reindex is a ground instance of the registered v3 family",
      all(path.terminal_reindex.family_identifier
          == presentation.tetrahedral_reindex_family.identifier
          and path.terminal_reindex.family_digest
          == presentation.tetrahedral_reindex_family.family_digest
          for path in theorem.panel_paths))
check("E14 every inherited suffix is the exact shortest Work-105 path",
      all(path.v2_suffix.verifies() and path.v2_suffix.path_length == 2
          for path in theorem.panel_paths))
check("E15 every lower-bound certificate is attained",
      all(path.minimality.verifies()
          and path.minimality.total_lower_bound == path.total_length
          for path in theorem.panel_paths))
fresh = cz.compile_bipyramid_normalization(10)
check("E16 an independent n=10 compilation verifies", fresh.verifies())
check("E17 n=10 has exact length eleven and maximum sixty",
      fresh.total_length == 11 and fresh.maximum_carrier_tetrahedra == 60)
check("E18 every compiled zero-Pachner step preserves empty U and Phi zero",
      all(am.U(snapshot.rebuild()) == ()
          and am.phi_semantic(snapshot.rebuild()) == 0
          for snapshot in (fresh.source,) + tuple(
              row.target for row in fresh.zero_pachner_steps)))


section("F. Lean proof layer and source commitments")

lean_path = ROOT / "env-lean/EnvLean/CollaredZeroPachner.lean"
lean_text = lean_path.read_text(encoding="utf-8")
check("F1 the Lean source hash is bound by the report",
      report.lean_source_sha256 == WORK109_LEAN_SHA256
      == hashlib.sha256(lean_path.read_bytes()).hexdigest())
check("F2 every named theorem is present",
      all(f"theorem {name}" in lean_text for name in report.lean_theorems))
check("F3 the Lean source contains no sorry, admit, or axiom declaration",
      "sorry" not in lean_text.lower()
      and "admit" not in lean_text.lower()
      and "axiom " not in lean_text.lower())
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_run = subprocess.run(
    [str(lean_bin / "lake"), "env", "lean",
     "EnvLean/CollaredZeroPachner.lean"],
    cwd=ROOT / "env-lean",
    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
         "PATH": f"{lean_bin}:{os.environ.get('PATH', '')}"},
    text=True,
    capture_output=True,
    check=False,
)
check("F4 the focused Lean module recompiles", lean_run.returncode == 0,
      lean_run.stderr[-800:] if lean_run.returncode else "Lean PASS")
check("F5 the production module source is externally hash-bound",
      WORK109_SOURCE_SHA256 != "PENDING"
      and hashlib.sha256((ROOT / "apoly/collared_zero_pachner.py")
                         .read_bytes()).hexdigest() == WORK109_SOURCE_SHA256)
check("F6 the report disposition is exact",
      report.disposition
      == "proved-collared-zero-pachner-bipyramid-normalization-v3")
check("F7 the report does not claim global kernel completeness",
      "geometric-kernel completeness" in " ".join(report.nonclaims))


section("G. Adversarial fail-closed controls")

check("G1 Z22 rejects a source whose opposite diagonal already exists",
      rejects(lambda: cz.instantiate_z22(pc.tetra_macroball(pc.K0_BITS), (0, 1))))
check("G2 Z31 rejects an incomplete degree-four link",
      rejects(lambda: cz.instantiate_z31(vk.all_zero_bipyramid_macroball(4), 0)))
check("G3 Z13 rejects a nonfresh vertex identifier",
      rejects(lambda: cz.instantiate_z13(context_source, 0,
                                         new_vertex_identifier=0)))
check("G4 Z13 rejects a nonzero changed patch",
      rejects(lambda: cz.instantiate_z13(context_source, 2)))
check("G5 the bipyramid compiler rejects n below three",
      rejects(lambda: cz.compile_bipyramid_normalization(2)))
bad_schema = reseal_schema(replace(
    presentation.schema_cells[0], interface_edge_nodes=()))
check("G6 removing the full edge interface fails after resealing",
      not bad_schema.verifies())
bad_guard = reseal_guard(replace(
    z22.occurrence.guard, uses_phi_oracle=True))
check("G7 enabling a Phi oracle fails after resealing",
      not bad_guard.verifies(z22.source))
bad_occurrence = reseal_occurrence(replace(
    z22.occurrence, exact_inverse_replay=False))
check("G8 erasing inverse replay fails after resealing",
      not bad_occurrence.verifies())
duplicated_context = reseal_occurrence(replace(
    z22.occurrence,
    unchanged_face_ids=(z22.occurrence.unchanged_face_ids
                        + (z22.occurrence.unchanged_face_ids[0],))))
check("G9 duplicating a context face identifier fails after resealing",
      not duplicated_context.verifies())
bad_lift = reseal_lift(replace(
    z22.lift, source_intersection=()))
check("G10 shrinking the source intersection fails after resealing",
      not bad_lift.verifies(z22.occurrence))
bad_lift2 = reseal_lift(replace(
    z13.lift, unchanged_complement_literal=False))
check("G11 discarding the unchanged complement fails after resealing",
      not bad_lift2.verifies(z13.occurrence))
bad_step = reseal_step(replace(z31, lift=bad_lift2))
check("G12 crossing occurrence and lift certificates fails",
      not bad_step.verifies())
path4 = theorem.panel_paths[1]
bad_minimality = reseal_minimality(replace(
    path4.minimality, required_opening_steps=0))
check("G13 deleting the mandatory opening lower bound fails",
      not bad_minimality.verifies())
bad_path = reseal_path(replace(path4, total_length=4))
check("G14 shortening the certified n=4 path fails after resealing",
      not bad_path.verifies())
bad_reindex = reseal_reindex(replace(
    path4.terminal_reindex, family_digest="0" * 64))
bad_reindex_path = reseal_path(replace(path4, terminal_reindex=bad_reindex))
check("G15 an unregistered zero-cost tetrahedral bridge fails after resealing",
      not bad_reindex_path.verifies())
bad_report = reseal_report(replace(report, disposition="global-kernel-complete"))
check("G16 an overpromoted report disposition fails after resealing",
      not bad_report.verifies())


EXPECTED = 95
if PASS != EXPECTED:
    raise AssertionError(f"FAIL: expected exactly {EXPECTED} checks, observed {PASS}")

print(f"\nExperiment 124 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Certificate digest: {report.report_digest}", flush=True)
