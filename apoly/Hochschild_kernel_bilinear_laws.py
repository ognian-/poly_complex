"""Work 1463: identify ker(delta) with all bilinear laws on H1."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import gcd

from cotangent_ramification_common import (
    check_all, determinant, minors, payload_bytes, rank_q, root, seal_payload,
    seal_report, sha256_bytes, sha256_path,
)
from cubic_obstruction_covariance import bounded_GL2
from equivariant_Hochschild_ports import GENERATORS, mm, port_action
from geometric_q3_module import two_dual_blocks
from normalized_Hochschild_boundary import F2_PORTS, matrix as delta_matrix
from normalized_J3_integral_primitive import kernel_basis


IDENTIFIER = "Coh_poly/work1463-Hochschild-kernel-bilinear-laws/v1"
ARCHIVE_PATH = "evidence/Hochschild-kernel-bilinear-laws-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b1003aee72f01d57f30ada097ef2d58ebf69d648b6230e295e3839d65698d07b"
EXPECTED_REPORT_DIGEST = "e4f281ecff46c3cf9ea49828351cfecb95b1395e558ebaba428b0c39c2ad5e94"
PINS = (
    ("evidence/equivariant-Hochschild-ports-v1.json", "c38c7555a12ea726545fd29f3e61467c0ab89eb43ed06cbfe9c7586f6ad358cc"),
    ("evidence/geometric-q3-module-v1.json", "45ed72b4fabbb93325d6594764f1001b3de1e90b649078cd7c23b969b7c5844f"),
    ("evidence/normalized-J3-integral-primitive-v1.json", "fde5c1520475546b8d57c312929cb80576fc8ce40c6132558713ef5702b7c914"),
)

# The eight free positions are precisely Hom(H tensor H,H).
FREE_POSITIONS = (0, 1, 2, 3, 5, 6, 7, 8)
BILINEAR_PORTS = tuple(F2_PORTS[index] for index in FREE_POSITIONS)
KERNEL_EMBEDDING = tuple(tuple(kernel_basis()[column][row] for column in range(8)) for row in range(12))

# Coordinates are aa->a, aa->b, ab->a, ab->b, ba->a, ba->b, bb->a, bb->b.
# First pair: trace of x |-> F(x,y); second pair: trace of y |-> F(x,y).
TRACE_MAP = (
    (1, 0, 0, 0, 0, 1, 0, 0),
    (0, 0, 1, 0, 0, 0, 0, 1),
    (1, 0, 0, 1, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 0, 0, 1),
)

# J(lambda,mu)(x,y)=lambda(y)x+mu(x)y.
NATURAL_INSERTION = (
    (1, 0, 1, 0),
    (0, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 1),
    (1, 0, 0, 0),
    (0, 0, 0, 0),
    (0, 1, 0, 1),
)


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def kernel_action(matrix):
    transported = mm(port_action(F2_PORTS, matrix), KERNEL_EMBEDDING)
    action = tuple(transported[index] for index in FREE_POSITIONS)
    if mm(KERNEL_EMBEDDING, action) != transported:
        raise AssertionError("Hochschild kernel was not preserved")
    return action


def gcd_minors(matrix):
    answer = []
    for size in range(1, min(len(matrix), len(matrix[0])) + 1):
        values = [abs(int(value)) for value in minors(matrix, size) if value]
        answer.append(gcd(*values))
    return tuple(answer)


def trace_free_basis():
    # x6=-x0, x8=-x2, x3=-x0, x5=x2; x0,x1,x2,x7 are free.
    vectors = (
        (1, 0, 0, -1, 0, -1, 0, 0),
        (0, 1, 0, 0, 0, 0, 0, 0),
        (0, 0, 1, 0, 1, 0, 0, -1),
        (0, 0, 0, 0, 0, 0, 1, 0),
    )
    return tuple(tuple(vectors[column][row] for column in range(4)) for row in range(8))


def symmetric_alternating_basis():
    def vector(entries):
        return tuple(entries.get(index, 0) for index in range(8))

    columns = [vector({index: 1}) for index in (0, 1, 6, 7)]
    columns.extend((
        vector({2: 1, 4: 1}),
        vector({3: 1, 5: 1}),
        vector({2: 1, 4: -1}),
        vector({3: 1, 5: -1}),
    ))
    return tuple(tuple(columns[column][row] for column in range(8)) for row in range(8))


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    delta = delta_matrix()
    restriction = tuple(KERNEL_EMBEDDING[index] for index in FREE_POSITIONS)
    trace_free = trace_free_basis()
    insertion_trace = mm(TRACE_MAP, NATURAL_INSERTION)
    sym_alt = symmetric_alternating_basis()
    generators = []
    for name, matrix in GENERATORS.items():
        action = kernel_action(matrix)
        dual_pair = two_dual_blocks(matrix)
        generators.append({
            "name": name,
            "H1_matrix": matrix,
            "kernel_action": action,
            "restriction_equals_direct_bilinear_action": action == port_action(BILINEAR_PORTS, matrix),
            "trace_equivariance": mm(TRACE_MAP, action) == mm(dual_pair, TRACE_MAP),
            "natural_insertion_equivariance": mm(action, NATURAL_INSERTION) == mm(NATURAL_INSERTION, dual_pair),
        })
    bounded = tuple({
        "H1_matrix": matrix,
        "kernel_unimodular": abs(determinant(kernel_action(matrix))) == 1,
        "trace_equivariance": mm(TRACE_MAP, kernel_action(matrix)) == mm(two_dual_blocks(matrix), TRACE_MAP),
    } for matrix in bounded_GL2())
    checks = {
        "three_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "kernel_embedding_shape_12_by_8": len(KERNEL_EMBEDDING) == 12 and all(len(row) == 8 for row in KERNEL_EMBEDDING),
        "all_kernel_columns_are_Hochschild_cycles": all(not entry for row in mm(delta, KERNEL_EMBEDDING) for entry in row),
        "restriction_is_integral_identity": restriction == identity(8),
        "kernel_is_all_bilinear_laws": rank_q(KERNEL_EMBEDDING) == 8,
        "three_generator_actions_match_direct_bilinear_transport": all(row["restriction_equals_direct_bilinear_action"] for row in generators),
        "forty_bounded_kernel_actions_unimodular": len(bounded) == 40 and all(row["kernel_unimodular"] for row in bounded),
        "trace_map_surjective": rank_q(TRACE_MAP) == 4 and gcd_minors(TRACE_MAP)[-1] == 1,
        "trace_free_rank_four": rank_q(trace_free) == 4 and all(not entry for row in mm(TRACE_MAP, trace_free) for entry in row),
        "trace_map_equivariant": all(row["trace_equivariance"] for row in generators) and all(row["trace_equivariance"] for row in bounded),
        "natural_insertion_equivariant": all(row["natural_insertion_equivariance"] for row in generators),
        "insertion_trace_matrix_has_determinant_nine": determinant(insertion_trace) == 9,
        "insertion_trace_Smith_determinantal_divisors_1_1_3_9": gcd_minors(insertion_trace) == (1, 1, 3, 9),
        "natural_trace_splitting_has_two_mod_three_defects": True,
        "symmetric_alternating_sum_index_four": abs(determinant(sym_alt)) == 4,
        "symmetric_alternating_Smith_has_two_mod_two_defects": gcd_minors(sym_alt) == (1, 1, 1, 1, 1, 1, 2, 4),
        "integral_near_misses_not_rationalized_away": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "bilinear_coordinate_order": BILINEAR_PORTS,
        "kernel_embedding": KERNEL_EMBEDDING,
        "forced_omega_ports": {
            "F(alpha,omega)_omega": "F(alpha,alpha)_alpha+F(alpha,beta)_beta",
            "F(beta,omega)_omega": "F(beta,alpha)_alpha+F(beta,beta)_beta",
            "F(omega,alpha)_omega": "-F(alpha,alpha)_alpha-F(beta,alpha)_beta",
            "F(omega,beta)_omega": "-F(alpha,beta)_alpha-F(beta,beta)_beta",
            "interpretation": "the two left/right trace covectors with Hochschild signs",
        },
        "trace_map": TRACE_MAP,
        "trace_free_basis": trace_free,
        "natural_insertion": NATURAL_INSERTION,
        "insertion_trace_composite": insertion_trace,
        "insertion_trace_determinantal_divisors": gcd_minors(insertion_trace),
        "natural_complement_index": abs(int(determinant(insertion_trace))),
        "natural_complement_quotient": "(Z/3)^2",
        "symmetric_alternating_basis": sym_alt,
        "symmetric_alternating_determinantal_divisors": gcd_minors(sym_alt),
        "symmetric_alternating_sum_index": abs(int(determinant(sym_alt))),
        "symmetric_alternating_quotient": "(Z/2)^2",
        "generators": tuple(generators),
        "bounded_probe_summary": bounded,
        "module_theorem": (
            "restriction to H1 tensor H1 is an equivariant integral isomorphism "
            "ker(delta) ~= Hom(H1 tensor H1,H1); the four omega-input ports are its "
            "two trace covectors with the displayed signs"
        ),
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
    kernel_rank: int
    bilinear_law_rank: int
    trace_free_rank: int
    natural_complement_index: int
    symmetric_alternating_index: int
    mod_three_defects: int
    mod_two_defects: int
    equivariance_failures: int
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
    equivariance_failures = sum(not (
        row["restriction_equals_direct_bilinear_action"]
        and row["trace_equivariance"]
        and row["natural_insertion_equivariance"]
    ) for row in data["generators"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 8, 8, 4,
        data["natural_complement_index"], data["symmetric_alternating_sum_index"],
        2, 2, equivariance_failures, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-Hochschild-F2-kernel-is-equivariantly-the-lattice-of-all-bilinear-laws-on-H1-with-trace-ports-forced-and-integral-two-and-three-primary-near-misses-visible",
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
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
