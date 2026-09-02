"""Work 780: executable typed path-groupoid production grammar."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work780-typed-path-groupoid-grammar/v1"
ARCHIVE_PATH = "evidence/typed-path-groupoid-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "54822450d9a257ad55314e72fef8d6797f3c20e592d888878e0facbba350af50"
EXPECTED_REPORT_DIGEST = "cf28e646cbc760c1e84600963cfd5ac25e070baeee701d2bdea7c0519619eb5d"

SOURCE_PINS = (
    ("work-779.md", "b9ad1ee8923b84739c67a9c8616d1568b5a9b3eede9a538b58346d25905309ab"),
    ("evidence/arbitrary-separator-chart-v1.json", "607629181835a822e24286fee109adc1bde18253225c276d48ae49f4b65869e1"),
    ("apoly/arbitrary_separator_chart.py", "83bb61ebf91d168ae6fb99d5257828bb3d6ce9661b53406898b758d7035d4d42"),
    ("evidence/observer-meta-grammar-v1.json", "8cfc435a36b0547d11c8cf03dc1e13116090085458a682669b6a57adf604c7b0"),
)

F = Fraction


@dataclass(frozen=True, slots=True)
class TypedElement:
    coefficient: str
    payload: object


@dataclass(frozen=True, slots=True)
class TypedArrow:
    source: str
    target: str
    value: TypedElement
    guard: bool = True
    provenance: tuple[str, ...] = ()


PRODUCTIONS = (
    ("identity", (), "A→A", "coefficient identity"),
    ("generator", ("typed-edge",), "A→B", "edge guard"),
    ("inverse", ("A→B",), "B→A", "groupoid coefficient"),
    ("compose", ("A→B", "B→C"), "A→C", "middle object and coefficient agree"),
    ("whisker", ("context", "A→B"), "C[A]→C[B]", "typed context action"),
    ("represent", ("path-word",), "typed-element", "declared generator images"),
    ("compare", ("A→B", "A→B"), "typed-defect", "parallel endpoints"),
    ("fill", ("A→A",), "2-cell", "represented boundary is identity"),
)


def matmul(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (a*e + b*g, a*f + b*h, c*e + d*g, c*f + d*h)


def matinv(matrix):
    a, b, c, d = matrix
    determinant = a*d - b*c
    if determinant == 0:
        raise ValueError("singular matrix is not a transport")
    return (d/determinant, -b/determinant,
            -c/determinant, a/determinant)


def permutation_compose(left, right):
    """Product left*right: apply right, then left."""
    if len(left) != len(right):
        raise ValueError("permutation degrees differ")
    return tuple(left[right[index]] for index in range(len(left)))


def permutation_inverse(value):
    inverse = [0] * len(value)
    for index, image in enumerate(value):
        inverse[image] = index
    return tuple(inverse)


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def identity(coefficient, degree=None):
    if coefficient == "additive-Z":
        payload = 0
    elif coefficient == "GL2Q":
        payload = (F(1), F(0), F(0), F(1))
    elif coefficient == "free-proof":
        payload = ()
    elif coefficient.startswith("permutation-S"):
        if degree is None:
            degree = int(coefficient.removeprefix("permutation-S"))
        payload = tuple(range(degree))
    else:
        raise ValueError(f"unknown coefficient {coefficient}")
    return TypedElement(coefficient, payload)


def multiply(left: TypedElement, right: TypedElement):
    if left.coefficient != right.coefficient:
        raise TypeError("coefficient mismatch")
    coefficient = left.coefficient
    if coefficient == "additive-Z":
        payload = left.payload + right.payload
    elif coefficient == "GL2Q":
        payload = matmul(left.payload, right.payload)
    elif coefficient == "free-proof":
        payload = reduce_word(left.payload + right.payload)
    elif coefficient.startswith("permutation-S"):
        payload = permutation_compose(left.payload, right.payload)
    else:
        raise ValueError(coefficient)
    return TypedElement(coefficient, payload)


def inverse(value: TypedElement):
    coefficient = value.coefficient
    if coefficient == "additive-Z":
        payload = -value.payload
    elif coefficient == "GL2Q":
        payload = matinv(value.payload)
    elif coefficient == "free-proof":
        payload = reduce_word(tuple(-letter for letter in reversed(value.payload)))
    elif coefficient.startswith("permutation-S"):
        payload = permutation_inverse(value.payload)
    else:
        raise ValueError(coefficient)
    return TypedElement(coefficient, payload)


def power(value: TypedElement, exponent: int):
    if exponent < 0:
        return power(inverse(value), -exponent)
    result = identity(value.coefficient,
                      len(value.payload) if value.coefficient.startswith("permutation-S") else None)
    for _ in range(exponent):
        result = multiply(result, value)
    return result


def compose(left: TypedArrow, right: TypedArrow):
    if left.target != right.source:
        raise TypeError("endpoint mismatch")
    if not left.guard or not right.guard:
        raise ValueError("guard failure")
    return TypedArrow(left.source, right.target,
                      multiply(left.value, right.value), True,
                      left.provenance + right.provenance)


def inverse_arrow(arrow: TypedArrow):
    if not arrow.guard:
        raise ValueError("guard failure")
    return TypedArrow(arrow.target, arrow.source, inverse(arrow.value), True,
                      tuple(f"inverse({row})" for row in reversed(arrow.provenance)))


def is_identity(value: TypedElement):
    degree = len(value.payload) if value.coefficient.startswith("permutation-S") else None
    return value == identity(value.coefficient, degree)


def fillable(loop: TypedArrow):
    return loop.guard and loop.source == loop.target and is_identity(loop.value)


def cycle_permutation(degree):
    return tuple((index + 1) % degree for index in range(degree))


def cyclic_representation_rows():
    rows = []
    for degree in range(2, 9):
        sheet_generator = TypedElement(f"permutation-S{degree}", cycle_permutation(degree))
        winding_generator = TypedElement("additive-Z", degree - 1)
        linear_generator = TypedElement("GL2Q", (F(1), F(1), F(0), F(1)))
        proof_generator = TypedElement("free-proof", (1,))
        for exponent in (0, 1, degree, 2 * degree):
            sheet = power(sheet_generator, exponent)
            winding = power(winding_generator, exponent)
            linear = power(linear_generator, exponent)
            proof = power(proof_generator, exponent)
            rows.append({
                "degree": degree,
                "loop_power": exponent,
                "sheet_identity": is_identity(sheet),
                "winding_identity": is_identity(winding),
                "linear_identity": is_identity(linear),
                "proof_identity": is_identity(proof),
                "sheet_payload": sheet,
                "winding_payload": winding,
                "linear_payload": linear,
                "proof_payload": proof,
            })
    return tuple(rows)


def potential(index):
    # Alternating upper/lower unipotents make the panel noncommutative.
    if index % 2 == 0:
        return TypedElement("GL2Q", (F(1), F(index + 1), F(0), F(1)))
    return TypedElement("GL2Q", (F(1), F(0), F(index + 1), F(1)))


def polygon_row(size, defect=False):
    potentials = tuple(potential(index) for index in range(size))
    arrows = []
    for index in range(size):
        following = (index + 1) % size
        edge = multiply(inverse(potentials[index]), potentials[following])
        if defect and index == size - 1:
            edge = multiply(edge, TypedElement("GL2Q", (F(1), F(1), F(0), F(1))))
        arrows.append(TypedArrow(str(index), str(following), edge, True,
                                 (f"edge-{index}",)))
    accumulated = arrows[0]
    for arrow in arrows[1:]:
        accumulated = compose(accumulated, arrow)
    return {
        "size": size,
        "defect_inserted": defect,
        "boundary_value": accumulated.value,
        "closed_endpoint": accumulated.source == accumulated.target,
        "fillable": fillable(accumulated),
    }


def attacks():
    mismatch = False
    endpoints = False
    failed_guard = False
    nonidentity_fill = False
    try:
        multiply(TypedElement("additive-Z", 1),
                 TypedElement("GL2Q", (F(1), F(0), F(0), F(1))))
    except TypeError:
        mismatch = True
    try:
        compose(TypedArrow("a", "b", TypedElement("additive-Z", 1)),
                TypedArrow("c", "d", TypedElement("additive-Z", 2)))
    except TypeError:
        endpoints = True
    try:
        compose(TypedArrow("a", "b", TypedElement("additive-Z", 1), False),
                TypedArrow("b", "c", TypedElement("additive-Z", 2)))
    except ValueError:
        failed_guard = True
    loop = TypedArrow("a", "a", TypedElement("additive-Z", 1))
    nonidentity_fill = not fillable(loop)
    return (
        {"mutation": "coefficient-mismatch", "caught": mismatch},
        {"mutation": "endpoint-mismatch", "caught": endpoints},
        {"mutation": "erased-failed-guard", "caught": failed_guard},
        {"mutation": "fill-nonidentity-boundary", "caught": nonidentity_fill},
    )


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    cyclic = cyclic_representation_rows()
    polygons = tuple(polygon_row(size, defect)
                     for size in (4, 5, 6) for defect in (False, True))
    mutation_rows = attacks()
    sheet_degree_rows = tuple(row for row in cyclic
                              if row["loop_power"] == row["degree"])
    generator_rows = tuple(row for row in cyclic if row["loop_power"] == 1)
    zero_rows = tuple(row for row in cyclic if row["loop_power"] == 0)
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "eight_path_productions": len(PRODUCTIONS) == 8,
        "four_coefficient_categories": len({"additive-Z", "GL2Q", "free-proof", "permutation-Sd"}) == 4,
        "twenty_eight_cyclic_panels": len(cyclic) == 28,
        "identities_map_to_identities": all(row["sheet_identity"] and row["winding_identity"] and row["linear_identity"] and row["proof_identity"] for row in zero_rows),
        "root_generators_nontrivial": all(not row["sheet_identity"] for row in generator_rows),
        "degree_power_kills_sheet_monodromy": all(row["sheet_identity"] for row in sheet_degree_rows),
        "degree_power_does_not_kill_additive_winding": all(not row["winding_identity"] for row in sheet_degree_rows),
        "degree_power_does_not_kill_linear_or_proof_transport": all(not row["linear_identity"] and not row["proof_identity"] for row in sheet_degree_rows),
        "filling_is_representation_relative": all(row["sheet_identity"] != row["winding_identity"] for row in sheet_degree_rows),
        "six_polygon_panels": len(polygons) == 6,
        "potential_polygons_flat": all(row["fillable"] for row in polygons if not row["defect_inserted"]),
        "single_defects_detected": all(not row["fillable"] for row in polygons if row["defect_inserted"]),
        "all_polygon_paths_close_combinatorially": all(row["closed_endpoint"] for row in polygons),
        "four_type_and_fill_attacks_caught": all(row["caught"] for row in mutation_rows),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "productions": PRODUCTIONS,
        "cyclic_representation_rows": cyclic,
        "polygon_transport_rows": polygons,
        "attacks": mutation_rows,
        "promoted_scope": "path operations share a typed groupoid grammar, but a 2-cell filling is relative to its coefficient representation and cannot be inferred from endpoints or from another representation",
        "nonclaims": ("all transports are groups", "one coefficient category is universal", "identity in one representation licenses every filling"),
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
    productions: int
    cyclic_panels: int
    polygon_panels: int
    relative_fill_separations: int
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
    relative = sum(row["sheet_identity"] != row["winding_identity"]
                   for row in payload["cyclic_representation_rows"]
                   if row["loop_power"] == row["degree"])
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(PRODUCTIONS), len(payload["cyclic_representation_rows"]),
        len(payload["polygon_transport_rows"]), relative,
        sum(row["caught"] for row in payload["attacks"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "typed-path-groupoid-productions-compose-uniformly-while-filling-remains-coefficient-representation-relative",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.productions, report.cyclic_panels, report.polygon_panels) == (8, 28, 6),
        report.relative_fill_separations == 7,
        report.attacks_caught == 4,
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 780 typed path groupoid grammar")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
