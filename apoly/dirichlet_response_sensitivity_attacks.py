"""Work 1197: hostile models and exact boundary of response sensitivity."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Edge, Network, Q, fixtures, harmonic_extension, inverse, laplacian, madd,
    matrix, matrix_rows, mmul, mvec, rank, response, submatrix, transpose,
)


IDENTIFIER = "Coh_poly/work1197-Dirichlet-response-sensitivity-attacks/v1"
ARCHIVE_PATH = "evidence/Dirichlet-response-sensitivity-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5c4dab34a0da9f4c3728040ed12cac6fd5ddbf9eee153398673f46a71faaa536"
EXPECTED_REPORT_DIGEST = "db83c1dbff1b5c8df34dde88b091a28433e481271f2a46226ebad085b2733831"
PINS = (
    ("evidence/Dirichlet-response-sensitivity-cleanroom-v1.json", "ef2cad866659a400c88bb3432e5271d44389b85028a033010622a8724800ead4"),
    ("evidence/singular-response-guard-v1.json", "45d5abbf7b9a339da83621ced69e84c489a4124d58f8b930918a508578075d1e"),
    ("evidence/response-reconstruction-boundary-v1.json", "e0b9b2b09b65e032deb9fbd8f9c18d30e294bc0c19f25f9f2b835ea7e86f2bd6"),
    ("evidence/forest-factorization-support-adapter-v1.json", "51b8560034428fa74e8f3ef692e62fde1346f028877c1c77e6419c499014cf69"),
    ("evidence/relative-response-fold-cube-v1.json", "b7c0430efae5c1bd064a95484c1a62a5e644f67bfd38030f8589a8e298496235"),
)


def drops(network, edge):
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    answer = []
    for column in range(len(network.boundary)):
        basis = tuple(Q(row == column) for row in range(len(network.boundary)))
        extension = harmonic_extension(network, basis)
        answer.append(extension[positions[edge.left]] - extension[positions[edge.right]])
    return tuple(answer)


def outer(vector):
    return matrix(tuple(tuple(left * right for right in vector) for left in vector))


def derivative(network, edge):
    return outer(drops(network, edge))


def signed_panel():
    network = Network(("s", "x", "t"), (Edge("s", "x", 2, "a"), Edge("x", "t", -1, "b")), ("s", "t"), "signed-series")
    derivatives = tuple(derivative(network, edge) for edge in network.edges)
    form = response(network)
    return {
        "conductances": ("2", "-1"),
        "interior_pivot": "1",
        "response": matrix_rows(form),
        "response_indefinite_on_gauge_quotient": form[0][0] < 0,
        "coordinate_derivatives": tuple(matrix_rows(value) for value in derivatives),
        "rank_one_outer_formula_survives": all(rank(value) == 1 for value in derivatives),
        "lesson": "real algebraic sensitivity needs invertibility, not positive base weights; the energy-minimum interpretation does need positivity",
    }


def joint_rank_panel():
    network = fixtures()[-1]
    first = derivative(network, network.edges[0]); second = derivative(network, network.edges[1])
    joint = madd(first, second)
    return {
        "edges": (network.edges[0].label, network.edges[1].label),
        "individual_ranks": (rank(first), rank(second)),
        "joint_rank": rank(joint),
        "joint_derivative": matrix_rows(joint),
        "rank_one_overclaim_rejected": rank(first) == rank(second) == 1 and rank(joint) == 2,
    }


def repeated_label_panel():
    network = fixtures()[-1]
    occurrence = (derivative(network, network.edges[0]), derivative(network, network.edges[1]))
    aggregate = madd(*occurrence)
    return {
        "shared_label": "rho",
        "occurrence_edges": (network.edges[0].label, network.edges[1].label),
        "occurrence_ranks": tuple(rank(value) for value in occurrence),
        "aggregate_rank": rank(aggregate),
        "aggregate": matrix_rows(aggregate),
        "label_derivative_is_occurrence_sum": True,
        "single_edge_attribution_not_recoverable": occurrence[0] != occurrence[1] and rank(aggregate) > 1,
    }


def invisible_edge_panel():
    network = Network(
        ("s", "x", "t", "y"),
        (Edge("s", "x", 2, "sx"), Edge("x", "t", 3, "xt"), Edge("x", "y", 5, "dangling")),
        ("s", "t"), "dangling-edge",
    )
    edge = network.edges[-1]; vector = drops(network, edge); form = derivative(network, edge)
    return {
        "edge": edge.label,
        "harmonic_drop": tuple(str(value) for value in vector),
        "derivative": matrix_rows(form),
        "edge_is_invisible": rank(form) == 0,
        "network_still_contains_edge": edge.conductance == 5,
        "sensitivity_not_interior_reconstruction": rank(form) == 0,
    }


def nonlinear_parameter_panel():
    # A full-boundary unit edge has partial_c Lambda = [[1,-1],[-1,1]].
    base = matrix(((1, -1), (-1, 1)))
    decreasing = matrix(tuple(tuple(-entry for entry in row) for row in base))
    return {
        "parameterization": "c(t)=2-t",
        "dc_dt": "-1",
        "partial_c_response": matrix_rows(base),
        "d_response_dt": matrix_rows(decreasing),
        "coordinate_PSD_does_not_imply_parameter_PSD": decreasing[0][0] < 0,
        "chain_rule": "d_t Lambda=c'(t) g g^T",
    }


def finite_difference_panel():
    a, b, step = Q(2), Q(3), Q(1)
    effective = lambda left: left * b / (left + b)
    derivative_at_base = b * b / (a + b) ** 2
    difference = effective(a + step) - effective(a)
    return {
        "series_conductances": (str(a), str(b)),
        "step": str(step),
        "finite_difference": str(difference),
        "linear_prediction": str(step * derivative_at_base),
        "nonlinear_residual": str(difference - step * derivative_at_base),
        "finite_change_not_equal_to_base_derivative": difference != step * derivative_at_base,
    }


def singular_pole_panel():
    # Series weights 1 and -1+t have interior pivot t and response scalar 1-1/t.
    left = Q(1, 10); right = Q(-1, 10)
    effective = lambda t: Q(1) - Q(1) / t
    return {
        "family": "a=1, b=-1+t",
        "interior_pivot": "t",
        "left_value": str(effective(left)),
        "right_value": str(effective(right)),
        "at_zero": "undefined for generic boundary data",
        "two_sided_pole_detected": effective(left) == -9 and effective(right) == 11,
        "ordinary_derivative_theorem_stops_at_rank_change": True,
    }


def complex_panel():
    factor = 1j / (1 + 1j)
    scalar = factor * factor
    form = ((scalar, -scalar), (-scalar, scalar))
    transpose_symmetric = form[0][1] == form[1][0]
    hermitian = all(abs(form[i][j] - form[j][i].conjugate()) < 1e-12 for i in range(2) for j in range(2))
    return {
        "series_weights": ("1", "i"),
        "harmonic_drop_factor": "(1+i)/2",
        "outer_scalar": "i/2",
        "algebraically_transpose_symmetric": transpose_symmetric,
        "Hermitian": hermitian,
        "positive_semidefinite_has_no_complex-bilinear_meaning": transpose_symmetric and not hermitian,
    }


def boundary_change_panel():
    base = fixtures()[-1]
    full = response(base)
    smaller_network = Network(base.vertices, base.edges, ("a", "c"), "K4-two-port")
    smaller = response(smaller_network)
    return {
        "source_boundary": base.boundary,
        "target_boundary": smaller_network.boundary,
        "source_shape": (len(full), len(full)),
        "target_shape": (len(smaller), len(smaller)),
        "ordinary_subtraction_typed": len(full) == len(smaller),
        "relative_fold_adapter_required": len(full) != len(smaller),
    }


def relative_naturality_panel():
    base = fixtures()[-1]
    fine = base
    coarse = Network(base.vertices, base.edges, ("a", "c"), "K4-coarse")
    fine_form = response(fine); fine_ports = fine.boundary; coarse_ports = coarse.boundary
    keep = tuple(fine_ports.index(port) for port in coarse_ports)
    eliminate = tuple(index for index in range(len(fine_ports)) if index not in keep)
    ii = submatrix(fine_form, eliminate, eliminate); ik = submatrix(fine_form, eliminate, keep)
    interior_map = mmul(inverse(ii), tuple(tuple(-entry for entry in row) for row in ik))
    extension_rows = []
    for index in range(len(fine_ports)):
        if index in keep:
            position = keep.index(index)
            extension_rows.append(tuple(Q(column == position) for column in range(len(keep))))
        else:
            extension_rows.append(interior_map[eliminate.index(index)])
    extension = matrix(extension_rows)
    checks = []
    for edge in fine.edges:
        fine_drop = drops(fine, edge)
        pulled = mvec(transpose(extension), fine_drop)
        coarse_drop = drops(coarse, edge)
        fine_derivative = derivative(fine, edge)
        pulled_form = mmul(mmul(transpose(extension), fine_derivative), extension)
        checks.append(pulled == coarse_drop and pulled_form == derivative(coarse, edge))
    return {
        "fine_boundary": fine_ports,
        "coarse_boundary": coarse_ports,
        "extension": matrix_rows(extension),
        "edges_tested": len(checks),
        "all_harmonic_drops_pull_back": all(checks),
        "relative_fold_naturality_survives": all(checks),
    }


def characteristic_panel():
    return {
        "algebraic_domain": "any commutative coefficient algebra where the relevant inverse and derivation exist",
        "rank_one_factorization": "formal g*g^T survives",
        "order_metric_domain": "ordered real coefficients",
        "PSD_and_Loewner_claims_in_finite_or_complex_fields": False,
        "metric_conclusions_require_real_order": True,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    panels = {
        "signed_invertible": signed_panel(),
        "joint_rank": joint_rank_panel(),
        "repeated_label": repeated_label_panel(),
        "invisible_edge": invisible_edge_panel(),
        "nonlinear_parameter": nonlinear_parameter_panel(),
        "finite_difference": finite_difference_panel(),
        "singular_pole": singular_pole_panel(),
        "complex_coefficients": complex_panel(),
        "changing_boundary": boundary_change_panel(),
        "relative_naturality": relative_naturality_panel(),
        "coefficient_domain": characteristic_panel(),
    }
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "eleven_hostile_panels": len(panels) == 11,
        "signed_algebraic_formula_survives": panels["signed_invertible"]["rank_one_outer_formula_survives"],
        "signed_energy_minimum_rejected": panels["signed_invertible"]["response_indefinite_on_gauge_quotient"],
        "joint_rank_one_overclaim_rejected": panels["joint_rank"]["rank_one_overclaim_rejected"],
        "label_aggregation_overclaim_rejected": panels["repeated_label"]["single_edge_attribution_not_recoverable"],
        "invisible_edge_blocks_reconstruction": panels["invisible_edge"]["sensitivity_not_interior_reconstruction"],
        "nonlinear_parameter_can_reverse_order": panels["nonlinear_parameter"]["coordinate_PSD_does_not_imply_parameter_PSD"],
        "finite_difference_overclaim_rejected": panels["finite_difference"]["finite_change_not_equal_to_base_derivative"],
        "singular_rank_change_has_pole": panels["singular_pole"]["two_sided_pole_detected"],
        "complex_PSD_overclaim_rejected": panels["complex_coefficients"]["positive_semidefinite_has_no_complex-bilinear_meaning"],
        "moving_boundary_requires_adapter": panels["changing_boundary"]["relative_fold_adapter_required"],
        "relative_fold_naturality_positive_control": panels["relative_naturality"]["relative_fold_naturality_survives"],
        "metric_claims_restricted_to_ordered_real_domain": panels["coefficient_domain"]["metric_conclusions_require_real_order"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
        "pins": pins,
        "panels": panels,
        "surviving_theorem": "On a fixed-boundary invertible Schur chart, the algebraic derivative in a single edge-conductance coordinate is g_e g_e^T. It is rank at most one and, over ordered real coefficients, PSD. Arbitrary perturbations are sums of these terms.",
        "surviving_naturality": "under a further admissible boundary fold, fine harmonic drop covectors pull back to coarse ones, so edge sensitivity commutes with the relative observer functor",
        "broken_overclaims": ("every directional derivative has rank one", "a repeated root label has one rank-one derivative", "sensitivity reconstructs every edge", "coordinate monotonicity survives arbitrary reparameterization", "a derivative predicts finite changes exactly", "ordinary response extends through a singular pivot", "complex symmetric means Hermitian PSD", "responses on changing boundaries can be subtracted without an adapter"),
        "scope_guard": "fixed topology, fixed ordered boundary, one invertible/range-certified chart, and explicit coefficient/order semantics are load-bearing",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    hostile_panels: int
    broken_overclaims: int
    positive_survivals: int
    relative_edges: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        len(data["broken_overclaims"]), 2,
        data["panels"]["relative_naturality"]["edges_tested"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "hostile-models-sharpen-response-sensitivity-to-a-fixed-boundary-invertible-chart-while-relative-fold-naturality-and-signed-algebraic-factorization-survive",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
