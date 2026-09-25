"""Positive leaf-constrained tree information: exact block formula and controls.

Current manual synthesis prompted by S05's historical Fisher/cumulant contact.
Independent edge log-parameters are essential. No publisher or atlas mutation.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from itertools import combinations
import json


class GuardError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise GuardError(message)


def vertices(n, leaves):
    require(type(n) is int and 2 <= n <= 10, "bounded constructor requires 2<=n<=10")
    require(type(leaves) is list and all(type(v) is int and 0 <= v < n for v in leaves)
            and len(set(leaves)) == len(leaves) < n, "proper distinct prescribed leaf set")
    return sorted(leaves), [v for v in range(n) if v not in leaves]


def positive_weights(n, leaves, weights):
    leaves, core = vertices(n, leaves)
    require(type(weights) is list and len(weights) == n and
            all(type(r) is list and len(r) == n for r in weights), "square weight matrix required")
    require(all(type(x) in (int, str) for r in weights for x in r), "exact integer/rational-string weights only")
    try:
        matrix = [[Q(x) for x in row] for row in weights]
    except (ValueError, ZeroDivisionError) as error:
        raise GuardError("invalid exact rational weight") from error
    require(all(matrix[i][i] == 0 for i in range(n)), "diagonal is not an edge parameter")
    require(all(matrix[i][j] == matrix[j][i] > 0 for i in range(n) for j in range(i + 1, n)),
            "strictly positive symmetric edge weights required; signed/zero chart rejected")
    return leaves, core, matrix


def inverse_and_determinant(matrix):
    size = len(matrix)
    augmented = [[Q(x) for x in row] + [Q(i == j) for j in range(size)]
                 for i, row in enumerate(matrix)]
    determinant = Q(1)
    for column in range(size):
        pivot = next((r for r in range(column, size) if augmented[r][column]), None)
        require(pivot is not None, "singular grounded core Laplacian")
        if pivot != column:
            augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
            determinant = -determinant
        value = augmented[column][column]; determinant *= value
        augmented[column] = [x / value for x in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            scale = augmented[row][column]
            augmented[row] = [a - scale * b for a, b in zip(augmented[row], augmented[column])]
    return [r[size:] for r in augmented], determinant


def rank(matrix):
    if not matrix:
        return 0
    rows = [[Q(x) for x in row] for row in matrix]; lead = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(lead, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[lead], rows[pivot] = rows[pivot], rows[lead]
        scale = rows[lead][column]
        rows[lead] = [x / scale for x in rows[lead]]
        for i in range(lead + 1, len(rows)):
            scale = rows[i][column]
            rows[i] = [a - scale * b for a, b in zip(rows[i], rows[lead])]
        lead += 1
        if lead == len(rows):
            break
    return lead


def expected_rank(u, s):
    require(type(u) is int and u >= 1 and type(s) is int and s >= 0, "rank parameters")
    return 0 if u == 1 else u * (u - 1) // 2 - 1 + s * (u - 1)


def factor_information(n, leaves, weights):
    """Hessian in independent theta_e=log(w_e), never in raw weights."""
    leaves, core, w = positive_weights(n, leaves, weights)
    edges = list(combinations(range(n), 2)); positions = {e: i for i, e in enumerate(edges)}
    m, u, s = len(edges), len(core), len(leaves)
    mean = [Q(0)] * m; covariance = [[Q(0) for _ in edges] for _ in edges]
    core_edges = list(combinations(core, 2)); core_indices = [positions[e] for e in core_edges]
    groundless = core[:-1]
    laplacian = [[sum(w[a][v] for v in core if v != a) if a == b else -w[a][b]
                  for b in groundless] for a in groundless]
    inv, partition = inverse_and_determinant(laplacian)
    incidence = [[Q(v == a) - Q(v == b) for v in groundless] for a, b in core_edges]

    def pairing(a, b):
        return sum((a[i] * inv[i][j] * b[j] for i in range(u - 1) for j in range(u - 1)), Q(0))

    for a, e in enumerate(core_edges):
        i = positions[e]; mean[i] = w[e[0]][e[1]] * pairing(incidence[a], incidence[a])
        for b, f in enumerate(core_edges):
            j = positions[f]
            covariance[i][j] = -w[e[0]][e[1]] * w[f[0]][f[1]] * pairing(incidence[a], incidence[b]) ** 2
        covariance[i][i] += mean[i]
    blocks = []
    if core_edges:
        blocks.append({"kind": "core-tree", "indices": core_indices, "fixed_edge_count": u - 1})
    for leaf in leaves:
        attachment_edges = [tuple(sorted((leaf, v))) for v in core]
        indices = [positions[e] for e in attachment_edges]
        total = sum((w[leaf][v] for v in core), Q(0)); partition *= total
        for i, v in zip(indices, core):
            mean[i] = w[leaf][v] / total
        for i in indices:
            for j in indices:
                covariance[i][j] = (mean[i] if i == j else Q(0)) - mean[i] * mean[j]
        blocks.append({"kind": "leaf-attachment", "leaf": leaf, "indices": indices, "fixed_edge_count": 1})
    loop_indices = [positions[e] for e in combinations(leaves, 2)]
    gauges = []
    for block in blocks:
        gauges.append({"kind": block["kind"] + "-scale", "support": block["indices"],
                       "vector": [Q(i in block["indices"]) for i in range(m)]})
    for i in loop_indices:
        gauges.append({"kind": "suppressed-loop", "support": [i], "vector": [Q(i == j) for j in range(m)]})
    predicted = expected_rank(u, s); measured = rank(covariance)
    require(measured == predicted, "exact covariance rank differs from proved formula")
    require(rank([g["vector"] for g in gauges]) == m - measured, "gauge family is not a full independent nullspace")
    require(all(sum((row[i] * g["vector"][i] for i in range(m)), Q(0)) == 0
                for row in covariance for g in gauges), "claimed gauge is not null")
    require(sum(mean, Q(0)) == n - 1, "tree-size mean normalization")
    return {"n": n, "leaves": leaves, "core": core, "edges": edges, "partition": partition,
            "mean": mean, "covariance": covariance, "blocks": blocks, "suppressed_loop_indices": loop_indices,
            "nullspace_basis": gauges, "rank": measured, "rank_formula": predicted, "nullity": m - measured,
            "coordinates": "independent real edge log-weights", "probability_scope": "strictly positive complete-graph weights"}


def enumerated_masses(n, leaves, weights):
    """Independent bounded edge-subset/union-find check, not Pruefer or blocks.

    Raw masses may have signs. This helper makes no probability claim.
    """
    require(type(n) is int and 2 <= n <= 6, "independent enumeration restricted to 2..6")
    edges = list(combinations(range(n), 2)); result = []
    for chosen in combinations(range(len(edges)), n - 1):
        parents = list(range(n)); degrees = [0] * n; acyclic = True

        def root(v):
            while parents[v] != v:
                v = parents[v]
            return v

        for i in chosen:
            a, b = edges[i]; ra, rb = root(a), root(b)
            if ra == rb:
                acyclic = False; break
            parents[ra] = rb; degrees[a] += 1; degrees[b] += 1
        if not acyclic or any(degrees[v] != 1 for v in leaves):
            continue
        mass = Q(1)
        for i in chosen:
            a, b = edges[i]; mass *= weights[a][b]
        result.append((chosen, mass))
    return edges, result


def enumeration_information(n, leaves, weights):
    leaves, core, w = positive_weights(n, leaves, weights)
    edges, masses = enumerated_masses(n, leaves, w)
    partition = sum((mass for _, mass in masses), Q(0)); m = len(edges)
    first = [Q(0)] * m; second = [[Q(0) for _ in edges] for _ in edges]
    for chosen, mass in masses:
        for i in chosen:
            first[i] += mass
            for j in chosen:
                second[i][j] += mass
    mean = [x / partition for x in first]
    covariance = [[second[i][j] / partition - mean[i] * mean[j] for j in range(m)] for i in range(m)]
    return {"partition": partition, "mean": mean, "covariance": covariance, "rank": rank(covariance),
            "basis_count": len(masses), "core": core}


def joint_cumulant(masses, indices):
    """Direct inclusion cumulants through order3, including repeated indices."""
    require(1 <= len(indices) <= 3, "bounded cumulant order1..3")
    z = sum((mass for _, mass in masses), Q(0))
    require(z > 0 and all(mass > 0 for _, mass in masses), "positive ensemble required")

    def moment(js):
        required = set(js)
        return sum((mass for chosen, mass in masses if required <= set(chosen)), Q(0)) / z

    if len(indices) == 1:
        return moment(indices)
    a, b = indices[:2]
    if len(indices) == 2:
        return moment((a, b)) - moment((a,)) * moment((b,))
    c = indices[2]
    return (moment((a, b, c)) - moment((a, b)) * moment((c,))
            - moment((a, c)) * moment((b,)) - moment((b, c)) * moment((a,))
            + 2 * moment((a,)) * moment((b,)) * moment((c,)))


def vertex_information(n, leaves, vertex_weights):
    """A deliberately different, non-independent edge parameter receiver."""
    leaves, core = vertices(n, leaves)
    require(type(vertex_weights) is list and len(vertex_weights) == n and
            all(type(x) in (int, str) for x in vertex_weights), "exact positive vertex weights")
    try:
        xs = [Q(x) for x in vertex_weights]
    except (ValueError, ZeroDivisionError) as error:
        raise GuardError("invalid vertex rational") from error
    require(all(x > 0 for x in xs), "strictly positive vertex weights")
    weights = [[0 if i == j else str(xs[i] * xs[j]) for j in range(n)] for i in range(n)]
    edge = factor_information(n, leaves, weights); total = sum((xs[v] for v in core), Q(0))
    q = [xs[v] / total if v in core else Q(0) for v in range(n)]
    covariance = [[(n - 2) * ((q[i] if i == j else Q(0)) - q[i] * q[j]) for j in range(n)] for i in range(n)]
    # Pullback under theta_ab=eta_a+eta_b is affine: B^T H B, no acceleration.
    pulled = [[sum((edge["covariance"][a][b] for a, e in enumerate(edge["edges"]) if i in e
                    for b, f in enumerate(edge["edges"]) if j in f), Q(0))
               for j in range(n)] for i in range(n)]
    require(pulled == covariance, "vertex-log pullback differs from closed formula")
    value = rank(covariance); predicted = len(core) - 1 if n > 2 else 0
    require(value == predicted, "vertex-log rank")
    return {"n": n, "leaves": leaves, "core": core, "covariance": covariance,
            "rank": value, "edge_rank_before_pullback": edge["rank"],
            "coordinate_warning": "vertex log-parameters are not independent edge log-parameters"}


def fixture_weights(n):
    matrix = [[0 for _ in range(n)] for _ in range(n)]
    for i, j in combinations(range(n), 2):
        matrix[i][j] = matrix[j][i] = str(Q((i + 2) * (j + 3) + 1, i + j + 2))
    return matrix


def construct(packet):
    require(type(packet) is dict and set(packet) == {"n", "leaves", "weights"}, "exact leaf-information input fields")
    return factor_information(packet["n"], packet["leaves"], packet["weights"])


def serial(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {k: serial(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [serial(v) for v in value]
    return value


def packet():
    from theory257_adjudication import ROOT, file_sha
    cases = [(2, []), (2, [0]), (3, []), (4, []), (4, [0]), (4, [0, 1]), (4, [0, 1, 2]), (5, [0, 2]), (6, [0, 1])]
    panels = []
    for n, leaves in cases:
        weights = fixture_weights(n); fast = factor_information(n, leaves, weights)
        slow = enumeration_information(n, leaves, weights)
        require(all(fast[key] == slow[key] for key in ("partition", "mean", "covariance", "rank")), "independent enumeration disagreement")
        panels.append({**fast, "basis_count": slow["basis_count"], "independent_enumeration_exact": True})
    signed = [[0, Q(2), Q(3)], [Q(2), 0, Q(-1)], [Q(3), Q(-1), 0]]
    _, masses = enumerated_masses(3, [], signed)
    signed_control = {"raw_tree_masses": [mass for _, mass in masses], "polynomial_sum": sum((x for _, x in masses), Q(0)),
                      "positive_partition_does_not_make_signed_masses_probabilities": True}
    nonpositive_rejected = []
    for bad in (0, -1):
        weights = fixture_weights(3); weights[0][1] = weights[1][0] = bad
        try:
            factor_information(3, [], weights)
        except GuardError:
            nonpositive_rejected.append(bad)
        else:
            raise GuardError("nonpositive probabilistic input accepted")
    paths = ("theory263-source-search-runs.json", "theory263-leaf-trees.md", "apoly/theory263_leaf_trees.py", "theory263-leaf-trees.json",
             "work-1206.md", "work-1207.md", "apoly/tree_information_metric.py", "apoly/tree_higher_cumulants.py",
             "apoly/response_jet_forest_relation_atlas.py", "evidence/tree-information-metric-v1.json", "evidence/tree-higher-cumulants-v1.json",
             "evidence/Relative-presentation-descent-promoted-atlas-v1.json")
    sources = {path: file_sha(ROOT / path) for path in paths}
    search = json.loads((ROOT / paths[0]).read_text())
    returned = {}
    for arm in ("before", "after"):
        result = search["arms"][arm]["questions"][4]["result"]
        require(result["question"] == "Can leaf-constrained spanning-tree factorization guide a tropical flag fibre construction?", "S05 address changed")
        returned[arm] = [r["id"] for r in result["reviewed_roles"]["portfolio"]]
        require({"rj-tree-Fisher", "rj-tree-cumulant"} <= set(returned[arm]), "actual search contact missing")
    return serial({"schema": "Theory263LeafInformation-v1", "panels": panels,
                   "vertex_pullback_controls": [vertex_information(4, [], [1, 2, 3, 5]), vertex_information(5, [0, 1], [1, 2, 3, 5, 7])],
                   "signed_control": signed_control, "nonpositive_inputs_rejected": nonpositive_rejected,
                   "source_pins": sources, "code_pins": {p: file_sha(ROOT / p) for p in ("apoly/theory263_leaf_information.py", "tests/test_theory263_leaf_information.py")},
                   "argument_pins": {"theory263-leaf-information.md": file_sha(ROOT / "theory263-leaf-information.md")},
                   "search_contact": {"question": "S05", "json_pointer": "/arms/after/questions/4/result/reviewed_roles/portfolio", "returned_ids": returned,
                                      "attribution": "Actual contact in both arms; current manual synthesis, not a measured gain caused by registry enlargement."},
                   "theorem": {"rank_u_at_least_2": "binom(u,2)-1+s*(u-1)", "rank_u_equal_1": 0,
                               "kernel": "SS coordinates, plus core all-ones if u>=2, plus each leaf attachment all-ones",
                               "higher_cumulants": "all cross-block mixed cumulants vanish; all scale gauges kill derivative tensors of order>=2"},
                   "authority": "current receiver-local mathematical argument plus independent finite exact checks; inherited Fisher/cumulant identities attributed, not broad historical replay",
                   "automatic_promotions": 0, "historical_generators_replayed": 0, "formally_verified": False})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); result = packet()
    if args.write:
        from theory257_adjudication import install, json_data
        install("theory263-leaf-information.json", json_data(result))
    print(json.dumps({"panels": len(result["panels"]), "ranks": [r["rank"] for r in result["panels"]],
                      "source_pins": len(result["source_pins"]), "automatic_promotions": 0}, indent=2))
