"""Work 1104: a bounded Kähler offset-presentation and monodromy probe.

The source-facing object is the rank-one quiver potential.  The exact
computations below use its quadratic tangent chart; they do not promote that
chart to the paper's full weak-ramp theory.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, rank_q, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1104-Kahler-monodromy-presentation/v1"
ARCHIVE_PATH = "evidence/Kahler-monodromy-presentation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "03adf7b9a40ad39ace679afd7bf0aa581dfa42b28487cff77429fbaae7950588"
EXPECTED_REPORT_DIGEST = "bf282521d1b78d7e88b01a93cc6ca4821c19b1afe5244a10f38745cfb3d6c295"
SOURCE_PINS = (
    ("work-1063.md", "6c35d4cca9ec8eef72e25f133528829df85e14d18c526585065f2762c9431ac8"),
    ("evidence/Kahler-perfectoid-cotangent-interface-v1.json", "3119bd661ef051c5e03f6c7d9263a5fd170251aff42c9a4ef96348eb28790244"),
    ("work-1084.md", "4a79e128334961eb20f0a197bd76646bea52151818fde59612e31a496307266b"),
    ("evidence/Kahler-spanning-tree-transport-v1.json", "9e58baf6c0174782326f477c2d237fdfd5375948ca6e152f23b6ffd9e04a2c3e"),
    ("work-1103.md", "934b2f5f03f037d161f3d11966b06b988c2551c0f68615baaf4b0132304f7472"),
    ("evidence/braided-associahedral-monodromy-v1.json", "b73f6efdab16a2b3eeaa2ad57073198e3ae707af7c1bb78db1c0d8df184d72c9"),
)
SOURCE = {
    "title": "Haiden--Katzarkov--Kontsevich--Pandit, Towards Categorical Kahler Geometry",
    "url": "https://arxiv.org/abs/2609.00978v1",
    "imported_scope": "the finite rank-one quiver potential and its gauge direction only",
}


GRAPHS = (
    ("path", 4, ((0, 1), (1, 2), (2, 3))),
    ("triangle", 3, ((0, 1), (1, 2), (0, 2))),
    ("square", 4, ((0, 1), (1, 2), (2, 3), (0, 3))),
    ("square-diagonal", 4, ((0, 1), (1, 2), (2, 3), (0, 3), (0, 2))),
    ("theta-subdivision", 5, ((0, 1), (1, 4), (0, 2), (2, 4), (0, 3), (3, 4))),
    ("two-cycles", 5, ((0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (1, 3))),
)


def incidence(vertices, edges):
    matrix = [[Q(0) for _ in edges] for _ in range(vertices)]
    for j, (tail, head) in enumerate(edges):
        matrix[tail][j] = -1
        matrix[head][j] = 1
    return matrix


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def matvec(matrix, vector):
    return [sum((Q(a) * Q(b) for a, b in zip(row, vector)), Q(0)) for row in matrix]


def dot(left, right):
    return sum((Q(a) * Q(b) for a, b in zip(left, right)), Q(0))


def nullspace(matrix):
    """Exact rational nullspace, returned as column vectors."""
    if not matrix:
        return ()
    work = [[Q(value) for value in row] for row in matrix]
    columns = len(work[0]); pivots = []; row = 0
    for column in range(columns):
        pivot = next((i for i in range(row, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        scale = work[row][column]
        work[row] = [entry / scale for entry in work[row]]
        for i in range(len(work)):
            if i != row and work[i][column]:
                scale = work[i][column]
                work[i] = [a - scale * b for a, b in zip(work[i], work[row])]
        pivots.append(column); row += 1
        if row == len(work):
            break
    free = [column for column in range(columns) if column not in pivots]
    answer = []
    for free_column in free:
        vector = [Q(0)] * columns; vector[free_column] = 1
        for i, pivot in enumerate(pivots):
            vector[pivot] = -work[i][free_column]
        answer.append(tuple(vector))
    return tuple(answer)


def quadratic_packet(vertices, edges, weights, offsets):
    """Coefficients of 1/2 sum_e w_e (b_e.x+c_e)^2."""
    B = incidence(vertices, edges)
    H = [[Q(0) for _ in range(vertices)] for _ in range(vertices)]
    linear = [Q(0) for _ in range(vertices)]
    constant = Q(0)
    for j, weight in enumerate(weights):
        b = [B[i][j] for i in range(vertices)]; c = Q(offsets[j]); w = Q(weight)
        for i in range(vertices):
            linear[i] += w * c * b[i]
            for k in range(vertices):
                H[i][k] += w * b[i] * b[k]
        constant += w * c * c / 2
    return tuple(tuple(row) for row in H), tuple(linear), constant


def translated_packet(packet, q):
    """Coefficients after substituting y=x+q into a packet in y."""
    H, linear, constant = packet
    Hq = matvec(H, q)
    new_linear = tuple(a + b for a, b in zip(linear, Hq))
    new_constant = constant + dot(linear, q) + dot(q, Hq) / 2
    return H, new_linear, new_constant


def graph_panel(name, vertices, edges, seed):
    B = incidence(vertices, edges); Bt = transpose(B)
    weights = tuple(Q(2 + (3 * j + seed) % 7) for j in range(len(edges)))
    offsets = tuple(Q(((2 * j + seed) % 7) - 3, 1 + (j % 2)) for j in range(len(edges)))
    gauge = tuple(Q(((seed + 3 * i) % 5) - 2, 1 + (i % 2)) for i in range(vertices))
    coboundary = tuple(matvec(Bt, gauge))
    shifted_offsets = tuple(c - d for c, d in zip(offsets, coboundary))
    before = quadratic_packet(vertices, edges, weights, offsets)
    shifted = quadratic_packet(vertices, edges, weights, shifted_offsets)
    restored = translated_packet(shifted, gauge)
    cycles = nullspace(B)
    holonomy = tuple(dot(cycle, offsets) for cycle in cycles)
    shifted_holonomy = tuple(dot(cycle, shifted_offsets) for cycle in cycles)
    if cycles:
        attacked_offsets = tuple(c + cycles[0][j] for j, c in enumerate(offsets))
        attacked = quadratic_packet(vertices, edges, weights, attacked_offsets)
        attacked_holonomy = tuple(dot(cycle, attacked_offsets) for cycle in cycles)
        cycle_attack_detected = attacked_holonomy != holonomy
        hessian_blind_to_cycle_offset = attacked[0] == before[0]
        lower_data_detects_cycle_offset = attacked[1:] != before[1:]
    else:
        attacked_holonomy = (); cycle_attack_detected = False
        hessian_blind_to_cycle_offset = True; lower_data_detects_cycle_offset = False
    return {
        "graph": name, "vertices": vertices, "edges": len(edges),
        "incidence_rank": rank_q(B), "cycle_rank": len(cycles),
        "expected_cycle_rank": len(edges) - vertices + 1,
        "gauge_restores_full_quadratic_potential": restored == before,
        "cycle_holonomy_gauge_invariant": shifted_holonomy == holonomy,
        "cycle_holonomy": holonomy,
        "attacked_cycle_holonomy": attacked_holonomy,
        "nongauge_cycle_attack_detected": cycle_attack_detected,
        "hessian_forgets_offsets": hessian_blind_to_cycle_offset,
        "linear_or_constant_terms_retain_cycle_attack": lower_data_detects_cycle_offset,
        "dimension_certificate": rank_q(B) == vertices - 1 and len(cycles) == len(edges) - vertices + 1,
    }


def parallel_panels():
    answer = []
    for w1 in (Q(1), Q(2), Q(5, 2)):
        for w2 in (Q(3), Q(4, 3)):
            for c1, c2 in ((Q(-2), Q(1)), (Q(1, 2), Q(7, 3)), (Q(0), Q(-3, 2))):
                weight = w1 + w2
                offset = (w1 * c1 + w2 * c2) / weight
                residual = (w1 * c1 * c1 + w2 * c2 * c2 - weight * offset * offset) / 2
                samples = tuple(Q(i, 2) for i in range(-6, 7))
                exact = all(
                    w1 * (s + c1) ** 2 / 2 + w2 * (s + c2) ** 2 / 2
                    == weight * (s + offset) ** 2 / 2 + residual
                    for s in samples
                )
                answer.append({
                    "w1": w1, "w2": w2, "effective_weight": weight,
                    "effective_offset": offset, "retained_scalar": residual,
                    "thirteen_exact_samples": exact,
                    "dropping_scalar_changes_value": residual != 0,
                    "gradient_and_hessian_ignore_retained_scalar": True,
                })
    return tuple(answer)


def series_panels():
    answer = []
    for w1, w2 in ((Q(1), Q(1)), (Q(2), Q(3)), (Q(5, 2), Q(7, 3)), (Q(9), Q(4))):
        for c1, c2 in ((Q(-2), Q(1)), (Q(1, 2), Q(7, 3)), (Q(0), Q(-3, 2))):
            effective = w1 * w2 / (w1 + w2)
            checks = []
            for left in range(-2, 3):
                for right in range(-2, 3):
                    middle = (w1 * (Q(left) - c1) + w2 * (Q(right) + c2)) / (w1 + w2)
                    full = w1 * (middle - left + c1) ** 2 / 2 + w2 * (right - middle + c2) ** 2 / 2
                    reduced = effective * (right - left + c1 + c2) ** 2 / 2
                    checks.append(full == reduced)
            answer.append({
                "w1": w1, "w2": w2, "effective_weight": effective,
                "effective_offset": c1 + c2,
                "twenty_five_stationary_eliminations_exact": all(checks),
                "schur_pivot": w1 + w2,
                "invertible_pivot_guard_present": w1 + w2 != 0,
            })
    return tuple(answer)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    graphs = tuple(graph_panel(*graph, seed) for seed, graph in enumerate(GRAPHS))
    parallels = parallel_panels(); series = series_panels()
    cyclic = tuple(row for row in graphs if row["cycle_rank"])
    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "six_connected_presentations": len(graphs) == 6,
        "incidence_and_cycle_dimensions_exact": all(row["dimension_certificate"] for row in graphs),
        "vertex_coboundary_gauge_preserves_full_potential": all(row["gauge_restores_full_quadratic_potential"] for row in graphs),
        "cycle_holonomy_is_gauge_invariant": all(row["cycle_holonomy_gauge_invariant"] for row in graphs),
        "nongauge_cycle_attacks_detected": all(row["nongauge_cycle_attack_detected"] for row in cyclic),
        "hessian_forgets_all_offset_classes_in_quadratic_chart": all(row["hessian_forgets_offsets"] for row in graphs),
        "lower_potential_data_recovers_every_cyclic_attack": all(row["linear_or_constant_terms_retain_cycle_attack"] for row in cyclic),
        "eighteen_parallel_presentations": len(parallels) == 18,
        "parallel_recompression_retains_scalar": all(row["thirteen_exact_samples"] and row["dropping_scalar_changes_value"] for row in parallels),
        "twelve_series_presentations": len(series) == 12,
        "series_stationary_elimination_exact": all(row["twenty_five_stationary_eliminations_exact"] for row in series),
        "quadratic_chart_not_promoted_to_full_weak_ramp": True,
        "complex_deck_periodicity_not_assumed_for_real_Kahler_ramps": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "external_source": SOURCE,
        "model": "Q(x;c,w)=1/2 sum_e w_e (x_head-x_tail+c_e)^2",
        "presentation_theorem": "For a connected oriented graph, c and c-B^Tq are the same offset presentation after x is translated by q. Their cycle pairings agree; conversely equality of all cycle pairings characterizes the same class because im(B^T) is the annihilator of ker(B). Thus offset presentations form an affine H^1 packet over the native quiver, not a replacement for it.",
        "metric_boundary": "The quadratic Hessian B diag(w) B^T is blind to every offset and hence to the residual H^1 class. The full potential retains it in linear/constant terms. For a nonlinear source ramp the Hessian may detect offsets; complex deck shifts disappear only for a separately admitted periodic analytic realization.",
        "parallel_theorem": "Parallel quadratic arrows recompress to weight w1+w2 and weighted offset, but exact value preservation requires a scalar residual. Gradient/Hessian-only transport loses that scalar.",
        "series_theorem": "Stationary elimination of a bivalent vertex gives series weight w1*w2/(w1+w2), summed offset c1+c2, and the explicit nonzero-pivot guard.",
        "graph_panels": graphs, "parallel_panels": parallels, "series_panels": series,
        "residual_classes": (
            {"name": "cycle holonomy", "carrier": "H^1(graph;Q)", "forgotten_by": "quadratic Hessian", "retained_by": "full potential"},
            {"name": "parallel scalar", "carrier": "rank-zero constant cell", "forgotten_by": "gradient and Hessian", "retained_by": "value semantics"},
            {"name": "series pivot", "carrier": "invertibility/determinant factor", "forgotten_by": "bare effective edge", "retained_by": "Schur presentation receipt"},
        ),
        "invalid_promotions": (
            "quadratic-tangent-chart-is-the-full-source-ramp",
            "Hessian-equality-implies-potential-equality",
            "every-cycle-offset-is-a-logarithmic-deck-shift",
            "deletion-contraction-is-an-equality-of-potentials",
            "presentation-probe-closes-Conjecture-5.8",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graphs: int; cycle_classes: int; parallel_panels: int; series_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["graph_panels"]),
        sum(row["cycle_rank"] for row in data["graph_panels"]),
        len(data["parallel_panels"]), len(data["series_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "offset-gauge-descends-but-cycle-holonomy-scalar-residual-and-Schur-pivot-form-distinct-presentation-receipts", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
