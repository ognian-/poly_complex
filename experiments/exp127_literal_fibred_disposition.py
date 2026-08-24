#!/usr/bin/env python3
"""Work-112 gate for the exact literal v3.1 fibred disposition."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(sys.argv[0]).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import collared_zero_pachner as cz  # noqa: E402
from apoly import defect_wallet as dw  # noqa: E402
from apoly import literal_fibred_disposition as lf  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp127 accepts no arguments")


WORK112_SOURCE_SHA256 = (
    "ea5679c40307c7d8282fc9f41a56b33c617f814fdf67218446bdadab4c70aab5"
)
WORK112_LEAN_SHA256 = (
    "04569992e7e7afb28a8da7a10a0e78dfee5f8908e9fbdb94adf8ca6c8b5f7668"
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


def rejects(callable_, exceptions=(TypeError, ValueError, AssertionError)) -> bool:
    try:
        callable_()
    except exceptions:
        return True
    return False


def reseal(value, digest_field: str):
    return replace(value, **{
        digest_field: lf._sha256(value.canonical_payload),
    })


def active_cutoff(value, cutoff: int) -> tuple[int, ...]:
    sphere = lf._semantic(value)
    return tuple(sorted(
        len(face.cycle) for face in sphere.faces
        if len(face.cycle) >= cutoff
        and am.face_is_active(sphere, face.identifier)
    ))


def active_without_negative_units(value) -> tuple[int, ...]:
    sphere = lf._semantic(value)
    labels = sphere.label_map
    return tuple(sorted(
        len(face.cycle) for face in sphere.faces
        if len(face.cycle) >= 4
        and all(labels[vertex].kind not in (am.LabelKind.ZERO, am.LabelKind.NEG_ONE)
                for vertex in face.cycle)
    ))


def triangular_prism() -> am.Macroball:
    n = 3
    cycles = (
        (0, 2, 1),
        (3, 4, 5),
        (0, 1, 4, 3),
        (1, 2, 5, 4),
        (2, 0, 3, 5),
    )
    sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(i, am.AtomicLabel.zero()) for i in range(6)),
        tuple(am.SemanticFace(i, cycle) for i, cycle in enumerate(cycles)),
        "exp127-triangular-prism-mutant",
    )
    return am.canonical_macroball(sphere)


def split_cube_side() -> am.Macroball:
    cube = lf.all_zero_prism_macroball(4)
    faces = tuple(
        face for face in cube.semantic.faces if face.identifier != 2
    ) + (
        am.SemanticFace(2, (0, 1, 5)),
        am.SemanticFace(6, (0, 5, 4)),
    )
    sphere = am.SemanticSphere(
        cube.semantic.vertices,
        tuple(sorted(faces, key=lambda face: face.identifier)),
        "exp127-split-cube-side-mutant",
    )
    return am.canonical_macroball(sphere)


print("Experiment 127 -- Work-112 literal fibred disposition", flush=True)

report = lf.build_literal_fibred_disposition()
inventory = report.inventory
invariant = report.invariant
steps = lf.build_representative_steps()
cancellation = report.cancellation_family
prisms = report.prism_family


section("A. Exact version boundary and disposition")

check("A1 the Work-112 report replays", report.verifies())
check("A2 the selected presentation is exactly v3.1",
      report.presentation_identifier == lf.V31_PRESENTATION_IDENTIFIER
      == "M_total/post-audit5/defect-wallet-pilot/v3.1")
check("A3 the exact presentation digest is source-bound",
      report.presentation_digest == lf.V31_PRESENTATION_DIGEST
      == "9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de")
check("A4 the literal geometric-kernel theorem is refuted",
      report.disposition.startswith("refuted-literal-v3.1-geometric-kernel"))
check("A5 countable zero-fibre moduli are part of the disposition",
      "countable-polygon-spectrum-moduli" in report.disposition)
check("A6 the strongest theorem is path soundness plus noninjectivity",
      "preserves Phi" in report.strongest_original_category_theorem
      and "not injective" in report.strongest_original_category_theorem)
check("A7 the scope names only the recursively expanded exact category",
      "six typed step variants" in report.scope)
check("A8 exactly eight nonclaims remain explicit", len(report.nonclaims) == 8)
check("A9 the Work82 external counit seam remains conditional",
      "conditional" in report.nonclaims[0])
check("A10 the countable result is only a lower bound",
      "lower bounds" in report.nonclaims[1])
check("A11 the three other faithful occurrence lifts remain open",
      all(word in report.nonclaims[2]
          for word in ("factor", "occurrence", "birth")))
check("A12 localized categories are not identified with literal geometry",
      "Morse-localized" in report.nonclaims[3])
check("A13 no carrier transcript or path bound is claimed",
      "carrier transcript" in report.nonclaims[4])
check("A14 no coherence or FDT claim is imported",
      "finite derivation type" in report.nonclaims[5])
check("A15 Python quotient identities remain unfaithful",
      "not faithful" in report.nonclaims[6])
check("A16 tau triangles are excluded from the semantic invariant",
      "never treated" in report.nonclaims[7])
check("A17 the report digest is content-bound",
      report.report_digest == lf._sha256(report.canonical_payload))


section("B. Recursive generator inventory and triangular census")

check("B1 the recursive inventory replays", inventory.verifies())
check("B2 the manifest chain is v3.1 to v3 to v2 to Work85",
      inventory.presentation_digest == lf.V31_PRESENTATION_DIGEST
      and inventory.work109_digest == lf.WORK109_PRESENTATION_DIGEST
      and inventory.work102_digest == lf.WORK102_PRESENTATION_DIGEST
      and inventory.work85_digest != inventory.work102_digest)
check("B3 all six typed variants occur exactly once as rows",
      tuple(row.kind for row in inventory.rows) == tuple(lf.V31StepKind))
check("B4 the exact slot vector is 4,4,2,4,1,6",
      tuple(row.slot_count for row in inventory.rows) == (4, 4, 2, 4, 1, 6))
check("B5 the total registry has exactly 21 slots",
      inventory.total_registered_slots == 21)
check("B6 exactly fourteen directed horizontal cells are registered",
      inventory.exact_horizontal_directed_count == 14)
check("B7 the four Work82 vertical schemas are exact",
      inventory.exact_vertical_schema_count == 4
      and inventory.row(lf.V31StepKind.VERTICAL).entry_ids
      == tuple(row.identifier for row in bf.M_V))
check("B8 both retained Work85 structural equations are exact",
      inventory.exact_old_structural_count == 2)
check("B9 the Work109 tetra reindex is one schema family",
      inventory.exact_new_structural_family_count == 1)
check("B10 exactly ten contextual schemas have an AST census",
      len(inventory.contextual_schema_census) == 10)
check("B11 every changed semantic face has exact AST degree three",
      all(set(row.source_face_degrees + row.target_face_degrees) == {3}
          for row in inventory.contextual_schema_census))
check("B12 the Work109 changed-face counts are exact",
      tuple((len(row.source_face_degrees), len(row.target_face_degrees))
            for row in inventory.contextual_schema_census[:4])
      == ((2, 2), (2, 2), (1, 3), (3, 1)))
check("B13 the Work110 changed-face counts are exact",
      tuple((len(row.source_face_degrees), len(row.target_face_degrees))
            for row in inventory.contextual_schema_census[4:])
      == ((9, 13), (13, 9), (13, 13), (13, 13), (13, 9), (9, 13)))
check("B14 every contextual typed API requires a literal complement",
      all("literal" in row.context_policy
          for row in inventory.contextual_schema_census))
check("B15 all four retained v2 lift digests are exact",
      len(inventory.retained_v2_generator_digests) == 4)
check("B16 naked Work79 schemas are explicitly excluded",
      "Work-79" in inventory.excluded_rows[0])
check("B17 raw debt is explicitly excluded",
      "M_debt" in inventory.excluded_rows[1])
check("B18 unlifted occurrence rules and v3.2 are excluded",
      "Work-86" in inventory.excluded_rows[2]
      and "v3.2" in inventory.excluded_rows[3])
check("B19 tau triangles are explicitly excluded",
      "tau(S)" in inventory.excluded_rows[4])
check("B20 all eight frozen source pins replay from raw bytes",
      len(inventory.source_pins) == 8
      and all(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest
              for path, digest in inventory.source_pins))


section("C. Typed total steps and both polygon spectra")

check("C1 the invariant certificate replays", invariant.verifies())
check("C2 the cutoff is exactly four", invariant.cutoff == 4)
check("C3 all ten census digests are source-bound",
      invariant.contextual_schema_census_digests
      == tuple(row.census_digest for row in inventory.contextual_schema_census))
check("C4 all four v2 ground lift digests are source-bound",
      invariant.ground_v2_generator_digests
      == inventory.retained_v2_generator_digests)
check("C5 both old structural IDs are source-bound",
      len(invariant.structural_transport_ids) == 2)
check("C6 all vertical IDs are source-bound",
      len(invariant.vertical_schema_ids) == 4)
check("C7 every raw family has one digest-bound Lean constructor bridge",
      tuple(row.kind for row in invariant.family_proofs)
      == tuple(lf.V31StepKind)
      and all(row.verifies(inventory) for row in invariant.family_proofs))
check("C8 arbitrary finite path induction is asserted",
      invariant.arbitrary_finite_path_length is True)
check("C9 opaque Work79 and raw debt are not admitted",
      invariant.opaque_work79_schema_admitted is False
      and invariant.raw_debt_admitted is False)
check("C10 exactly 21 representatives are spectrum-blind admitted",
      len(steps) == 21 and all(row.admits(inventory) for row in steps))
check("C11 all admitted representatives receive derived family proofs",
      all(invariant.proves_step(row) for row in steps))
check("C12 exactly 21 representative typed certificates replay",
      len(steps) == 21 and all(row.verifies(inventory) for row in steps))
check("C13 representative counts match every registry slot",
      Counter(row.kind for row in steps)
      == Counter({row.kind: row.slot_count for row in inventory.rows}))
check("C14 every step has exactly one typed payload",
      all(len(row.payloads) == 1 for row in steps))
check("C15 every step preserves H from actual endpoint snapshots",
      all(lf.active_polygon_spectrum(row.source)
          == lf.active_polygon_spectrum(row.target) == row.active_spectrum
          for row in steps))
check("C16 every step preserves P from actual endpoint snapshots",
      all(lf.polygon_spectrum(row.source)
          == lf.polygon_spectrum(row.target) == row.polygon_spectrum_value
          for row in steps))
check("C17 every step preserves Phi from actual endpoints",
      all(row.source.phi_srepr == row.target.phi_srepr for row in steps))
check("C18 the four vertical representatives cover all Mv kinds",
      {row.vertical_occurrence.kind for row in steps
       if row.kind is lf.V31StepKind.VERTICAL} == set(bf.VerticalMoveKind))
check("C19 every v2 horizontal endpoint has empty polygon spectrum",
      all(row.polygon_spectrum_value == () for row in steps
          if row.kind is lf.V31StepKind.V2_HORIZONTAL))
check("C20 both Work85 total reindexes replay",
      sum(row.kind is lf.V31StepKind.WORK85_STRUCTURAL for row in steps) == 2)
check("C21 all four Work109 directions replay",
      {row.zero_pachner.occurrence.kind for row in steps
       if row.kind is lf.V31StepKind.ZERO_PACHNER}
      == set(cz.ZeroPachnerKind))
check("C22 the tetrahedral structural family has empty P",
      next(row for row in steps
           if row.kind is lf.V31StepKind.TETRA_REINDEX).polygon_spectrum_value == ())
check("C23 all six Work110 compound directions replay",
      {row.wallet_compound.occurrence.kind for row in steps
       if row.kind is lf.V31StepKind.WALLET_COMPOUND}
      == set(dw.WalletCellKind))


polygon_context = dw._build_context(
    ((30, am.AtomicLabel.atom(2)),
     (31, am.AtomicLabel.atom(3)),
     (32, am.AtomicLabel.atom(4))),
    ((105, (30, 31, 32)),
     (900, (0, 5, 31, 30)),
     (901, (5, 10, 32, 31)),
     (902, (0, 30, 32, 10))),
)
polygon_path = dw.compile_work54_wallet_path(polygon_context)
polygon_objects = tuple(lf.certified_object(state.macroball)
                        for state in polygon_path.states)
check("C24 a nonvacuous polygon context has H=(4,) throughout",
      tuple(lf.active_polygon_spectrum(row) for row in polygon_objects)
      == ((4,),) * 4)
check("C25 the same context has P=(4,4,4) throughout",
      tuple(lf.polygon_spectrum(row) for row in polygon_objects)
      == ((4, 4, 4),) * 4)
check("C26 Work110 deliberately changes the cutoff-three spectrum",
      active_cutoff(polygon_objects[0], 3)
      != active_cutoff(polygon_objects[1], 3))


section("D. Unconditional cancellation-family obstruction")

check("D1 the cancellation theorem replays", cancellation.verifies())
check("D2 its domain is every exact n>=0", "n>=0" in cancellation.degree_domain)
check("D3 the symbolic H formula is exact",
      cancellation.spectrum_formula
      == "H(G([+x_1^n,-x_1^n]))=(n+4,n+4); H(G(empty))=()")
check("D4 the symbolic Phi formula is exact",
      cancellation.phi_formula.endswith("=0"))
check("D5 the diagnostic panel includes Work111 degree 125",
      cancellation.panel_degrees == (0, 1, 2, 5, 125))
check("D6 every panel witness replays",
      all(row.verifies() for row in cancellation.panel))
check("D7 panel spectra are 4,5,6,9,129 in duplicate",
      tuple(row.source_active_spectrum for row in cancellation.panel)
      == ((4, 4), (5, 5), (6, 6), (9, 9), (129, 129)))
check("D8 every source retains two signed occurrences",
      all(len(row.source_occurrences) == 2 for row in cancellation.panel))
check("D9 every source collection is exactly zero",
      all(row.collection_zero for row in cancellation.panel))
check("D10 every target occurrence tuple is literal empty",
      all(row.empty_occurrences == () for row in cancellation.panel))
check("D11 every source and target has exact Phi zero",
      all(row.source_phi_srepr == row.empty_phi_srepr for row in cancellation.panel))
check("D12 every source is separated from empty by H",
      cancellation.every_member_separated_from_empty
      and all(row.source_active_spectrum != row.empty_active_spectrum
              for row in cancellation.panel))
check("D13 distinct degrees are pairwise separated",
      cancellation.pairwise_separated)
check("D14 Nat injects into zero-fibre components",
      cancellation.countable_component_injection
      and cancellation.component_injection.verifies(invariant)
      and "EqvGen" in cancellation.component_injection.component_relation)
check("D15 the panel is explicitly not the universal proof source",
      "not the source" in cancellation.proof_basis[-1])
degree_zero = cancellation.panel[0]
check("D16 the cutoff-four quadrilateral case already suffices",
      degree_zero.source_active_spectrum == (4, 4))
check("D17 opposite sign is active rather than cancelled from H",
      active_without_negative_units(degree_zero.source) == (4,)
      and lf.active_polygon_spectrum(degree_zero.source) == (4, 4))
check("D18 replacing the multiset by a set loses multiplicity",
      tuple(sorted(set(degree_zero.source_active_spectrum))) == (4,)
      != degree_zero.source_active_spectrum)
check("D19 cutoff five would miss the minimal witness",
      active_cutoff(degree_zero.source, 5) == ())


section("E. Independent all-zero prism family")

check("E1 the prism theorem replays", prisms.verifies())
check("E2 the domain is every exact n>=4", "n>=4" in prisms.domain)
check("E3 the exact shape formulas are recorded",
      prisms.shape_formula
      == ("vertices=2*n", "edges=3*n", "faces=n+2",
          "semantic_triangles=0", "tau_triangles=6*n",
          "carrier_tetrahedra=6*n"))
check("E4 every prism panel witness replays",
      all(row.verifies() for row in prisms.panel))
check("E5 panel sizes are independent",
      prisms.panel_sizes == (4, 5, 8, 16))
check("E6 every prism has zero semantic triangles",
      all(row.semantic_triangle_count == 0 for row in prisms.panel))
check("E7 tau triangles are nonzero and not semantic faces",
      all(row.tau_triangles == 6 * row.side_count > 0
          for row in prisms.panel))
check("E8 P has exact cardinality n+2",
      all(len(row.prism_polygon_spectrum) == row.side_count + 2
          for row in prisms.panel))
check("E9 P separates every prism from empty",
      prisms.every_member_separated_from_empty
      and all(row.prism_polygon_spectrum != row.empty_polygon_spectrum
              for row in prisms.panel))
check("E10 spectrum cardinality separates distinct n",
      prisms.pairwise_separated
      and len({len(row.prism_polygon_spectrum) for row in prisms.panel})
      == len(prisms.panel))
check("E11 active H intentionally cannot see all-zero prisms",
      all(row.prism_active_spectrum == () for row in prisms.panel))
check("E12 every prism has exact Phi zero and U empty",
      all(row.prism_phi_srepr == row.empty_phi_srepr
          and am.u_occurrences(row.prism.semantic_macroball.rebuild()) == ()
          for row in prisms.panel))
cube = prisms.panel[0]
check("E13 the cube has V8 E12 F6 and 24 carrier tetrahedra",
      (cube.vertices, cube.edges, cube.faces, cube.carrier_tetrahedra)
      == (8, 12, 6, 24))
check("E14 the triangular prism is excluded from the inert family",
      rejects(lambda: lf.all_zero_prism_macroball(3)))
triangular = triangular_prism()
check("E15 the excluded triangular prism really admits Work109 Z13",
      cz.instantiate_z13(triangular, 0).verifies())
split_cube = split_cube_side()
check("E16 a split cube side really admits Work109 Z22",
      cz.instantiate_z22(split_cube, (0, 5)).verifies())
prism_root = lf.certified_object(cube.prism.semantic_macroball)
prism_one_four = min(
    (row for row in bf.vertical_neighbors(prism_root.certified_fibre.current)
     if row.kind is bf.VerticalMoveKind.ONE_FOUR),
    key=lambda row: (row.site, row.inverse_site),
)
prism_refined = bf.transport_vertical(prism_root.certified_fibre, prism_one_four)
check("E17 a noncanonical vertical prism refinement preserves semantic P",
      prism_refined.verifies()
      and len(prism_refined.current.oriented_tetrahedra) == 27
      and lf.polygon_spectrum(lf.certified_object(prism_refined))
      == cube.prism_polygon_spectrum)


section("F. Ladder disposition and adversarial mutations")

check("F1 every typed ladder arrow verifies",
      all(row.verifies() for row in report.ladder))
check("F2 carrier-fibre connectivity is first non-unconditional",
      next(row.identifier for row in report.ladder
           if row.first_non_unconditional) == "carrier-fibre-connectivity")
check("F3 semantic-section reduction is first refuted",
      next(row.identifier for row in report.ladder
           if row.first_refuted) == "semantic-section-reduction")
status = {row.identifier: row.status for row in report.ladder}
check("F4 forward projection and occurrence classification are proved",
      status["certified-carrier-projection"] is lf.LadderStatus.PROVED
      and status["occurrence-classification"] is lf.LadderStatus.PROVED)
check("F5 the all-four lift is refuted while three rules stay open",
      status["all-four-cartesian-occurrence-lifts"]
      is lf.LadderStatus.REFUTED_V31
      and "remain separately open" in next(
          row.evidence for row in report.ladder
          if row.identifier == "all-four-cartesian-occurrence-lifts"))
check("F6 Phi component classification is refuted",
      status["component-classification-by-Phi"]
      is lf.LadderStatus.REFUTED_V31)
semantic_section_evidence = next(
    row.evidence for row in report.ladder
    if row.identifier == "semantic-section-reduction"
)
check("F7 semantic-section failure uses prisms and excludes cancellation",
      "all-zero n-prisms" in semantic_section_evidence
      and "cancellation objects are not used" in semantic_section_evidence)

forged_total = reseal(replace(
    inventory, total_registered_slots=20,
), "inventory_digest")
check("F8 a self-resealed stale total count fails", not forged_total.verifies())
forged_exclusion = reseal(replace(
    inventory, excluded_rows=inventory.excluded_rows[1:],
), "inventory_digest")
check("F9 admitting arbitrary Work79 syntax fails", not forged_exclusion.verifies())
forged_census = reseal(replace(
    inventory.contextual_schema_census[0],
    source_face_degrees=(3, 4),
    maximum_changed_face_valence=4,
), "census_digest")
check("F10 a changed quadrilateral self-reseal fails", not forged_census.verifies())
forged_cutoff_three = reseal(replace(invariant, cutoff=3), "certificate_digest")
check("F11 cutoff three fails the exact invariant contract",
      not forged_cutoff_three.verifies())
forged_cutoff_five = reseal(replace(invariant, cutoff=5), "certificate_digest")
check("F12 cutoff five fails the exact invariant contract",
      not forged_cutoff_five.verifies())
first_step = steps[0]
forged_spectrum = reseal(replace(
    first_step, active_spectrum=(999,),
), "step_digest")
check("F13 forged spectrum metadata is admitted but not certified",
      forged_spectrum.admits(inventory)
      and invariant.proves_step(forged_spectrum)
      and not forged_spectrum.verifies(inventory)
      and invariant.certify_path(
          forged_spectrum.source, (forged_spectrum,)
      ).verifies(invariant))
forged_double_payload = reseal(replace(
    first_step, v2_horizontal=next(
        row.v2_horizontal for row in steps
        if row.kind is lf.V31StepKind.V2_HORIZONTAL
    ),
), "step_digest")
check("F14 a two-payload tagged step fails admission",
      not forged_double_payload.admits(inventory)
      and not forged_double_payload.verifies(inventory))
forged_kind = reseal(replace(
    first_step, kind=lf.V31StepKind.WALLET_COMPOUND,
), "step_digest")
check("F15 a payload under the wrong variant fails admission",
      not forged_kind.admits(inventory)
      and not forged_kind.verifies(inventory))
forged_cancellation = reseal(replace(
    cancellation, pairwise_separated=False,
), "theorem_digest")
check("F16 removing pairwise separation fails",
      not forged_cancellation.verifies())
forged_component = reseal(replace(
    cancellation.component_injection,
    component_relation="trusted component Boolean without a quotient",
), "certificate_digest")
forged_countable = reseal(replace(
    cancellation, component_injection=forged_component,
), "theorem_digest")
check("F17 removing the EqvGen component adapter fails",
      not forged_countable.verifies())
forged_prism_active = reseal(replace(
    cube, prism_active_spectrum=(4, 4, 4, 4, 4, 4),
), "witness_digest")
check("F18 using H rather than P for all-zero prisms fails",
      not forged_prism_active.verifies())
forged_prism_formula = reseal(replace(
    prisms, spectrum_formula="H(P_n) is nonempty",
), "theorem_digest")
check("F19 a false active-prism formula fails",
      not forged_prism_formula.verifies())
forged_ladder = tuple(
    replace(row, status=lf.LadderStatus.OPEN)
    if row.identifier == "semantic-section-reduction" else row
    for row in report.ladder
)
forged_report = reseal(replace(report, ladder=forged_ladder), "report_digest")
check("F20 reopening the refuted semantic unit fails",
      not forged_report.verifies())

zero_context = dw._build_context(
    ((30, am.AtomicLabel.zero()),
     (31, am.AtomicLabel.atom(3)),
     (32, am.AtomicLabel.atom(4))),
    ((105, (30, 31, 32)),
     (900, (0, 5, 31, 30)),
     (901, (5, 10, 32, 31)),
     (902, (0, 30, 32, 10))),
)
zero_path = dw.compile_work54_wallet_path(zero_context)
zero_objects = tuple(lf.certified_object(state.macroball)
                     for state in zero_path.states)
check("F21 activity is recomputed after a context label mutation",
      tuple(lf.active_polygon_spectrum(row) for row in zero_objects)
      == ((),) * 4)
check("F22 P ignores that activity mutation and remains literal",
      tuple(lf.polygon_spectrum(row) for row in zero_objects)
      == ((4, 4, 4),) * 4)


section("G. Focused Lean and source commitments")

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
dynamic_loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
lean_paths = [
    lean_root / "lib/lean",
    ROOT / "env-lean/.lake/build/lib/lean",
    *sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")),
]
lean_command = [
    str(dynamic_loader),
    "--library-path",
    ":".join((
        str(glibc_root / "lib64"),
        str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"),
    )),
    str(lean_bin / "lean"),
    str(ROOT / "env-lean/EnvLean/LiteralFibredDisposition.lean"),
]
lean = subprocess.run(
    lean_command,
    cwd=ROOT,
    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
         "LEAN_PATH": ":".join(str(path) for path in lean_paths)},
    text=True,
    capture_output=True,
    check=False,
)
check("G1 the focused Lean module compiles", lean.returncode == 0,
      lean.stdout + lean.stderr)
lean_text = (ROOT / "env-lean/EnvLean/LiteralFibredDisposition.lean").read_text()
check("G2 both H and P triangular replacements are formally derived",
      "theorem triangularReplacement_preserves_longActiveSpectrum" in lean_text
      and "theorem triangularReplacement_preserves_longPolygonSpectrum" in lean_text)
check("G3 the exact six-constructor semantic relation is formal",
      "inductive V31SemanticStep" in lean_text
      and "theorem v31SemanticStep_preserves_H" in lean_text
      and "theorem v31SemanticStep_preserves_P" in lean_text)
check("G4 all-degree cancellation separation is formal",
      "theorem cancellationFamily_pairwise_separated" in lean_text)
check("G5 all-prism separation is formal",
      "theorem prismFamily_pairwise_separated" in lean_text)
check("G6 the EqvGen component injection is formally derived",
      "theorem cancellationFamily_component_injection" in lean_text
      and "Quotient.exact sameComponent" in lean_text)
check("G7 the production source matches its external commitment",
      hashlib.sha256((ROOT / "apoly/literal_fibred_disposition.py").read_bytes()).hexdigest()
      == WORK112_SOURCE_SHA256)
check("G8 the Lean source matches its external commitment",
      hashlib.sha256((ROOT / "env-lean/EnvLean/LiteralFibredDisposition.lean").read_bytes()).hexdigest()
      == WORK112_LEAN_SHA256)


print(
    "\nDigests: "
    f"inventory={inventory.inventory_digest} "
    f"invariant={invariant.certificate_digest} "
    f"component={cancellation.component_injection.certificate_digest} "
    f"cancellation={cancellation.theorem_digest} "
    f"prism={prisms.theorem_digest} report={report.report_digest}",
    flush=True,
)
print(f"Experiment 127 complete: {PASS} PASS, 0 FAIL", flush=True)
