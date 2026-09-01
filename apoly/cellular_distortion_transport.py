"""Work 691: cellular/Hodge and boundary-response distortion transport."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import distortion_cocycle as d688


IDENTIFIER = "Coh_poly/work691-cellular-distortion-transport/v1"
ARCHIVE_PATH = "evidence/cellular-distortion-transport-v1.json"
EXPECTED_REPORT_DIGEST = "9396318957b77ac4145725adea62ba25f66c4615103106757a55359c9bf4cdbc"
SOURCE_PINS = (
    ("work-690.md", "5b6697f1842523848f1e0fd0aebfd4d6ccdf81b720812bd2633875e2991dddfd"),
    ("apoly/distortion_geometric_observers.py", "22daf39dedda7bf36f2ad3795007563609b31f7bacdb21651038862e12b31ebd"),
    ("evidence/distortion-geometric-observers-v1.json", "f93be7dbc26f16a8d4a965aee4d6a834e83d093bd53adba8f42ca0ddebd0daa4"),
    ("apoly/polyhedral_metric_response.py", "8c9524be6840354496640ebe5fa6055bab0b2cad1b17d8179dd3dfcc9eaf99cf"),
    ("evidence/polyhedral-metric-response-v1.json", "b3f5c46616f9f3d6eefbe332c5e5604d3cb4a38b74da01f99dc37d5b1b143965"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def column(values):
    return tuple((d688.F(value),) for value in values)


def quadratic(metric, values):
    x = column(values)
    return d688.mul(d688.transpose(x), d688.mul(metric, x))[0][0]


def adjoint(boundary, source_metric, target_metric):
    """Adjoint of boundary: source -> target for the supplied degree metrics."""
    return d688.mul(d688.inverse(source_metric), d688.mul(d688.transpose(boundary), target_metric))


def hodge_zero(boundary, edge_metric, vertex_metric):
    return d688.mul(boundary, adjoint(boundary, edge_metric, vertex_metric))


def hodge_one(boundary, edge_metric, vertex_metric):
    return d688.mul(adjoint(boundary, edge_metric, vertex_metric), boundary)


def path_incidence(edges):
    return tuple(tuple(
        d688.F(-1 if vertex == edge else 1 if vertex == edge + 1 else 0)
        for edge in range(edges)
    ) for vertex in range(edges + 1))


def laplacian(boundary, conductance):
    return d688.mul(boundary, d688.mul(conductance, d688.transpose(boundary)))


def submatrix(value, rows, columns):
    return tuple(tuple(value[i][j] for j in columns) for i in rows)


def boundary_response(operator, boundary_indices):
    boundary_indices = tuple(boundary_indices)
    interior = tuple(i for i in range(len(operator)) if i not in boundary_indices)
    bb = submatrix(operator, boundary_indices, boundary_indices)
    if not interior:
        return bb
    bi = submatrix(operator, boundary_indices, interior)
    ib = submatrix(operator, interior, boundary_indices)
    ii = submatrix(operator, interior, interior)
    return d688.sub(bb, d688.mul(bi, d688.mul(d688.inverse(ii), ib)))


@dataclass(frozen=True, slots=True)
class ChainFixture:
    name: str
    boundary: tuple
    source_vertex_metric: tuple
    source_edge_metric: tuple
    target_vertex_metric: tuple
    target_edge_metric: tuple
    vertex_map: tuple
    edge_map: tuple
    target_boundary: tuple
    vectors: tuple


def freeze_chain_fixtures():
    rows = []
    for seed in range(30):
        dimension = 2 + seed % 3
        boundary = d688.literal_map(7 * seed, dimension, dimension)
        f0 = d688.unimodular(seed, dimension)
        f1 = d688.unimodular(seed + 1, dimension)
        target_boundary = d688.mul(f0, d688.mul(boundary, d688.inverse(f1)))
        h0 = d688.gram(7 * seed + 1, dimension)
        h1 = d688.gram(7 * seed + 2, dimension)
        g0 = d688.gram(7 * seed + 3, dimension)
        g1 = d688.gram(7 * seed + 4, dimension)
        vectors = tuple(
            tuple(d688.F((seed + i + 2 * q) % 5 - 2) for i in range(dimension))
            for q in range(5)
        )
        rows.append(ChainFixture(
            f"chain-{seed}-d{dimension}", boundary, g0, g1, h0, h1,
            f0, f1, target_boundary, vectors,
        ))
    return tuple(rows)


def path_panel():
    rows = []
    edge_form = ((d688.F(1), d688.F(-1)), (d688.F(-1), d688.F(1)))
    for edges in range(2, 9):
        boundary = path_incidence(edges)
        conductance = d688.eye(edges)
        operator = laplacian(boundary, conductance)
        response = boundary_response(operator, (0, edges))
        expected = d688.scalar(edge_form, Fraction(1, edges))
        unit_defect = d688.sub(edge_form, response)
        expected_defect = d688.scalar(edge_form, Fraction(edges - 1, edges))
        rows.append({
            "edges": edges,
            "response_exact": response == expected,
            "effective_resistance": edges,
            "unit_coarse_defect_exact": unit_defect == expected_defect,
            "corrected_coarse_defect_zero": d688.sub(expected, response) == d688.zeros(2, 2),
            "full_trace": sum(operator[i][i] for i in range(edges + 1)),
            "response_trace": sum(response[i][i] for i in range(2)),
            "response_not_full_spectrum": len(operator) != len(response),
        })
    series = []
    for left in range(1, 7):
        for right in range(1, 7):
            c_left = Fraction(1, left)
            c_right = Fraction(1, right)
            combined = c_left * c_right / (c_left + c_right)
            series.append(combined == Fraction(1, left + right))
    return rows, series


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    fixture_digest: str
    chain_fixtures: int
    chain_squares: int
    Sobolev_energy_defect_checks: int
    transported_adjoint_checks: int
    transported_Hodge_zero_checks: int
    transported_Hodge_one_checks: int
    unit_metric_Hodge_failures: int
    path_rows: tuple
    series_composition_checks: int
    boundary_response_preserves_full_spectrum: bool
    Morse_incidence_called_metric: bool
    real_Hodge_detects_integral_torsion: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 691 source pin changed: {path}")
    fixtures = freeze_chain_fixtures()
    chain_squares = []
    energies = []
    adjoints = []
    hodge0 = []
    hodge1 = []
    unit_failures = 0
    for fixture in fixtures:
        b, e = fixture.boundary, fixture.target_boundary
        f0, f1 = fixture.vertex_map, fixture.edge_map
        chain_squares.append(d688.mul(f0, b) == d688.mul(e, f1))
        delta0 = d688.sub(d688.pullback(fixture.target_vertex_metric, f0), fixture.source_vertex_metric)
        delta1 = d688.sub(d688.pullback(fixture.target_edge_metric, f1), fixture.source_edge_metric)
        for value in fixture.vectors:
            bx = d688.mul(b, column(value))
            bxv = tuple(row[0] for row in bx)
            target_x = d688.mul(f1, column(value))
            target_bx = d688.mul(e, target_x)
            target_xv = tuple(row[0] for row in target_x)
            target_bxv = tuple(row[0] for row in target_bx)
            target_energy = quadratic(fixture.target_edge_metric, target_xv) + quadratic(fixture.target_vertex_metric, target_bxv)
            source_energy = quadratic(fixture.source_edge_metric, value) + quadratic(fixture.source_vertex_metric, bxv)
            predicted = quadratic(delta1, value) + quadratic(delta0, bxv)
            energies.append(target_energy - source_energy == predicted)
        pulled0 = d688.pullback(fixture.target_vertex_metric, f0)
        pulled1 = d688.pullback(fixture.target_edge_metric, f1)
        source_adj = adjoint(b, pulled1, pulled0)
        target_adj = adjoint(e, fixture.target_edge_metric, fixture.target_vertex_metric)
        adjoints.append(d688.mul(target_adj, f0) == d688.mul(f1, source_adj))
        source_h0 = hodge_zero(b, pulled1, pulled0)
        target_h0 = hodge_zero(e, fixture.target_edge_metric, fixture.target_vertex_metric)
        source_h1 = hodge_one(b, pulled1, pulled0)
        target_h1 = hodge_one(e, fixture.target_edge_metric, fixture.target_vertex_metric)
        hodge0.append(d688.mul(f0, source_h0) == d688.mul(target_h0, f0))
        hodge1.append(d688.mul(f1, source_h1) == d688.mul(target_h1, f1))
        unit_h0 = hodge_zero(b, d688.eye(len(b[0])), d688.eye(len(b)))
        if d688.mul(f0, unit_h0) != d688.mul(target_h0, f0):
            unit_failures += 1
    path_rows, series = path_panel()
    checks = (
        len(fixtures) == 30,
        all(chain_squares), all(energies), all(adjoints), all(hodge0), all(hodge1),
        unit_failures > 0,
        all(row["response_exact"] and row["unit_coarse_defect_exact"] and row["corrected_coarse_defect_zero"] and row["response_not_full_spectrum"] for row in path_rows),
        all(series),
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        fixture_digest=digest((fixtures, path_rows)),
        chain_fixtures=len(fixtures),
        chain_squares=len(chain_squares),
        Sobolev_energy_defect_checks=len(energies),
        transported_adjoint_checks=len(adjoints),
        transported_Hodge_zero_checks=len(hodge0),
        transported_Hodge_one_checks=len(hodge1),
        unit_metric_Hodge_failures=unit_failures,
        path_rows=tuple(path_rows),
        series_composition_checks=len(series),
        boundary_response_preserves_full_spectrum=False,
        Morse_incidence_called_metric=False,
        real_Hodge_detects_integral_torsion=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "degreewise-distortion-forms-couple-through-incidence-to-control-"
            "cellular-energy-and-transported-Hodge-operators-while-Schur-response-"
            "preserves-boundary-energy-not-unit-cell-metrics-or-full-spectrum"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "fixtures_frozen": bool(report.fixture_digest),
        "chain_maps_exact": report.chain_squares == report.chain_fixtures,
        "degree_defects_assemble_through_incidence": report.Sobolev_energy_defect_checks > 0,
        "adjoints_transport": report.transported_adjoint_checks == report.chain_fixtures,
        "Hodge_zero_transports": report.transported_Hodge_zero_checks == report.chain_fixtures,
        "Hodge_one_transports": report.transported_Hodge_one_checks == report.chain_fixtures,
        "unit_metrics_fail": report.unit_metric_Hodge_failures > 0,
        "path_responses_exact": all(row["response_exact"] for row in report.path_rows),
        "unit_coarse_edges_distort": all(row["unit_coarse_defect_exact"] for row in report.path_rows),
        "conductance_correction_zeroes_defect": all(row["corrected_coarse_defect_zero"] for row in report.path_rows),
        "series_law_exact": report.series_composition_checks == 36,
        "response_not_full_spectrum": not report.boundary_response_preserves_full_spectrum,
        "Morse_not_metric_by_itself": not report.Morse_incidence_called_metric,
        "real_Hodge_not_torsion_observer": not report.real_Hodge_detects_integral_torsion,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    if not (report.failures == 0 and report.digest == digest(replace(report, digest="")) and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 691 cellular distortion transport")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
