"""Work 459: policy, refinement, and truncation attacks.

The tests separate a multivalued terminal family from a point selected by one
policy.  They also build an explicit special deformation retract for an edge
subdivision and exhibit terminal-state drift under growing finite truncations.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from typed_finite_dynamics import (
    DirectedCellComplex, Edge, cycle_complex, matmul, terminal_components,
)


IDENTIFIER = "Coh_poly/work459-stable-choice-robustness/v1"
EXPECTED_REPORT_DIGEST = "a9d099efbb282a3939831df337464762dd62546ba590d0c82ce028ffd0c7e2e0"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def matrix_subtract(left, right):
    return [[a - b for a, b in zip(lrow, rrow)]
            for lrow, rrow in zip(left, right)]


def identity(size):
    return [[1 if row == column else 0 for column in range(size)]
            for row in range(size)]


def deterministic_limit(complex_, choices, start):
    current = start
    seen = []
    while current not in seen:
        seen.append(current)
        targets = [edge.target for edge in complex_.edges if edge.source == current]
        if not targets:
            return ("fixed", current, tuple(seen))
        current = choices.get(current, sorted(targets)[0])
        if current not in targets:
            raise ValueError("policy selected a nonexistent transition")
    begin = seen.index(current)
    return ("cycle", tuple(seen[begin:]), tuple(seen))


def alternatives_fixture(with_joint=False):
    if with_joint:
        vertices = ("s", "a", "b", "j")
        edges = (Edge("sa", "s", "a"), Edge("sb", "s", "b"),
                 Edge("aj", "a", "j"), Edge("bj", "b", "j"))
    else:
        vertices = ("s", "a", "b")
        edges = (Edge("sa", "s", "a"), Edge("sb", "s", "b"))
    return DirectedCellComplex(vertices, edges, (), tuple((v, "same") for v in vertices))


def truncation(length):
    vertices = tuple(str(index) for index in range(length + 1))
    edges = tuple(Edge(f"e{index}", str(index), str(index + 1))
                  for index in range(length))
    return DirectedCellComplex(vertices, edges, (), tuple((v, "same") for v in vertices))


def subdivision_sdr_equations():
    coarse = cycle_complex(0, False)
    fine = cycle_complex(0, True)
    # Vertex order coarse=(a,b,c,d), fine=(a,x,b,c,d).
    p0 = [[1, 0, 0, 0, 0],
          [0, 1, 1, 0, 0],
          [0, 0, 0, 1, 0],
          [0, 0, 0, 0, 1]]
    i0 = [[1, 0, 0, 0],
          [0, 0, 0, 0],
          [0, 1, 0, 0],
          [0, 0, 1, 0],
          [0, 0, 0, 1]]
    # Edge order coarse=(ab,bc,cd,da), fine=(ax,xb,bc,cd,da).
    p1 = [[1, 0, 0, 0, 0],
          [0, 0, 1, 0, 0],
          [0, 0, 0, 1, 0],
          [0, 0, 0, 0, 1]]
    i1 = [[1, 0, 0, 0],
          [1, 0, 0, 0],
          [0, 1, 0, 0],
          [0, 0, 1, 0],
          [0, 0, 0, 1]]
    # h0(x)=-xb and h0 vanishes elsewhere.
    h0 = [[0, -1, 0, 0, 0] if row == 1 else [0, 0, 0, 0, 0]
          for row in range(5)]
    dc, df = coarse.boundary_one(), fine.boundary_one()
    chain_p = matmul(dc, p1) == matmul(p0, df)
    chain_i = matmul(df, i1) == matmul(i0, dc)
    pi0 = matmul(p0, i0) == identity(4)
    pi1 = matmul(p1, i1) == identity(4)
    dh = matmul(df, h0)
    hd = matmul(h0, df)
    hom0 = dh == matrix_subtract(identity(5), matmul(i0, p0))
    hom1 = hd == matrix_subtract(identity(5), matmul(i1, p1))
    special = all(h0[row][column] == 0 for row in range(5) for column in range(5)
                  if row != 1 or column != 1)
    return (chain_p, chain_i, pi0, pi1, hom0, hom1, special,
            coarse.betti() == fine.betti() == (1, 1, 0))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    alternative_terminal_family: tuple[tuple[str, ...], ...]
    left_policy_limit: tuple
    right_policy_limit: tuple
    selected_point_policy_independent: bool
    terminal_family_policy_independent: bool
    joined_left_limit: tuple
    joined_right_limit: tuple
    connector_removes_policy_split: bool
    subdivision_equations: tuple[bool, ...]
    subdivision_is_special_retract: bool
    truncation_terminals: tuple[tuple[tuple[str, ...], ...], ...]
    truncation_terminal_continues: bool
    orientation_is_harmless: bool
    raw_point_attractor_promoted: bool
    typed_family_with_comparison_promoted: bool
    conley_continuation_promoted: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    alternatives = alternatives_fixture(False)
    left = deterministic_limit(alternatives, {"s": "a"}, "s")
    right = deterministic_limit(alternatives, {"s": "b"}, "s")
    family = terminal_components(alternatives)
    joined = alternatives_fixture(True)
    joined_left = deterministic_limit(joined, {"s": "a"}, "s")
    joined_right = deterministic_limit(joined, {"s": "b"}, "s")
    subdivision = subdivision_sdr_equations()
    truncations = tuple(terminal_components(truncation(length)) for length in (2, 3, 4))
    terminal_continues = all(
        truncations[index][0] == truncations[index + 1][0]
        for index in range(len(truncations) - 1)
    )
    checks = (
        family == (("a",), ("b",)), left[1] == "a", right[1] == "b",
        joined_left[1] == joined_right[1] == "j", all(subdivision),
        truncations == ((('2',),), (('3',),), (('4',),)),
        not terminal_continues,
    )
    return _seal(Report(
        IDENTIFIER, family, left, right, left[1] == right[1], True,
        joined_left, joined_right, joined_left[1] == joined_right[1] == "j",
        subdivision, all(subdivision), truncations, terminal_continues,
        False, False, True, False, sum(not check for check in checks),
        "a-point-attractor-selected-by-tie-breaking-is-not-invariant-the-multivalued-terminal-family-is-policy-independent-a-supplied-connector-can-remove-the-split-edge-subdivision-is-related-by-an-explicit-special-retract-and-growing-truncations-create-drifting-false-terminals-so-only-typed-families-with-declared-comparison-maps-are-promoted",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and not report.selected_point_policy_independent
        and report.terminal_family_policy_independent
        and report.connector_removes_policy_split
        and report.subdivision_is_special_retract
        and not report.truncation_terminal_continues
        and not report.orientation_is_harmless
        and not report.raw_point_attractor_promoted
        and report.typed_family_with_comparison_promoted
        and not report.conley_continuation_promoted
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 459 stable-choice robustness")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
