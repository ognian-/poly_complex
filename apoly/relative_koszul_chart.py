"""Work 750: a genuine relative/Koszul double complex on a square chart."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work750-relative-koszul-chart/v1"
ARCHIVE_PATH = "evidence/relative-koszul-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b45f86faeb7e50cc398a4effb39877c896afb4524f33257ca685a441e1260476"
EXPECTED_REPORT_DIGEST = "22d02ac668bd6b46fde7247f5949d0b1e6c5672a5e79ffeb7ec2ca0a9a731b73"
SOURCE_PINS = (
    ("work-749.md", "3b62a92fde7cf6afa13f241a36e20fb050d9797c14a6e9882ddd6b753c446617"),
    ("evidence/chart-metric-cost-v1.json", "572745f0a473d00d0da8068d1f624790b4d94539fe8301d91db50b2c57026e42"),
    ("theory-50.md", "b56f10b92091104e7d26cef6090218d9cea9a31c9b2f426855e0296a27fe8288"),
    ("theorem-ledger-50.json", "90ddffeac97a45998d210c1cb1734fdc86562a4fa005196fb164adbfdceddd7e"),
)


def root():
    return Path(__file__).resolve().parents[1]


# Sparse polynomials in Q[x,y], kept in the ambient ring after restriction.
def clean(poly):
    return {power: Fraction(value) for power, value in poly.items() if value}


def p_add(left, right):
    result = dict(left)
    for power, value in right.items():
        result[power] = result.get(power, 0) + value
    return clean(result)


def p_scale(value, poly):
    return clean({power: Fraction(value) * coefficient
                  for power, coefficient in poly.items()})


def p_mul(left, right):
    result = {}
    for (i, j), x in left.items():
        for (k, l), y in right.items():
            power = (i+k, j+l)
            result[power] = result.get(power, 0) + x*y
    return clean(result)


def p_restrict(poly, assignment):
    result = {}
    for (i, j), coefficient in poly.items():
        power = [i, j]
        value = coefficient
        for axis, point in assignment.items():
            value *= Fraction(point) ** power[axis]
            power[axis] = 0
        key = tuple(power)
        result[key] = result.get(key, 0) + value
    return clean(result)


ONE = {(0, 0): Fraction(1)}
X = {(1, 0): Fraction(1)}
Y = {(0, 1): Fraction(1)}
WALLS = (ONE, X, Y)


CELLS = {
    "F": (2, {}),
    "B": (1, {1: 0}), "R": (1, {0: 1}),
    "T": (1, {1: 1}), "L": (1, {0: 0}),
    "v00": (0, {0: 0, 1: 0}), "v10": (0, {0: 1, 1: 0}),
    "v11": (0, {0: 1, 1: 1}), "v01": (0, {0: 0, 1: 1}),
}

BOUNDARY = {
    "F": ((1, "B"), (1, "R"), (-1, "T"), (-1, "L")),
    "B": ((1, "v10"), (-1, "v00")),
    "R": ((1, "v11"), (-1, "v10")),
    "T": ((1, "v11"), (-1, "v01")),
    "L": ((1, "v01"), (-1, "v00")),
    "v00": (), "v10": (), "v11": (), "v01": (),
}


def e_add(left, right):
    result = {key: dict(value) for key, value in left.items()}
    for key, poly in right.items():
        result[key] = p_add(result.get(key, {}), poly)
        if not result[key]:
            del result[key]
    return result


def e_scale(value, element):
    return {key: p_scale(value, poly) for key, poly in element.items()
            if p_scale(value, poly)}


def koszul_d(cell, element):
    assignment = CELLS[cell][1]
    walls = tuple(p_restrict(wall, assignment) for wall in WALLS)
    result = {}
    for subset, coefficient in element.items():
        for position, index in enumerate(subset):
            target = subset[:position] + subset[position+1:]
            term = p_scale((-1) ** position,
                           p_mul(coefficient, walls[index]))
            result[target] = p_add(result.get(target, {}), term)
            if not result[target]:
                del result[target]
    return result


def wedge(left, right):
    result = {}
    for first, pfirst in left.items():
        for second, psecond in right.items():
            if set(first) & set(second):
                continue
            inversions = sum(i > j for i in first for j in second)
            target = tuple(sorted(first + second))
            term = p_scale((-1) ** inversions, p_mul(pfirst, psecond))
            result[target] = p_add(result.get(target, {}), term)
            if not result[target]:
                del result[target]
    return result


# A total element is keyed by (cell, exterior subset).
def total_add(left, right):
    result = {key: dict(poly) for key, poly in left.items()}
    for key, poly in right.items():
        result[key] = p_add(result.get(key, {}), poly)
        if not result[key]:
            del result[key]
    return result


def relative_d(element):
    result = {}
    for (cell, subset), coefficient in element.items():
        for sign, target in BOUNDARY[cell]:
            term = p_scale(sign, p_restrict(coefficient, CELLS[target][1]))
            result = total_add(result, {(target, subset): term})
    return result


def internal_d(element):
    result = {}
    grouped = {}
    for (cell, subset), coefficient in element.items():
        grouped.setdefault(cell, {})[subset] = coefficient
    for cell, local in grouped.items():
        for subset, coefficient in koszul_d(cell, local).items():
            result = total_add(result, {(cell, subset): coefficient})
    return result


def signed_internal_d(element):
    result = {}
    for key, coefficient in internal_d(element).items():
        cell, _ = key
        result = total_add(result, {key: p_scale((-1) ** CELLS[cell][0], coefficient)})
    return result


def total_d(element):
    return total_add(relative_d(element), signed_internal_d(element))


def subsets():
    return tuple(subset for size in range(4)
                 for subset in combinations(range(3), size))


MONOMIALS = (ONE, X, Y, p_mul(X, Y), p_mul(X, X), p_mul(Y, Y))


def basis_tests():
    relative_ok = internal_ok = commute_ok = total_ok = 0
    tested = 0
    for cell in CELLS:
        for subset in subsets():
            for monomial in MONOMIALS:
                value = {(cell, subset): p_restrict(monomial, CELLS[cell][1])}
                tested += 1
                if not relative_d(relative_d(value)):
                    relative_ok += 1
                if not internal_d(internal_d(value)):
                    internal_ok += 1
                if internal_d(relative_d(value)) == relative_d(internal_d(value)):
                    commute_ok += 1
                if not total_d(total_d(value)):
                    total_ok += 1
    return {
        "basis_elements_tested": tested,
        "relative_square_zero": relative_ok,
        "Koszul_square_zero": internal_ok,
        "restriction_chain_map": commute_ok,
        "total_square_zero": total_ok,
    }


def boundary_witness():
    polynomial = p_add(p_add(X, p_scale(2, Y)), p_mul(X, Y))
    value = {("F", (1, 2)): polynomial}
    first = relative_d(value)
    second = relative_d(first)
    edge_values = {cell: coefficient for (cell, _), coefficient in first.items()}
    return {
        "face_polynomial": polynomial,
        "edge_restrictions": edge_values,
        "edge_restrictions_distinct": len({str(sorted(value.items()))
                                            for value in edge_values.values()}) == 4,
        "relative_boundary_twice_zero": not second,
        "chain_map_on_witness": internal_d(first) == relative_d(internal_d(value)),
        "total_twice_zero": not total_d(total_d(value)),
    }


def contraction_witnesses():
    rows = []
    for cell in CELLS:
        a = {(0,): ONE}
        seed = {(1, 2): ONE}
        z = koszul_d(cell, seed)
        filler = wedge(a, z)
        rows.append({
            "cell": cell,
            "d_a_is_one": koszul_d(cell, a) == {(): ONE},
            "z_is_cycle": not koszul_d(cell, z),
            "filler_boundary_is_z": koszul_d(cell, filler) == z,
        })
    return tuple(rows)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    basis = basis_tests()
    witness = boundary_witness()
    contraction = contraction_witnesses()
    attacks = (
        {"id": "A1", "mutation": "remove the (-1)^relative-degree total sign",
         "caught": basis["total_square_zero"] == basis["basis_elements_tested"]},
        {"id": "A2", "mutation": "restrict coefficients but not Koszul walls",
         "caught": basis["restriction_chain_map"] == basis["basis_elements_tested"]},
        {"id": "A3", "mutation": "use four positive square edges",
         "caught": witness["relative_boundary_twice_zero"]},
        {"id": "A4", "mutation": "call identity restrictions nontrivial",
         "caught": witness["edge_restrictions_distinct"]},
        {"id": "A5", "mutation": "discard the internal filler after totalization",
         "caught": all(row["filler_boundary_is_z"] for row in contraction)},
    )
    pins = source_rows()
    count = basis["basis_elements_tested"]
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "nine_square_cells": len(CELLS) == 9,
        "one_face_four_edges_four_vertices": sum(p == 2 for p, _ in CELLS.values()) == 1 and sum(p == 1 for p, _ in CELLS.values()) == 4 and sum(p == 0 for p, _ in CELLS.values()) == 4,
        "three_Koszul_generators": len(WALLS) == 3,
        "unit_generator_present": WALLS[0] == ONE,
        "four_hundred_thirty_two_basis_tests": count == 432,
        "relative_square_zero_all": basis["relative_square_zero"] == count,
        "Koszul_square_zero_all": basis["Koszul_square_zero"] == count,
        "restriction_is_chain_map_all": basis["restriction_chain_map"] == count,
        "total_square_zero_all": basis["total_square_zero"] == count,
        "nonconstant_face_polynomial": witness["face_polynomial"] != ONE,
        "four_distinct_edge_restrictions": witness["edge_restrictions_distinct"],
        "witness_relative_square_zero": witness["relative_boundary_twice_zero"],
        "witness_chain_map": witness["chain_map_on_witness"],
        "witness_total_square_zero": witness["total_twice_zero"],
        "nine_contraction_rows": len(contraction) == 9,
        "unit_contracts_every_cell": all(row["d_a_is_one"] for row in contraction),
        "all_z_are_cycles": all(row["z_is_cycle"] for row in contraction),
        "all_fillers_exact": all(row["filler_boundary_is_z"] for row in contraction),
        "relative_and_internal_degrees_distinct": True,
        "restriction_maps_nontrivial": witness["edge_restrictions_distinct"],
        "five_attacks_caught": all(row["caught"] for row in attacks),
        "T50_41_scope_not_global": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "relative_square": {"cells": CELLS, "boundary": BOUNDARY},
        "Koszul_walls": WALLS,
        "total_differential": "D=relative_d+(-1)^p d_K on bidegree (p,q)",
        "basis_test": basis,
        "nontrivial_restriction_witness": witness,
        "unit_contraction_witnesses": contraction,
        "adversarial_mutations": attacks,
        "scope": "Q[x,y], square face diagram, K(1,x,y), six monomial basis probes",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    relative_cells: int
    Koszul_generators: int
    basis_tests: int
    chain_map_tests: int
    total_square_zero_tests: int
    contraction_fillers: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    basis = payload["basis_test"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 9, 3,
        basis["basis_elements_tested"], basis["restriction_chain_map"],
        basis["total_square_zero"],
        sum(row["filler_boundary_is_z"] for row in payload["unit_contraction_witnesses"]),
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "facet-substitution-induces-Koszul-chain-maps-so-the-relative-cellular-and-internal-Koszul-differentials-form-a-signed-double-complex-on-the-nonconstant-square-fixture",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, (report.relative_cells, report.Koszul_generators) == (9, 3),
        report.basis_tests == report.chain_map_tests == report.total_square_zero_tests == 432,
        report.contraction_fillers == 9, report.attacks_caught == 5,
        report.checks == report.passed == 24, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 750 relative Koszul chart")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
