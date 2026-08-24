#!/usr/bin/env python3
"""Work-110 gate for the defect-graded collared-wallet pilot."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import inspect
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(sys.argv[0]).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import audit4_contracts as a4  # noqa: E402
from apoly import collared_zero_pachner as cz  # noqa: E402
from apoly import defect_wallet as dw  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp125 accepts no arguments")


# Filled only after the production sources are stable.  These commitments are
# external to the files being hashed and hence cannot self-certify.
WORK110_SOURCE_SHA256 = (
    "16350e8f20e84f4db69a35da21906b7d54680bbaed121d7013555eb35ad70952"
)
WORK110_LEAN_SHA256 = (
    "3780514cc5f2f5cb6f0894f6d4472b754104d65841ae3840a2db58251978524d"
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


def reseal(value, digest_field: str):
    return replace(value, **{digest_field: dw._sha256(value.canonical_payload)})


def reseal_disk(value: cz.CollaredSemanticDisk) -> cz.CollaredSemanticDisk:
    return replace(value, disk_digest=cz._sha256(value.canonical_payload))


print("Experiment 125 -- Work-110 defect-wallet pilot", flush=True)

report = dw.build_work110_report()
presentation = report.presentation
canonical = report.canonical_pilot
atom_context = report.atom_context_pilot

# A second interior subdivision demonstrates that the unchanged-context
# matcher is structural rather than a two-case lookup table.
rich_context = dw._build_context(
    (
        (98, am.AtomicLabel.atom(2)),
        (99, am.AtomicLabel.atom(3)),
    ),
    (
        (105, (0, 5, 99)),
        (902, (5, 98, 99)),
        (903, (98, 0, 99)),
        (900, (5, 10, 98)),
        (901, (10, 0, 98)),
    ),
)
rich_path = dw.compile_work54_wallet_path(rich_context)
polygon_context = dw._build_context(
    (
        (30, am.AtomicLabel.atom(2)),
        (31, am.AtomicLabel.atom(3)),
        (32, am.AtomicLabel.atom(4)),
    ),
    (
        (105, (30, 31, 32)),
        (900, (0, 5, 31, 30)),
        (901, (5, 10, 32, 31)),
        (902, (0, 30, 32, 10)),
    ),
)
polygon_path = dw.compile_work54_wallet_path(polygon_context)


section("A. Version boundary and provenance")

check("A1 the Work-110 report replays", report.verifies())
check("A2 the v3.1 presentation replays", presentation.verifies())
check("A3 the presentation identifier is fresh",
      presentation.identifier
      == "M_total/post-audit5/defect-wallet-pilot/v3.1")
check("A4 the predecessor is the frozen Work-109 presentation",
      presentation.predecessor_identifier
      == cz.COLLARED_PRESENTATION_IDENTIFIER)
check("A5 the Work-109 presentation digest is exact",
      presentation.predecessor_presentation_digest
      == dw.WORK109_PRESENTATION_DIGEST
      == "bdeb939ef14bd5889743ab37e9cbe432bc58e71758e6f88142f58de96172a2af")
check("A6 the Work-109 report digest is exact",
      presentation.predecessor_report_digest
      == dw.WORK109_REPORT_DIGEST
      == "bea1da4e7579d3f3d0debb8484ac132d065085cd0cf1ed9f3a8e718f454939be")
check("A7 the exact Work-54 source is externally pinned",
      report.work54_document_sha256
      == dw.WORK54_DOCUMENT_SHA256
      == hashlib.sha256((ROOT / "work-54.md").read_bytes()).hexdigest())
check("A8 exactly six directed schemas are registered",
      len(presentation.schemas) == len(tuple(dw.WalletCellKind)) == 6)
check("A9 exactly three reversible family identifiers are registered",
      presentation.reversible_family_ids
      == ("Mh/v3.1/defect-wallet/e01",
          "Mh/v3.1/defect-wallet/e13",
          "Mh/v3.1/defect-wallet/e39"))
check("A10 the report disposition is pilot-scoped",
      report.disposition == "proved-exact-work54-collared-wallet-pilot-v3.1"
      and "exact T0-T1-T3-T9" in report.scope)
check("A11 the category-level defect certificate replays",
      presentation.category_certificate.verifies()
      and presentation.category_certificate
      == dw.build_defect_category_certificate())


section("B. Defect grading and inverse-closed compound cells")

schemas = {schema.kind: schema for schema in presentation.schemas}
edges = {kind: dw._build_defect_edge(kind) for kind in dw.WalletCellKind}
forward_kinds = (
    dw.WalletCellKind.E01_FORWARD,
    dw.WalletCellKind.E13_FORWARD,
    dw.WalletCellKind.E39_FORWARD,
)
check("B1 every registered defect edge replays",
      all(edge.verifies(kind) for kind, edge in edges.items()))
check("B2 every raw edge is one literal 2--2 flip",
      all(len(edge.removed_triangles) == len(edge.added_triangles) == 2
          for edge in edges.values()))
check("B3 every raw pilot defect is nonzero",
      all(edge.source_potential != edge.target_potential
          and edge.defect != dw.POLY_ZERO for edge in edges.values()))
check("B4 the forward defects are exactly 1-b, b-a, a-1",
      tuple(edges[kind].defect for kind in forward_kinds)
      == (dw.POLY_ONE_MINUS_B,
          dw.Poly4(0, -1, 1, 0),
          dw.Poly4(-1, 1, 0, 0)))
check("B5 target wallets equal source wallets plus defects",
      all(edge.target_wallet == edge.source_wallet + edge.defect
          for edge in edges.values()))
check("B6 the three forward defects telescope to zero",
      sum((edges[kind].defect for kind in forward_kinds), dw.POLY_ZERO)
      == dw.POLY_ZERO)
check("B7 reverse defects are literal negatives",
      all(edges[dw._inverse_kind(kind)].defect == -edges[kind].defect
          for kind in dw.WalletCellKind))
check("B8 inverse pointers are involutive",
      all(dw._inverse_kind(dw._inverse_kind(kind)) is kind
          for kind in dw.WalletCellKind))
check("B9 raw flips remain in M_debt",
      all(edge.raw_evidence_kind is a4.MoveClass.DEBT
          for edge in edges.values()))
check("B10 only the whole corrected cell is marked M_exact",
      all(edge.corrected_evidence_kind is a4.MoveClass.EXACT
          for edge in edges.values())
      and presentation.evidence_separation
      == ("raw flips remain M_debt",
          "only whole compound cells enter M_exact"))
check("B11 every schema has a declared reverse schema",
      all(schemas[dw._inverse_kind(kind)].inverse_identifier == kind.value
          for kind in dw.WalletCellKind))
check("B12 every source and target patch has the uniform bound at most 13",
      all(schema.source_selected_face_bound <= 13
          and schema.target_selected_face_bound <= 13
          for schema in schemas.values()))
check("B13 every compound cell is a closed Work-79 finite AST",
      all(type(schema.local_schema) is a4.LocalSchema
          and schema.local_schema.bound.policy
          is a4.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE
          for schema in schemas.values()))
check("B14 each AST interface alternates three vertices with actual edges",
      all(schema.local_schema.before.interface_nodes
          == schema.local_schema.after.interface_nodes
          == ("v0", "e0x10", "v10", "e5x10", "v5", "e0x5")
          for schema in schemas.values()))


section("C. Literal wallets and arbitrary unchanged contexts")

check("C1 the canonical one-face context is a certified disk",
      canonical.context.verifies()
      and canonical.context.disk_counts == (3, 3, 1))
check("C2 the atom-whiskered three-face context is a certified disk",
      atom_context.context.verifies()
      and atom_context.context.disk_counts == (4, 6, 3))
check("C3 the independently refined five-face context is certified",
      rich_context.verifies() and rich_context.disk_counts == (5, 9, 5))
check("C3b a regular context with polygonal faces is certified",
      polygon_context.verifies() and polygon_context.disk_counts == (6, 9, 4))
check("C4 all contexts have the same complete oriented collar",
      all(context.oriented_boundary == (0, 5, 10)
          for context in (canonical.context, atom_context.context,
                          rich_context, polygon_context)))
check("C5 the nontrivial contexts retain their literal labels",
      atom_context.context.extra_vertices
      == ((99, am.AtomicLabel.atom(2)),)
      and rich_context.extra_vertices
      == ((98, am.AtomicLabel.atom(2)), (99, am.AtomicLabel.atom(3))))
check("C6 all four structurally different paths replay",
      canonical.verifies() and atom_context.verifies()
      and rich_path.verifies() and polygon_path.verifies())
check("C7 the base route is the exact Work-54 route",
      all(path.base_route == (0, 1, 3, 9)
          for path in (canonical, atom_context, rich_path, polygon_path)))
check("C8 the base potentials are the exact Work-54 profile",
      tuple(state.base_potential.coefficients for state in canonical.states)
      == ((1, 1, 1, 1), (0, 1, 2, 1),
          (0, 2, 1, 1), (1, 1, 1, 1)))
check("C9 the wallet profile is exactly 0, 1-b, 1-a, 0",
      canonical.wallet_profile
      == (dw.POLY_ZERO, dw.POLY_ONE_MINUS_B,
          dw.POLY_ONE_MINUS_A, dw.POLY_ZERO))
check("C10 wallet atom geometry has the declared signed contributions",
      all(atom.verifies()
          for state in canonical.states for atom in state.wallet.atoms))
check("C11 empty states have no wallet vertices",
      tuple(
          tuple(vertex.identifier for vertex in state.macroball.rebuild().semantic.vertices
                if vertex.identifier in (20, 21, 22))
          for state in (canonical.states[0], canonical.states[3])
      ) == ((), ()))
check("C12 the 1-b wallet has exactly vertices 21 and 20",
      tuple(atom.vertex_identifier for atom in canonical.states[1].wallet.atoms)
      == (21, 20))
check("C13 the 1-a wallet has exactly vertices 22 and 20",
      tuple(atom.vertex_identifier for atom in canonical.states[2].wallet.atoms)
      == (22, 20))
check("C14 every augmented total is constant within each context",
      all(len(set(path.augmented_phi_profile)) == 1
          for path in (canonical, atom_context, rich_path, polygon_path)))
check("C15 distinct unchanged contexts change only the common summand",
      len({path.augmented_phi_profile[0]
           for path in (canonical, atom_context, rich_path, polygon_path)}) == 4)


section("D. Collared occurrences and public inverses")

check("D1 all twelve forward pilot occurrences replay",
      all(step.occurrence.verifies()
          for path in (canonical, atom_context, rich_path, polygon_path)
          for step in path.steps))
check("D2 every selected patch is a literal semantic disk",
      all(step.occurrence.source_disk.verifies(step.source.rebuild().semantic)
          and step.occurrence.target_disk.verifies(step.target.rebuild().semantic)
          for step in canonical.steps))
check("D3 the empty selected disk has counts 7,15,9",
      canonical.steps[0].occurrence.source_disk.semantic_counts == (7, 15, 9)
      and canonical.steps[-1].occurrence.target_disk.semantic_counts == (7, 15, 9))
check("D4 either nonempty wallet selected disk has counts 9,21,13",
      all(disk.semantic_counts == (9, 21, 13)
          for disk in (
              canonical.steps[0].occurrence.target_disk,
              canonical.steps[1].occurrence.source_disk,
              canonical.steps[1].occurrence.target_disk,
              canonical.steps[2].occurrence.source_disk,
          )))
check("D5 both sides expose the full three-edge collar",
      all(step.occurrence.source_disk.boundary_edges
          == step.occurrence.target_disk.boundary_edges
          == ((0, 10), (10, 5), (5, 0))
          for step in canonical.steps))
check("D6 no occurrence accepts a requested target or Phi oracle",
      all(step.occurrence.bounded_source_guard_replayed
          and not step.occurrence.uses_requested_target
          and not step.occurrence.uses_phi_oracle
          and not step.occurrence.uses_unbounded_star_metavariable
          for path in (canonical, atom_context, rich_path, polygon_path)
          for step in path.steps))
check("D7 every public inverse replays",
      all(dw.instantiate_inverse(step).verifies()
          for step in canonical.steps))
check("D8 every public inverse swaps literal snapshots",
      all(dw.instantiate_inverse(step).source == step.target
          and dw.instantiate_inverse(step).target == step.source
          for step in canonical.steps))
check("D9 applying the public inverse twice recovers each directed kind",
      all(dw.instantiate_inverse(dw.instantiate_inverse(step)).occurrence.kind
          is step.occurrence.kind for step in canonical.steps))
check("D10 the source matcher rejects the wrong Work-54 state",
      rejects(lambda: dw.instantiate_wallet_step(
          canonical.states[0].macroball.rebuild(),
          dw.WalletCellKind.E13_FORWARD,
          context=canonical.context,
      )))
check("D11 the constructor rejects values outside its source category",
      rejects(lambda: dw.instantiate_wallet_step(
          "not-a-sphere", dw.WalletCellKind.E01_FORWARD,
      )))
occurrence_source = inspect.getsource(dw._build_occurrence)
public_signature = inspect.signature(dw.instantiate_wallet_step)
check("D12 source matching has no requested-target or Phi parameter",
      "target" not in public_signature.parameters
      and "phi_semantic" not in occurrence_source)
saved_phi_semantic = am.phi_semantic


def forbidden_phi_oracle(*_args, **_kwargs):
    raise AssertionError("the bounded matcher touched Phi")


am.phi_semantic = forbidden_phi_oracle
try:
    matcher_without_phi = dw._match_wallet_source(
        canonical.states[0].macroball.rebuild(),
        dw.WalletCellKind.E01_FORWARD,
        canonical.context,
    )
finally:
    am.phi_semantic = saved_phi_semantic
check("D13 the bounded applicability matcher executes with Phi disabled",
      matcher_without_phi)
check("D14 source and target patches replay the registered AST endpoints",
      all(dw._selected_pattern_from_semantic(
              step.source.rebuild().semantic,
              step.occurrence.source.selected_face_ids,
          ) == schemas[step.occurrence.kind].local_schema.before
          and dw._selected_pattern_from_semantic(
              step.target.rebuild().semantic,
              step.occurrence.target.selected_face_ids,
          ) == schemas[step.occurrence.kind].local_schema.after
          for step in canonical.steps))


section("E. Canonical cone-sector carrier lifts")

expected_sector_sizes = ((27, 39), (39, 39), (39, 27))
check("E1 canonical sector tetrahedron counts are exact",
      tuple((len(step.lift.source_sector), len(step.lift.target_sector))
            for step in canonical.steps) == expected_sector_sizes)
check("E2 all selected source and target sectors are certified balls",
      all(step.lift.source_sector_is_ball and step.lift.target_sector_is_ball
          for path in (canonical, atom_context, rich_path, polygon_path)
          for step in path.steps))
check("E3 every sector/complement intersection is exactly the frontier cone",
      all(step.lift.source_intersection
          == step.lift.target_intersection
          == step.lift.common_frontier_cone
          for path in (canonical, atom_context, rich_path, polygon_path)
          for step in path.steps))
check("E4 the frontier cone records all three collar edges",
      all(len(step.lift.common_frontier_cone) == 3
          for step in canonical.steps))
check("E5 canonical one-face contexts contribute three complement tetrahedra",
      all(len(step.lift.source_complement)
          == len(step.lift.target_complement) == 3
          for step in canonical.steps))
check("E6 atom-whiskered contexts contribute nine complement tetrahedra",
      all(len(step.lift.source_complement)
          == len(step.lift.target_complement) == 9
          for step in atom_context.steps))
check("E7 richer five-face contexts contribute fifteen complement tetrahedra",
      all(len(step.lift.source_complement)
          == len(step.lift.target_complement) == 15
          for step in rich_path.steps))
check("E7b polygonal four-face contexts contribute fifteen complement tetrahedra",
      all(len(step.lift.source_complement)
          == len(step.lift.target_complement) == 15
          for step in polygon_path.steps))
check("E8 every unchanged carrier complement is literally equal",
      all(step.lift.unchanged_complement_literal
          and step.lift.source_complement == step.lift.target_complement
          for path in (canonical, atom_context, rich_path, polygon_path)
          for step in path.steps))
check("E9 replacing just the cone sector gives the exact target carrier",
      all(step.lift.exact_carrier_replacement
          for path in (canonical, atom_context, rich_path, polygon_path)
          for step in path.steps))
check("E10 all lift certificates replay against their occurrences",
      all(step.lift.verifies(step.occurrence)
          for path in (canonical, atom_context, rich_path, polygon_path)
          for step in path.steps))


section("F. Path composition and literal terminal discharge")

check("F1 all step targets are the next literal path sources",
      all(step.target == canonical.states[index + 1].macroball
          for index, step in enumerate(canonical.steps)))
check("F2 the three certified defects sum to zero",
      sum(canonical.defect_profile, dw.POLY_ZERO) == dw.POLY_ZERO)
check("F3 endpoint base potentials agree",
      canonical.states[0].base_potential
      == canonical.states[-1].base_potential == dw.POLY_COMMON)
check("F4 endpoint wallets are canonical empty wallets",
      canonical.states[0].wallet.canonical_empty
      and canonical.states[-1].wallet.canonical_empty)
check("F5 terminal discharge is tied to the final geometric step",
      canonical.terminal_discharge.verifies(canonical.steps[-1]))
check("F6 terminal discharge deletes precisely vertices 22 and 20",
      canonical.terminal_discharge.removed_wallet_vertices == (22, 20))
check("F7 no deleted wallet vertex survives in the target sphere",
      all(identifier not in canonical.steps[-1].target.rebuild().semantic.label_map
          for identifier in (22, 20)))
check("F8 the terminal cap is literally the five unsubdivided cap faces",
      canonical.terminal_discharge.target_cap_faces
      == tuple((100 + index, am.SemanticFace(
                   100 + index, ((index + 1) % 6, index, 10),
               ).cycle)
               for index in range(5)))
check("F9 the terminal target carries no wallet-vertex metadata substitute",
      canonical.terminal_discharge.target_wallet_vertices == ()
      and canonical.terminal_discharge.target_is_literal_empty_cap)
check("F10 terminal discharge works unchanged in all nontrivial contexts",
      atom_context.terminal_discharge.verifies(atom_context.steps[-1])
      and rich_path.terminal_discharge.verifies(rich_path.steps[-1])
      and polygon_path.terminal_discharge.verifies(polygon_path.steps[-1]))


section("G. Lean arithmetic and external source commitments")

lean_path = ROOT / "env-lean/EnvLean/DefectWallet.lean"
lean_text = lean_path.read_text(encoding="utf-8")
check("G1 the Lean source hash is externally bound",
      report.lean_source_sha256 == WORK110_LEAN_SHA256
      == hashlib.sha256(lean_path.read_bytes()).hexdigest())
check("G2 every named Lean theorem is present",
      all(f"theorem {name}" in lean_text for name in report.lean_theorems))
check("G3 the Lean source contains no sorry, admit, or axiom declaration",
      "sorry" not in lean_text.lower()
      and "admit" not in lean_text.lower()
      and "axiom " not in lean_text.lower())
check("G4 the Lean layer proves edge augmented-total preservation",
      "theorem edge_augmentedTotal_preserved" in lean_text)
check("G5 the Lean layer proves arbitrary finite defect telescoping",
      "theorem defect_sum_telescopes" in lean_text
      and "theorem wallet_telescopes" in lean_text
      and "theorem path_augmentedTotal_preserved" in lean_text)
check("G6 the Lean layer proves the category cocycle and wallet functor laws",
      all(f"theorem {name}" in lean_text
          for name in presentation.category_certificate.lean_theorems)
      and set(presentation.category_certificate.lean_theorems)
      <= set(report.lean_theorems))
check("G7 the Lean layer proves the exact Work-54 coefficient profile",
      "theorem potential_coefficient_profile" in lean_text
      and "theorem defect_profile" in lean_text)
check("G8 the Lean layer explicitly excludes a geometric-port theorem",
      "no geometric wallet port or collared lift is constructed" in lean_text)
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_run = subprocess.run(
    [str(lean_bin / "lake"), "env", "lean", "EnvLean/DefectWallet.lean"],
    cwd=ROOT / "env-lean",
    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
         "PATH": f"{lean_bin}:{os.environ.get('PATH', '')}"},
    text=True,
    capture_output=True,
    check=False,
)
check("G9 the focused Lean module recompiles", lean_run.returncode == 0,
      lean_run.stderr[-800:] if lean_run.returncode else "Lean PASS")
check("G10 the production Python source is externally hash-bound",
      WORK110_SOURCE_SHA256 != "PENDING"
      and hashlib.sha256((ROOT / "apoly/defect_wallet.py").read_bytes()).hexdigest()
      == WORK110_SOURCE_SHA256)
check("G11 the report keeps the exact pilot nonclaims",
      report.nonclaims == presentation.nonclaims
      and all(term in " ".join(report.nonclaims)
              for term in ("only the exact Work-54", "no uniform",
                           "not paths", "remain open")))


section("H. Adversarial mutation rejection")

schema = schemas[dw.WalletCellKind.E01_FORWARD]
bad_schema = reseal(replace(schema, interface_vertices=(0, 5, 10)),
                    "schema_digest")
check("H1 a reversed collar vertex order is rejected", not bad_schema.verifies())
bad_schema = reseal(replace(schema, interface_edges=schema.interface_edges[:-1]),
                    "schema_digest")
check("H2 an incomplete collar edge set is rejected", not bad_schema.verifies())
bad_schema = reseal(replace(schema, source_selected_face_bound=99),
                    "schema_digest")
check("H3 an unbounded-looking source patch is rejected", not bad_schema.verifies())
bad_local_schema = replace(
    schema.local_schema,
    after=schema.local_schema.before,
)
bad_schema = reseal(replace(schema, local_schema=bad_local_schema), "schema_digest")
check("H4 replacing the target finite AST by the source AST is rejected",
      not bad_schema.verifies())

edge = edges[dw.WalletCellKind.E01_FORWARD]
bad_edge = reseal(replace(edge, raw_evidence_kind=a4.MoveClass.EXACT), "edge_digest")
check("H5 promoting a raw nonzero flip to M_exact is rejected",
      not bad_edge.verifies(dw.WalletCellKind.E01_FORWARD))
bad_edge = reseal(replace(edge, defect=dw.POLY_ZERO), "edge_digest")
check("H6 forging a zero raw defect is rejected",
      not bad_edge.verifies(dw.WalletCellKind.E01_FORWARD))
bad_edge = reseal(replace(edge, target_wallet=dw.POLY_ZERO), "edge_digest")
check("H7 breaking the wallet update equation is rejected",
      not bad_edge.verifies(dw.WalletCellKind.E01_FORWARD))
bad_edge = reseal(replace(edge, corrected_evidence_kind=a4.MoveClass.DEBT),
                  "edge_digest")
check("H8 demoting the registered compound cell to debt is rejected",
      not bad_edge.verifies(dw.WalletCellKind.E01_FORWARD))

wallet = canonical.states[1].wallet
bad_atom = replace(wallet.atoms[0], contribution=dw.POLY_ZERO)
bad_wallet = reseal(replace(wallet, atoms=(bad_atom, wallet.atoms[1])),
                    "wallet_digest")
check("H9 a forged wallet atom contribution is rejected", not bad_wallet.verifies())
bad_wallet = reseal(replace(wallet, canonical_empty=True), "wallet_digest")
check("H10 a nonempty wallet marked canonically empty is rejected",
      not bad_wallet.verifies())

context = canonical.context
bad_context = reseal(replace(context, oriented_boundary=(0, 10, 5)),
                     "context_digest")
check("H11 a context with the selected-disk boundary orientation is rejected",
      not bad_context.verifies())
bad_context = reseal(replace(context, value_srepr="Integer(1)"),
                     "context_digest")
check("H12 a forged context contribution is rejected", not bad_context.verifies())
check("H13 context identifiers colliding with wallet vertices are rejected",
      rejects(lambda: dw._build_context(
          ((20, am.AtomicLabel.one()),),
          ((105, (0, 5, 20)), (900, (5, 10, 20)), (901, (10, 0, 20))),
      )))
check("H14 context face identifiers colliding with selected faces are rejected",
      rejects(lambda: dw._build_context((), ((3, (0, 5, 10)),))))
check("H14b a context violating the Work-80 face-intersection axiom is rejected",
      rejects(lambda: dw._build_context(
          ((30, am.AtomicLabel.atom(2)),),
          ((105, (0, 5, 30, 10)), (900, (5, 10, 30))),
      )))

state = canonical.states[1]
bad_state = reseal(replace(state, augmented_phi_srepr="Integer(0)"),
                   "state_digest")
check("H15 a forged augmented Phi value is rejected", not bad_state.verifies())
bad_state = reseal(replace(state, selected_face_ids=state.selected_face_ids[:-1]),
                   "state_digest")
check("H16 removing one selected face is rejected", not bad_state.verifies())

occurrence = canonical.steps[0].occurrence
bad_occurrence = reseal(replace(occurrence, uses_requested_target=True),
                        "occurrence_digest")
check("H17 a target-aware occurrence flag is rejected",
      not bad_occurrence.verifies())
bad_occurrence = reseal(replace(occurrence, uses_phi_oracle=True),
                        "occurrence_digest")
check("H18 a Phi-aware occurrence flag is rejected", not bad_occurrence.verifies())
bad_occurrence = reseal(replace(occurrence, bounded_source_guard_replayed=False),
                        "occurrence_digest")
check("H19 bypassing the bounded source matcher is rejected",
      not bad_occurrence.verifies())
bad_occurrence = reseal(replace(occurrence, exact_inverse_replay=False),
                        "occurrence_digest")
check("H20 an occurrence without inverse replay is rejected",
      not bad_occurrence.verifies())
wrong_target_occurrence = reseal(replace(
    occurrence,
    target=canonical.states[2],
    target_disk=canonical.steps[1].occurrence.target_disk,
), "occurrence_digest")
check("H21 a same-total but schema-wrong target state is rejected",
      not wrong_target_occurrence.verifies())
bad_disk = reseal_disk(replace(
    occurrence.source_disk,
    boundary_edges=occurrence.source_disk.boundary_edges[:-1],
))
bad_occurrence = reseal(replace(occurrence, source_disk=bad_disk),
                        "occurrence_digest")
check("H22 an occurrence missing one actual collar edge is rejected",
      not bad_occurrence.verifies())

lift = canonical.steps[0].lift
bad_lift = reseal(replace(lift, source_intersection=()), "lift_digest")
check("H23 a forged sector/complement intersection is rejected",
      not bad_lift.verifies(occurrence))
bad_lift = reseal(replace(lift, unchanged_complement_literal=False),
                  "lift_digest")
check("H24 a nonliteral complement certificate is rejected",
      not bad_lift.verifies(occurrence))
bad_lift = reseal(replace(lift, exact_carrier_replacement=False), "lift_digest")
check("H25 a failed exact carrier replacement is rejected",
      not bad_lift.verifies(occurrence))
bad_lift = reseal(replace(lift, arbitrary_literal_context=False), "lift_digest")
check("H26 a forged nonparametric-context flag is rejected",
      not bad_lift.verifies(occurrence))

discharge = canonical.terminal_discharge
bad_discharge = reseal(replace(discharge, target_wallet_vertices=(20,)),
                       "discharge_digest")
check("H27 a metadata-only nonempty terminal wallet is rejected",
      not bad_discharge.verifies(canonical.steps[-1]))
bad_discharge = reseal(replace(discharge, target_cap_faces=()),
                       "discharge_digest")
check("H28 a missing literal terminal cap is rejected",
      not bad_discharge.verifies(canonical.steps[-1]))
final_occurrence = canonical.steps[-1].occurrence
nonempty_target_occurrence = reseal(replace(
    final_occurrence,
    target=canonical.states[1],
    target_disk=canonical.steps[0].occurrence.target_disk,
), "occurrence_digest")
nonempty_target_step = reseal(replace(
    canonical.steps[-1], occurrence=nonempty_target_occurrence,
), "step_digest")
check("H29 a same-total but geometrically nonempty terminal target is rejected",
      not canonical.terminal_discharge.verifies(nonempty_target_step))

bad_path = reseal(replace(
    canonical,
    wallet_profile=(dw.POLY_ZERO,) * 4,
), "path_digest")
check("H30 a forged path wallet profile is rejected", not bad_path.verifies())
bad_path = reseal(replace(
    canonical,
    augmented_phi_profile=(canonical.augmented_phi_profile[0],) * 3
    + ("Integer(0)",),
), "path_digest")
check("H31 a broken augmented-total profile is rejected", not bad_path.verifies())

category_certificate = presentation.category_certificate
bad_category = reseal(replace(
    category_certificate,
    proved_laws=category_certificate.proved_laws[:-1],
), "certificate_digest")
check("H32 deleting a proved category law is rejected", not bad_category.verifies())
bad_presentation = reseal(replace(
    presentation,
    category_certificate=bad_category,
), "presentation_digest")
check("H33 a presentation cannot detach the formal category certificate",
      not bad_presentation.verifies())

bad_presentation = reseal(replace(
    presentation,
    evidence_separation=("raw flips enter M_exact", "forged"),
), "presentation_digest")
check("H34 collapsing M_debt into M_exact is rejected",
      not bad_presentation.verifies())
bad_report = reseal(replace(
    report,
    disposition="proved-global-geometric-kernel-completeness",
), "report_digest")
check("H35 a global-completeness overclaim is rejected", not bad_report.verifies())


print(f"\nExperiment 125 complete: {PASS} PASS, 0 FAIL", flush=True)
