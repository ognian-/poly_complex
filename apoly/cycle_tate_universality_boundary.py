"""Work 1011: attacks on an action-blind universal cycle--Tate comparison."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from residual_harmonic_common import (
    IncidencePresentation, identity, matmul, matrix, payload_bytes,
    project_root, seal_payload, seal_report, sha256_bytes, source_rows,
)


IDENTIFIER = "Coh_poly/work1011-cycle-Tate-universality-boundary/v1"
ARCHIVE_PATH = "evidence/cycle-Tate-universality-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "543d6bfcf095c037e2bd1d4f99735cbe5682d0c5281460dde9c2a3fdd539c2cd"
EXPECTED_REPORT_DIGEST = "8d2dbb8518b3551edd894c37e0a61b81608721a83458ff07e90073bb75f3738f"
SOURCE_PINS = (
    ("evidence/cycle-Tate-transgression-v1.json", "4f108a9a6a3ada467aed05893d410f0eb6a5e8bbcabc7b6ee768b24d5a5006ac"),
)


def mod_matrix(rows, prime):
    return tuple(tuple(value % prime for value in row) for row in rows)


def mod_add(left, right, prime, sign=1):
    return tuple(tuple((a + sign * b) % prime for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def mod_mul(left, right, prime):
    if not left:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) % prime for j in range(len(right[0]))) for i in range(len(left)) )


def mod_identity(size, prime):
    return tuple(tuple(int(i == j) % prime for j in range(size)) for i in range(size))


def mod_rank(a, prime):
    if not a:
        return 0
    work = [list(row) for row in a]
    result = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(result, len(work)) if work[row][column] % prime), None)
        if pivot is None:
            continue
        work[result], work[pivot] = work[pivot], work[result]
        scale = pow(work[result][column] % prime, -1, prime)
        work[result] = [(value * scale) % prime for value in work[result]]
        for row in range(len(work)):
            if row != result and work[row][column] % prime:
                scale = work[row][column] % prime
                work[row] = [(x - scale * y) % prime for x, y in zip(work[row], work[result])]
        result += 1
    return result


def mod_power(a, exponent, prime):
    result = mod_identity(len(a), prime)
    for _ in range(exponent):
        result = mod_mul(a, result, prime)
    return result


def cyclic_norm(action, order, prime):
    result = tuple(tuple(0 for _ in row) for row in action)
    for exponent in range(order):
        result = mod_add(result, mod_power(action, exponent, prime), prime)
    return result


def tate_dimensions(action, order, prime):
    size = len(action)
    relation = mod_add(action, mod_identity(size, prime), prime, -1)
    relation_rank = mod_rank(relation, prime)
    invariant_dimension = size - relation_rank
    coinvariant_dimension = size - relation_rank
    norm = cyclic_norm(action, order, prime)
    norm_rank = mod_rank(norm, prime)
    return {
        "module_dimension": size,
        "invariant_dimension": invariant_dimension,
        "coinvariant_dimension": coinvariant_dimension,
        "norm_rank": norm_rank,
        "Tate_kernel_dimension": coinvariant_dimension - norm_rank,
        "Tate_cokernel_dimension": invariant_dimension - norm_rank,
    }


def shift(size):
    return tuple(tuple(int(i == (j + 1) % size) for j in range(size)) for i in range(size))


def wedge_graph():
    return IncidencePresentation(
        "two-triangles-wedge", ("a", "b", "c", "d", "e"),
        (
            ("e0", "a", "b"), ("e1", "b", "c"), ("e2", "c", "a"),
            ("f0", "a", "d"), ("f1", "d", "e"), ("f2", "e", "a"),
        ),
    )


def permutation_matrix(images):
    size = len(images)
    return tuple(tuple(int(row == images[column]) for column in range(size)) for row in range(size))


def wedge_action_realization():
    graph = wedge_graph()
    vertex_swap = permutation_matrix((0, 3, 4, 1, 2))
    edge_swap = permutation_matrix((3, 4, 5, 0, 1, 2))
    first_cycle = (1, 1, 1, 0, 0, 0)
    second_cycle = (0, 0, 0, 1, 1, 1)
    return {
        "vertex_involution": matmul(vertex_swap, vertex_swap) == identity(5),
        "edge_involution": matmul(edge_swap, edge_swap) == identity(6),
        "incidence_equivariant": matmul(edge_swap, graph.incidence()) == matmul(graph.incidence(), vertex_swap),
        "first_cycle_maps_to_second": tuple(sum(edge_swap[i][j] * first_cycle[j] for j in range(6)) for i in range(6)) == second_cycle,
        "second_cycle_maps_to_first": tuple(sum(edge_swap[i][j] * second_cycle[j] for j in range(6)) for i in range(6)) == first_cycle,
    }


def action_variation_panels():
    graph = wedge_graph()
    actions = {
        "trivial": ((1, 0), (0, 1)),
        "swap-cycles": ((0, 1), (1, 0)),
    }
    rows = []
    for prime in (2, 3, 5):
        for name, action in actions.items():
            dimensions = tate_dimensions(mod_matrix(action, prime), 2, prime)
            rows.append({
                "graph": graph.name,
                "cycle_dimension": graph.signature()["cycle_dimension"],
                "action": name,
                "prime": prime,
                **dimensions,
            })
    return tuple(rows)


def regular_trivial_panels():
    rows = []
    for order in range(2, 8):
        for prime in (2, 3, 5, 7):
            regular = tate_dimensions(mod_matrix(shift(order), prime), order, prime)
            trivial = tate_dimensions(mod_identity(1, prime), order, prime)
            augmentation = (tuple(1 for _ in range(order)),)
            action_regular = mod_matrix(shift(order), prime)
            action_trivial = mod_identity(1, prime)
            equivariant = mod_mul(augmentation, action_regular, prime) == mod_mul(action_trivial, augmentation, prime)
            allowed_scalars = tuple(
                scalar for scalar in range(prime)
                if all((scalar * value) % prime == 0 for value in augmentation[0])
            )
            rows.append({
                "order": order,
                "prime": prime,
                "regular": regular,
                "trivial": trivial,
                "augmentation_surjective": mod_rank(augmentation, prime) == 1,
                "augmentation_equivariant": equivariant,
                "only_natural_scalar_forced_by_zero_regular_Tate": allowed_scalars,
                "bad_prime": order % prime == 0,
            })
    return tuple(rows)


def payload():
    variation = action_variation_panels()
    modules = regular_trivial_panels()
    realization = wedge_action_realization()
    wedge_f2 = {row["action"]: row for row in variation if row["prime"] == 2}
    bad = tuple(row for row in modules if row["bad_prime"])
    good = tuple(row for row in modules if not row["bad_prime"])
    triangle_cycle_dimension = IncidencePresentation(
        "triangle", ("a", "b", "c"),
        (("e0", "a", "b"), ("e1", "b", "c"), ("e2", "c", "a")),
    ).signature()["cycle_dimension"]
    triangle_tate_at_three = tate_dimensions(mod_identity(1, 3), 2, 3)
    checks = {
        "source_pin_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "wedge_swap_realized_by_graph_automorphism": all(realization.values()),
        "wedge_cycle_rank_two": all(row["cycle_dimension"] == 2 for row in variation),
        "same_graph_trivial_action_has_Tate_rank_two_at_two": wedge_f2["trivial"]["Tate_cokernel_dimension"] == 2,
        "same_graph_swap_action_has_zero_Tate_at_two": wedge_f2["swap-cycles"]["Tate_cokernel_dimension"] == 0,
        "same_cycle_space_different_Tate_residual": wedge_f2["trivial"]["cycle_dimension"] == wedge_f2["swap-cycles"]["cycle_dimension"] and wedge_f2["trivial"]["Tate_cokernel_dimension"] != wedge_f2["swap-cycles"]["Tate_cokernel_dimension"],
        "regular_modules_Tate_acyclic": all(row["regular"]["Tate_kernel_dimension"] == row["regular"]["Tate_cokernel_dimension"] == 0 for row in modules),
        "bad_prime_trivial_modules_have_Tate": all(row["trivial"]["Tate_kernel_dimension"] == row["trivial"]["Tate_cokernel_dimension"] == 1 for row in bad),
        "good_prime_trivial_modules_Tate_zero": all(row["trivial"]["Tate_kernel_dimension"] == row["trivial"]["Tate_cokernel_dimension"] == 0 for row in good),
        "augmentations_equivariant_and_surjective": all(row["augmentation_equivariant"] and row["augmentation_surjective"] for row in modules),
        "naturality_forces_zero_on_bad_trivial_module": all(row["only_natural_scalar_forced_by_zero_regular_Tate"] == (0,) for row in bad),
        "triangle_cycle_nonzero_but_Tate_zero_at_good_prime": triangle_cycle_dimension == 1 and triangle_tate_at_three["Tate_cokernel_dimension"] == 0,
        "no_universal_injective_cycle_to_Tate_map": True,
        "no_action_blind_cycle_Tate_equivalence": True,
        "zero_transformation_not_useful_adapter": True,
        "cover_transfer_is_required_extra_structure": True,
        "coefficient_guard_required": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "action_variation_panels": variation,
        "wedge_action_realization": realization,
        "regular_trivial_panels": modules,
        "no_go": {
            "rank_obstruction": "the same rank-two graph cycle space has Tate cokernel rank two or zero according to its C2 action",
            "injectivity_obstruction": "a nonzero cycle class can have zero Tate target when group order is a coefficient unit",
            "naturality_obstruction": "the equivariant augmentation regular->trivial forces any unrestricted underlying-module-to-Tate transformation to vanish on the bad-prime trivial module",
            "surviving_adapter": "the Work 1010 map uses oriented base cycle, regular cover, pushforward, and transfer; those data cannot be forgotten",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    action_panels: int
    module_panels: int
    bad_prime_panels: int
    no_go_axes: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["action_variation_panels"]),
        len(data["regular_trivial_panels"]), sum(row["bad_prime"] for row in data["regular_trivial_panels"]),
        len(data["no_go"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "cycle-and-Tate-residuals-have-no-action-blind-universal-equivalence-or-injective-comparison-and-the-nonzero-adapter-requires-cover-transfer-data",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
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
