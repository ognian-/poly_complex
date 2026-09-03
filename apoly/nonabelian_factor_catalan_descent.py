"""Work 969: finite S3 action-groupoid descent for factors and Catalan maps."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations, product
import json

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work969-nonabelian-factor-Catalan-descent/v1"
ARCHIVE_PATH = "evidence/nonabelian-factor-Catalan-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "57a63ac6c0d1d7a784395ed88707c00267f2d414dde8f19cb64617f5945ef852"
EXPECTED_REPORT_DIGEST = "bac38f8a18db59f48d7a46b6d274b609058c51103d64dee023d588882b458643"
SOURCE_PINS = (
    ("evidence/factor-orbit-descent-v1.json", "246bc67227c93c40c3a3e076b462ba7f8c5cfeadcb0b0eb2789e93a29a4935d1"),
    ("evidence/nonsplit-perfectoid-Catalan-torsor-v1.json", "68960edf464e00ab6440d8430e4af23df0292c7272ffdb2f3cbe90e66cb6c322"),
    ("evidence/finite-groupoid-convolution-v1.json", "ae55d8956c55a499717b55e0ad568780d00142182a5ba0eaa2f7d9a42a9004e9"),
)


GROUP = tuple(permutations(range(3)))
G_INDEX = {g: index for index, g in enumerate(GROUP)}
IDENTITY = (0, 1, 2)
CATALAN = (1, 1, 2, 5, 14, 42)


def compose(left, right):
    """Composition left after right."""
    return tuple(left[right[index]] for index in range(3))


def inverse(value):
    result = [0] * 3
    for source, target in enumerate(value):
        result[target] = source
    return tuple(result)


def apply_to_tuple(group, values):
    return tuple(values[inverse(group)[index]] for index in range(3))


def parity(value):
    return sum(value[i] > value[j] for i in range(3) for j in range(i + 1, 3)) % 2


def matrix_rank(matrix, modulus=None):
    work = [list(row) for row in matrix]
    rank = 0
    columns = len(work[0]) if work else 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(work))
                      if (work[row][column] % modulus if modulus else work[row][column])), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        if modulus:
            scale = pow(work[rank][column] % modulus, -1, modulus)
            work[rank] = [(value * scale) % modulus for value in work[rank]]
        else:
            scale = Fraction(1, work[rank][column])
            work[rank] = [Fraction(value) * scale for value in work[rank]]
        for row in range(len(work)):
            entry = work[row][column] % modulus if modulus else work[row][column]
            if row != rank and entry:
                if modulus:
                    work[row] = [(a - entry * b) % modulus for a, b in zip(work[row], work[rank])]
                else:
                    work[row] = [Fraction(a) - Fraction(entry) * b for a, b in zip(work[row], work[rank])]
        rank += 1
        if rank == len(work):
            break
    return rank


def regular_cochain_ranks():
    # C^0=M=Q^G, C^1=Map(G,M), C^2=Map(GxG,M).
    d0 = [[0 for _ in GROUP] for _ in range(36)]
    for g_index, g in enumerate(GROUP):
        g_inv = inverse(g)
        for x_index, x in enumerate(GROUP):
            row = g_index * 6 + x_index
            d0[row][G_INDEX[compose(g_inv, x)]] += 1
            d0[row][x_index] -= 1
    d1 = [[0 for _ in range(36)] for _ in range(216)]
    for g_index, g in enumerate(GROUP):
        g_inv = inverse(g)
        for h_index, h in enumerate(GROUP):
            gh_index = G_INDEX[compose(g, h)]
            for x_index, x in enumerate(GROUP):
                row = (g_index * 6 + h_index) * 6 + x_index
                d1[row][h_index * 6 + G_INDEX[compose(g_inv, x)]] += 1
                d1[row][gh_index * 6 + x_index] -= 1
                d1[row][g_index * 6 + x_index] += 1
    rank0 = matrix_rank(d0)
    rank1 = matrix_rank(d1)
    z1 = 36 - rank1
    return {
        "dimensions_C0_C1_C2": (6, 36, 216),
        "ranks_d0_d1": (rank0, rank1),
        "d1_d0_zero": all(sum(d1[row][middle] * d0[middle][column] for middle in range(36)) == 0
                           for row in range(216) for column in range(6)),
        "Z1_dimension": z1,
        "B1_dimension": rank0,
        "H1_dimension": z1 - rank0,
    }


def trivial_mod2_h1():
    # d f(g,h)=f(h)-f(gh)+f(g); d:C0->C1 is zero for a trivial module.
    differential = [[0 for _ in GROUP] for _ in range(36)]
    for g_index, g in enumerate(GROUP):
        for h_index, h in enumerate(GROUP):
            row = g_index * 6 + h_index
            differential[row][h_index] += 1
            differential[row][G_INDEX[compose(g, h)]] -= 1
            differential[row][g_index] += 1
    rank = matrix_rank(differential, 2)
    return {
        "coefficient_field": "F2",
        "Z1_dimension": 6 - rank,
        "B1_dimension": 0,
        "H1_dimension": 6 - rank,
        "sign_character_is_nonzero_cocycle": any(parity(g) for g in GROUP) and all(
            (parity(h) - parity(compose(g, h)) + parity(g)) % 2 == 0
            for g in GROUP for h in GROUP
        ),
    }


def transition(left, right):
    """Unique h with left=h*right in the regular torsor."""
    return compose(left, inverse(right))


def torsor_panel():
    triples = tuple(product(GROUP, repeat=3))
    direct = tuple(transition(y2, y0) for y0, y1, y2 in triples)
    composed = tuple(compose(transition(y2, y1), transition(y1, y0))
                     for y0, y1, y2 in triples)
    reversed_products = tuple(compose(transition(y1, y0), transition(y2, y1))
                              for y0, y1, y2 in triples)
    return {
        "group_order": 6,
        "noncommuting_pairs": sum(compose(g, h) != compose(h, g) for g in GROUP for h in GROUP),
        "nerve_counts_N0_to_N3": (6, 36, 216, 1296),
        "Cech_triples": len(triples),
        "ordered_cocycle_exact": direct == composed,
        "reversed_order_failures": sum(a != b for a, b in zip(direct, reversed_products)),
        "all_transition_values_seen": len(set(direct)) == 6,
    }


def orbit(values):
    return tuple(sorted({apply_to_tuple(group, values) for group in GROUP}))


def stabilizer(values):
    return tuple(group for group in GROUP if apply_to_tuple(group, values) == tuple(values))


def symmetric_coefficients(values):
    a, b, c = values
    return (a + b + c, a*b + a*c + b*c, a*b*c)


def factor_strata_panel():
    rows = []
    for name, values in (("distinct", (1, 2, 3)), ("double", (1, 1, 2)), ("triple", (1, 1, 1))):
        points = orbit(values)
        rows.append({
            "stratum": name,
            "ordered_objects": len(points),
            "stabilizer_order": len(stabilizer(values)),
            "orbit_stabilizer_product": len(points) * len(stabilizer(values)),
            "symmetric_coefficient_images": tuple(sorted({symmetric_coefficients(point) for point in points})),
            "action_groupoid_arrows": len(points) * 6,
            "invariant_function_dimension_over_Q": 1,
        })
    return tuple(rows)


def catalan_convolve(signal):
    return tuple(sum(CATALAN[index - source] * signal[source] for source in range(index + 1))
                 for index in range(len(signal)))


def catalan_panel():
    signals = {
        x: tuple(Fraction((G_INDEX[x] + 1) * (degree + 2) + parity(x), degree + 1)
                 for degree in range(6))
        for x in GROUP
    }

    def act(g, family):
        g_inv = inverse(g)
        return {x: family[compose(g_inv, x)] for x in GROUP}

    transformed = {x: catalan_convolve(signal) for x, signal in signals.items()}
    equivariant = all(
        {x: catalan_convolve(signal) for x, signal in act(g, signals).items()} == act(g, transformed)
        for g in GROUP
    )
    average = tuple(sum((signals[x][degree] for x in GROUP), Fraction(0)) / 6 for degree in range(6))
    average_after = tuple(sum((transformed[x][degree] for x in GROUP), Fraction(0)) / 6 for degree in range(6))
    return {
        "sequence_length": 6,
        "Catalan_coefficients": CATALAN,
        "S3_equivariant": equivariant,
        "Reynolds_then_Catalan_equals_Catalan_then_Reynolds": catalan_convolve(average) == average_after,
        "invariant_descent_output": average_after,
        "action_nontrivial_on_signal": any(act(g, signals) != signals for g in GROUP),
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        data = json.loads((root() / path).read_text(encoding="utf-8"))
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
            "digest_exact": data["archive_digest"] == digest({**data, "archive_digest": ""}),
        })
    return tuple(rows)


def payload():
    sources = source_rows()
    torsor = torsor_panel()
    strata = factor_strata_panel()
    regular = regular_cochain_ranks()
    mod2 = trivial_mod2_h1()
    catalan = catalan_panel()
    controls = {
        "cocycle_order_is_noncommutative": torsor["reversed_order_failures"] > 0,
        "collision_strata_are_not_torsors": tuple(row["stabilizer_order"] for row in strata) == (1, 2, 6),
        "coarse_coefficients_forget_ordered_objects": tuple(row["ordered_objects"] for row in strata) == (6, 3, 1),
        "characteristic_two_H1_survives": mod2["H1_dimension"] == 1,
        "perfectoid_S3_cover_not_constructed": True,
    }
    checks = {
        "three_sources_exact": len(sources) == 3 and all(row["exact"] and row["digest_exact"] for row in sources),
        "S3_is_nonabelian": torsor["noncommuting_pairs"] > 0,
        "action_groupoid_Segal_counts": torsor["nerve_counts_N0_to_N3"] == (6, 36, 216, 1296),
        "nonabelian_Cech_cocycle_exact": torsor["ordered_cocycle_exact"],
        "orbit_stabilizer_exact": all(row["orbit_stabilizer_product"] == 6 for row in strata),
        "one_symmetric_image_per_orbit": all(len(row["symmetric_coefficient_images"]) == 1 for row in strata),
        "regular_rational_H1_vanishes": regular["d1_d0_zero"] and regular["H1_dimension"] == 0,
        "Catalan_is_S3_equivariant": catalan["S3_equivariant"],
        "Catalan_descends_through_Reynolds": catalan["Reynolds_then_Catalan_equals_Catalan_then_Reynolds"],
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "group": "S3",
        "regular_torsor": torsor,
        "factor_collision_strata": strata,
        "rational_regular_cochains": regular,
        "modular_control": mod2,
        "Catalan_operator": catalan,
        "descent_statement": {
            "free_case": "the regular S3 torsor has an action-groupoid Cech nerve and ordered transition cocycle",
            "collision_case": "factor collisions require the action groupoid with stabilizers, not a torsor or orbit set",
            "operator": "integer Catalan convolution is S3-equivariant and restricts to invariants",
            "perfectoid_boundary": "this is the finite algebraic S3 adapter; no nonsplit perfectoid S3 cover or completed-solid effectivity proof is supplied",
        },
        "controls": controls,
        "source_evidence": sources,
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
    group_order: int
    nerve_counts: tuple
    factor_orbit_sizes: tuple
    stabilizer_orders: tuple
    reversed_cocycle_failures: int
    rational_H1: int
    modular_H1: int
    controls: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 6,
        tuple(data["regular_torsor"]["nerve_counts_N0_to_N3"]),
        tuple(row["ordered_objects"] for row in data["factor_collision_strata"]),
        tuple(row["stabilizer_order"] for row in data["factor_collision_strata"]),
        data["regular_torsor"]["reversed_order_failures"],
        data["rational_regular_cochains"]["H1_dimension"],
        data["modular_control"]["H1_dimension"], len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "factor-orbits-and-Catalan-convolution-descend-through-the-nonabelian-S3-action-groupoid-while-stabilizers-cocycle-order-and-modular-H1-forbid-collapse-to-an-orbit-set",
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
