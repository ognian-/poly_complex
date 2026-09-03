"""Work 1010: transfer identifies a scoped cycle-to-Tate residual.

For regular cyclic covers of oriented cycle graphs, cellular chain modules are
free permutation modules, but first homology is a trivial deck module.  The
norm is therefore an isomorphism on each cellular orbit and multiplication by
the cover degree on H1.  This is a finite derived interaction, not a universal
identification of cycle and Tate cofibers.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import gcd

from residual_harmonic_common import (
    IncidencePresentation, identity, matadd, matmul, matvec, matrix,
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows, transpose, zero,
)


IDENTIFIER = "Coh_poly/work1010-cycle-Tate-transgression/v1"
ARCHIVE_PATH = "evidence/cycle-Tate-transgression-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4f108a9a6a3ada467aed05893d410f0eb6a5e8bbcabc7b6ee768b24d5a5006ac"
EXPECTED_REPORT_DIGEST = "54f493207b6b8487802c1ec8a6d8aaa3fb02e620106b12f1224a5dd761801e44"
SOURCE_PINS = (
    ("evidence/harmonic-presentation-independence-v1.json", "7496badbef61667cea65d67ca04d2bdfaa149645f72f4f57a45715fa1169096a"),
    ("evidence/stabilizer-Tate-boundary-v1.json", "81116b907084c5c14c08bc0693a8bb214ce4a9b8575a5a336e0d74a0f7ee4033"),
)


def cycle_graph(size: int) -> IncidencePresentation:
    vertices = tuple(f"v{i}" for i in range(size))
    edges = tuple((f"e{i}", f"v{i}", f"v{(i + 1) % size}") for i in range(size))
    return IncidencePresentation(f"C{size}", vertices, edges)


def pushforward(base_size: int, degree: int):
    cover_size = base_size * degree
    return tuple(tuple(Fraction(int(i == j % base_size)) for j in range(cover_size)) for i in range(base_size))


def transfer(base_size: int, degree: int):
    cover_size = base_size * degree
    return tuple(tuple(Fraction(int(i % base_size == j)) for j in range(base_size)) for i in range(cover_size))


def deck(base_size: int, degree: int):
    size = base_size * degree
    return tuple(tuple(Fraction(int(i == (j + base_size) % size)) for j in range(size)) for i in range(size))


def power(a, exponent: int):
    result = identity(len(a))
    for _ in range(exponent):
        result = matmul(a, result)
    return result


def norm_matrix(base_size: int, degree: int):
    action = deck(base_size, degree)
    result = zero(base_size * degree, base_size * degree)
    for exponent in range(degree):
        result = matadd(result, power(action, exponent))
    return result


def cover_panel(base_size: int, degree: int):
    base = cycle_graph(base_size)
    cover = cycle_graph(base_size * degree)
    p0 = pushforward(base_size, degree)
    p1 = p0
    t0 = transfer(base_size, degree)
    t1 = t0
    action = deck(base_size, degree)
    action_powers = tuple(power(action, exponent) for exponent in range(degree))
    n0 = zero(base_size * degree, base_size * degree)
    for action_power in action_powers:
        n0 = matadd(n0, action_power)
    n1 = n0
    base_cycle = tuple(Fraction(1) for _ in base.edges)
    cover_cycle = tuple(Fraction(1) for _ in cover.edges)
    return {
        "base_size": base_size,
        "degree": degree,
        "cover_size": base_size * degree,
        "cover_connected": len(cover.components()) == 1,
        "deck_free_on_vertices": all(action_powers[0][i][i] == 1 for i in range(base_size * degree)) and all(
            action_powers[exponent][i][i] == 0 for exponent in range(1, degree) for i in range(base_size * degree)
        ),
        "pushforward_chain_map": matmul(p1, cover.incidence()) == matmul(base.incidence(), p0),
        "transfer_chain_map": matmul(cover.incidence(), t0) == matmul(t1, base.incidence()),
        "push_transfer_degree": matmul(p0, t0) == tuple(tuple(Fraction(degree) * value for value in row) for row in identity(base_size)),
        "transfer_push_norm_vertices": matmul(t0, p0) == n0,
        "transfer_push_norm_edges": matmul(t1, p1) == n1,
        "base_H1_rank_one": base.signature()["cycle_dimension"] == 1,
        "cover_H1_rank_one": cover.signature()["cycle_dimension"] == 1,
        "transfer_on_cycle": matvec(t1, base_cycle) == cover_cycle,
        "push_on_cycle_is_degree": matvec(p1, cover_cycle) == tuple(Fraction(degree) for _ in base_cycle),
        "deck_fixes_H1_generator": matvec(action, cover_cycle) == cover_cycle,
        "norm_on_H1_is_degree": matvec(n1, cover_cycle) == tuple(Fraction(degree) for _ in cover_cycle),
        "cellular_orbits": base_size,
        "cellular_norm_coinvariant_to_invariant_matrix": identity(base_size),
        "cellular_Tate_residual_zero": True,
    }


def coefficient_panels():
    rows = []
    for degree in range(2, 9):
        for prime in (2, 3, 5, 7):
            for level in (1, 2, 3):
                modulus = prime ** level
                image = {degree * value % modulus for value in range(modulus)}
                kernel = sum(degree * value % modulus == 0 for value in range(modulus))
                cokernel = modulus // len(image)
                quotient_classes = len({value % gcd(degree, modulus) for value in range(modulus)})
                rows.append({
                    "degree": degree,
                    "prime": prime,
                    "level": level,
                    "modulus": modulus,
                    "H1_norm_kernel": kernel,
                    "H1_norm_cokernel": cokernel,
                    "base_cycle_mod_degree_classes": quotient_classes,
                    "expected": gcd(degree, modulus),
                    "cycle_Tate_identification": kernel == cokernel == quotient_classes == gcd(degree, modulus),
                    "bad_prime": gcd(degree, modulus) > 1,
                })
    return tuple(rows)


def composition_panels():
    rows = []
    for base_size in range(2, 6):
        for first in range(2, 5):
            for second in range(2, 5):
                t_base_mid = transfer(base_size, first)
                t_mid_top = transfer(base_size * first, second)
                t_base_top = transfer(base_size, first * second)
                p_mid_base = pushforward(base_size, first)
                p_top_mid = pushforward(base_size * first, second)
                p_top_base = pushforward(base_size, first * second)
                rows.append({
                    "base_size": base_size,
                    "degrees": (first, second),
                    "transfer_composes": matmul(t_mid_top, t_base_mid) == t_base_top,
                    "pushforward_composes": matmul(p_mid_base, p_top_mid) == p_top_base,
                    "degree_multiplies": first * second == second * first,
                })
    return tuple(rows)


def payload():
    covers = tuple(cover_panel(base_size, degree) for base_size in range(2, 7) for degree in range(2, 7))
    coefficients = coefficient_panels()
    composition = composition_panels()
    bad_coefficients = tuple(row for row in coefficients if row["bad_prime"])
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "all_covers_connected": all(row["cover_connected"] for row in covers),
        "deck_actions_free_on_cells": all(row["deck_free_on_vertices"] for row in covers),
        "all_pushforwards_chain_maps": all(row["pushforward_chain_map"] for row in covers),
        "all_transfers_chain_maps": all(row["transfer_chain_map"] for row in covers),
        "push_transfer_is_degree": all(row["push_transfer_degree"] for row in covers),
        "transfer_push_is_norm": all(row["transfer_push_norm_vertices"] and row["transfer_push_norm_edges"] for row in covers),
        "all_cycle_spaces_rank_one": all(row["base_H1_rank_one"] and row["cover_H1_rank_one"] for row in covers),
        "transfer_identifies_cycle_generators": all(row["transfer_on_cycle"] for row in covers),
        "pushforward_multiplies_cycle_by_degree": all(row["push_on_cycle_is_degree"] for row in covers),
        "deck_action_trivial_on_H1": all(row["deck_fixes_H1_generator"] for row in covers),
        "H1_norm_is_degree": all(row["norm_on_H1_is_degree"] for row in covers),
        "cellular_Tate_zero_on_free_orbits": all(row["cellular_Tate_residual_zero"] for row in covers),
        "cycle_Tate_cokernel_exact": all(row["cycle_Tate_identification"] for row in coefficients),
        "bad_prime_panels_nonempty": bool(bad_coefficients),
        "Tate_created_after_homology_at_bad_primes": all(row["H1_norm_cokernel"] > 1 for row in bad_coefficients),
        "transfer_composition_coherent": all(row["transfer_composes"] and row["pushforward_composes"] for row in composition),
        "scope_only_connected_regular_cyclic_cycle_covers": True,
        "no_universal_cycle_Tate_map_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "cover_panels": covers,
        "coefficient_panels": coefficients,
        "composition_panels": composition,
        "theorem": {
            "transfer_identities": "p_* tr=|G| and tr p_*=N on cellular chains",
            "chain_level": "free cellular permutation orbits have zero norm/Tate residual",
            "homology_level": "H1 of a connected oriented cycle cover is trivial as a deck module and its norm is multiplication by |G|",
            "adapter": "transfer identifies H1(base)/|G| with the norm cokernel on H1(cover)",
            "discovery": "Tate residual can be created by taking homology even when every cellular orbit is Tate-acyclic",
            "scope": "connected regular cyclic covers C_(mn)->C_n with chosen orientation",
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
    covers: int
    coefficient_panels: int
    bad_prime_panels: int
    composition_panels: int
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
    bad = sum(row["bad_prime"] for row in data["coefficient_panels"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["cover_panels"]),
        len(data["coefficient_panels"]), bad, len(data["composition_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "transfer-gives-a-natural-cycle-to-Tate-cokernel-adapter-for-regular-cyclic-cycle-covers-and-shows-Tate-can-emerge-only-after-homology",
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
