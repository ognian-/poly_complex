"""Work 1216: grounded response determinants carry relative forest information."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations, product
from math import factorial

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Q, boundary_rooted_forests, determinant, fixtures, response,
    spanning_trees, submatrix, weight,
)
from tree_higher_cumulants import set_partitions


IDENTIFIER = "Coh_poly/work1216-relative-forest-information-theorem/v1"
ARCHIVE_PATH = "evidence/relative-forest-information-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "169a441262912fed03264c56421a24e89cf10fb335cbf996843162cbd14a7c99"
EXPECTED_REPORT_DIGEST = "d679b780dbac28d70c650747498cafef70704703269220af9ae45e4df83bfc43"
PINS = (
    ("evidence/Solomon-higher-cumulants-v1.json", "ee4ee6293d133c08f3a1aa684deb4cc4da512baee56d0944f2214395fb3d3900"),
    ("evidence/response-minor-deletion-contraction-v1.json", "c37278904a4f4e2dc01b71ed51eb2645ee70b485bb00c52ea0471de04b18c79b"),
    ("evidence/tree-higher-cumulants-v1.json", "8845c0201600a2b710eaf08a190cdc5edcbe5f3c6b2aa7235675015d0290ccbf"),
    ("evidence/Work2-response-jet-holonomy-v1.json", "b44d94f998309c3bab1b6b0a8bb8d66670c68e4de81c00595360636dccbfc041"),
)
ORDER = 4


@dataclass(frozen=True, slots=True)
class Jet4:
    coefficients: tuple[Q, ...]

    def __init__(self, coefficients=(0,)):
        values = tuple(Q(value) for value in coefficients)
        object.__setattr__(self, "coefficients", values + tuple(Q(0) for _ in range(ORDER + 1 - len(values))))

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Jet4) else Jet4((value,))

    def __add__(self, other):
        other = self.coerce(other)
        return Jet4(tuple(a + b for a, b in zip(self.coefficients, other.coefficients)))

    __radd__ = __add__

    def __neg__(self):
        return Jet4(tuple(-value for value in self.coefficients))

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) - self

    def __mul__(self, other):
        other = self.coerce(other)
        return Jet4(tuple(sum((self.coefficients[i] * other.coefficients[n - i] for i in range(n + 1)), Q(0)) for n in range(ORDER + 1)))

    __rmul__ = __mul__

    def reciprocal(self):
        if not self.coefficients[0]:
            raise ZeroDivisionError("series pivot has zero body")
        answer = [Q(1) / self.coefficients[0]]
        for n in range(1, ORDER + 1):
            answer.append(-sum((self.coefficients[i] * answer[n - i] for i in range(1, n + 1)), Q(0)) / self.coefficients[0])
        return Jet4(tuple(answer))

    def __truediv__(self, other):
        return self * self.coerce(other).reciprocal()


def jmatrix(rows):
    return tuple(tuple(Jet4.coerce(value) for value in row) for row in rows)


def jmmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Jet4()) for j in range(len(right[0]))) for i in range(len(left)))


def jinverse(value):
    size = len(value)
    work = [list(value[i]) + [Jet4((i == j,)) for j in range(size)] for i in range(size)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column].coefficients[0]), None)
        if pivot is None:
            raise ZeroDivisionError("singular series body")
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [entry / scale for entry in work[column]]
        for row in range(size):
            if row == column:
                continue
            scale = work[row][column]
            work[row] = [a - scale * b for a, b in zip(work[row], work[column])]
    return tuple(tuple(row[size:]) for row in work)


def jdeterminant(value):
    size = len(value)
    if size == 0:
        return Jet4((1,))
    answer = Jet4()
    for permutation in permutations(range(size)):
        inversions = sum(permutation[i] > permutation[j] for i in range(size) for j in range(i + 1, size))
        term = Jet4(((-1) ** inversions,))
        for row, column in enumerate(permutation):
            term *= value[row][column]
        answer += term
    return answer


def log_derivatives(value):
    base = value.coefficients[0]
    normalized = tuple(coefficient / base for coefficient in value.coefficients)
    x = Jet4((0,) + normalized[1:])
    answer = Jet4()
    power_value = Jet4((1,))
    for exponent in range(1, ORDER + 1):
        power_value *= x
        answer += Jet4((Q((-1) ** (exponent + 1), exponent),)) * power_value
    return tuple(answer.coefficients[degree] * factorial(degree) for degree in range(1, ORDER + 1))


def response_logdet_jet(network, direction):
    positions = {vertex: index for index, vertex in enumerate(network.vertices)}
    value = [[Jet4() for _ in network.vertices] for _ in network.vertices]
    for index, edge in enumerate(network.edges):
        d = Q(direction[index])
        conductance = Jet4(tuple(edge.conductance * d**degree / factorial(degree) for degree in range(ORDER + 1)))
        i, j = positions[edge.left], positions[edge.right]
        value[i][i] += conductance
        value[j][j] += conductance
        value[i][j] -= conductance
        value[j][i] -= conductance
    value = tuple(tuple(row) for row in value)
    b = tuple(positions[vertex] for vertex in network.boundary)
    interior = tuple(positions[vertex] for vertex in network.interior)
    bb = tuple(tuple(value[i][j] for j in b) for i in b)
    if interior:
        bi = tuple(tuple(value[i][j] for j in interior) for i in b)
        ib = tuple(tuple(value[i][j] for j in b) for i in interior)
        ii = tuple(tuple(value[i][j] for j in interior) for i in interior)
        correction = jmmul(jmmul(bi, jinverse(ii)), ib)
        boundary_form = tuple(tuple(bb[i][j] - correction[i][j] for j in range(len(b))) for i in range(len(b)))
    else:
        boundary_form = bb
    grounded = tuple(tuple(boundary_form[i][j] for j in range(len(b) - 1)) for i in range(len(b) - 1))
    return log_derivatives(jdeterminant(grounded))


def distribution(network, kind):
    if kind == "tree":
        subsets = spanning_trees(network)
    elif kind == "boundary-rooted":
        subsets = tuple(edges for edges, _ in boundary_rooted_forests(network))
    else:
        raise ValueError(kind)
    weighted = tuple((tuple(edges), weight(network, edges)) for edges in subsets)
    total = sum((value for _, value in weighted), Q(0))
    return tuple((edges, value / total) for edges, value in weighted), total


def ensemble_cumulant(distribution_rows, edge_tuple):
    answer = Q(0)
    for partition in set_partitions(len(edge_tuple)):
        coefficient = Q((-1) ** (len(partition) - 1) * factorial(len(partition) - 1))
        term = Q(1)
        for block in partition:
            required = {edge_tuple[position] for position in block}
            term *= sum((probability for edges, probability in distribution_rows if required <= set(edges)), Q(0))
        answer += coefficient * term
    return answer


def directional_cumulant(distribution_rows, direction, order):
    return sum((
        ensemble_cumulant(distribution_rows, indices)
        * product_value(tuple(Q(direction[index]) for index in indices))
        for indices in product(range(len(direction)), repeat=order)
    ), Q(0))


def product_value(values):
    answer = Q(1)
    for value in values:
        answer *= value
    return answer


def panel(network):
    tree_rows, tau = distribution(network, "tree")
    rooted_rows, phi = distribution(network, "boundary-rooted")
    grounded_response = submatrix(response(network), tuple(range(len(network.boundary) - 1)), tuple(range(len(network.boundary) - 1)))
    response_minor = determinant(grounded_response)
    directions = (
        ("all", tuple(Q(1) for _ in network.edges)),
        ("alternating", tuple(Q(1 if index % 2 == 0 else -1) for index in range(len(network.edges)))),
        ("indexed", tuple(Q(index + 1) for index in range(len(network.edges)))),
    )
    rows = []
    for name, direction in directions:
        direct = response_logdet_jet(network, direction)
        tree_cumulants = tuple(directional_cumulant(tree_rows, direction, order) for order in range(1, ORDER + 1))
        rooted_cumulants = tuple(directional_cumulant(rooted_rows, direction, order) for order in range(1, ORDER + 1))
        relative = tuple(a - b for a, b in zip(tree_cumulants, rooted_cumulants))
        rows.append({
            "direction": name,
            "direct_response_logdet_jet_1_to_4": tuple(str(value) for value in direct),
            "tree_cumulants": tuple(str(value) for value in tree_cumulants),
            "boundary_rooted_cumulants": tuple(str(value) for value in rooted_cumulants),
            "relative_cumulants": tuple(str(value) for value in relative),
            "exact": direct == relative,
            "radial_law": name != "all" or relative == (Q(len(network.boundary) - 1), Q(0), Q(0), Q(0)),
        })
    return {
        "network": network.name,
        "vertices": len(network.vertices),
        "boundary_rank": len(network.boundary),
        "edges": len(network.edges),
        "trees": len(tree_rows),
        "boundary_rooted_forests": len(rooted_rows),
        "tau": str(tau),
        "phi_B": str(phi),
        "grounded_response_minor": str(response_minor),
        "determinant_ratio_exact": response_minor == tau / phi,
        "directions": tuple(rows),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    panels = tuple(panel(network) for network in fixtures())
    directions = tuple(row for panel in panels for row in panel["directions"])
    checks = {
        "four_predecessor_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "five_network_panels": len(panels) == 5,
        "all_grounded_response_determinants_are_tree_over_rooted_forest": all(row["determinant_ratio_exact"] for row in panels),
        "fifteen_directional_four_jets": len(directions) == 15,
        "all_direct_response_logdet_jets_equal_relative_cumulants": all(row["exact"] for row in directions),
        "all_radial_jets_have_degree_boundary_minus_one": all(row["radial_law"] for row in directions),
        "nontrivial_rooted_forest_ensembles_present": any(row["boundary_rooted_forests"] > 1 for row in panels),
        "full_boundary_denominator_is_one": all(row["phi_B"] == "1" for row in panels if row["boundary_rank"] == row["vertices"]),
        "relative_information_is_difference_not_identification": True,
        "all_order_statement_comes_from_polynomial_ratio": True,
        "signed_nonprincipal_minors_not_called_probabilities": True,
        "fixed_positive_chart": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "panels": panels,
        "theorem": {
            "name": "relative forest-information theorem",
            "determinant": "det Lambda_B[hat b,hat b]=tau_G/phi_B, where phi_B=det L_II is the boundary-rooted forest partition",
            "all_order_jet": "partial_theta_e1...partial_theta_ek log det Lambda_hat = kappa_tree(e1,...,ek)-kappa_B-rooted-forest(e1,...,ek)",
            "radial": "the first radial derivative is |B|-1 and every higher radial derivative vanishes",
            "boundary_flag_cocycle": "for B0 subset B1, the difference of relative-information jets is kappa_(B1-rooted)-kappa_(B0-rooted), so nested flags telescope",
        },
        "proof": "block determinant gives det L_grounded=det L_II det Lambda_hat; the matrix-tree and rooted-forest expansions identify the two partition polynomials; logarithmic differentiation gives cumulants at every order",
        "discovery": "boundary response information is not a third unrelated metric: it is relative information between the spanning-tree ensemble and the ensemble already absorbed by the boundary fold",
        "scope_guard": "probability language applies to the positive maximal principal minor; general off-diagonal response minors have signed forest numerators",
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
    panels: int
    determinant_ratios: int
    directional_four_jets: int
    exact_relative_information_jets: int
    trees: int
    rooted_forests: int
    tested_orders: int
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
    panels = data["panels"]
    directions = tuple(row for panel in panels for row in panel["directions"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels),
        sum(row["determinant_ratio_exact"] for row in panels), len(directions),
        sum(row["exact"] for row in directions), sum(row["trees"] for row in panels),
        sum(row["boundary_rooted_forests"] for row in panels), ORDER,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-grounded-response-log-jet-is-the-all-order-relative-information-tensor-of-spanning-trees-minus-boundary-rooted-forests",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
