"""Finite source-adjacent separations; not verification of the monodromy paper."""
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def add(*terms):
    out = [F(0)] * max(map(len, terms))
    for p in terms:
        for i, x in enumerate(p):
            out[i] += x
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def scale(p, c):
    return [c * x for x in p]


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def closure(generators):
    identity = tuple(range(len(generators[0])))
    seen, todo = {identity}, [identity]
    while todo:
        p = todo.pop()
        for q in generators:
            r = compose(p, q)
            if r not in seen:
                seen.add(r)
                todo.append(r)
    return seen


def main():
    # Actual source-example elimination, only at these five exact parameters.
    traces = []
    for c in map(F, [-2, 1, 2, 4, 5]):
        den, num = [-1, 1], [1, c]
        px = add(mul([-1, 3], mul(den, den)),
                 mul(mul([-3, 1, 1], num), den),
                 scale(mul([0, 1], mul(num, num)), -2))
        den_y, num_x = [c, -1], [-1, -1]
        py = add(mul([-1, -3], mul(den_y, den_y)),
                 mul(mul([3, 1], num_x), den_y),
                 mul([0, 1], mul(num_x, num_x)),
                 scale(mul([0, 0, 1], mul(num_x, den_y)), -2))
        assert len(px) == len(py) == 5
        sx, sy = -px[-2] / px[-1], -py[-2] / py[-1]
        assert sx == 2 * c - 4 / c
        assert py == [-c*c-3*c, -3*c*c-2*c+4, 5+7*c, 2*c-3, -2]
        assert sy == c - F(3, 2)
        assert sy != 2 * c - F(3, 2)
        assert sum(px) != 0  # x=1 would be the excluded substitution pole.
        # y=c is also excluded; it is not a root for these parameters.
        assert sum(v * c ** i for i, v in enumerate(py)) != 0
        traces.append({"c": str(c), "x_sum": str(sx), "y_sum": str(sy),
                       "printed_y_sum": str(2*c-F(3, 2)), "printed_residual": str(c)})

    # Small imprimitive restriction/global groups have the same unique blocks,
    # but need not be equal. This is a finite group fixture, not a cover.
    swap = (1, 0, 2, 3, 4, 5)
    cycle_blocks = (2, 3, 4, 5, 0, 1)
    swap_blocks = (2, 3, 0, 1, 4, 5)
    local = closure([swap, cycle_blocks])
    global_group = closure([swap, cycle_blocks, swap_blocks])
    assert len(local) == 24 and len(global_group) == 48 and local < global_group
    expected_blocks = {frozenset([0, 1]), frozenset([2, 3]), frozenset([4, 5])}
    for group in (local, global_group):
        transpositions = [p for p in group if sum(i != p[i] for i in range(6)) == 2]
        assert len(transpositions) == 3
        edges = {frozenset(i for i in range(6) if p[i] != i) for p in transpositions}
        assert edges == expected_blocks
        assert all({frozenset(p[i] for i in b) for b in expected_blocks} == expected_blocks
                   for p in group)

    # Cyclic fourth-power fibre: opposite pairs have zero line trace, but their
    # parabola second-coordinate traces differ. Exact Gaussian integer tuples.
    z = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    square = lambda w: (w[0] ** 2 - w[1] ** 2, 2 * w[0] * w[1])
    sums = lambda inds, values: tuple(sum(values[i][j] for i in inds) for j in range(2))
    assert sums([0, 2], z) == sums([1, 3], z) == (0, 0)
    zz = list(map(square, z))
    assert sums([0, 2], zz) == (2, 0) and sums([1, 3], zz) == (-2, 0)
    # Every proper nonempty subset is trace-separated by some S4 orbit element.
    checked = 0
    for r in range(1, 4):
        for sub in itertools.combinations(range(4), r):
            orbit_sums = {sums([p[i] for i in sub], z)
                          for p in itertools.permutations(range(4))}
            assert len(orbit_sums) > 1
            checked += 1
    assert checked == 14

    # Square-free nonlinear relation does not rule out a rational branch:
    # (t-c)(t^2-c), c=2, has rational root t=2 and disjoint factors.
    c, t = F(2), F(2)
    p = [c * c, -c, -c, F(1)]
    assert sum(x * t ** i for i, x in enumerate(p)) == 0
    assert t * t - c != 0 and c != 0  # factors coprime and individually square-free.

    print(json.dumps({
        "schema": "SeptemberFiniteSeparationReceipt-v1", "phase": "PhaseFW",
        "source_example_parameter_checks": traces,
        "finite_local_group_order": 24, "finite_global_group_order": 48,
        "common_transposition_blocks": [[0, 1], [2, 3], [4, 5]],
        "s4_proper_subset_separations": checked,
        "cyclic_line_trace": [0, 0], "parabola_second_traces": [[2, 0], [-2, 0]],
        "nonlinear_squarefree_rational_branch_control": "(t-2)(t^2-2) at t=2",
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "automatic_promotions": 0, "native_checker_calls": 0,
        "claim": "Exact finite fixtures and five source-example eliminations; the displayed y-trace slope differs. Not a generic cover, source theorem or interpolation certification."
    }, indent=2))


if __name__ == "__main__":
    main()
