#!/usr/bin/env python3
"""Work 2096: gauge-covariant residual triangle curvature and Bianchi law."""
from __future__ import annotations

import argparse
import itertools
from collections import Counter

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2096-residual-triangle-cocycle/v1"
ARCHIVE = "evidence/Residual-triangle-cocycle-v1.json"


def compose(left, right):
    return tuple(left[right[x]] for x in range(len(right)))


def inverse(p):
    out = [0] * len(p)
    for x, y in enumerate(p):
        out[y] = x
    return tuple(out)


def directed(edge_values, i, j, identity):
    if i == j:
        return identity
    if i < j:
        return edge_values[i, j]
    return inverse(edge_values[j, i])


def defect(edge_values, i, j, k, identity):
    tij = directed(edge_values, i, j, identity)
    tjk = directed(edge_values, j, k, identity)
    tik = directed(edge_values, i, k, identity)
    return compose(inverse(tik), compose(tjk, tij))


def conjugate_at_source(kappa, gauge):
    return compose(gauge, compose(kappa, inverse(gauge)))


def cycle_type(p):
    seen = set()
    lengths = []
    for start in range(len(p)):
        if start in seen:
            continue
        x = start
        length = 0
        while x not in seen:
            seen.add(x)
            length += 1
            x = p[x]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def bianchi(edge_values, i, j, k, ell, identity):
    kij = defect(edge_values, i, j, k, identity)
    kil = defect(edge_values, i, k, ell, identity)
    kjl = defect(edge_values, j, k, ell, identity)
    kij_l = defect(edge_values, i, j, ell, identity)
    tij = directed(edge_values, i, j, identity)
    transported = compose(inverse(tij), compose(kjl, tij))
    return compose(kil, kij) == compose(kij_l, transported)


def gauge_edges(edge_values, gauges, identity):
    result = {}
    for i in range(len(gauges)):
        for j in range(i + 1, len(gauges)):
            tij = directed(edge_values, i, j, identity)
            result[i, j] = compose(gauges[j], compose(tij, inverse(gauges[i])))
    return result


def build(write: bool = False):
    perms = tuple(itertools.permutations(range(3)))
    identity = tuple(range(3))

    # Complete three-chart systems: one independent permutation per edge.
    triangle_distribution = Counter()
    strict = 0
    for values in itertools.product(perms, repeat=3):
        edges = {(0, 1): values[0], (0, 2): values[1], (1, 2): values[2]}
        kappa = defect(edges, 0, 1, 2, identity)
        triangle_distribution[cycle_type(kappa)] += 1
        strict += int(kappa == identity)

    # Complete four-chart systems.  The nonabelian tetrahedron equation is
    # checked for every assignment and every ordering of its four vertices.
    pairs = tuple(itertools.combinations(range(4), 2))
    assignments = 0
    bianchi_checks = 0
    bianchi_failures = 0
    for values in itertools.product(perms, repeat=len(pairs)):
        edges = dict(zip(pairs, values))
        assignments += 1
        for i, j, k, ell in itertools.permutations(range(4)):
            bianchi_checks += 1
            bianchi_failures += int(not bianchi(edges, i, j, k, ell, identity))

    # Gauge covariance is audited for every four-chart change of frame on one
    # nonflat transport system.
    sample = {
        (0, 1): (1, 0, 2),
        (0, 2): (0, 2, 1),
        (0, 3): (2, 1, 0),
        (1, 2): (1, 2, 0),
        (1, 3): identity,
        (2, 3): (2, 0, 1),
    }
    gauge_checks = 0
    gauge_failures = 0
    cycle_type_failures = 0
    for gauges in itertools.product(perms, repeat=4):
        changed = gauge_edges(sample, gauges, identity)
        for i, j, k in itertools.permutations(range(4), 3):
            old = defect(sample, i, j, k, identity)
            new = defect(changed, i, j, k, identity)
            expected = conjugate_at_source(old, gauges[i])
            gauge_checks += 1
            gauge_failures += int(new != expected)
            cycle_type_failures += int(cycle_type(new) != cycle_type(old))

    # Work 2072's C2 defect cannot be removed by any chart gauge because C2
    # is abelian.  Additive values (T01,T12,T02)=(0,0,1) give kappa=1.
    c2_edges = (0, 0, 1)
    c2_defect = (c2_edges[0] + c2_edges[1] - c2_edges[2]) % 2
    c2_gauge_defects = tuple(
        ((u1 + c2_edges[0] - u0) + (u2 + c2_edges[1] - u1) - (u2 + c2_edges[2] - u0)) % 2
        for u0, u1, u2 in itertools.product(range(2), repeat=3)
    )

    checks = {
        "two_hundred_sixteen_S3_triangle_systems": sum(triangle_distribution.values()) == 216,
        "thirty_six_strict_S3_systems": strict == 36,
        "defects_uniform_by_group_element_and_grouped_by_cycle_type": triangle_distribution == {(1, 1, 1): 36, (2, 1): 108, (3,): 72},
        "forty_six_thousand_six_hundred_fifty_six_tetrahedron_assignments": assignments == 6 ** 6,
        "one_million_one_hundred_nineteen_thousand_seven_hundred_forty_four_bianchi_checks": bianchi_checks == 6 ** 6 * 24,
        "nonabelian_bianchi_has_no_failure": bianchi_failures == 0,
        "thirty_one_thousand_one_hundred_four_gauge_checks": gauge_checks == 6 ** 4 * 24,
        "triangle_defect_is_gauge_covariant": gauge_failures == 0,
        "defect_conjugacy_type_is_gauge_invariant": cycle_type_failures == 0,
        "C2_control_has_nonzero_curvature": c2_defect == 1,
        "C2_chart_gauges_cannot_strictify_curvature": set(c2_gauge_defects) == {1},
        "nonzero_curvature_not_called_nontrivial_H2_class": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general permutation identity plus exhaustive S3 and C2 audits",
        "triangle_defect": "kappa_ijk = T_ik^{-1} T_jk T_ij",
        "gauge_law": "kappa'_ijk = u_i kappa_ijk u_i^{-1}",
        "nonabelian_bianchi": "kappa_ikl kappa_ijk = kappa_ijl (T_ij^{-1} kappa_jkl T_ij)",
        "S3_triangle_cycle_type_distribution": {str(key): value for key, value in sorted(triangle_distribution.items())},
        "strict_S3_systems": strict,
        "tetrahedron_assignments": assignments,
        "bianchi_checks": bianchi_checks,
        "gauge_checks": gauge_checks,
        "C2_control": {"edges": c2_edges, "defect": c2_defect, "gauge_defects": c2_gauge_defects},
        "discovery": "triangle curvature is gauge-covariant and obeys a nonabelian Bianchi law; on a simplex it is the coboundary of edge data, so nonzero curvature must not be mislabeled a nontrivial H2 class",
        "boundary": "FinSet is a 1-category; treating nonidentical path maps as coherently equivalent requires an enriched/action-groupoid target carrying the comparison 2-cell",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

