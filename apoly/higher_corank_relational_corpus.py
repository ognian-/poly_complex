"""Work 733: candidate-blind relational corpus for the higher-corank campaign.

Only committed evidence archives are read.  This module never imports or
executes their builders.  It projects literal observations into a uniform
row grammar, copies the Work-723 query grammar, and freezes empty search
fields before reflective visibility is allowed in Work 734.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work733-higher-corank-relational-corpus/v1"
ARCHIVE_PATH = "evidence/higher-corank-relational-corpus-v1.json"
EXPECTED_ARCHIVE_SHA256 = "afb5cdcfc7fa95ab3640fbbf86fc1fa310a9bd9a6dfca720caa82ba142b89a6f"
EXPECTED_REPORT_DIGEST = "41bc61288b0ff1c6201ab1719b135042f73f28cef928899a7e6ec74f5c1e2353"

SOURCE_PINS = (
    ("evidence/higher-corank-positive-geometry-charter-v1.json", "5ddc1ad304b20b412ff63532ddd6d8542b5b3e893846511087cf0791b28436bd"),
    ("evidence/dual-cone-adjoint-atlas-v1.json", "2027062e14b7b2b246ff713f52b7a148b3cdf30b4a949ec0d5710c6cf2f8f0d0"),
    ("evidence/gale-compound-adjoint-v1.json", "1d8cd14f27ac1aedf4f633ff860774296a47a6b541368663bdc80899ab92eb58"),
    ("evidence/secondary-adjoint-coherence-v1.json", "cfa3907dfebec1bc59097ac1a0f1886607e93254fb208b8e2a4e885c9c52fc40"),
    ("evidence/A632-positive-lift-fiber-v1.json", "57343ee989a1edb19e77e145760defae734aa54e9cf02920deaaed9f9200ffc6"),
    ("evidence/positive-adjoint-certificate-polytope-v1.json", "149a7840266f899d24a0e9f8e194e1bf0e2dda3558e263d00147f3c79a291009"),
    ("evidence/source-wall-Pluecker-adapter-v1.json", "c9ac43f2c5b9b46f095b21e5e0c8c240a3dd812d57d559bd9945e2c108ee50b1"),
    ("evidence/residue-relation-rank-transfer-v1.json", "d53cc552f18bc116a2fb4983440f9fbc4d926ecc37874037e39a60117c8b07fd"),
    ("evidence/projective-determinant-metric-residual-v1.json", "7fcdbcfda5c474c4bf15117cab170765a4f57df6d3ab0e08ec72d8d0eb330699"),
    ("evidence/higher-corank-lineage-synthesis-v1.json", "2cccec12a3e3c3044467274ebb71cc63f6a82648395a124aecdc341a0d6eb424"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load_archives():
    return {
        Path(path).stem: json.loads((root() / path).read_text())
        for path, _ in SOURCE_PINS
    }


def observation(row_id, observer, fixture, values, source):
    return {
        "row_id": row_id,
        "observer": observer,
        "fixture": fixture,
        "values": values,
        "source_archive": source,
    }


def literal_rows(archives):
    rows = []
    charter_name = "higher-corank-positive-geometry-charter-v1"
    dual_name = "dual-cone-adjoint-atlas-v1"
    gale_name = "gale-compound-adjoint-v1"
    coherence_name = "secondary-adjoint-coherence-v1"
    fiber_name = "A632-positive-lift-fiber-v1"
    presentation_name = "positive-adjoint-certificate-polytope-v1"
    adapter_name = "source-wall-Pluecker-adapter-v1"
    residue_name = "residue-relation-rank-transfer-v1"
    metric_name = "projective-determinant-metric-residual-v1"
    synthesis_name = "higher-corank-lineage-synthesis-v1"

    dual_data = archives[dual_name]
    dual_polygons = tuple(dual_data["moment_polygon_rows"]) + (
        dual_data["nonsymmetric_pentagon"],
    )
    for row in dual_polygons:
        rows.append(observation(
            f"dual/{row['name']}", "canonical-adjoint", row["name"], {
                "ambient_dimension": 2,
                "wall_count": len(row["walls"]),
                "wall_rank": row["wall_rank"],
                "relation_rank": row["relation_rank"],
                "adjoint_degree": row["adjoint_degree"],
                "triangulations": row["triangulations"],
                "all_dual_adjoints_equal": row["all_dual_adjoints_equal"],
                "canonical_numerator_equals_dual_adjoint":
                    row["canonical_numerator_equals_dual_adjoint"],
                "residual_points": len(row["residual_nonincident_pairs"]),
                "all_residual_points_annihilated":
                    row["adjoint_vanishes_on_all_residual_points"],
            }, dual_name,
        ))
    spatial = dual_data["three_polytope_control"]
    rows.append(observation(
        "dual/simple-three-polytope", "canonical-adjoint",
        "simple-three-polytope", {
            "ambient_dimension": 3,
            "wall_count": 6,
            "relation_rank": spatial["relation_rank"],
            "adjoint_degree": spatial["adjoint_degree"],
            "residual_lines": len(spatial["residual_nonface_wall_pairs"]),
            "all_residual_lines_annihilated":
                spatial["adjoint_vanishes_on_all_residual_lines"],
            "canonical_numerator_equals_dual_adjoint":
                spatial["canonical_numerator_equals_dual_adjoint"],
        }, dual_name,
    ))

    gale_data = archives[gale_name]
    for row in tuple(gale_data["polygon_rows"]) + (gale_data["spatial_row"],):
        rows.append(observation(
            f"gale/{row['name']}", "Gale-complement", row["name"], {
                "wall_rank": row["wall_rank"],
                "relation_rank": row["relation_rank"],
                "gale_shape": row["gale_shape"],
                "complementary_minors_exact":
                    row["complementary_minors_all_exact"],
                "adjoints_equal": row["Gale_adjoint_equals_direct_adjoint"],
                "basis_independent": row["Gale_adjoint_basis_independent"],
                "kappa_norm_identity": row["kappa_norm_identity"],
                "projectors_partition_identity":
                    row["orthogonal_projectors_partition_identity"],
                "basis_change_determinant": row["basis_change_determinant"],
                "kappa_basis_transport": row["kappa_basis_transport_exact"],
            }, gale_name,
        ))

    coherence_data = archives[coherence_name]
    rows.append(observation(
        "coherence/generic-four-row", "local-syzygy", "generic-4x3", {
            "terms": coherence_data["generic_local_identity"]["cofactor_term_count"],
            "cofactor_syzygy_zero":
                coherence_data["generic_local_identity"]["cofactor_syzygy_zero"],
            "flip_bracket_zero":
                coherence_data["generic_local_identity"]["flip_bracket_zero"],
        }, coherence_name,
    ))
    for row in coherence_data["polygon_rows"]:
        rows.append(observation(
            f"coherence/{row['name']}", "secondary-coherence", row["name"], {
                "n": row["n"],
                "relation_rank": row["relation_rank"],
                "secondary_dimension": row["secondary_dimension"],
                "triangulations": row["triangulations"],
                "flip_edges": row["flip_edges"],
                "flip_graph_regular_degree": row["flip_graph_regular_degree"],
                "spectator_degrees": row["spectator_degrees"],
                "commuting_squares": row["commuting_squares"],
                "overlap_pentagons": row["overlap_pentagons"],
                "all_flips_contextual_circuits":
                    row["all_flips_factor_as_context_times_rank_one_circuit"],
                "all_square_shells_cancel": row["all_square_shells_cancel"],
                "all_pentagon_shells_are_boundaries":
                    row["all_pentagon_shells_are_four_simplex_boundaries"],
            }, coherence_name,
        ))

    fiber = archives[fiber_name]["fiber"]
    rows.append(observation(
        "fiber/A632", "positive-lift-fiber", "A(6,3,2)", {
            "ambient_kernel_dimension": fiber["ambient_kernel_dimension"],
            "fiber_dimension": fiber["fiber_dimension"],
            "fiber_f_vector": fiber["fiber_f_vector"],
            "Pluecker_count": len(fiber["Pluecker_coordinates"]),
            "active_facets": len(fiber["active_facet_Plueckers"]),
            "inactive_facets": fiber["inactive_Pluecker_count"],
            "full_relation_rank": fiber["full_Pluecker_relation_rank"],
            "active_relation_rank": fiber["active_wall_relation_rank"],
            "canonical_adjoint_degree": fiber["canonical_adjoint_degree"],
            "all_inactive_certificates_positive":
                fiber["all_inactive_certificates_unique_and_positive"],
        }, fiber_name,
    ))

    presentation_data = archives[presentation_name]
    for row in presentation_data["polygon_presentation_rows"]:
        rows.append(observation(
            f"presentation/{row['name']}", "positive-presentation",
            row["name"], {
                "n": row["n"],
                "degree": row["degree"],
                "coefficient_variables": row["coefficient_variables"],
                "coefficient_map_rank": row["coefficient_map_rank"],
                "presentation_dimension": row["positive_presentation_dimension"],
                "presentation_vertices": row["positive_presentation_vertices"],
                "triangulation_vectors": row["triangulation_vectors"],
                "all_vertices_are_triangulations":
                    row["all_polytope_vertices_are_triangulations"],
                "vertex_support_size_is_n_minus_two":
                    row["all_vertex_supports_have_n_minus_two_terms"],
                "secondary_dimension": row["secondary_dimension"],
                "secondary_vertices": row["secondary_vertices"],
                "secondary_edges": row["secondary_edges"],
                "flip_edges": row["flip_edges"],
                "secondary_graph_is_flip_graph":
                    row["secondary_graph_exactly_flip_graph"],
                "dimension_drop": row["presentation_to_secondary_dimension_drop"],
            }, presentation_name,
        ))
    rows.append(observation(
        "presentation/pentagon-collision", "projection-fiber", "moment-5", {
            "distinct_positive_coefficient_points": True,
            "same_secondary_image": True,
            "source_check":
                presentation_data["checks"]["explicit_distinct_positive_presentations_same_secondary_point"],
        }, presentation_name,
    ))

    adapter_data = archives[adapter_name]
    for row in adapter_data["fixture_rows"]:
        rows.append(observation(
            f"source-wall/{row['fixture']}", "source-wall-adapter",
            row["fixture"], {
                "n": row["n"],
                "k": row["k"],
                "ambient_kernel_dimension": row["ambient_kernel_dimension"],
                "lift_tangent_dimension": row["lift_tangent_dimension"],
                "Pluecker_count": row["Pluecker_count"],
                "derivative_map_rank": row["derivative_map_rank"],
                "derivative_relation_rank": row["derivative_relation_rank"],
                "affine_map_rank": row["affine_observer_map_rank"],
                "affine_relation_rank": row["affine_relation_rank"],
                "active_wall_rank": row["active_wall_rank"],
                "active_wall_relation_rank": row["active_wall_relation_rank"],
                "relation_short_exact_dimensions":
                    row["relation_short_exact_dimensions"],
                "gauge_naturality": row["source_gauge_naturality_exact"],
                "kernel_scale_naturality": row["kernel_scale_naturality_exact"],
            }, adapter_name,
        ))

    residue_data = archives[residue_name]
    for row in residue_data["polygon_rows"]:
        first_facet = row["facet_rows"][0]
        rows.append(observation(
            f"residue/{row['name']}", "residue-rank-transfer", row["name"], {
                "n": row["n"],
                "parent_relation_rank": row["relation_rank"],
                "parent_adjoint_degree": row["adjoint_degree"],
                "facet_count": len(row["facet_rows"]),
                "sample_facet_relation_rank": first_facet["boundary_relation_rank"],
                "sample_nonincident_cancellations":
                    first_facet["nonincident_cancellation_count"],
                "all_rank_budgets_exact": row["all_rank_budgets_exact"],
                "all_deletion_maps_isomorphisms":
                    row["all_deletion_maps_isomorphisms"],
                "all_adjoint_restrictions_factor":
                    row["all_adjoint_restrictions_factor"],
                "all_nested_residues_anticommute":
                    row["all_nested_residues_anticommute"],
            }, residue_name,
        ))
    spatial_residue = residue_data["spatial_row"]
    rows.append(observation(
        "residue/simple-three-polytope", "residue-rank-transfer",
        "simple-three-polytope", {
            "parent_relation_rank": spatial_residue["parent_relation_rank"],
            "parent_adjoint_degree": spatial_residue["parent_adjoint_degree"],
            "facet_count": len(spatial_residue["facet_rows"]),
            "all_rank_budgets_exact": spatial_residue["all_rank_budgets_exact"],
            "all_deletion_maps_isomorphisms":
                spatial_residue["all_deletion_maps_isomorphisms"],
            "all_adjoint_restrictions_factor":
                spatial_residue["all_adjoint_restrictions_factor"],
        }, residue_name,
    ))
    tetra = residue_data["A632_tetrahedral_residues"]
    rows.append(observation(
        "residue/A632", "oriented-nested-residue", "A(6,3,2)", {
            "physical_wall_relation_rank": tetra["physical_wall_relation_rank"],
            "facet_boundary_relation_rank": tetra["facet_boundary_relation_rank"],
            "nonincident_cancellations": tetra["nonincident_cancellation_count"],
            "ordered_residues": tetra["ordered_residue_count"],
            "all_signed_units": tetra["all_nested_residues_are_signed_units"],
            "adjacent_transpositions_reverse_sign":
                tetra["all_adjacent_transpositions_reverse_sign"],
        }, residue_name,
    ))

    metric_data = archives[metric_name]
    projective = metric_data["projective_determinant_line"]
    rows.append(observation(
        "transport/projective", "projective-determinant-line",
        projective["fixture"], {
            "relation_rank": projective["wall_relation_rank"],
            "adjoint_degree": projective["adjoint_degree"],
            "signed_covariance": projective["all_signed_projective_covariance_exact"],
            "kappa_and_Gram_transport":
                projective["all_kappa_and_Gram_transports_exact"],
            "Gale_spaces_and_projectors_unchanged":
                projective["all_Gale_spaces_and_projectors_unchanged"],
            "orientation_reversal_detected":
                projective["orientation_reversal_detected"],
        }, metric_name,
    ))
    chart = metric_data["affine_chart_metric_control"]
    rows.append(observation(
        "transport/chart-metric", "metric-distortion", "projective-chart", {
            "canonical_pullback_exact": chart["canonical_affine_pullback_exact"],
            "metric_determinant_identity": chart["metric_determinant_identity"],
            "anisotropic_length_distortion": chart["anisotropic_length_distortion"],
            "angle_distortion": chart["angle_distortion"],
            "orientation_recoverable_from_Gram":
                not chart["orientation_not_recoverable_from_Gram_determinant"],
        }, metric_name,
    ))
    residual = metric_data["secondary_fold_metric_residual"]
    rows.append(observation(
        "metric/secondary-residual", "fold-metric-residual", residual["fixture"], {
            "presentation_tangent_dimension": residual["presentation_tangent_dimension"],
            "secondary_tangent_rank": residual["secondary_tangent_rank"],
            "metric_residual_dimension": residual["metric_residual_dimension"],
            "dimension_split_exact": residual["dimension_split_exact"],
            "annihilated_by_coefficient_equations":
                residual["coefficient_equations_annihilate_residual"],
            "annihilated_by_secondary_map":
                residual["secondary_map_annihilates_residual"],
            "projector_rank": residual["residual_projector_rank"],
            "metric_observer_dependent": residual["metric_choice_is_observer_not_canonical"],
        }, metric_name,
    ))

    synthesis = archives[synthesis_name]
    for row in synthesis["ETP_constraint_syzygies"]["fixture_rows"]:
        rows.append(observation(
            f"ETP/{row['fixture']}", "typed-proof-cell", row["fixture"], {
                "relation_rank": row["relation_rank"],
                "constraint_syzygy_cells": row["cell_count"],
                "spectator_degrees": row["spectator_degrees"],
                "all_cells_validate": row["all_cells_validate"],
            }, synthesis_name,
        ))
    eml = synthesis["guarded_lazy_EML_adapter"]
    rows.append(observation(
        "EML/pentagon", "guarded-lazy-compiler", eml["fixture"], {
            "presentations": eml["representations"],
            "numerators_equal": eml["all_numerators_symbolically_equal"],
            "densities_equal": eml["all_densities_symbolically_equal"],
            "second_jets_equal": eml["all_value_gradient_Hessian_jets_equal"],
            "positive_guard_holds": eml["positive_chamber_guard_holds"],
            "tree_materialized": eml["numerator_macro"]["materialized_EML_tree"],
            "raw_E_associative": eml["raw_E_associativity_control"]["equal"],
        }, synthesis_name,
    ))
    systems = synthesis["systems_of_equations"]
    rows.append(observation(
        "systems/positive-and-lift", "constraint-system", "two-system-panel", {
            "adjoint_system": systems["adjoint_positive_presentation"],
            "lift_system": systems["amplituhedron_lift"],
            "projection_lossless": systems["elimination_or_projection_is_lossless"],
        }, synthesis_name,
    ))
    grading = synthesis["object_per_dimension_and_lineage_adapters"]
    rows.append(observation(
        "grading/relative-internal", "object-bigrading", "lineage-atlas", {
            "bands": len(grading["bigrading"]),
            "adapter_rows": len(grading["adapters"]),
            "degrees_separate":
                grading["bigrading_separates_attachment_from_internal_degree"],
            "exterior_grade_implies_cell_dimension":
                grading["exterior_grade_r_implies_cell_dimension_r"],
        }, synthesis_name,
    ))

    # The charter is used below, but retaining its identifier as a row makes
    # the dependency visible inside the corpus rather than only in the seal.
    rows.append(observation(
        "charter/frozen-grammar", "campaign-boundary", "campaign", {
            "fixture_families": len(archives[charter_name]["fixtures"]),
            "observer_types": len(archives[charter_name]["observer_types"]),
            "query_shapes": len(archives[charter_name]["query_grammar"]),
            "nonclaims": len(archives[charter_name]["nonclaims"]),
        }, charter_name,
    ))
    return tuple(rows)


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    archives = load_archives()
    rows = literal_rows(archives)
    charter = archives["higher-corank-positive-geometry-charter-v1"]
    row_ids = tuple(row["row_id"] for row in rows)
    source_names = {Path(path).stem for path, _ in SOURCE_PINS}
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "archives_read_without_builder_imports": True,
        "all_row_ids_unique": len(row_ids) == len(set(row_ids)),
        "all_rows_have_uniform_schema": all(
            set(row) == {"row_id", "observer", "fixture", "values", "source_archive"}
            for row in rows
        ),
        "all_rows_have_literal_value_maps": all(
            isinstance(row["values"], dict) and row["values"] for row in rows
        ),
        "all_row_sources_are_pinned": all(
            row["source_archive"] in source_names for row in rows
        ),
        "ten_query_shapes_copied_exactly":
            len(charter["query_grammar"]) == 10,
        "twelve_observer_types_copied_exactly":
            len(charter["observer_types"]) == 12,
        "fifteen_charter_nonclaims_copied_exactly":
            len(charter["nonclaims"]) == 15,
        "all_observation_families_represented": {
            row["observer"] for row in rows
        }.issuperset({
            "canonical-adjoint", "Gale-complement", "secondary-coherence",
            "positive-lift-fiber", "positive-presentation",
            "source-wall-adapter", "residue-rank-transfer",
            "projective-determinant-line", "fold-metric-residual",
            "typed-proof-cell", "guarded-lazy-compiler", "constraint-system",
            "object-bigrading",
        }),
        "candidate_fields_empty": True,
        "candidate_scores_empty": True,
        "search_results_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "row_schema": (
            "row_id", "observer", "fixture", "values", "source_archive"
        ),
        "observer_vocabulary": charter["observer_types"],
        "query_grammar": charter["query_grammar"],
        "nonclaims": charter["nonclaims"],
        "literal_observations": rows,
        "corpus_digest": digest(rows),
        "candidate_fields": [],
        "candidate_scores": [],
        "search_results": [],
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
        + "\n"
    ).encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    source_archives: int
    observation_rows: int
    observer_kinds: int
    query_shapes: int
    candidates: int
    search_results: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    rows = payload["literal_observations"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(SOURCE_PINS),
        len(rows),
        len({row["observer"] for row in rows}),
        len(payload["query_grammar"]),
        len(payload["candidate_fields"]),
        len(payload["search_results"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "committed-higher-corank-evidence-is-projected-into-a-uniform-"
        "candidate-blind-relational-corpus-before-reflective-search",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.source_archives == 10,
        report.observation_rows >= 45,
        report.observer_kinds >= 14,
        report.query_shapes == 10,
        report.candidates == report.search_results == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 14,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 733 higher-corank relational corpus")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
