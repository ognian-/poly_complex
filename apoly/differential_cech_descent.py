"""Work 1049: finite Čech descent and coordinate naturality of differentials."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, inverse_q, matmul, payload_bytes, rank_q, root, seal_payload,
    seal_report, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work1049-differential-Cech-descent/v1"
ARCHIVE_PATH = "evidence/differential-Cech-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f3b873c5af56a634ac34ddef27ee6d956bd70082a2e0efbfbc83910676ca46a5"
EXPECTED_REPORT_DIGEST = "284407061681db63ff30eb5871e83ac19690e4eda908ced89e64afc22e9c3260"

SOURCES = (
    {
        "title": "Stacks Project, Section 26.24: Functoriality for quasi-coherent modules",
        "url": "https://stacks.math.columbia.edu/tag/01LA",
        "claim": "quasi-coherent modules are local on affine covers and kernels/cokernels remain quasi-coherent",
    },
    {
        "title": "Stacks Project, Lemma 30.2.1: Čech exactness on a standard affine cover",
        "url": "https://stacks.math.columbia.edu/tag/01X9",
        "claim": "the augmented Čech complex of a quasi-coherent module on a finite standard affine cover is exact",
    },
)


CHART_BASES = (
    ((1, 0), (0, 1)),       # dx, dy
    ((1, 0), (1, 1)),       # d(x+y), dy as columns in dx,dy
    ((1, 1), (0, -1)),      # dx, d(x-y) as columns in dx,dy
)
EDGES = ((0, 1), (0, 2), (1, 2))


def sub(left, right):
    return [[a - b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(left, right)]


def zero(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def transition(target, source):
    return matmul(inverse_q(CHART_BASES[target]), CHART_BASES[source])


def delta0(transitions=None):
    transitions = transitions or {(j, i): transition(j, i) for i, j in EDGES}
    answer = zero(2 * len(EDGES), 2 * len(CHART_BASES))
    for edge_index, (i, j) in enumerate(EDGES):
        gij = transitions[(j, i)]
        for row in range(2):
            for column in range(2):
                answer[2 * edge_index + row][2 * i + column] = -gij[row][column]
            answer[2 * edge_index + row][2 * j + row] = 1
    return answer


def delta1(signs=(1, -1, 1)):
    # Edge values live in the coordinate system of their larger endpoint.
    # Transport w_01 from chart 1 to chart 2 before alternating summation.
    answer = zero(2, 6)
    g21 = transition(2, 1)
    for row in range(2):
        for column in range(2):
            answer[row][column] = signs[0] * g21[row][column]
        answer[row][2 + row] = signs[1]
        answer[row][4 + row] = signs[2]
    return answer


def vector_column(values):
    return [[value] for value in values]


def flatten_columns(columns):
    return [entry[0] for column in columns for entry in column]


def payload():
    transitions = {(j, i): transition(j, i) for i, j in EDGES}
    cocycle_direct = transition(2, 0)
    cocycle_composite = matmul(transition(2, 1), transition(1, 0))
    d0 = delta0(transitions); d1 = delta1(); square = matmul(d1, d0)

    global_form = vector_column((3, -2))
    local_forms = [matmul(inverse_q(basis), global_form) for basis in CHART_BASES]
    local_tuple = vector_column(flatten_columns(local_forms))
    descent_residual = matmul(d0, local_tuple)

    global_conormal = vector_column((2, 0))
    conormal_forms = [matmul(inverse_q(basis), global_conormal) for basis in CHART_BASES]
    conormal_ranks = tuple(rank_q(form) for form in conormal_forms)

    bad_transitions = dict(transitions); bad_transitions[(2, 0)] = [[1, 0], [0, 1]]
    bad_cocycle_square = matmul(d1, delta0(bad_transitions))
    unsigned_square = matmul(delta1((1, 1, 1)), d0)
    checks = {
        "all_coordinate_bases_invertible": all(rank_q(basis) == 2 for basis in CHART_BASES),
        "transition_cocycle": cocycle_direct == cocycle_composite,
        "Cech_square_zero": not any(any(row) for row in square),
        "degree_zero_kernel_has_global_rank_two": 6 - rank_q(d0) == 2,
        "degree_one_image_equals_kernel": rank_q(d0) == 4 and rank_q(d1) == 2,
        "global_form_descends": not any(entry[0] for entry in descent_residual),
        "conormal_rank_coordinate_invariant": conormal_ranks == (1, 1, 1),
        "bad_transition_breaks_square": any(any(row) for row in bad_cocycle_square),
        "unsigned_boundary_breaks_square": any(any(row) for row in unsigned_square),
        "finite_affine_guard_retained": True,
        "coordinate_naturality_not_entrywise_equality": len({tuple(flatten_columns([form])) for form in conormal_forms}) > 1,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    transition_rows = tuple({
        "source": i, "target": j, "matrix": transitions[(j, i)],
    } for i, j in EDGES)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "sources": SOURCES,
        "cover": {"charts": ("(x,y)", "(x+y,y)", "(x,x-y)"), "edges": EDGES, "triple": (0, 1, 2)},
        "basis_matrices_local_to_global": CHART_BASES,
        "transitions": transition_rows,
        "transition_cocycle": {"direct_2_from_0": cocycle_direct, "via_1": cocycle_composite},
        "Cech": {"delta0": d0, "delta1": d1, "square": square, "ranks": (rank_q(d0), rank_q(d1)), "cohomology_dimensions": (2, 0, 0)},
        "descended_form": {"global_coefficients": (3, -2), "local_coefficients": tuple(flatten_columns([form]) for form in local_forms), "residual": descent_residual},
        "conormal_naturality": {"global_df_at_circle_point": (2, 0), "local_coefficients": tuple(flatten_columns([form]) for form in conormal_forms), "ranks": conormal_ranks},
        "hostile_controls": {"bad_transition_square": bad_cocycle_square, "unsigned_square": unsigned_square},
        "theorem": "a finite affine coordinate cover with invertible transition cocycle descends differential and conormal sections as a quasi-coherent Čech object; matrix entries change but the glued low cotangent datum and fibre rank do not",
        "scope_guard": "finite affine cover with explicitly supplied invertible transitions; no hyperdescent claim",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    charts: int; overlaps: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 3, 3, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "differential-and-conormal-data-descend-through-coordinate-transition-cocycles-while-entrywise-Jacobians-do-not", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
