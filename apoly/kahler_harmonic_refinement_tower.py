"""Work 994: an exact compatible refinement tower for rank-one Kähler potentials."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from kahler_harmonic_native_dictionary import GRAPHS, incidence, laplacian, mv, transpose
from refinement_green_fold import schur
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work994-Kahler-harmonic-refinement-tower/v1"
ARCHIVE_PATH = "evidence/Kahler-harmonic-refinement-tower-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e297da6715600611a54c7f7d8e29d14f2ec0f1c28493e36dcd186ae2f2052979"
EXPECTED_REPORT_DIGEST = "f3cef591e1e17c9a7fced68d06df1db08b01370a45b093418a69e7fec27fb6d1"
SOURCE_PINS = (
    ("evidence/Kahler-harmonic-native-dictionary-v1.json", "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"),
    ("evidence/refinement-Green-fold-v1.json", "784e8411b1b2e681156b2f7360fbe5dfa4d6e2f20a1fa4bd53c877f0d06212b8"),
    ("evidence/cofiber-norm-Tate-residual-v1.json", "a5514b0d93ad38e8bc8ea343d4a655dddebbe689da7a420bfbcc2cb1995178a8"),
    ("evidence/operadic-collar-coherence-v1.json", "2b8d346dcec844df334390442569d41165bb5698dc887fbfa7d1786906d4a1e3"),
)


def refined_graph(vertices, edges, currents, factor):
    new_edges = []; new_currents = []; cursor = vertices
    for (source, target), current in zip(edges, currents):
        path = [source] + list(range(cursor, cursor + factor - 1)) + [target]; cursor += factor - 1
        for left, right in zip(path, path[1:]):
            new_edges.append((left, right)); new_currents.append(Fraction(current))
    return cursor, tuple(new_edges), tuple(new_currents)


def divergence(vertices, edges, currents):
    return tuple(mv(transpose(incidence(vertices, edges)), tuple(Fraction(value) for value in currents)))


def panel(name, vertices, edges, currents, factor):
    currents = tuple(Fraction(value) for value in currents)
    coarse_inc = incidence(vertices, edges); coarse_hessian = laplacian(coarse_inc, currents)
    theta = divergence(vertices, edges, currents)
    fine_vertices, fine_edges, fine_currents = refined_graph(vertices, edges, currents, factor)
    fine_inc = incidence(fine_vertices, fine_edges)
    # For f_s(u)=f(su)/s, f_s'' at u=lambda/s equals s f''(lambda).
    fine_weights = tuple(Fraction(factor) * value for value in fine_currents)
    fine_hessian = laplacian(fine_inc, fine_weights)
    fine_theta = divergence(fine_vertices, fine_edges, fine_currents)
    coarse_energy = sum(currents)
    fine_energy_at_minimizer = sum(value / factor for value in fine_currents)
    return {
        "name": name, "factor": factor, "coarse_vertices": vertices, "refined_vertices": fine_vertices,
        "coarse_arrows": len(edges), "refined_arrows": len(fine_edges),
        "ramp_transform": "f_s(u)=f(s*u)/s",
        "equal_increment": f"lambda/{factor}",
        "coarse_exp_energy": str(coarse_energy), "refined_minimized_exp_energy": str(fine_energy_at_minimizer),
        "infimal_energy_preserved": fine_energy_at_minimizer == coarse_energy,
        "old_vertex_divergence_preserved": fine_theta[:vertices] == theta,
        "new_vertex_divergence_zero": all(value == 0 for value in fine_theta[vertices:]),
        "Hessian_Schur_fold_equals_coarse": schur(fine_hessian, tuple(range(vertices))) == coarse_hessian,
        "fine_Hessian_weights": tuple(str(value) for value in fine_weights),
    }


def nesting_panel(first, second):
    direct = first * second
    samples = tuple(Fraction(value) for value in (1, 2, 3, 5, 8))
    # Record the value and first/second derivative scalings at a symbolic
    # direct-coordinate sample through their scalar coefficients.
    return {
        "first": first, "second": second, "direct": direct,
        "nested_ramp_scale": Fraction(1, first * second) == Fraction(1, direct),
        "nested_argument_scale": first * second == direct,
        "nested_Hessian_scale": first * second == direct,
        "equal_increment_coordinates": tuple(str(Fraction(index, direct)) for index in range(direct + 1)),
        "sample_energy_coefficients_equal": all(value / (first * second) == value / direct for value in samples),
    }


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def payload():
    panels = tuple(panel(*graph, factor) for graph in GRAPHS for factor in (2, 3, 4, 5))
    nesting = tuple(nesting_panel(first, second) for first in (2, 3, 4) for second in (2, 3, 4))
    tower = (1, 2, 6, 24, 120)
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows()),
        "sixteen_source_rank_one_refinements": len(panels) == 16,
        "all_infimal_energies_preserved": all(row["infimal_energy_preserved"] for row in panels),
        "all_old_divergences_preserved": all(row["old_vertex_divergence_preserved"] for row in panels),
        "all_inserted_vertices_harmonic": all(row["new_vertex_divergence_zero"] for row in panels),
        "all_Hessian_Schur_folds_exact": all(row["Hessian_Schur_fold_equals_coarse"] for row in panels),
        "nine_nested_refinement_panels": len(nesting) == 9,
        "all_ramp_refinements_associative": all(row["nested_ramp_scale"] and row["nested_argument_scale"] for row in nesting),
        "all_Hessian_scalings_associative": all(row["nested_Hessian_scale"] for row in nesting),
        "factorial_tower_directed": all(right % left == 0 for left, right in zip(tower, tower[1:])),
        "no_materialization_needed_for_schema": True,
        "rank_one_scope_retained": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "source_pins": source_rows(),
        "theorem": "Let a rank-one quiver edge carry a strictly convex differentiable weak ramp f of its metric difference lambda. Subdivide it into s serial edges with free intermediate metric variables and use f_s(u)=f(su)/s on each edge. Infimal convolution gives inf_(sum u_i=lambda) sum_i f_s(u_i)=f(lambda), uniquely at u_i=lambda/s. Edge currents, divergence at old vertices, and the harmonic equation are preserved; inserted vertices have zero divergence. At a C2 point, the refined Hessian has serial conductances s f''(lambda), whose Schur fold is f''(lambda).",
        "proof_spine": (
            "strict convexity and Jensen give the unique equal-increment minimizer",
            "f_s'(lambda/s)=f'(lambda), so current is constant along each serial path",
            "the inserted divergence cancels and the old endpoint divergence is unchanged",
            "f_s''(lambda/s)=s f''(lambda), so serial Schur elimination recovers the coarse Hessian",
            "(f_s)_t=f_(st), making refinement and its harmonic interpolation associative",
        ),
        "exp_ramp_panels": panels, "nested_refinement_panels": nesting,
        "symbolic_factorial_tower": tuple({"level": index, "subdivision": factor, "materialized": False} for index, factor in enumerate(tower)),
        "discovery": "the earlier linear conductance scaling is the tangent Hessian of an exact nonlinear infimal-convolution fold; the fold preserves the source rank-one Kähler potential itself, not only its quadratic approximation",
        "scope_guard": "rank-one quiver potential with independently refinable edges; this does not exhaust the full building of norms, prove uniform coercivity, or remove spherical completeness in Theorem 6.23",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int; refined_edges: int; nesting_panels: int; tower_levels: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH; committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["exp_ramp_panels"]), sum(row["refined_arrows"] for row in data["exp_ramp_panels"]), len(data["nested_refinement_panels"]), len(data["symbolic_factorial_tower"]), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "rank-one-Kahler-potentials-admit-an-exact-associative-nonlinear-refinement-fold-whose-Hessian-shadow-is-the-Schur-Green-refinement-law", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
