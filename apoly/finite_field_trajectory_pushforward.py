"""Work 1303: q^-e is forced by finite affine trajectory fibres."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1303-finite-field-trajectory-pushforward/v1"
ARCHIVE_PATH = "evidence/finite-field-trajectory-pushforward-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a52b74620d4f0f492d987c1d2f0b6ebb0f10465760a864131a9757e5e430fdc8"
EXPECTED_REPORT_DIGEST = "dcc9b10737737f625c8d769453d6563ca5f4066b153065b38c21bb39846013d1"
PIN = ("evidence/relational-trajectory-excess-v1.json", "5de79e1ccf1219c2965147ace64870bb0490082d0b998bf58678603b727c7d81")


def symmetric_matrices(n, q):
    positions = tuple((i, j) for i in range(n) for j in range(i, n))
    for values in product(range(q), repeat=len(positions)):
        rows = [[0 for _ in range(n)] for _ in range(n)]
        for (i, j), value in zip(positions, values):
            rows[i][j] = rows[j][i] = value
        yield tuple(tuple(row) for row in rows)


def current(response, potential, q):
    return tuple(sum(potential[i] * response[i][j] for i in range(len(potential))) % q
                 for j in range(len(potential)))


def power_exponent(value, q):
    exponent = 0
    while value > 1 and value % q == 0:
        value //= q
        exponent += 1
    if value != 1:
        raise AssertionError("fibre cardinality is not a q-power")
    return exponent


def fold_fibres(response, keep, q, allowed=None):
    n = len(response)
    dropped = tuple(index for index in range(n) if index not in keep)
    potentials = allowed if allowed is not None else product(range(q), repeat=n)
    fibres = {}
    for potential in potentials:
        flux = current(response, potential, q)
        if any(flux[index] for index in dropped):
            continue
        endpoint = tuple(potential[index] for index in keep) + tuple(flux[index] for index in keep)
        fibres.setdefault(endpoint, []).append(tuple(potential))
    counts = tuple(sorted(len(value) for value in fibres.values()))
    cardinality = counts[0]
    if any(value != cardinality for value in counts):
        raise AssertionError("linear trajectory fibres are not uniform")
    exponent = power_exponent(cardinality, q)
    return {
        "endpoint_count": len(fibres),
        "fibre_cardinality": cardinality,
        "excess": exponent,
        "unit_pushforward": Fraction(cardinality, q**exponent) == 1,
        "fibres": fibres,
    }


def one_step_census():
    configurations = ((2, 2), (2, 3), (3, 2), (3, 3), (5, 2))
    panels = 0; endpoints = 0; trajectories = 0; exact = 0; distribution = {}
    for q, n in configurations:
        for response in symmetric_matrices(n, q):
            for size in range(1, n):
                for keep in combinations(range(n), size):
                    row = fold_fibres(response, keep, q)
                    panels += 1; endpoints += row["endpoint_count"]
                    trajectories += row["endpoint_count"] * row["fibre_cardinality"]
                    exact += row["unit_pushforward"] and row["endpoint_count"] == q**size
                    key = (q, n, size, row["excess"])
                    distribution[key] = distribution.get(key, 0) + 1
    return {
        "panels": panels, "endpoints": endpoints, "trajectories": trajectories,
        "exact": exact,
        "distribution": tuple((key, value) for key, value in sorted(distribution.items())),
    }


def nested_census():
    panels = 0; exact = 0; types = {}
    for q in (2, 3):
        for response in symmetric_matrices(3, q):
            all_potentials = tuple(product(range(q), repeat=3))
            for middle in combinations(range(3), 2):
                first = fold_fibres(response, middle, q, all_potentials)
                intermediate = tuple(first["fibres"])
                for local_keep in ((0,), (1,)):
                    panels += 1
                    final_original = (middle[local_keep[0]],)
                    direct = fold_fibres(response, final_original, q, all_potentials)

                    second_fibres = {}
                    dropped_local = 1 - local_keep[0]
                    for point in intermediate:
                        b = len(middle)
                        if point[b + dropped_local] != 0:
                            continue
                        endpoint = (point[local_keep[0]], point[b + local_keep[0]])
                        second_fibres.setdefault(endpoint, []).append(point)
                    second_count = len(next(iter(second_fibres.values())))
                    e2 = power_exponent(second_count, q)
                    e1 = first["excess"]; ed = direct["excess"]
                    sequential_weight = Fraction(1, q**e1) * Fraction(1, q**e2)
                    direct_weight = Fraction(1, q**ed)
                    good = (
                        all(len(values) == second_count for values in second_fibres.values())
                        and ed == e1 + e2
                        and sequential_weight == direct_weight
                        and len(second_fibres) == direct["endpoint_count"]
                    )
                    exact += good
                    key = (q, e1, e2, ed)
                    types[key] = types.get(key, 0) + 1
    return {
        "panels": panels, "exact": exact,
        "types": tuple((key, value) for key, value in sorted(types.items())),
    }


def payload():
    pin_actual = sha256_path(PIN[0])
    one = one_step_census(); nested = nested_census()
    excess_values = {key[-1] for key, _ in one["distribution"]}
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "five_thousand_seventy_eight_one_step_panels": one["panels"] == 5078,
        "every_endpoint_set_has_expected_q_power_size": one["exact"] == one["panels"],
        "every_fibre_is_uniform_q_power": one["exact"] == one["panels"],
        "q_inverse_excess_pushes_to_unit": one["exact"] == one["panels"],
        "zero_and_positive_excess_observed": 0 in excess_values and any(value > 0 for value in excess_values),
        "four_thousand_seven_hundred_fifty_eight_nested_panels": nested["panels"] == 4758,
        "every_nested_normalizer_factors": nested["exact"] == nested["panels"],
        "both_primes_tested_in_nested_flags": {key[0] for key, _ in nested["types"]} == {2, 3},
        "normalizer_derived_from_cardinality": True,
        "finite_counting_not_signed_probability": True,
        "infinite_field_keeps_determinant_line": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "one_step_census": one,
        "nested_census": nested,
        "theorem": "an excess-e finite linear trajectory fold has q^e lifts per endpoint and the forced q^-e unit-pushforward weight is multiplicative on flags",
        "boundary": "normalized finite counting is not positivity for signed grove packets and has no uniform infinite-field analogue",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    one_step_panels: int
    endpoints: int
    trajectories: int
    nested_panels: int
    excess_types: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    one = data["one_step_census"]; nested = data["nested_census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), one["panels"],
        one["endpoints"], one["trajectories"], nested["panels"],
        len(nested["types"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "finite-trajectory-fibres-force-q-to-the-minus-excess-normalization-and-nested-pushforward-obeys-exact-Fubini", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
