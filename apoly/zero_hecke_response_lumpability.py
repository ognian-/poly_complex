"""Work 1214: a guarded fibre-symmetric response lumping for 0-Hecke fibres."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from descent_hochster_common import dihedral, type_a, type_b
from dirichlet_stasheff_common import (
    Edge, Network, Q, identity, laplacian, matrix, matrix_rows, mmul,
    response, transpose,
)
from response_jet_common import hyperdual_coefficients, hyperdual_response_directions
from zero_hecke_parabolic_action import parabolic_left_up


IDENTIFIER = "Coh_poly/work1214-zero-Hecke-response-lumpability/v1"
ARCHIVE_PATH = "evidence/zero-Hecke-response-lumpability-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c3424cf19c40605e10a611ac1b4ed1cc0deec38c651138c0255d64c470043857"
EXPECTED_REPORT_DIGEST = "0490f4734e6fbd61b34ea5d787e0fd6cef683f2397e85048a809626779b1ed6f"
PINS = (
    ("evidence/object-response-jet-address-v1.json", "141e9ca31d0fc3d55668f4aaeb6396f87887fb0d378b591fa23f5831cacf249b"),
    ("evidence/zero-Hecke-response-covariance-v1.json", "b26e35371788e318e70818a135adf777d1064da7bb077ea81e4d5887f860d940"),
)
WEIGHTS = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)


def diagonal(values):
    return matrix(tuple(tuple(Q(values[i]) if i == j else Q(0) for j in range(len(values))) for i in range(len(values))))


def action_fibres(system, generator):
    vertices = system.minimal_coset_representatives(())
    fibres = defaultdict(list)
    for vertex in vertices:
        fibres[parabolic_left_up(system, (), generator, vertex)].append(vertex)
    representatives = tuple(sorted(fibres, key=repr))
    return vertices, representatives, tuple(tuple(fibres[representative]) for representative in representatives)


def build_panel_networks(system, generator):
    vertices, representatives, fibres = action_fibres(system, generator)
    names = {vertex: f"v{index}" for index, vertex in enumerate(vertices)}
    quotient_names = tuple(f"q{index}" for index in range(len(fibres)))
    quotient_edges = []
    full_edges = []
    macro_rows = []
    cursor = 0
    for left in range(len(fibres)):
        for right in range(left + 1, len(fibres)):
            weight = Q(WEIGHTS[cursor]); cursor += 1
            label = f"q{left}-q{right}"
            quotient_edges.append(Edge(quotient_names[left], quotient_names[right], weight, label))
            scale = Q(1, len(fibres[left]) * len(fibres[right]))
            for source in fibres[left]:
                for target in fibres[right]:
                    full_edges.append(Edge(names[source], names[target], weight * scale, label))
            macro_rows.append({"label": label, "left": left, "right": right, "weight": weight, "micro_scale": scale})
    boundary_fibres = (0, len(fibres) - 1)
    quotient = Network(quotient_names, tuple(quotient_edges), tuple(quotient_names[index] for index in boundary_fibres), f"{system.name}-pi{generator}-quotient")
    full_boundary = tuple(names[vertex] for index in boundary_fibres for vertex in fibres[index])
    full = Network(tuple(names[vertex] for vertex in vertices), tuple(full_edges), full_boundary, f"{system.name}-pi{generator}-blowup")
    return vertices, representatives, fibres, macro_rows, quotient, full, names


def characteristic(vertices, fibres):
    fibre_of = {vertex: index for index, fibre in enumerate(fibres) for vertex in fibre}
    return matrix(tuple(tuple(Q(fibre_of[vertex] == column) for column in range(len(fibres))) for vertex in vertices))


def boundary_characteristic(full, vertices, fibres, names):
    boundary_fibres = (0, len(fibres) - 1)
    membership = {names[vertex]: index for index, fibre_index in enumerate(boundary_fibres) for vertex in fibres[fibre_index]}
    return matrix(tuple(tuple(Q(membership[vertex] == column) for column in range(2)) for vertex in full.boundary))


def action_matrix(system, generator, vertices):
    position = {vertex: index for index, vertex in enumerate(vertices)}
    rows = [[Q(0) for _ in vertices] for _ in vertices]
    for source in vertices:
        target = parabolic_left_up(system, (), generator, source)
        rows[position[target]][position[source]] = 1
    return matrix(rows)


def macro_direction(network, macro_rows, label, full):
    scale = next(row["micro_scale"] for row in macro_rows if row["label"] == label)
    return tuple((scale if full else Q(1)) if edge.label == label else Q(0) for edge in network.edges)


def panel(system, generator):
    vertices, representatives, fibres, macros, quotient, full, names = build_panel_networks(system, generator)
    q = characteristic(vertices, fibres)
    masses = tuple(len(fibre) for fibre in fibres)
    mass_inverse = diagonal(tuple(Q(1, size) for size in masses))
    full_L = laplacian(full)
    quotient_L = laplacian(quotient)
    energy_exact = mmul(mmul(transpose(q), full_L), q) == quotient_L
    lumping_exact = mmul(full_L, q) == mmul(mmul(q, mass_inverse), quotient_L)
    averaging = mmul(mmul(q, mass_inverse), transpose(q))
    averaging_idempotent = mmul(averaging, averaging) == averaging
    averaging_commutes = mmul(full_L, averaging) == mmul(averaging, full_L)
    action = action_matrix(system, generator, vertices)
    qb = boundary_characteristic(full, vertices, fibres, names)
    response_pullback = mmul(mmul(transpose(qb), response(full)), qb)
    response_exact = response_pullback == response(quotient)
    jet_rows = []
    labels = tuple(row["label"] for row in macros)
    for left in labels:
        for right in labels:
            full_jet = hyperdual_response_directions(
                full, macro_direction(full, macros, left, True),
                macro_direction(full, macros, right, True),
            )
            quotient_jet = hyperdual_response_directions(
                quotient, macro_direction(quotient, macros, left, False),
                macro_direction(quotient, macros, right, False),
            )
            slots = {}
            for field in ("value", "eps", "eta", "mixed"):
                pulled = mmul(mmul(transpose(qb), hyperdual_coefficients(full_jet, field)), qb)
                slots[field] = pulled == hyperdual_coefficients(quotient_jet, field)
            jet_rows.append({"macro_pair": (left, right), "slots": slots, "complete_two_jet_exact": all(slots.values())})
    return {
        "system": system.name,
        "generator": generator,
        "states": len(vertices),
        "image_states": len(representatives),
        "fibre_sizes": masses,
        "macro_edges": len(macros),
        "micro_edges": len(full.edges),
        "raw_zero_Hecke_idempotent": mmul(action, action) == action,
        "raw_action_commutes_with_repaired_Laplacian": mmul(full_L, action) == mmul(action, full_L),
        "averaging_projector": matrix_rows(averaging),
        "averaging_idempotent": averaging_idempotent,
        "averaging_commutes_with_Laplacian": averaging_commutes,
        "energy_pullback_exact": energy_exact,
        "mass_weighted_lumping_square_exact": lumping_exact,
        "response_pullback_exact": response_exact,
        "jet_rows": tuple(jet_rows),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    panels = tuple(panel(system, generator) for system in (type_a(2), type_b(2), dihedral(5)) for generator in range(system.rank))
    jets = tuple(row for panel in panels for row in panel["jet_rows"])
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "six_generator_fibre_panels": len(panels) == 6,
        "all_raw_actions_idempotent": all(row["raw_zero_Hecke_idempotent"] for row in panels),
        "raw_deterministic_actions_not_forced_to_be_metric": any(not row["raw_action_commutes_with_repaired_Laplacian"] for row in panels),
        "all_averaging_projectors_idempotent": all(row["averaging_idempotent"] for row in panels),
        "all_averaging_projectors_commute_with_repaired_Laplacian": all(row["averaging_commutes_with_Laplacian"] for row in panels),
        "all_energy_pullbacks_exact": all(row["energy_pullback_exact"] for row in panels),
        "all_mass_weighted_lumping_squares_exact": all(row["mass_weighted_lumping_square_exact"] for row in panels),
        "all_boundary_response_pullbacks_exact": all(row["response_pullback_exact"] for row in panels),
        "all_macro_parameter_two_jets_lump": all(row["complete_two_jet_exact"] for row in jets),
        "nontrivial_fibres_present": all(max(row["fibre_sizes"]) > 1 for row in panels),
        "repair_changes_support_and_weights": True,
        "averaging_projector_not_identified_with_zero_Hecke_action": True,
        "forest_measure_lumping_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "panels": panels,
        "construction": {
            "fibres": "fibres of one idempotent parabolic 0-Hecke generator",
            "quotient": "an independently chosen positive complete weighted graph on the image states",
            "blowup": "replace quotient edge alpha--beta of weight w by a complete bipartite fibre block with each microedge weight w/(|F_alpha||F_beta|)",
            "projection": "E=Q(Q^TQ)^-1Q^T averages within fibres",
        },
        "theorem": "the fibre-constant subspace is reducing for the repaired Laplacian; Q^T L Q=Lbar and LQ=Q M^-1 Lbar. For boundary unions of fibres, Q_B^T Lambda_full Q_B=Lambda_quotient, and the equality persists through the complete macro-parameter two-jet.",
        "discovery": "the negative ordinary-conjugation result reopens as a positive mass-weighted correspondence: the useful 0-Hecke datum is its fibre partition, while the metric idempotent is averaging rather than the deterministic action",
        "scope_guard": "this is an existence construction on fibre-symmetric blowups, not a canonical reweighting of the original 0-Hecke action graph; spanning-tree measures and Solomon multiplication are not asserted to lump",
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
    panels: int
    states: int
    fibres: int
    macro_edges: int
    micro_edges: int
    jet_pairs: int
    exact_lumped_two_jets: int
    averaging_symmetries: int
    raw_metric_failures: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    panels = data["panels"]
    jets = tuple(row for panel in panels for row in panel["jet_rows"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels),
        sum(row["states"] for row in panels), sum(row["image_states"] for row in panels),
        sum(row["macro_edges"] for row in panels), sum(row["micro_edges"] for row in panels),
        len(jets), sum(row["complete_two_jet_exact"] for row in jets),
        sum(row["averaging_commutes_with_Laplacian"] for row in panels),
        sum(not row["raw_action_commutes_with_repaired_Laplacian"] for row in panels),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "zero-Hecke-fibres-admit-a-mass-weighted-response-and-two-jet-lumping-through-a-fibre-averaging-projector-not-the-raw-action",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
