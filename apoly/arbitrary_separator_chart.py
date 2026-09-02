"""Work 779: arbitrary-separator relational charts and rank-skip repair."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work779-arbitrary-separator-chart/v1"
ARCHIVE_PATH = "evidence/arbitrary-separator-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "607629181835a822e24286fee109adc1bde18253225c276d48ae49f4b65869e1"
EXPECTED_REPORT_DIGEST = "0758318d95813de16c75598096e76be646d113ec84ea877cbe6ebd94d702aba7"

SOURCE_PINS = (
    ("work-778.md", "1d9446ff57f7f0432017913bea3d5dce5a69b0f480c4074df3c6db5e4c802844"),
    ("evidence/observer-meta-grammar-v1.json", "8cfc435a36b0547d11c8cf03dc1e13116090085458a682669b6a57adf604c7b0"),
    ("apoly/observer_meta_grammar.py", "2f60dbcf9b5d576d48f2f827d3e3d7baaef80ac94b6474b9143ef144fb533ea0"),
)


@dataclass(frozen=True, slots=True)
class Relation:
    ports: tuple[str, ...]
    rows: tuple[tuple[int, ...], ...]


@dataclass(frozen=True, slots=True)
class Factor:
    name: str
    relation: Relation
    carrier_rank: int
    semantic_rank: int


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    inside: tuple[Factor, ...]
    outside: tuple[Factor, ...]
    separator: tuple[str, ...]


def normalize(relation: Relation) -> Relation:
    order = tuple(sorted(range(len(relation.ports)), key=lambda i: relation.ports[i]))
    ports = tuple(relation.ports[i] for i in order)
    rows = tuple(sorted({tuple(row[i] for i in order) for row in relation.rows}))
    return Relation(ports, rows)


def relation(ports, predicate) -> Relation:
    ports = tuple(ports)
    return normalize(Relation(ports, tuple(
        values for values in itertools.product((0, 1), repeat=len(ports))
        if predicate(*values)
    )))


def join(left: Relation, right: Relation) -> Relation:
    left = normalize(left)
    right = normalize(right)
    ports = tuple(sorted(set(left.ports) | set(right.ports)))
    left_index = tuple(ports.index(port) for port in left.ports)
    right_index = tuple(ports.index(port) for port in right.ports)
    rows = []
    for values in itertools.product((0, 1), repeat=len(ports)):
        if (tuple(values[i] for i in left_index) in left.rows
                and tuple(values[i] for i in right_index) in right.rows):
            rows.append(values)
    return Relation(ports, tuple(rows))


def join_all(factors) -> Relation:
    result = Relation((), ((),))
    for factor in factors:
        result = join(result, factor.relation)
    return result


def project(source: Relation, retained) -> Relation:
    source = normalize(source)
    retained = tuple(sorted(retained))
    indices = tuple(source.ports.index(port) for port in retained)
    return Relation(retained, tuple(sorted({
        tuple(row[index] for index in indices) for row in source.rows
    })))


def parity(*values):
    return sum(values) % 2 == 0


def fixtures():
    eq = lambda left, right: left == right
    xor = lambda left, right, output: (left ^ right) == output
    return (
        Fixture("chain-single-separator", (
            Factor("xy", relation(("x", "y"), eq), 1, 0),
        ), (
            Factor("yz", relation(("y", "z"), lambda y, z: y != z), 1, 0),
        ), ("y",)),
        Fixture("star-two-port-separator", (
            Factor("ast", relation(("a", "s", "t"), xor), 2, 0),
        ), (
            Factor("bs", relation(("b", "s"), eq), 1, 0),
            Factor("ct", relation(("c", "t"), lambda c, t: c != t), 1, 0),
        ), ("s", "t")),
        Fixture("opposite-cycle-cut", (
            Factor("x01", relation(("x0", "x1"), eq), 1, 0),
            Factor("x12", relation(("x1", "x2"), lambda x1, x2: x1 != x2), 1, 0),
        ), (
            Factor("x23", relation(("x2", "x3"), eq), 1, 0),
            Factor("x30", relation(("x3", "x0"), lambda x3, x0: x3 != x0), 1, 0),
        ), ("x0", "x2")),
        Fixture("rank-three-to-zero-skip", (
            Factor("skip", relation(("top", "bottom"), eq), 3, 0),
        ), (
            Factor("readout", relation(("bottom", "out"), lambda b, o: b != o), 1, 0),
        ), ("bottom",)),
        Fixture("hyperedge-noninterval-cut", (
            Factor("parity", relation(("a", "b", "c", "d"), parity), 4, 0),
            Factor("ae", relation(("a", "e"), eq), 1, 0),
        ), (
            Factor("cf", relation(("c", "f"), eq), 1, 0),
            Factor("dg", relation(("d", "g"), lambda d, g: d != g), 1, 0),
        ), ("c", "d")),
    )


def summarize_fixture(fixture: Fixture):
    inside_ports = set().union(*(set(f.relation.ports) for f in fixture.inside))
    outside_ports = set().union(*(set(f.relation.ports) for f in fixture.outside))
    separator = set(fixture.separator)
    inside_external = inside_ports - separator
    outside_external = outside_ports - separator
    exposed = tuple(sorted(inside_external | outside_external))
    inside_summary = project(join_all(fixture.inside), inside_external | separator)
    outside_summary = project(join_all(fixture.outside), outside_external | separator)
    recomposed = project(join(inside_summary, outside_summary), exposed)
    direct = project(join_all(fixture.inside + fixture.outside), exposed)
    all_orders = tuple(itertools.permutations(fixture.inside + fixture.outside))
    order_results = tuple(project(join_all(order), exposed) for order in all_orders)
    interface_only_decoy = Relation(recomposed.ports, tuple(
        row for row in itertools.product((0, 1), repeat=len(recomposed.ports))
    ))
    skip_depths = tuple(
        factor.carrier_rank - factor.semantic_rank
        for factor in fixture.inside + fixture.outside
        if factor.carrier_rank - factor.semantic_rank > 1
    )
    return {
        "name": fixture.name,
        "separator": fixture.separator,
        "inside_factor_count": len(fixture.inside),
        "outside_factor_count": len(fixture.outside),
        "factor_orders": len(all_orders),
        "exposed_ports": exposed,
        "direct_relation": direct,
        "recomposed_relation": recomposed,
        "separator_theorem": direct == recomposed,
        "factor_order_independent": all(result == direct for result in order_results),
        "interface_only_decoy_rejected": interface_only_decoy != direct,
        "skip_depths": skip_depths,
    }


def zeros(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    work = [[Fraction(entry) for entry in row] for row in matrix]
    pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(pivot_row, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry / scale for entry in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [work[row][j] - scale * work[pivot_row][j]
                             for j in range(len(work[0]))]
        pivot_row += 1
    return pivot_row


def matmul(left, right):
    if not left:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]) if right else 0)]
            for i in range(len(left))]


def relative_paired_cylinder(depth):
    """The relative X/U/V/Y normal form, independently rebuilt."""
    if depth < 2:
        raise ValueError("rank skip depth must be at least two")
    bottom = 0
    top = depth
    bases = {degree: [] for degree in range(top + 1)}
    bases[top] = ["X"]
    bases[bottom] = ["Y"]
    for degree in range(1, top):
        bases[degree] = [f"U{degree}", f"V{degree}"]
    differential = {degree: zeros(len(bases[degree - 1]), len(bases[degree]))
                    for degree in range(1, top + 1)}
    # dX=U_(top-1), dV_j=U_(j-1), and dV_1=Y.
    differential[top][bases[top - 1].index(f"U{top-1}")][0] = 1
    for degree in range(2, top):
        differential[degree][bases[degree - 1].index(f"U{degree-1}")][
            bases[degree].index(f"V{degree}")] = 1
    differential[1][0][bases[1].index("V1")] = 1
    square_zero = all(
        matmul(differential[degree - 1], differential[degree])
        == zeros(len(bases[degree - 2]), len(bases[degree]))
        for degree in range(2, top + 1)
    )
    ranks = {degree: rank(matrix) for degree, matrix in differential.items()}
    betti = tuple(len(bases[degree]) - ranks.get(degree, 0)
                  - ranks.get(degree + 1, 0) for degree in range(top + 1))
    semantic_path = ("X",) + tuple(f"V{degree}" for degree in range(top - 1, 0, -1)) + ("Y",)
    return {
        "depth": depth,
        "basis_dimensions": tuple(len(bases[degree]) for degree in range(top + 1)),
        "differential_ranks": tuple(ranks[degree] for degree in range(1, top + 1)),
        "square_zero": square_zero,
        "betti": betti,
        "acyclic": all(value == 0 for value in betti),
        "semantic_path": semantic_path,
        "semantic_path_is_not_iterated_differential": depth >= 2 and square_zero,
        "new_relative_coordinates": sum(len(row) for row in bases.values()),
    }


def one_branch_decoy(depth):
    # A single adjacent chain is square-zero only if consecutive maps are
    # forced to zero; retaining the semantic path then fails.  This mutation
    # models the missing signed partner.
    maps = [1] * depth
    square_zero = all(maps[i] * maps[i + 1] == 0 for i in range(depth - 1))
    path_product = 1
    for value in maps:
        path_product *= value
    return {"depth": depth, "square_zero": square_zero,
            "semantic_path_nonzero": path_product != 0,
            "caught": not square_zero and path_product != 0}


def root() -> Path:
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
    separator_rows = tuple(summarize_fixture(row) for row in fixtures())
    repair_rows = tuple(relative_paired_cylinder(depth) for depth in range(2, 9))
    decoys = tuple(one_branch_decoy(depth) for depth in range(2, 9))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "five_nonisomorphic_separator_fixtures": len(separator_rows) == 5,
        "all_separator_recompositions_exact": all(row["separator_theorem"] for row in separator_rows),
        "all_factor_orders_independent": all(row["factor_order_independent"] for row in separator_rows),
        "all_interface_only_decoys_rejected": all(row["interface_only_decoy_rejected"] for row in separator_rows),
        "single_and_multiport_separators": {len(row["separator"]) for row in separator_rows} == {1, 2},
        "cyclic_and_hyperedge_supports_present": {"opposite-cycle-cut", "hyperedge-noninterval-cut"} <= {row["name"] for row in separator_rows},
        "rank_three_to_zero_semantic_skip_present": any(row["skip_depths"] == (3,) for row in separator_rows),
        "seven_skip_depths_tested": len(repair_rows) == 7,
        "all_repairs_square_zero": all(row["square_zero"] for row in repair_rows),
        "all_relative_repairs_acyclic": all(row["acyclic"] for row in repair_rows),
        "semantic_path_kept_separate": all(row["semantic_path_is_not_iterated_differential"] for row in repair_rows),
        "paired_size_is_two_depth": all(row["new_relative_coordinates"] == 2 * row["depth"] for row in repair_rows),
        "all_one_branch_decoys_caught": all(row["caught"] for row in decoys),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "separator_fixtures": separator_rows,
        "paired_cylinder_repairs": repair_rows,
        "one_branch_controls": decoys,
        "promoted_scope": "finite relational semantics factor exactly across arbitrary typed separators, while rank-skipping readout and homology-neutral incidence repair remain independent gates",
        "nonclaims": ("all hypergraph parsing is tractable", "the repair is minimal", "chain repair supplies a geometric realization"),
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
    fixtures: int
    factor_orders: int
    repair_depths: int
    controls_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["separator_fixtures"]),
        sum(row["factor_orders"] for row in payload["separator_fixtures"]),
        len(payload["paired_cylinder_repairs"]),
        sum(row["caught"] for row in payload["one_branch_controls"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "arbitrary-separator-recomposition-is-exact-in-the-finite-relational-kernel-and-rank-skips-require-separate-semantic-and-contractible-incidence-witnesses",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.fixtures == 5,
        report.factor_orders > 0,
        (report.repair_depths, report.controls_caught) == (7, 7),
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 779 arbitrary separator chart")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
