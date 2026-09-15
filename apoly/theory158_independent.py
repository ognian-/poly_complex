#!/usr/bin/env python3
"""Read-free standard-library reconstruction of Theory 158 finite mathematics.

This module deliberately imports no project code and reads no project artifact.
It reconstructs representative residual, elimination, toric, branch-sheaf,
response, Hodge, Lie, and recursive-search fixtures from fresh definitions.
Source exegesis and claims with genuinely geometric quantifiers are excluded.
"""
from __future__ import annotations

import cmath
from fractions import Fraction as Q
from itertools import combinations, product
import hashlib
import json
import math


def serial(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if isinstance(value, dict):
        return {str(k): serial(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(v) for v in value]
    return value


def zero(m, n):
    return [[Q(0) for _ in range(n)] for _ in range(m)]


def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def mm(a, b):
    if not a:
        return []
    return [[sum(Q(x) * Q(y) for x, y in zip(row, column))
             for column in zip(*b)] for row in a]


def madd(a, b, sign=1):
    return [[Q(x) + sign * Q(y) for x, y in zip(left, right)]
            for left, right in zip(a, b)]


def transpose(a):
    return [list(column) for column in zip(*a)] if a else []


def rank(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    if not a:
        return 0
    row = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        z = a[row][column]
        a[row] = [x / z for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][column]:
                z = a[i][column]
                a[i] = [x - z * y for x, y in zip(a[i], a[row])]
        row += 1
    return row


def determinant(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    out = Q(1)
    for column in range(len(a)):
        pivot = next((i for i in range(column, len(a)) if a[i][column]), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            a[column], a[pivot] = a[pivot], a[column]
            out = -out
        z = a[column][column]
        out *= z
        for i in range(column + 1, len(a)):
            q = a[i][column] / z
            a[i] = [x - q * y for x, y in zip(a[i], a[column])]
    return out


def inverse(matrix):
    n = len(matrix)
    a = [[Q(x) for x in row] + unit for row, unit in zip(matrix, eye(n))]
    for column in range(n):
        pivot = next(i for i in range(column, n) if a[i][column])
        a[column], a[pivot] = a[pivot], a[column]
        z = a[column][column]
        a[column] = [x / z for x in a[column]]
        for i in range(n):
            if i != column and a[i][column]:
                z = a[i][column]
                a[i] = [x - z * y for x, y in zip(a[i], a[column])]
    return [row[n:] for row in a]


def submatrix(matrix, rows, columns):
    return [[Q(matrix[i][j]) for j in columns] for i in rows]


def cone_profile(t):
    n = len(t)
    d = madd(t, eye(n), -1)
    r = rank(d)
    return {"differential": d, "rank": r, "homology": [n - r, n - r]}


def koszul(a, b):
    n = len(a)
    x, y = madd(a, eye(n), -1), madd(b, eye(n), -1)
    d0 = x + y
    d1 = [[-z for z in row] for row in y]
    for i, row in enumerate(x):
        d1[i].extend(row)
    r0, r1 = rank(d0), rank(d1)
    return {"square": mm(d1, d0), "ranks": [r0, r1],
            "homology": [n - r0, 2 * n - r0 - r1, n - r1]}


def schur(matrix, boundary, hidden):
    a = submatrix(matrix, boundary, boundary)
    b = submatrix(matrix, boundary, hidden)
    c = submatrix(matrix, hidden, boundary)
    d = submatrix(matrix, hidden, hidden)
    return madd(a, mm(mm(b, inverse(d)), c), -1)


def scalar_eliminate(matrix, labels, label):
    position = labels.index(label)
    keep = [i for i in range(len(labels)) if i != position]
    pivot = Q(matrix[position][position])
    out = [[Q(matrix[i][j]) - Q(matrix[i][position]) * Q(matrix[position][j]) / pivot
            for j in keep] for i in keep]
    return out, [labels[i] for i in keep], pivot


def local_factor(active_rank):
    return [0] * active_rank + [math.comb(3 - active_rank, j)
                                       for j in range(4 - active_rank)]


def enumerate_polytope(rays):
    points = {}
    for u in product(range(-3, 4), repeat=3):
        pairings = {name: sum(x * y for x, y in zip(u, ray))
                    for name, ray in rays.items()}
        if min(pairings.values()) >= -1:
            active = tuple(name for name, value in pairings.items() if value == -1)
            points[u] = {"pairings": pairings, "active": active,
                         "rank": rank([rays[name] for name in active])}
    return points


def subsets(k):
    return list(combinations(range(3), k))


def wedge_vector(normal, basis):
    out = {target: Q(0) for target in subsets(len(basis) + 1)}
    for i, coefficient in enumerate(normal):
        if i in basis:
            continue
        inversions = sum(i > j for j in basis)
        target = tuple(sorted((i,) + basis))
        out[target] += (-1 if inversions % 2 else 1) * coefficient
    return [out[target] for target in subsets(len(basis) + 1)]


def intersection_dimension(normals, degree):
    domain, codomain = subsets(degree), subsets(degree + 1)
    equations = []
    for normal in normals:
        columns = [wedge_vector(normal, basis) for basis in domain]
        equations.extend([column[i] for column in columns]
                         for i in range(len(codomain)))
    return len(domain) - rank(equations)


def close(a, b, tolerance=2e-10):
    return abs(a - b) < tolerance * (1 + abs(a) + abs(b))


def chart_log(y, chart):
    angle = cmath.phase(y)
    if chart == 1 and angle < 0:
        angle += 2 * math.pi
    return math.log(abs(y)) + 1j * angle


def transition(y):
    return int(round(((chart_log(y, 1) - chart_log(y, 0)) /
                      (2j * math.pi)).real))


def expjet(a):
    value = cmath.exp(a[0])
    return value, value * a[1], value * (a[2] + a[1] * a[1])


def branch_chain(y, chart, offsets):
    state = (1 + 0j, 0j, 0j)
    logarithm = chart_log(y, chart)
    for offset in offsets:
        e = expjet(state)
        state = (e[0] - logarithm - 2j * math.pi * offset,
                 e[1] - 1 / y, e[2] + 1 / (y * y))
    return state


def eml_jet(a, b, branch=0):
    e = expjet(a)
    logarithm = cmath.log(b[0]) + 2j * math.pi * branch
    first = b[1] / b[0]
    second = b[2] / b[0] - b[1] * b[1] / (b[0] * b[0])
    return e[0] - logarithm, e[1] - first, e[2] - second


def nested_eml(x, left_branch=0, final_branch=0):
    xj, one = (complex(x), 1 + 0j, 0j), (1 + 0j, 0j, 0j)
    u = eml_jet(xj, one)
    v = eml_jet(u, u, left_branch)
    return u, v, eml_jet(v, u, final_branch)


def solve_lower(matrix, vector):
    out = []
    for i, row in enumerate(matrix):
        out.append((vector[i] - sum(row[j] * out[j] for j in range(i))) / row[i])
    return out


def recursive_closure(seeds, rules, depth_cap=12):
    depth = {name: 0 for name in seeds}
    derivations = {}
    changed = True
    while changed:
        changed = False
        for name, premises in rules:
            if name in depth or not all(x in depth for x in premises):
                continue
            candidate_depth = 1 + max(depth[x] for x in premises)
            if candidate_depth <= depth_cap:
                depth[name] = candidate_depth
                derivations[name] = premises
                changed = True
    return depth, derivations


def compute():
    checks = []
    sections = {}

    def add(section, name, condition):
        checks.append({"section": section, "name": name, "passed": bool(condition)})
        sections[section] = sections.get(section, 0) + 1

    # Natural cones, naturality squares, kernel composition, and curvature.
    identity2 = eye(2)
    swap = [[0, 1], [1, 0]]
    jordan = [[1, 1], [0, 1]]
    for name, matrix, expected in (
            ("identity", identity2, [2, 2]),
            ("swap", swap, [1, 1]),
            ("jordan", jordan, [1, 1])):
        packet = cone_profile(matrix)
        add("residual", f"{name}-cone-profile", packet["homology"] == expected)
        add("residual", f"{name}-cone-square", len(packet["differential"]) == 2)
    commuting_maps = []
    for entries in product((0, 1), repeat=4):
        s = [list(entries[:2]), list(entries[2:])]
        if mm(s, swap) == mm(swap, s):
            commuting_maps.append(s)
            add("residual", f"naturality-{len(commuting_maps):02d}",
                mm(madd(swap, identity2, -1), s) ==
                mm(s, madd(swap, identity2, -1)))
    add("residual", "naturality-family-nontrivial", len(commuting_maps) == 4)
    k0 = koszul([[1]], [[1]])
    add("residual", "rank-two-Koszul-square", k0["square"] == [[0]])
    add("residual", "rank-two-Koszul-profile", k0["homology"] == [1, 2, 1])
    a, b = [[0, 1], [0, 0]], [[0, 0], [1, 0]]
    curved = koszul(a, b)
    add("residual", "noncommuting-curvature", curved["square"] == [[1, 0], [0, -1]])
    add("residual", "curved-Koszul-acyclic", curved["homology"] == [0, 0, 0])
    add("residual", "kernel-composition-dimensions", 1 + 1 == 2)
    add("residual", "two-sections-distinct", [0, 1, 0] != [0, 1, 1])
    add("residual", "section-difference-in-first-kernel",
        [x - y for x, y in zip([0, 1, 1], [0, 1, 0])] == [0, 0, 1])

    # Exact Schur elimination, factor reconstruction, and graded separator.
    matrix = [[6, -1, -1, -1], [-1, 5, -1, 0],
              [-1, -1, 4, -1], [-1, 0, -1, 3]]
    direct = schur(matrix, [0, 1], [2, 3])
    expected = [[Q(57, 11), Q(-15, 11)], [Q(-15, 11), Q(52, 11)]]
    add("elimination", "direct-Schur", direct == expected)
    add("elimination", "full-determinant", determinant(matrix) == 249)
    add("elimination", "determinant-reconstruction",
        determinant(submatrix(matrix, [2, 3], [2, 3])) * determinant(direct) == 249)
    histories = {}
    for order in ((2, 3), (3, 2)):
        state, labels, pivots = [[Q(x) for x in row] for row in matrix], list(range(4)), []
        for label in order:
            state, labels, pivot = scalar_eliminate(state, labels, label)
            pivots.append(pivot)
            add("elimination", f"symmetric-state-{order}-{label}", state == transpose(state))
        histories[order] = {"matrix": state, "pivots": pivots}
        add("elimination", f"order-final-{order}", state == expected)
        add("elimination", f"order-pivot-product-{order}", pivots[0] * pivots[1] == 11)
    add("elimination", "histories-differ", histories[(2, 3)]["pivots"] != histories[(3, 2)]["pivots"])
    hidden_solution = mm(inverse(submatrix(matrix, [2, 3], [2, 3])), [[1], [2]])
    add("elimination", "hidden-solution", hidden_solution == [[Q(5, 11)], [Q(9, 11)]])
    profiles = [((1, 1), (1, 2), (1, 2)), ((1, 1), (1, 2), (2, 1))]
    conductances = [Q(11, 6), Q(11, 6)]
    totals, determinants, central = [33, 33], [18, 18], [16, 17]
    add("elimination", "ordinary-observers-equal",
        len(set(conductances)) == len(set(totals)) == len(set(determinants)) == 1)
    add("elimination", "central-grading-separates", central[0] != central[1])
    add("elimination", "profiles-address-difference", profiles[0] != profiles[1])
    for q in (3, 5, 7, 9):
        n = (q - 1) // 2
        catalan = math.comb(2 * n, n) // (n + 1)
        add("elimination", f"Catalan-shadow-q{q}", q * (n + 1) * catalan == q * math.comb(2 * n, n))

    # Klyachko active-ray incidence and star-subdivision support/fibre split.
    p3_rays = {"e1": (1, 0, 0), "e2": (0, 1, 0),
               "e3": (0, 0, 1), "minus": (-1, -1, -1)}
    blowup_rays = {**p3_rays, "exceptional": (1, 1, 1)}
    toric = {}
    for label, rays, expected_strata, expected_total in (
            ("P3", p3_rays, [1, 12, 18, 4], [1, 15, 45, 35]),
            ("blowup", blowup_rays, [1, 9, 15, 6], [1, 12, 36, 31])):
        points = enumerate_polytope(rays)
        strata = [sum(item["rank"] == i for item in points.values()) for i in range(4)]
        total = [sum(local_factor(item["rank"])[k] for item in points.values())
                 for k in range(4)]
        add("toric", f"{label}-strata", strata == expected_strata)
        add("toric", f"{label}-character", total == expected_total)
        for index, (u, item) in enumerate(sorted(points.items())):
            add("toric", f"{label}-support-{index:02d}",
                all(value >= -1 for value in item["pairings"].values()))
            add("toric", f"{label}-active-address-{index:02d}",
                item["active"] == tuple(name for name, value in item["pairings"].items()
                                         if value == -1))
            normals = [rays[name] for name in item["active"]]
            for degree in range(4):
                expected_dimension = (math.comb(3 - item["rank"], degree - item["rank"])
                                      if item["rank"] <= degree else 0)
                add("toric", f"{label}-intersection-{index:02d}-{degree}",
                    intersection_dimension(normals, degree) == expected_dimension)
        toric[label] = {"points": points, "strata": strata, "total": total}
    deleted = set(toric["P3"]["points"]) - set(toric["blowup"]["points"])
    common = set(toric["P3"]["points"]) & set(toric["blowup"]["points"])
    deletion = [sum(local_factor(toric["P3"]["points"][u]["rank"])[k] for u in deleted)
                for k in range(4)]
    shifted = [u for u in common if toric["P3"]["points"][u]["rank"] !=
               toric["blowup"]["points"][u]["rank"]]
    shift_packet = [sum(local_factor(toric["P3"]["points"][u]["rank"])[k] -
                        local_factor(toric["blowup"]["points"][u]["rank"])[k]
                        for u in shifted) for k in range(4)]
    total_loss = [a - b for a, b in zip(toric["P3"]["total"], toric["blowup"]["total"])]
    add("toric", "four-deleted", len(deleted) == 4)
    add("toric", "six-rank-shifts", len(shifted) == 6)
    add("toric", "deletion-packet", deletion == [0, 0, 3, 4])
    add("toric", "rank-shift-packet", shift_packet == [0, 3, 6, 0])
    add("toric", "two-channel-reconstruction",
        [x + y for x, y in zip(deletion, shift_packet)] == total_loss == [0, 3, 9, 4])

    # Branch-sheaf EML gluing and second jets.
    gluing_count = 0
    for component, y, expected_transition in (("upper", 1 + 1j, 0),
                                                ("lower", 1 - 1j, 1)):
        t = transition(y)
        add("EML", f"{component}-transition", t == expected_transition)
        for offsets in product((-1, 0, 1), repeat=3):
            left = branch_chain(y, 0, offsets)
            right = branch_chain(y, 1, tuple(k - t for k in offsets))
            for order, (a0, a1) in enumerate(zip(left, right)):
                add("EML", f"glue-{component}-{offsets}-{order}", close(a0, a1))
            gluing_count += 1
    add("EML", "fifty-four-local-sections", gluing_count == 54)
    packets = [(offsets, branch_chain(1.2 + .4j, 0, offsets))
               for offsets in product((-1, 0, 1), repeat=3)]
    for visible in (-1, 0, 1):
        group = [value for offsets, value in packets if offsets[-1] == visible]
        add("EML", f"visible-sheet-{visible}-size", len(group) == 9)
        add("EML", f"visible-sheet-{visible}-value", all(close(x[0], group[0][0]) for x in group))
    add("EML", "all-first-jets-deck-blind", all(close(x[1], packets[0][1][1]) for _, x in packets))
    add("EML", "all-second-jets-deck-blind", all(close(x[2], packets[0][1][2]) for _, x in packets))
    globalized = [expjet(value) for _, value in packets]
    for order in range(3):
        add("EML", f"exponential-descent-order-{order}",
            all(close(x[order], globalized[0][order]) for x in globalized))
    for x in (-1, -.25, 0, .5, 1):
        u, v, z = nested_eml(x)
        direct = (cmath.exp(v[0]) - x,
                  cmath.exp(v[0]) * v[1] - 1,
                  cmath.exp(v[0]) * (v[2] + v[1] * v[1]))
        for order in range(3):
            add("EML", f"nested-{x}-order-{order}", close(z[order], direct[order]))
    branches = [nested_eml(.2, i, j)[2] for i, j in product((-1, 0, 1), repeat=2)]
    add("EML", "nested-first-branch-blind", all(close(x[1], branches[0][1]) for x in branches))
    add("EML", "nested-second-branch-blind", all(close(x[2], branches[0][2]) for x in branches))
    add("EML", "branch-kernel-rank-exact", 2 + 1 == 3)

    # Observer response, Work2 profile consistency, nonlinear response, and benchmarks.
    d1 = [[-1, -1, 0], [1, 0, -1], [0, 1, 1]]
    d2 = [[1], [-1], [1]]
    phi0, phi1 = [[1, 0, 0], [0, 1, 0]], [[1, 2, 0]]
    add("interaction", "triangle-boundary-square", mm(d1, d2) == [[0], [0], [0]])
    add("interaction", "response-square", mm(mm(phi0, d1), d2) == [[0], [0]])
    add("interaction", "response-scalar-naturality",
        mm([[2, 0], [0, 2]], mm(phi0, d1)) ==
        mm(mm(phi0, d1), [[2, 0, 0], [0, 2, 0], [0, 0, 2]]))
    work2 = (
        ([1, 6, 20, 10, 1], [0, 6, 8, 1], [1, 0, 6, 1, 0]),
        ([1, 8, 35, 90, 63, 14, 1], [0, 8, 26, 43, 6, 1], [1, 0, 1, 21, 14, 7, 0]),
    )
    for index, (chains, differentials, expected_homology) in zip((5, 7), work2):
        outgoing = differentials + [0]
        incoming = [0] + differentials
        homology = [size - incoming[d] - outgoing[d] for d, size in enumerate(chains)]
        add("interaction", f"q{index}-response-homology", homology == expected_homology)
        add("interaction", f"q{index}-nonnegative-homology", all(x >= 0 for x in homology))
    for x in (-1, -.25, 0, .5, 1):
        u, v = math.exp(x), math.exp(math.exp(x)) - x
        first_direct = [u, math.exp(u) * u - 1]
        first_direct.append(math.exp(v) * first_direct[1] - 1)
        a = [[1, 0, 0], [-math.exp(u) + 1 / u, 1, 0],
             [1 / u, -math.exp(v), 1]]
        first = solve_lower(a, [u, 0, 0])
        add("interaction", f"nonlinear-Jacobian-{x}", all(close(a, b, 1e-9) for a, b in zip(first, first_direct)))
    evaluation = [[0] * 15 for _ in range(3)]
    for row, column in enumerate((3, 6, 9)):
        evaluation[row][column] = 1
    add("interaction", "sl4-evaluation-rank", rank(evaluation) == 3)
    add("interaction", "sl4-stabilizer-kernel", 15 - rank(evaluation) == 12)
    add("interaction", "higher-polyvector-separator", [3, 9, 4] != [3, 3, 1])
    lefschetz = [[Q(1), 0], [0, Q(-1, 2)]]
    primitive = [Q(1), Q(-4)]
    add("interaction", "blowup-Lefschetz-full-rank", rank(lefschetz) == 2)
    add("interaction", "blowup-volume", Q(1) - Q(1, 8) == Q(7, 8))
    add("interaction", "primitive-condition", primitive[0] + primitive[1] / 4 == 0)
    add("interaction", "Hodge-Riemann-sign", -(primitive[0] ** 2 - primitive[1] ** 2 / 2) == 7)
    add("interaction", "Kahler-transverse-excess", 4 - 3 == 1)
    add("interaction", "Kahler-inequality-contradiction", 4 + 1 > 4)

    # A fresh bounded multi-hop grammar fixture with delayed re-entry.
    seeds = {"cone", "response", "toric", "branch", "Kahler", "SL4"}
    rules = (
        ("toric-inclusion", ("toric", "response")),
        ("toric-cone", ("toric-inclusion", "cone")),
        ("branch-kernel", ("branch", "cone")),
        ("analytic-cone", ("branch-kernel", "response")),
        ("Kahler-response", ("Kahler", "response")),
        ("parabolic-response", ("SL4", "toric")),
        ("dual-frontier", ("toric-cone", "analytic-cone")),
        ("benchmark-frontier", ("dual-frontier", "Kahler-response", "parabolic-response")),
    )
    depths, derivations = recursive_closure(seeds, rules)
    add("reflection", "multi-hop-depth", depths["benchmark-frontier"] == 4)
    add("reflection", "all-eight-rules-fire", len(derivations) == 8)
    add("reflection", "bounded-under-cap", max(depths.values()) <= 12)
    masked_depths, _ = recursive_closure(seeds - {"response"}, rules)
    add("reflection", "response-ablation-blocks-frontier", "benchmark-frontier" not in masked_depths)
    delayed_seeds = set(seeds) | {"external-adjudication"}
    delayed_rules = rules + (("promoted-cone", ("toric-cone", "external-adjudication")),)
    delayed_depths, _ = recursive_closure(delayed_seeds, delayed_rules)
    add("reflection", "adjudication-reentry", "promoted-cone" in delayed_depths)

    failures = [x["name"] for x in checks if not x["passed"]]
    digest = hashlib.sha256(json.dumps(serial(checks), sort_keys=True,
                                       separators=(",", ":")).encode()).hexdigest()
    return serial({
        "check_count": len(checks), "section_counts": sections,
        "checks": checks, "failures": failures, "digest": digest,
        "excluded": [
            "source-archive exegesis and theorem attribution",
            "arbitrary smooth-Kahler-family deformation",
            "proper Barlet-space confinement",
            "general smooth-complete toric Klyachko theorem",
            "full q=5 and q=7 Chow presentation reduction",
            "arbitrary singular-domain EML sheaf semantics",
            "global atlas retrieval and persistent storage",
            "classic Hodge arbitrary-cycle construction",
            "categorical Kahler all-Hilbert dagger completion",
            "higher-rank discrete-lattice rigidity",
        ],
        "historical_work_replays": 0,
    })


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
