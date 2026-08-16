"""Experiment 110 -- higher rewrite maps and honest labels (Work 95).

Run with the project Sage launcher because the historical Work-69 positive
control uses polynomial-module matrices::

    /home/ogi/miniforge3/envs/apoly/bin/sage -python -u \
        experiments/exp110_higher_rewrite_maps.py

The gate reconstructs raw incidence and route boundaries independently,
checks the degreewise maps before reading any quotient-style rank data, and
then exercises the concrete finite-pointed-string relabelling category.  Its
small cardinality panel is only a regression; the generic finite restriction
is compiled in Lean in the final section.
"""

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

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import labelled_rewrite_functor as labelled  # noqa: E402
from apoly import polygraphic_resolution as resolution  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp110 accepts no arguments")


PASSED = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASSED
    if not bool(condition):
        raise AssertionError(f"{label}: {detail!r}")
    PASSED += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException] = Exception,
            text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def file_digest(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def json_digest(value: object, *, sort_keys: bool = True) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=sort_keys, separators=(",", ":"),
    ).encode()).hexdigest()


def independent_rank(matrix: resolution.IntegerMatrix) -> int:
    if matrix.nrows == 0 or matrix.ncols == 0:
        return 0
    return int(sp.Matrix(matrix.entries).rank())


def independent_boundary(linearization: resolution.OccurrenceLinearization,
                         relation: resolution.RelationOccurrence
                         ) -> tuple[tuple[str, int], ...]:
    coefficients = Counter(relation.left_path)
    coefficients.subtract(relation.right_path)
    return tuple(sorted((key, value) for key, value in coefficients.items()
                        if value))


def independent_cycle(linearization: resolution.OccurrenceLinearization,
                      relation: resolution.RelationOccurrence) -> bool:
    edges = {row.key: row for row in linearization.generators}
    incidence: Counter[str] = Counter()
    for key, coefficient in independent_boundary(linearization, relation):
        edge = edges[key]
        incidence[edge.source_key] -= coefficient * edge.orientation
        incidence[edge.target_key] += coefficient * edge.orientation
    return not +incidence and not -incidence


def independent_parallel_paths(
    linearization: resolution.OccurrenceLinearization,
    relation: resolution.RelationOccurrence,
) -> bool:
    edges = {row.key: row for row in linearization.generators}

    def endpoints(path: tuple[str, ...]) -> tuple[str, str] | None:
        if not path:
            return (relation.source_key, relation.target_key) \
                if relation.source_key == relation.target_key else None
        if any(key not in edges for key in path):
            return None
        route = tuple(edges[key] for key in path)
        if any(first.target_key != second.source_key
               for first, second in zip(route, route[1:])):
            return None
        return route[0].source_key, route[-1].target_key

    expected = relation.source_key, relation.target_key
    return endpoints(relation.left_path) == endpoints(relation.right_path) == expected


def payload_digest(value: object) -> str:
    return hashlib.sha256(repr(value).encode("utf-8")).hexdigest()


def resealed_reordered_aggregate(
    higher: resolution.HigherRewriteComparison,
) -> resolution.HigherRewriteComparison:
    pac = higher.pac
    selected = None
    for relation_index, relation in enumerate(pac.relations):
        for field in ("left_path", "right_path"):
            path = getattr(relation, field)
            for index in range(len(path) - 1):
                swapped = path[:index] + (path[index + 1], path[index]) + path[index + 2:]
                candidate_provisional = replace(relation, **{field: swapped})
                candidate = replace(
                    candidate_provisional,
                    relation_digest=payload_digest(
                        candidate_provisional.canonical_payload
                    ),
                )
                if Counter(swapped) == Counter(path) \
                        and not candidate.verifies_against(pac.generators):
                    selected = relation_index, candidate
                    break
            if selected is not None:
                break
        if selected is not None:
            break
    if selected is None:
        raise AssertionError("the route atlas lost its noncommuting reorder control")
    relation_index, candidate = selected
    relations = list(pac.relations)
    relations[relation_index] = candidate
    provisional_pac = replace(
        pac, relations=tuple(relations), certificate_digest="",
    )
    forged_pac = replace(
        provisional_pac,
        certificate_digest=payload_digest(provisional_pac.canonical_payload),
    )
    provisional_higher = replace(
        higher, pac=forged_pac, aggregate_digest="",
    )
    return replace(
        provisional_higher,
        aggregate_digest=payload_digest(provisional_higher.canonical_payload),
    )


def reseal_cut(
    linearization: resolution.OccurrenceLinearization, **changes: object,
) -> resolution.OccurrenceLinearization:
    provisional = replace(
        linearization, **changes, certificate_digest="",
    )
    return replace(
        provisional,
        certificate_digest=payload_digest(provisional.canonical_payload),
    )


def reseal_nested_cut(
    higher: resolution.HigherRewriteComparison, field: str,
    cut: resolution.OccurrenceLinearization,
) -> resolution.HigherRewriteComparison:
    provisional = replace(higher, **{field: cut}, aggregate_digest="")
    return replace(
        provisional,
        aggregate_digest=payload_digest(provisional.canonical_payload),
    )


def expected_selector(linearization: resolution.OccurrenceLinearization
                      ) -> resolution.IntegerMatrix:
    attached = tuple(
        index for index, row in enumerate(linearization.relations)
        if row.status is resolution.RelationStatus.ATTACHED_FILLER
    )
    return resolution.IntegerMatrix.from_columns(
        len(linearization.relations),
        tuple(tuple(1 if row == index else 0
                    for row in range(len(linearization.relations)))
              for index in attached),
    )


print("Experiment 110 -- higher rewrite maps and honest labels", flush=True)


section("A. Exact occurrence cuts and source typing")

higher = resolution.build_higher_rewrite_comparison()
pac, geometric = higher.pac, higher.geometric
check("A1 the aggregate Work-95 comparison replays", higher.verifies())
check("A2 P_AC has the exact raw occurrence sizes",
      (len(pac.vertices), len(pac.generators), len(pac.relations))
      == (248, 248, 72))
check("A3 G_total has the exact raw occurrence sizes",
      (len(geometric.vertices), len(geometric.generators),
       len(geometric.relations)) == (6, 6, 3))
check("A4 the AC family census is 5+22+12+32+1", Counter(
    row.family for row in pac.relations
) == Counter({
    "strict-S-critical": 5,
    "mixed-S/E-critical": 22,
    "internal-E/E": 12,
    "Peiffer/ADD": 16,
    "Peiffer/MUL": 16,
    "Work72-bounded-rewrite/equation": 1,
}))
check("A5 exactly the Work-72 relation is an attached P_AC filler",
      tuple(row.key for row in pac.relations
            if row.status is resolution.RelationStatus.ATTACHED_FILLER)
      == ("work72:Gamma_AZ_comm",))
check("A6 every geometric relation is boundary-only",
      geometric.source_complex.attached_basis == ()
      and all(row.status is resolution.RelationStatus.BOUNDARY_ONLY
              for row in geometric.relations))
check("A7 source pins replay byte-for-byte",
      all(pin.verifies() for item in (pac, geometric)
          for pin in item.source_pins)
      and len(higher.work94_source_pins) == 2
      and all(pin.verifies() for pin in higher.work94_source_pins))
check("A8 Work-94 aggregate digests are bound, not inferred from counts",
      len(higher.pac_work94_digest) == len(higher.geometric_work94_digest) == 64)
check("A9 every Work-94 global disposition remains OPEN",
      higher.work94_dispositions_open and higher.finite_candidate_atlas_only)


section("B. Raw paths before abelianized boundary columns")

all_relations = pac.relations + geometric.relations
check("B1 every relation retains its exact left/right path words",
      all(row.left_path and isinstance(row.right_path, tuple)
          for row in all_relations))
check("B2 independent path abelianization reproduces every sparse boundary",
      all(independent_boundary(item, row) == row.boundary
          for item in (pac, geometric) for row in item.relations))
check("B3 independent endpoint incidence makes every route boundary a cycle",
      all(independent_cycle(item, row)
          for item in (pac, geometric) for row in item.relations)
      and all(independent_parallel_paths(item, row)
              for item in (pac, geometric) for row in item.relations))
zero_shells = tuple(row.key for row in all_relations if not row.boundary)
expected_zero_shells = (
    "internal-E:0", "internal-E:11", "internal-E:5", "internal-E:6",
    "strict:strict-S-critical.0", "strict:strict-S-critical.1",
    "strict:strict-S-critical.2", "strict:strict-S-critical.4",
)
zero_rows = tuple(row for row in all_relations if not row.boundary)
check("B4 the eight zero columns are exact typed diagonal shells",
      zero_shells == expected_zero_shells
      and all(row.left_path == row.right_path and row.left_path
              for row in zero_rows), zero_shells)
check("B4a diagonal shells retain eight separately digested raw rows",
      len({row.key for row in zero_rows}) == 8
      and len({row.relation_digest for row in zero_rows}) == 8
      and all(row.source_key != "" and row.target_key != ""
              for row in zero_rows))
check("B5 no candidate shell is silently promoted to a source cell",
      pac.source_complex.attached_basis == ("work72:Gamma_AZ_comm",)
      and len(pac.source_complex.unattached_boundary_keys) == 71
      and len(geometric.source_complex.unattached_boundary_keys) == 3)
check("B6 the grading freezes the CW/polygraphic dimension shift",
      pac.grading == geometric.grading and pac.grading.dimension_shift == 1
      and pac.grading.next_actual_relation_degree == 3
      and pac.grading.next_polygraphic_dimension == 4)
check("B7 unavailable higher shells remain explicit",
      len(pac.unavailable_higher_shells) == 23
      and len(geometric.unavailable_higher_shells) >= 2)


section("C. Degreewise maps precede ranks and quotients")

for prefix, item, expected_rank, expected_cokernel in (
    ("PAC", pac, 248, 71), ("geometric", geometric, 6, 3),
):
    check(f"C {prefix} degree-zero map is the exact identity",
          item.degreewise_map.f0
          == resolution.IntegerMatrix.identity(len(item.vertices))
          and item.split_kernel_cokernel[0].cokernel_basis == ())
    check(f"C {prefix} generator map is the exact nonzero identity",
          item.degreewise_map.f1
          == resolution.IntegerMatrix.identity(expected_rank)
          and independent_rank(item.degreewise_map.f1) == expected_rank
          and item.split_kernel_cokernel[1].cokernel_basis == ())
    check(f"C {prefix} degree-two map is the attached-cell selector",
          item.degreewise_map.f2 == expected_selector(item)
          and len(item.split_kernel_cokernel[2].cokernel_basis)
          == expected_cokernel)
    check(f"C {prefix} first chain square vanishes exactly",
          item.defect_presentation.d_defect.multiply(item.degreewise_map.f1)
          == item.degreewise_map.f0.multiply(item.source_complex.d1))
    check(f"C {prefix} second chain square vanishes exactly",
          item.defect_presentation.d_syzygy.multiply(item.degreewise_map.f2)
          == item.degreewise_map.f1.multiply(item.source_complex.d2))
    check(f"C {prefix} scalar augmentation kills all generator defects",
          all(edge.scalar_defect == "0" for edge in item.generators)
          and all(
              next(vertex.scalar_value for vertex in item.vertices
                   if vertex.key == edge.source_key)
              == next(vertex.scalar_value for vertex in item.vertices
                      if vertex.key == edge.target_key)
              for edge in item.generators
          ))

check("C13 candidate ranks/nullities are presentation data only",
      (pac.dependencies.candidate_boundary_rank_over_qq,
       pac.dependencies.candidate_relation_nullity_over_qq,
       geometric.dependencies.candidate_boundary_rank_over_qq,
       geometric.dependencies.candidate_relation_nullity_over_qq)
      == (60, 12, 2, 1))
check("C14 neither candidate nullspace is advertised as actual 4-cells",
      not pac.dependencies.candidate_dependencies_are_higher_cells
      and not geometric.dependencies.candidate_dependencies_are_higher_cells
      and not higher.finite_four_dimensional_basis_claim)
check("C15 attached-cell kernels are zero in the finite source cuts",
      pac.dependencies.attached_relation_nullity_over_qq == 0
      and geometric.dependencies.attached_relation_nullity_over_qq == 0
      and all(
          row.kernel_basis == () and row.kernel_free_proved
          and row.cokernel_free_proved
          for item in (pac, geometric)
          for row in item.split_kernel_cokernel
      ))


section("D. Historical control and rejected cross-lane promotions")

control = higher.historical_control
check("D1 the historical Work-69 control replays", control.verifies())
check("D2 graph-cycle maps have exact ranks 8,3,0",
      (control.cycles_to_raw_rank, control.cycles_to_compressed_rank,
       control.cycles_to_minimal_rank) == (8, 3, 0))
check("D3 the minimal Koszul coordinate is genuinely missed",
      control.minimal_map_structurally_zero
      and control.missed_minimal_generator == (1,))
check("D4 no new nonzero Koszul comparison is claimed",
      higher.nonzero_koszul_comparison_claim is False)
check("D5 all three cross-lane failures are typed obstructions",
      tuple(row.identifier for row in higher.obstructions) == (
          "pac-to-hexagon-koszul", "geometric-to-local-gap",
          "pac-to-geometric-higher",
      ) and all(row.verifies() for row in higher.obstructions))
check("D6 arbitrary zero maps and dimension matching are rejected",
      all(not row.arbitrary_zero_map_is_evidence
              and not row.dimensions_used_as_map
              and row.disposition
              is resolution.ComparisonDisposition.REJECTED_TYPE_MISMATCH
              for row in higher.obstructions))


section("E. Concrete finite-pointed-string functor")

campaign = labelled.build_labelled_fi_star_campaign()
functor = labelled.LabelledFIStarFunctor
check("E1 the labelled campaign replays", campaign.verifies())
check("E2 Python names its exact concrete category without a skeleton claim",
      campaign.stability.constructed_category.startswith("FI_*^str:")
      and "skeleton" not in campaign.generic_laws.quantified_objects)
check("E3 the inert basepoint contributes no coordinates",
      tuple((len(functor.object(row).vertex_basis),
             len(functor.object(row).edge_basis),
             len(functor.object(row).filler_basis))
            for row in campaign.small_regression.objects)
      == ((0, 0, 0), (3, 3, 1), (6, 6, 2)))
check("E4 all eight small pointed injections are enumerated",
      campaign.small_regression.arrow_count == 8)
check("E5 the nonidentity two-label transposition is included",
      campaign.small_regression.transposition_count == 1)
check("E6 all nineteen small composable pairs obey composition",
      campaign.small_regression.composable_pair_count == 19
      and campaign.small_regression.all_compositions)
check("E7 every small relabelling obeys both chain squares",
      campaign.small_regression.all_chain_squares)

p3 = labelled.finite_pointed_set(("red", "green", "blue"))
q4 = labelled.finite_pointed_set(("u", "v", "w", "z"), basepoint="base")
injection = labelled.pointed_injection(p3, q4, ("z", "u", "w"))
check("E8 a non-panel injection obeys the generic executable naturality law",
      functor.naturality_law(injection))
check("E9 the generic identity law executes outside the regression panel",
      functor.identity_law(q4))
r5 = labelled.finite_pointed_set(("i", "j", "k", "l", "m"),
                                  basepoint="root")
after = labelled.pointed_injection(q4, r5, ("j", "l", "i", "m"))
check("E10 the generic composition law executes outside the panel",
      functor.composition_law(after, injection))
old_campaign, old_tower = labelled.replay_unlabelled_work73()
old_failure = old_campaign.symmetry_audit.failed_square
independent_residual = tuple(
    (index, int(value)) for index, value in enumerate(
        old_tower.complexes[0].stage.d1.column(old_failure.second_edge)
        - old_tower.complexes[0].stage.d1.column(old_failure.first_edge)
    ) if value
)
check("E11 Work-73 remains its exact unlabelled bound-poset obstruction",
      campaign.work73_obstruction.verifies()
      and old_campaign.verifies(old_tower)
      and old_failure.d1_naturality is False
      and independent_residual == old_failure.residual
      and campaign.work73_obstruction.failure_digest
      == payload_digest(old_failure)
      and campaign.work73_obstruction.fi_upgrade_rejected
      and tuple(labelled.UnlabelledWork73Obstruction.__dataclass_fields__)
      == (
          "source_pin", "tower_source_pins", "actual_category",
          "missing_label_field", "naive_vertex_action", "naive_edge_action",
          "first_failed_square", "failure_bound", "source_vertex",
          "first_edge", "second_edge", "first_target", "second_target",
          "residual", "rank_sequence", "failure_digest",
          "surviving_functor_verified", "fi_upgrade_rejected",
          "obstruction_digest",
      ))
check("E12 representation stability is not inferred",
      not campaign.stability.finite_generation_proved
      and not campaign.stability.stable_range_proved
      and not campaign.stability.character_polynomial_proved
      and not campaign.stability.representation_stability_claimed)


section("F. Adversarial fail-closed mutations")

zero_f1 = resolution.IntegerMatrix.zero(len(pac.generators), len(pac.generators))
check("F1 a post-hoc zero generator map is rejected", not replace(
    pac.degreewise_map, f1=zero_f1, generator_map_nonzero=False,
).verifies(pac.source_complex, pac.defect_presentation))
split_f2 = pac.split_kernel_cokernel[2]
unit_row = split_f2.source_coordinate_images[0]
doubled_entries = tuple(tuple(
    2 if row == unit_row and column == 0 else value
    for column, value in enumerate(values)
) for row, values in enumerate(split_f2.matrix.entries))
doubled_matrix = resolution.IntegerMatrix(
    split_f2.matrix.nrows, split_f2.matrix.ncols, doubled_entries,
)
wrong_control_provisional = replace(
    control, coefficient_domain=resolution.CoefficientDomain.ZZ,
    certificate_digest="",
)
wrong_control = replace(
    wrong_control_provisional,
    certificate_digest=payload_digest(wrong_control_provisional.canonical_payload),
)
check("F2 wrong rings and same-rank nonsplit integral maps are rejected",
      not replace(
          pac.defect_presentation,
          coefficient_domain=resolution.CoefficientDomain.QQ,
      ).verifies()
      and independent_rank(doubled_matrix) == independent_rank(split_f2.matrix)
      and not replace(split_f2, matrix=doubled_matrix).verifies()
      and not wrong_control.verifies())
check("F3 a changed grading shift is rejected",
      not replace(pac.grading, dimension_shift=0).verifies())
empty_left = replace(pac.relations[0], left_path=())
reordered_higher = resealed_reordered_aggregate(higher)
check("F4 erased and reordered same-multiset raw paths are rejected",
      not empty_left.verifies_against(pac.generators)
      and not reordered_higher.pac.verifies()
      and not reordered_higher.verifies())
check("F5 a boundary-only shell cannot carry a filler digest", rejects(
    lambda: replace(pac.relations[0], filler_digest="0" * 64), ValueError,
    "cannot carry"))
check("F6 a false 4-cell promotion flag is rejected", not replace(
    pac.dependencies, candidate_dependencies_are_higher_cells=True,
).verifies(pac.source_complex, pac.defect_presentation))
check("F7 a noninjective pointed map is rejected", rejects(lambda:
    labelled.pointed_injection(p3, q4, ("u", "u", "v")), ValueError,
    "injective"))
check("F8 a basepoint cannot be active", rejects(lambda:
    labelled.finite_pointed_set(("*", "x")), ValueError,
    "basepoint"))
check("F9 finite tests cannot be relabelled as the generic proof", not replace(
    campaign.generic_laws, finite_regression_used_as_proof=True,
).verifies())
check("F10 representation stability cannot be toggled on", not replace(
    campaign.stability, representation_stability_claimed=True,
).verifies())
wrong_failure_provisional = replace(
    campaign.work73_obstruction,
    first_edge=campaign.work73_obstruction.second_edge,
    obstruction_digest="",
)
wrong_failure = replace(
    wrong_failure_provisional,
    obstruction_digest=payload_digest(wrong_failure_provisional.canonical_payload),
)
check("F11 the exact Work-73 failure record is mandatory",
      not replace(
          campaign.work73_obstruction, missing_label_field=False,
      ).verifies()
      and not wrong_failure.verifies())

zero_pac_d1 = resolution.IntegerMatrix.zero(
    len(pac.vertices), len(pac.generators),
)
zero_incidence_cut = reseal_cut(
    pac,
    source_complex=replace(pac.source_complex, d1=zero_pac_d1),
    defect_presentation=replace(
        pac.defect_presentation, d_defect=zero_pac_d1,
    ),
)
zero_incidence_higher = reseal_nested_cut(
    higher, "pac", zero_incidence_cut,
)
zero_geometric_d2 = resolution.IntegerMatrix.zero(
    len(geometric.generators), len(geometric.relations),
)
zero_boundary_cut = reseal_cut(
    geometric,
    defect_presentation=replace(
        geometric.defect_presentation, d_syzygy=zero_geometric_d2,
    ),
    dependencies=replace(
        geometric.dependencies,
        candidate_boundary_rank_over_qq=0,
        candidate_relation_nullity_over_qq=len(geometric.relations),
    ),
)
replacement_index = next(
    index for index, relation in enumerate(pac.relations)
    if relation.status is resolution.RelationStatus.BOUNDARY_ONLY
    and relation.boundary
)
replacement_column = pac.defect_presentation.d_syzygy.column(replacement_index)
wrong_source_d2 = resolution.IntegerMatrix.from_columns(
    len(pac.generators), (replacement_column,),
)
wrong_selector = resolution.IntegerMatrix.from_columns(
    len(pac.relations),
    (tuple(1 if row == replacement_index else 0
           for row in range(len(pac.relations))),),
)
wrong_f2_map = replace(pac.degreewise_map, f2=wrong_selector)
wrong_split_f2 = replace(
    pac.split_kernel_cokernel[2],
    matrix=wrong_selector,
    source_coordinate_images=(replacement_index,),
    cokernel_basis=tuple(
        key for index, key in enumerate(
            pac.defect_presentation.syzygy_presentation_keys
        ) if index != replacement_index
    ),
)
wrong_filler_selection_cut = reseal_cut(
    pac,
    source_complex=replace(pac.source_complex, d2=wrong_source_d2),
    degreewise_map=wrong_f2_map,
    split_kernel_cokernel=(
        pac.split_kernel_cokernel[0], pac.split_kernel_cokernel[1],
        wrong_split_f2,
    ),
)
check("F12 fully resealed incidence, candidate-boundary, and filler-selection cuts fail internally",
      zero_incidence_cut.source_complex.verifies()
      and zero_incidence_cut.defect_presentation.verifies()
      and zero_incidence_cut.degreewise_map.verifies(
          zero_incidence_cut.source_complex,
          zero_incidence_cut.defect_presentation,
      )
      and zero_incidence_cut.certificate_digest
      == payload_digest(zero_incidence_cut.canonical_payload)
      and not zero_incidence_cut.verifies()
      and not zero_incidence_higher.verifies()
      and zero_boundary_cut.defect_presentation.verifies()
      and zero_boundary_cut.dependencies.verifies(
          zero_boundary_cut.source_complex,
          zero_boundary_cut.defect_presentation,
      )
      and not zero_boundary_cut.verifies()
      and wrong_filler_selection_cut.source_complex.verifies()
      and wrong_filler_selection_cut.degreewise_map.verifies(
          wrong_filler_selection_cut.source_complex,
          wrong_filler_selection_cut.defect_presentation,
      )
      and wrong_filler_selection_cut.split_kernel_cokernel[2].verifies()
      and not wrong_filler_selection_cut.verifies())

wrong_digest_cut = reseal_cut(pac, presentation_digest="0" * 64)
wrong_pin_cut = reseal_cut(pac, source_pins=(control.source_pins[0],))
wrong_digest_higher = reseal_nested_cut(higher, "pac", wrong_digest_cut)
wrong_work94_pin_provisional = replace(
    higher, work94_source_pins=(control.source_pins[0],), aggregate_digest="",
)
wrong_work94_pin_higher = replace(
    wrong_work94_pin_provisional,
    aggregate_digest=payload_digest(wrong_work94_pin_provisional.canonical_payload),
)
wrong_work94_role_pin = replace(
    higher.work94_source_pins[0], role="forged provenance role",
)
wrong_work94_role_provisional = replace(
    higher,
    work94_source_pins=(wrong_work94_role_pin, higher.work94_source_pins[1]),
    aggregate_digest="",
)
wrong_work94_role_higher = replace(
    wrong_work94_role_provisional,
    aggregate_digest=payload_digest(
        wrong_work94_role_provisional.canonical_payload
    ),
)
check("F13 presentation digests and source-pin registries are exact bindings",
      wrong_digest_cut.certificate_digest
      == payload_digest(wrong_digest_cut.canonical_payload)
      and not wrong_digest_cut.verifies()
      and not wrong_digest_higher.verifies()
      and all(pin.verifies() for pin in wrong_pin_cut.source_pins)
      and not wrong_pin_cut.verifies()
      and wrong_work94_pin_higher.work94_source_pins[0].verifies()
      and not wrong_work94_pin_higher.verifies()
      and wrong_work94_role_pin.verifies()
      and wrong_work94_role_higher.aggregate_digest != higher.aggregate_digest
      and not wrong_work94_role_higher.verifies())

attached_index = next(
    index for index, relation in enumerate(pac.relations)
    if relation.status is resolution.RelationStatus.ATTACHED_FILLER
)
wrong_filler_provisional = replace(
    pac.relations[attached_index], filler_digest="f" * 64,
    relation_digest="0" * 64,
)
wrong_filler = replace(
    wrong_filler_provisional,
    relation_digest=payload_digest(wrong_filler_provisional.canonical_payload),
)
wrong_relations = list(pac.relations)
wrong_relations[attached_index] = wrong_filler
wrong_source_metadata_cut = reseal_cut(pac, relations=tuple(wrong_relations))
wrong_unavailable_cut = reseal_cut(
    geometric, unavailable_higher_shells=("invented-shell",),
)
wrong_nonclaim_cut = reseal_cut(
    pac, exact_nonclaims=pac.exact_nonclaims[:-1],
)
check("F14 full occurrence snapshots and fixed scope metadata are source-bound",
      wrong_filler.verifies_against(pac.generators)
      and wrong_source_metadata_cut.certificate_digest
      == payload_digest(wrong_source_metadata_cut.canonical_payload)
      and not wrong_source_metadata_cut.verifies()
      and not wrong_unavailable_cut.verifies()
      and not wrong_nonclaim_cut.verifies())

wrong_campaign_pin_provisional = replace(
    campaign, work72_pin=control.source_pins[0], aggregate_digest="",
)
wrong_campaign_pin = replace(
    wrong_campaign_pin_provisional,
    aggregate_digest=payload_digest(wrong_campaign_pin_provisional.canonical_payload),
)
wrong_obstruction_pin_provisional = replace(
    campaign.work73_obstruction,
    source_pin=control.source_pins[0], obstruction_digest="",
)
wrong_obstruction_pin = replace(
    wrong_obstruction_pin_provisional,
    obstruction_digest=payload_digest(
        wrong_obstruction_pin_provisional.canonical_payload
    ),
)
wrong_obstruction_campaign_provisional = replace(
    campaign, work73_obstruction=wrong_obstruction_pin, aggregate_digest="",
)
wrong_obstruction_campaign = replace(
    wrong_obstruction_campaign_provisional,
    aggregate_digest=payload_digest(
        wrong_obstruction_campaign_provisional.canonical_payload
    ),
)
check("F15 labelled Work-72 and Work-73 source pins are exact registries",
      wrong_campaign_pin.work72_pin.verifies()
      and wrong_campaign_pin.aggregate_digest
      == payload_digest(wrong_campaign_pin.canonical_payload)
      and not wrong_campaign_pin.verifies()
      and wrong_obstruction_pin.source_pin.verifies()
      and wrong_obstruction_pin.obstruction_digest
      == payload_digest(wrong_obstruction_pin.canonical_payload)
      and not wrong_obstruction_pin.verifies()
      and not wrong_obstruction_campaign.verifies())


class DuckCertificate:
    certificate_digest = pac.certificate_digest
    regression_digest = campaign.small_regression.regression_digest
    obstruction_digest = campaign.work73_obstruction.obstruction_digest

    @staticmethod
    def verifies(*_args) -> bool:
        return True

    def __eq__(self, _other: object) -> bool:
        return True


duck = DuckCertificate()
duck_cut = reseal_cut(
    pac,
    source_complex=duck,
    defect_presentation=duck,
    degreewise_map=duck,
    split_kernel_cokernel=(duck, duck, duck),
    dependencies=duck,
)
check("F16 the standalone occurrence verifier rejects resealed duck dependencies",
      not duck_cut.verifies())

duck_higher_provisional = replace(
    higher,
    pac=duck,
    geometric=duck,
    historical_control=duck,
    obstructions=(duck, duck, duck),
    aggregate_digest="",
)
duck_higher = replace(
    duck_higher_provisional,
    aggregate_digest=payload_digest(duck_higher_provisional.canonical_payload),
)
check("F17 the higher aggregate rejects fully resealed duck subcertificates",
      not duck_higher.verifies())

duck_campaign_provisional = replace(
    campaign,
    work72_pin=duck,
    generic_laws=duck,
    small_regression=duck,
    work73_obstruction=duck,
    stability=duck,
    aggregate_digest="",
)
duck_campaign = replace(
    duck_campaign_provisional,
    aggregate_digest=payload_digest(duck_campaign_provisional.canonical_payload),
)
check("F18 the labelled aggregate rejects fully resealed duck subcertificates",
      not duck_campaign.verifies())

canonical_pin = higher.work94_source_pins[0]
foreign_module_pin = replace(canonical_pin, module="apoly.geometric_fdt")
traversal_pin = replace(
    canonical_pin,
    module="apoly.squier_modulo",
    artifact="../apoly/squier_modulo.py",
)
absolute_pin = replace(
    canonical_pin,
    artifact=str((ROOT / canonical_pin.artifact).resolve()),
)
non_python_pin = replace(
    canonical_pin,
    module="apoly.squier_modulo",
    artifact="apoly/squier_modulo.txt",
)


class SourcePinDuck:
    module = canonical_pin.module
    artifact = canonical_pin.artifact
    sha256 = canonical_pin.sha256
    role = canonical_pin.role

    @staticmethod
    def verifies() -> bool:
        return True

    def __eq__(self, _other: object) -> bool:
        return True


check("F19 source pins reject foreign modules and unsafe paths before import",
      not foreign_module_pin.verifies()
      and not traversal_pin.verifies()
      and not absolute_pin.verifies()
      and not non_python_pin.verifies()
      and not resolution.SourcePin.verifies(SourcePinDuck()))


section("G. Lean generic and finite-restriction gate")

environment = dict(os.environ)
environment["PYTHONDONTWRITEBYTECODE"] = "1"
environment["PYTHONPYCACHEPREFIX"] = "/tmp/apoly-exp110-pycache"
lean = subprocess.run(
    [str(ROOT / "lean-env.sh"), "lake", "env", "lean",
     "EnvLean/HigherRewriteComparison.lean"],
    cwd=ROOT, env=environment, text=True,
    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
)
lean_build = subprocess.run(
    [str(ROOT / "lean-env.sh"), "lake", "build",
     "EnvLean.HigherRewriteComparison"],
    cwd=ROOT, env=environment, text=True,
    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
)
lean_markers = (
    "relabel_id", "relabel_comp", "d1_relabel_natural",
    "d2_relabel_natural", "fiStar_relabel_id", "fiStar_relabel_comp",
    "fiStar_d1_relabel_natural", "fiStar_d2_relabel_natural",
    "work72_d1d2", "pacRawGeneratorMap_nonzero",
    "geometricRawGeneratorMap_nonzero",
    "historical_minimal_map_structurally_zero",
    "pac_fdt_still_open", "geometric_fdt_still_open",
)
check("G1 the Work-95 Lean module compiles and emits its importable object",
      lean.returncode == 0 and lean_build.returncode == 0,
      (lean.stdout + lean_build.stdout)[-1200:]
      if lean.returncode or lean_build.returncode else "")
check("G2 every generic and finite-restriction theorem reaches the gate",
      all(marker in lean.stdout for marker in lean_markers))
check("G3 no admitted theorem depends on sorryAx", "sorryAx" not in lean.stdout)


section("H. Predecessors, artifacts, and repository phase")

required = (
    "apoly/polygraphic_resolution.py",
    "apoly/labelled_rewrite_functor.py",
    "env-lean/EnvLean/HigherRewriteComparison.lean",
    "experiments/exp110_higher_rewrite_maps.py",
    "work-95.md",
)
check("H1 all five primary Work-95 artifacts exist",
      all((ROOT / path).is_file() for path in required))
lean_source = (ROOT / required[2]).read_text(encoding="utf-8")
forbidden_lean = re.compile(r"\b(sorry|admit)\b|^[ \t]*axiom\b", re.MULTILINE)
check("H2 Work-95 Lean has no sorry, admit, or custom axiom declaration",
      forbidden_lean.search(lean_source) is None)

root_lean = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
root_import_count = root_lean.count("import EnvLean.HigherRewriteComparison\n")
ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
check("H3 the aggregate Lean import is exact for the repository phase",
      (ledger["updated_after_work"] < 95 and root_import_count == 0)
      or (ledger["updated_after_work"] >= 95 and root_import_count == 1))

work = " ".join((ROOT / "work-95.md").read_text(
    encoding="utf-8").split()).replace("`", "")
check("H4 the Work log records the exact maps, counts, and phase",
      all(fragment in work for fragment in (
          "248", "72", "6", "3", "F0 = identity", "F1 = identity",
          "F2 = selector", "FI_*^str",
      )) and any(fragment in work for fragment in (
          "independent pre-promotion review", "independently reviewed",
      )))
check("H5 the Work log ends in the exact Work-96 scope and nonclaims",
      all(fragment in work for fragment in (
          "Recommended next scope", "Work 96", "15 research units",
          "not claim", "representation stability", "homotopy basis",
      )))

predecessor_paths = tuple(
    next((ROOT / "experiments").glob(f"exp{number}_*.py"))
    for number in range(94, 110)
)
predecessor_env = {
    **os.environ,
    "PATH": (
        f"{Path(sys.executable).resolve().parent}:"
        f"{os.environ.get('PATH', '')}"
    ),
}
predecessor_runs = tuple(subprocess.run(
    [sys.executable, str(path)], cwd=ROOT, text=True,
    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    env=predecessor_env,
) for path in predecessor_paths)
predecessor_failures = tuple(
    (path.name, run.returncode, run.stdout[-700:])
    for path, run in zip(predecessor_paths, predecessor_runs)
    if run.returncode != 0 or "0 FAIL" not in run.stdout
)
check("H6 every Audit-4 predecessor exp94 through exp109 passes",
      not predecessor_failures, predecessor_failures)

production = "\n".join(
    (ROOT / path).read_text(encoding="utf-8") for path in required[:2]
)
check("H7 production uses no random, float, timeout, or numerical fallback",
      all(token not in production for token in (
          "import random", "from random", "numpy", "float(",
          "time.time", "timeout=",
      )))

records = ledger["records"]
artifact_items = list(ledger["artifact_index"].items())
check("H8 the exact inherited Work-0--93 ledger prefix remains frozen",
      json_digest(records[:98])
      == "2449ec2970c19d2d6ffc7b7934b2b947b97b0ecd4c96608ec500b622a4db8dba"
      and json_digest(dict(artifact_items[:98]))
      == "84c620ca3a7b50f3e1725df829a5d7b728b72c7f9b7b69701a771dc87f75e1f4"
      and json_digest(artifact_items[:98], sort_keys=False)
      == "f13cc7ba3da4630e6078611c0bc1d4edc335df7d2d87fdd030b955b69229dab8")
records_by_id = {row["id"]: row for row in records}
work94_required = (
    "apoly/squier_modulo.py", "apoly/geometric_fdt.py",
    "env-lean/EnvLean/SquierModulo.lean",
    "env-lean/EnvLean/GeometricFDT.lean",
    "experiments/exp109_squier_modulo.py", "work-94.md",
)
work94_row = records_by_id["rewrite.geometric-fdt"]
work94_planned_row = {
    "id": "rewrite.geometric-fdt",
    "status": "open",
    "object": "finite derivation type for the exact frozen geometric polygraphic presentation",
    "hypotheses": [
        "a finite exact presentation",
        "an actual finite homotopy basis or a fully adapted sourced criterion",
        "double and globular coherence scopes remain explicit",
    ],
    "quantifiers": "not established; planned Work 94 applies only to G_total and does not update the broad rewrite.fdt record without identical scope",
    "scope": "planned presentation-specific FDT verdict, separate from four-rule AC FDT and global pi0 connectivity",
    "evidence": ["audit-4.md", "audit-4-coverage.md"],
    "permitted_wording": "FDT for the final geometric presentation remains a scoped Work-94 question",
    "forbidden_wording": "bounded homology, convergence of another presentation, or pi0 completeness proves geometric FDT",
}
work94_promoted_row = {
    "id": "rewrite.geometric-fdt",
    "status": "open",
    "object": "finite derivation type for the exact frozen geometric polygraphic presentation",
    "hypotheses": [
        "the exact Work-85 finite computad G_total with four M_v generators, empty M_h, two E_geom generators, and exact finite indexing",
        "a selected convergent R/E/S role and an occurrence-complete coherent square atlas",
        "an actual finite homotopy basis or a fully adapted sourced criterion with every comparison homotopy",
        "double and globular coherence scopes remain explicit",
    ],
    "quantifiers": "all raw proof paths and all identities among relations of exact G_total under its declared contexts, substitutions, and whiskerings; no result is transferred from P_AC or bounded ground controls",
    "scope": "Work 94 proves exact finite-computad indexing but leaves G_total double coherence, globular coherence, and FDT open at named missing orientation, filler, homotopy-basis, globular-adapter, and finite-Tietze premises; broad rewrite.fdt and four-rule AC records remain unchanged",
    "evidence": list(work94_required),
    "permitted_wording": "G_total is a finite computad; its double coherence, globular coherence, and FDT remain OPEN with named blockers",
    "forbidden_wording": "finite indexing, bounded word decompositions or homology, failed sufficient criteria, or an all-M_v two-cycle proves coherence or non-FDT, or transfers to broad or four-rule objects",
}
work94_planned = (
    ledger["updated_after_work"] == 93
    and work94_row == work94_planned_row
    and ledger["artifact_index"]["rewrite.geometric-fdt"]
    == ["audit-4.md", "audit-4-coverage.md"]
)
work94_promoted = (
    ledger["updated_after_work"] >= 94
    and work94_row == work94_promoted_row
    and ledger["artifact_index"]["rewrite.geometric-fdt"]
    == list(work94_required)
)
check("H9 Work 94 is only in its exact planned or promoted phase",
      work94_planned or work94_promoted)

target = "rewrite.higher-linearization"
target_row = records_by_id[target]
planned_target_row = {
    "id": target,
    "status": "open",
    "object": "degreewise higher comparison maps from raw polygraphic cells to defect and kernel-gap complexes, with honest labelled functoriality",
    "hypotheses": [
        "Works 83-85 and 94 have frozen their source and target complexes",
        "all rings, gradings, generator maps, and chain homotopies are explicit",
        "finite-pointed-set actions satisfy generic functor laws",
    ],
    "quantifiers": "not established; planned Work 95 rejects every rank analogy lacking an actual map",
    "scope": "planned higher linearization and FI_* screen; no nonzero Koszul comparison or representation stability is presupposed",
    "evidence": ["audit-4.md", "audit-4-coverage.md"],
    "permitted_wording": "typed higher comparison and labelled-functor maps remain Work-95 obligations",
    "forbidden_wording": "matching ranks or three bounded stages define a chain map, FI module, or representation-stability theorem",
}
promoted_target_row = {
    "id": target,
    "status": "computed",
    "object": "integral degreewise maps from the exact finite P_AC and G_total raw-occurrence cuts to their signed occurrence-defect presentations, together with the honest finite-pointed-label relabelling functor",
    "hypotheses": [
        "the frozen Work-94 candidate atlases, with only work72:Gamma_AZ_comm attached",
        "the desuspended grading and ZZ coefficient ring, exact ordered path words and endpoints, and split coordinate maps F0, F1, and F2",
        "the Work-69 QQ[a,b] control remains separately typed",
        "finite pointed objects and basepoint-preserving injections, with inert basepoint",
    ],
    "quantifiers": "all 248/248/72 P_AC and 6/6/3 G_total finite-cut coordinates; the one/zero attached C2 sources; every constructor-valid finite pointed object and basepoint-preserving injection in the declared Python and Lean interfaces",
    "scope": "F0 and F1 are identities and F2 is the exact attached-shell selector, with degree-2 cokernels ZZ^71 and ZZ^3; candidate QQ nullities 12 and 1 are not four-cells; all three cross-lane maps and the Work-73 FI_* upgrade remain absent",
    "evidence": list(required),
    "permitted_wording": "the declared finite cuts have exact nonzero integral chain maps and generic pointed-label functor laws, with the stated split cokernels and typed comparison failures",
    "forbidden_wording": "candidate shells or nullspaces form a homotopy basis or four-cells, the Work-69 Koszul direction has been mapped from these cuts, Work 73 is an FI_* module, or FDT, finite generation, or representation stability follows",
}
planned = (
    ledger["updated_after_work"] < 95
    and target_row == planned_target_row
    and ledger["artifact_index"][target]
    == ["audit-4.md", "audit-4-coverage.md"]
)
promoted = (
    ledger["updated_after_work"] >= 95
    and target_row == promoted_target_row
    and ledger["artifact_index"][target] == list(required)
)
check("H10 Work 95 is only in its exact planned or promoted phase",
      planned or promoted)
check("H11 broad and four-rule FDT claims remain OPEN", all(
    records_by_id[key]["status"] == "open" for key in (
        "rewrite.fdt", "rewrite.four-rule-ac-convergence",
        "rewrite.four-rule-fdt",
    )
))
coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
stage_rows = tuple(line for line in coverage.splitlines()
                   if line.startswith("| 95 | `exp110` |"))
check("H12 coverage has exactly one phase-aware Work-95 marker",
      len(stage_rows) == 1
      and any(word in stage_rows[0] for word in ("planned", "live", "complete")))
hashes = {path: file_digest(path) for path in required}
check("H13 every primary artifact has a distinct lowercase SHA-256",
      all(re.fullmatch(r"[0-9a-f]{64}", value) for value in hashes.values())
      and len(set(hashes.values())) == len(hashes))


section("I. Reproducibility manifest")

check("I1 both primary builders are deterministic cached builders",
      resolution.build_higher_rewrite_comparison() is higher
      and labelled.build_labelled_fi_star_campaign() is campaign)
check("I2 all aggregate and source digests are lowercase SHA-256",
      all(re.fullmatch(r"[0-9a-f]{64}", value) for value in (
          higher.aggregate_digest, campaign.aggregate_digest,
          higher.pac_work94_digest, higher.geometric_work94_digest,
          *(pin.sha256 for pin in higher.work94_source_pins),
          *(pin.sha256 for item in (pac, geometric) for pin in item.source_pins),
          *(pin.sha256 for pin in control.source_pins),
          campaign.work72_pin.sha256,
          campaign.work73_obstruction.source_pin.sha256,
          *(pin.sha256 for pin in campaign.work73_obstruction.tower_source_pins),
      )))

print("\nArtifact SHA-256", flush=True)
for path, value in hashes.items():
    print(f"  {path}: {value}", flush=True)
print(f"  higher aggregate: {higher.aggregate_digest}", flush=True)
print(f"  labelled aggregate: {campaign.aggregate_digest}", flush=True)
print(f"  zero abelianized shells retained: {len(zero_shells)}", flush=True)
EXPECTED_CHECKS = 87
if PASSED != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASSED}")
print(f"\nSUMMARY: {PASSED} PASS, 0 FAIL", flush=True)
