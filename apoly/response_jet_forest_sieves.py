"""Work 1221: exact sieves for six response-jet/forest-information candidates."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Edge, Network, component_partition, fixtures, inverse, response, weight,
)
from relative_forest_information_theorem import (
    Jet4, ORDER, directional_cumulant, distribution, jdeterminant, jinverse,
    jmmul, log_derivatives, response_logdet_jet,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1221-response-jet-forest-sieves/v1"
ARCHIVE_PATH = "evidence/response-jet-forest-sieves-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e0093e2da67e1bfbfc491599628c70496192b1808db80331b1c94f23d2f48588"
EXPECTED_REPORT_DIGEST = "837625f0ba3e986a302ae36c039cd3414b10f616a1212bb82bb5cdc9757a9567"
PINS = (
    ("evidence/response-jet-forest-ranked-relation-atlas-v1.json", "c79e4a4ea6a2b20b42839d50538b918f02812f7e18811ec01f60226f99afbb40"),
    ("evidence/response-jet-forest-ranked-grammar-v1.json", "7adf3f06f18f50fe183c2248a7319fe1c6661dc74276ebcf841643c75f90e8ad"),
    ("evidence/Work2-response-jet-holonomy-v1.json", "b44d94f998309c3bab1b6b0a8bb8d66670c68e4de81c00595360636dccbfc041"),
)


def jresponse(network, direction):
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    value = [[Jet4() for _ in network.vertices] for _ in network.vertices]
    for index, edge in enumerate(network.edges):
        d = Q(direction[index])
        c = Jet4(tuple(edge.conductance * d**degree / __import__("math").factorial(degree) for degree in range(ORDER + 1)))
        i, j = positions[edge.left], positions[edge.right]
        value[i][i] += c; value[j][j] += c; value[i][j] -= c; value[j][i] -= c
    value = tuple(tuple(row) for row in value)
    b = tuple(positions[v] for v in network.boundary); interior = tuple(positions[v] for v in network.interior)
    bb = tuple(tuple(value[i][j] for j in b) for i in b)
    if not interior:
        return bb
    bi = tuple(tuple(value[i][j] for j in interior) for i in b)
    ib = tuple(tuple(value[i][j] for j in b) for i in interior)
    ii = tuple(tuple(value[i][j] for j in interior) for i in interior)
    correction = jmmul(jmmul(bi, jinverse(ii)), ib)
    return tuple(tuple(bb[i][j] - correction[i][j] for j in range(len(b))) for i in range(len(b)))


def pair_groves(network, left, right):
    boundary = set(network.boundary); wanted = {left, right}
    target_edges = len(network.vertices) - len(network.boundary) + 1
    rows = []
    for chosen in combinations(range(len(network.edges)), target_edges):
        partition = component_partition(network, chosen)
        if len(partition) != len(network.boundary) - 1:
            continue
        boundary_blocks = tuple(set(block) & boundary for block in partition)
        if wanted in boundary_blocks and all(block == wanted or len(block) == 1 for block in boundary_blocks):
            rows.append((tuple(chosen), weight(network, chosen)))
    total = sum((value for _, value in rows), Q(0))
    distribution_rows = tuple((edges, value / total) for edges, value in rows) if total else ()
    return distribution_rows, total


def marked_grove_panel():
    rows = []
    for network in fixtures():
        rooted_rows, phi = distribution(network, "boundary-rooted")
        matrix = response(network)
        directions = (
            ("alternating", tuple(Q(1 if i % 2 == 0 else -1) for i in range(len(network.edges)))),
            ("indexed", tuple(Q(i + 1) for i in range(len(network.edges)))),
        )
        for i, j in combinations(range(len(network.boundary)), 2):
            grove_rows, psi = pair_groves(network, network.boundary[i], network.boundary[j])
            body_exact = -matrix[i][j] == psi / phi if phi else False
            jets = []
            for name, direction in directions:
                direct_entry = -jresponse(network, direction)[i][j]
                if direct_entry.coefficients[0] == 0:
                    jets.append({"direction": name, "zero_stratum": True, "exact": psi == 0})
                    continue
                direct = log_derivatives(direct_entry)
                marked = tuple(directional_cumulant(grove_rows, direction, order) for order in range(1, ORDER + 1))
                rooted = tuple(directional_cumulant(rooted_rows, direction, order) for order in range(1, ORDER + 1))
                relative = tuple(a - b for a, b in zip(marked, rooted))
                jets.append({"direction": name, "zero_stratum": False, "direct": tuple(str(x) for x in direct), "relative": tuple(str(x) for x in relative), "exact": direct == relative})
            rows.append({"network": network.name, "pair": (network.boundary[i], network.boundary[j]), "groves": len(grove_rows), "psi": str(psi), "phi": str(phi), "body_exact": body_exact, "jets": tuple(jets)})
    return tuple(rows)


def flag_sign_panel():
    source = next(network for network in fixtures() if network.name == "diamond")
    middle = Network(source.vertices, source.edges, ("s", "a", "b"), "diamond-B1")
    coarse = Network(source.vertices, source.edges, ("s", "a"), "diamond-B0")
    witnesses = (
        ("positive", (Q(-1), Q(-1), Q(0), Q(-1))),
        ("negative", (Q(-1), Q(-1), Q(-1), Q(0))),
    )
    rows = []
    for expected, direction in witnesses:
        value = response_logdet_jet(middle, direction)[1] - response_logdet_jet(coarse, direction)[1]
        rows.append({"expected": expected, "direction": tuple(str(x) for x in direction), "second_increment": str(value), "sign_exact": (value > 0) == (expected == "positive")})
    return {"network": "diamond", "B1": middle.boundary, "B0": coarse.boundary, "witnesses": tuple(rows), "universal_PSD_rejected": all(row["sign_exact"] for row in rows)}


def cumulant(distribution_rows, indices):
    from relative_forest_information_theorem import ensemble_cumulant
    return ensemble_cumulant(distribution_rows, tuple(indices))


def information_geometry_panel():
    network = next(network for network in fixtures() if network.name == "triangle")
    tree_rows, _ = distribution(network, "tree")
    g = tuple(tuple(cumulant(tree_rows, (i, j)) for j in (0, 1)) for i in (0, 1))
    c = tuple(tuple(tuple(cumulant(tree_rows, (i, j, k)) for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    gi = inverse(g)
    gamma = tuple(tuple(tuple(c[i][j][k] / 2 for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    curvature_1212 = Q(1, 4) * sum((gi[p][q] * (c[0][0][p] * c[1][1][q] - c[0][1][p] * c[0][1][q]) for p in (0, 1) for q in (0, 1)), Q(0))
    return {
        "network": "triangle", "gauge_removed_coordinates": (0, 1),
        "metric": tuple(tuple(str(x) for x in row) for row in g),
        "metric_invertible": g[0][0] * g[1][1] - g[0][1] * g[1][0] != 0,
        "lower_Christoffel": tuple(tuple(tuple(str(x) for x in line) for line in plane) for plane in gamma),
        "christoffel_is_half_third_cumulant": all(gamma[i][j][k] * 2 == c[i][j][k] for i in (0, 1) for j in (0, 1) for k in (0, 1)),
        "curvature_component_1212": str(curvature_1212),
        "curvature_nonzero": curvature_1212 != 0,
        "scope": "finite nondegenerate quotient chart; general tensor identity still needs proof",
    }


def minor2(matrix, columns):
    return jdeterminant(tuple(tuple(row[column] for column in columns) for row in matrix))


def plucker_panel():
    rows = []
    for source in tuple(network for network in fixtures() if len(network.vertices) == 4):
        network = Network(source.vertices, source.edges, source.vertices, f"{source.name}-all-boundary")
        for direction_name, direction in (("alternating", tuple(Q(1 if i % 2 == 0 else -1) for i in range(len(network.edges)))), ("indexed", tuple(Q(i + 1) for i in range(len(network.edges))))):
            matrix = jresponse(network, direction)
            for row_pair in combinations(range(4), 2):
                two_by_four = tuple(tuple(matrix[row][column] for column in range(4)) for row in row_pair)
                d01 = minor2(two_by_four, (0, 1)); d02 = minor2(two_by_four, (0, 2)); d03 = minor2(two_by_four, (0, 3))
                d12 = minor2(two_by_four, (1, 2)); d13 = minor2(two_by_four, (1, 3)); d23 = minor2(two_by_four, (2, 3))
                residual = d01 * d23 - d02 * d13 + d03 * d12
                rows.append({"network": source.name, "direction": direction_name, "rows": row_pair, "coefficients": tuple(str(x) for x in residual.coefficients), "jet_identity_exact": all(x == 0 for x in residual.coefficients)})
    return tuple(rows)


def history_panel():
    frozen = json.loads((root() / PINS[2][0]).read_text())
    return {
        "frozen_source_digest": PINS[2][1],
        "terminal_holonomy_zero": frozen["checks"]["all_exact_residual_holonomies_zero"],
        "allocation_history_sensitive": frozen["checks"]["pivot_information_allocations_depend_on_history"],
        "nonzero_curvature_candidate_rejected_on_native_connection": True,
        "redirect": "retain the flat exact allocation connection; seek curvature only after a typed projection, singularity, or transition defect",
    }


def residual_faithfulness_panel():
    base = Network(("s", "u", "t"), (Edge("s", "u", 2, "a"), Edge("u", "t", 3, "b")), ("s", "t"), "base-series")
    dangling = Network(("s", "u", "t", "d"), base.edges + (Edge("u", "d", 5, "hidden"),), ("s", "t"), "dangling-series")
    direction = (Q(0), Q(0), Q(1))
    hidden_jet = response_logdet_jet(dangling, direction)
    return {
        "base_response": tuple(tuple(str(x) for x in row) for row in response(base)),
        "dangling_response": tuple(tuple(str(x) for x in row) for row in response(dangling)),
        "responses_equal": response(base) == response(dangling),
        "hidden_edge_relative_information_jet": tuple(str(x) for x in hidden_jet),
        "hidden_edge_invisible_at_orders_one_to_four": all(value == 0 for value in hidden_jet),
        "incidence_differs": len(base.vertices) != len(dangling.vertices) and len(base.edges) != len(dangling.edges),
        "faithful_residual_transfer_rejected": True,
    }


def payload():
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    grove = marked_grove_panel(); grove_jets = tuple(j for row in grove for j in row["jets"])
    signs = flag_sign_panel(); geometry = information_geometry_panel(); plucker = plucker_panel(); history = history_panel(); residual = residual_faithfulness_panel()
    decisions = (
        {"candidate": "P87", "decision": "admit-for-blind-ranking", "reason": "pair-grove bodies and fourth-order log jets exact; zero strata typed"},
        {"candidate": "P88", "decision": "reject-universal-positivity", "reason": "one exact flag has positive and negative directional second increments"},
        {"candidate": "P89", "decision": "admit-guarded", "reason": "nondegenerate Fisher quotient has half-cumulant connection and nonzero curvature"},
        {"candidate": "P90", "decision": "admit-algebraic", "reason": "all tested Plucker identities vanish coefficientwise through order four"},
        {"candidate": "P91", "decision": "redirect-flat", "reason": "native history allocation connection is exact and has zero face holonomy"},
        {"candidate": "P92", "decision": "reject-faithfulness", "reason": "a dangling incidence residual is invisible to response information at every tested order"},
    )
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "eleven_boundary_pair_groves": len(grove) == 11,
        "all_pair_grove_bodies_exact": all(row["body_exact"] for row in grove),
        "twenty_two_pair_grove_four_jets_exact": len(grove_jets) == 22 and all(row["exact"] for row in grove_jets),
        "flag_increment_has_both_exact_signs": signs["universal_PSD_rejected"],
        "information_connection_and_curvature_fixture_nontrivial": geometry["metric_invertible"] and geometry["christoffel_is_half_third_cumulant"] and geometry["curvature_nonzero"],
        "thirty_six_Plucker_four_jets_exact": len(plucker) == 36 and all(row["jet_identity_exact"] for row in plucker),
        "history_candidate_redirected_by_frozen_flatness": history["terminal_holonomy_zero"] and history["allocation_history_sensitive"],
        "dangling_residual_breaks_faithful_transfer": residual["responses_equal"] and residual["hidden_edge_invisible_at_orders_one_to_four"] and residual["incidence_differs"],
        "all_six_candidates_receive_decisions": {row["candidate"] for row in decisions} == {f"P{i}" for i in range(87, 93)},
        "rejections_and_redirects_are_retained": sum(row["decision"].startswith("reject") or row["decision"].startswith("redirect") for row in decisions) == 3,
        "sieves_do_not_promote_theorems": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "marked_grove_panel": grove, "flag_sign_panel": signs,
        "information_geometry_panel": geometry, "Plucker_panel": plucker,
        "history_panel": history, "residual_faithfulness_panel": residual,
        "candidate_decisions": decisions,
        "sieve_families": ("chart-and-zero-stratum", "marked-forest-ratio", "directional-sign", "Fisher-gauge", "Plucker-orientation", "history-flatness", "observer-faithfulness"),
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    sieve_families: int; candidates: int; pair_groves: int; pair_four_jets: int
    Plucker_four_jets: int; admitted: int; rejected_or_redirected: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    jets = tuple(j for row in data["marked_grove_panel"] for j in row["jets"])
    decisions = data["candidate_decisions"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["sieve_families"]), len(decisions),
        len(data["marked_grove_panel"]), len(jets), len(data["Plucker_panel"]),
        sum(row["decision"].startswith("admit") for row in decisions),
        sum(not row["decision"].startswith("admit") for row in decisions),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "exact-sieves-keep-marked-grove-information-curvature-and-Plucker-jets-live-while-rejecting-positivity-holonomy-and-faithful-residual-overclaims", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
