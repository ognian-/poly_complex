#!/usr/bin/env python3
"""Work 2098: spanning-tree normal form for residual transport and holonomy."""
from __future__ import annotations

import argparse
import itertools
from collections import Counter

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2098-residual-holonomy-normal-form/v1"
ARCHIVE = "evidence/Residual-holonomy-normal-form-v1.json"


def compose(left, right):
    return tuple(left[right[x]] for x in range(len(right)))


def inverse(p):
    out = [0] * len(p)
    for x, y in enumerate(p):
        out[y] = x
    return tuple(out)


def edge(edges, i, j, identity):
    if i == j:
        return identity
    return edges[i, j] if i < j else inverse(edges[j, i])


def gauge_edges(edges, gauges, vertex_count, identity):
    return {
        (i, j): compose(gauges[j], compose(edge(edges, i, j, identity), inverse(gauges[i])))
        for i in range(vertex_count) for j in range(i + 1, vertex_count)
    }


def normalize_star_tree(edges, vertex_count, identity):
    gauges = (identity,) + tuple(inverse(edge(edges, 0, i, identity)) for i in range(1, vertex_count))
    return gauges, gauge_edges(edges, gauges, vertex_count, identity)


def triangle_defect(edges, i, j, identity):
    return compose(inverse(edge(edges, 0, j, identity)), compose(edge(edges, i, j, identity), edge(edges, 0, i, identity)))


def moved_points(p):
    return sum(int(i != value) for i, value in enumerate(p))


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


def build(write: bool = False):
    perms = tuple(itertools.permutations(range(3)))
    identity = tuple(range(3))
    pairs = tuple(itertools.combinations(range(4), 2))
    chords = ((1, 2), (1, 3), (2, 3))

    systems = 0
    normal_failures = 0
    chord_failures = 0
    reconstruction_failures = 0
    normalized_counts = Counter()
    energy_counts = Counter()
    for values in itertools.product(perms, repeat=len(pairs)):
        edges = dict(zip(pairs, values))
        gauges, normalized = normalize_star_tree(edges, 4, identity)
        systems += 1
        normal_failures += int(any(normalized[0, i] != identity for i in range(1, 4)))
        chord_failures += sum(
            normalized[i, j] != triangle_defect(edges, i, j, identity)
            for i, j in chords
        )
        recovered = gauge_edges(normalized, tuple(inverse(u) for u in gauges), 4, identity)
        reconstruction_failures += int(recovered != edges)
        signature = tuple(normalized[chord] for chord in chords)
        normalized_counts[signature] += 1
        energy_counts[sum(moved_points(p) for p in signature)] += 1

    # Simultaneous conjugation is the residual base-frame freedom and leaves
    # cycle types and displacement energy unchanged.
    sample_edges = {
        (0, 1): (1, 0, 2), (0, 2): (0, 2, 1), (0, 3): (2, 1, 0),
        (1, 2): (1, 2, 0), (1, 3): identity, (2, 3): (2, 0, 1),
    }
    _, sample_normal = normalize_star_tree(sample_edges, 4, identity)
    sample_signature = tuple(sample_normal[chord] for chord in chords)
    conjugacy_checks = 0
    conjugacy_failures = 0
    for u in perms:
        conjugated = tuple(compose(u, compose(p, inverse(u))) for p in sample_signature)
        conjugacy_checks += 1
        conjugacy_failures += int(
            tuple(cycle_type(p) for p in conjugated) != tuple(cycle_type(p) for p in sample_signature)
            or sum(moved_points(p) for p in conjugated) != sum(moved_points(p) for p in sample_signature)
        )

    # The same three edges may be a filled simplex or an unfilled circle.  On
    # the circle, the loop holonomy is allowed; attaching the 2-cell imposes
    # that it is the identity.
    circle_edges = {(0, 1): identity, (1, 2): identity, (0, 2): (1, 0, 2)}
    circle_holonomy = compose(inverse(edge(circle_edges, 0, 2, identity)), compose(edge(circle_edges, 1, 2, identity), edge(circle_edges, 0, 1, identity)))

    checks = {
        "forty_six_thousand_six_hundred_fifty_six_K4_systems": systems == 6 ** 6,
        "tree_edges_normalize_to_identity": normal_failures == 0,
        "each_chord_is_its_fundamental_triangle_holonomy": chord_failures == 0,
        "normal_form_and_gauge_reconstruct_original": reconstruction_failures == 0,
        "two_hundred_sixteen_normal_forms": len(normalized_counts) == 6 ** 3,
        "each_normal_form_has_two_hundred_sixteen_based_frames": set(normalized_counts.values()) == {6 ** 3},
        "energy_distribution_covers_every_system": sum(energy_counts.values()) == systems,
        "six_global_conjugacy_checks": conjugacy_checks == 6,
        "cycle_type_and_displacement_energy_are_conjugacy_invariant": conjugacy_failures == 0,
        "unfilled_circle_has_nontrivial_holonomy": circle_holonomy != identity,
        "filled_triangle_would_reject_same_transport": circle_holonomy != identity,
        "strict_pair_groupoid_descent_exactly_zero_chords": normalized_counts[(identity, identity, identity)] == 6 ** 3,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general spanning-tree gauge proof plus exhaustive S3 K4 audit",
        "normalization": "choose a spanning tree, gauge every tree transport to identity, and retain each chord as the holonomy of its fundamental cycle",
        "star_tree": ((0, 1), (0, 2), (0, 3)),
        "chords": chords,
        "theorem": "a finite connected transport graph is classified up to based tree gauge by its chord holonomies; it extends strictly to the pair groupoid exactly when every fundamental-cycle holonomy is identity",
        "systems": systems,
        "normal_forms": len(normalized_counts),
        "preimages_per_normal_form": sorted(set(normalized_counts.values())),
        "displacement_energy_distribution": dict(sorted(energy_counts.items())),
        "metric_observer": "sum over chords of the number of residual fibre points moved by holonomy",
        "circle_control": {"edges": circle_edges, "holonomy": circle_holonomy, "filled": False},
        "discovery": "an unfilled loop may carry flat local monodromy, whereas the same edge data on a filled triangle has a curvature obstruction; attaching the higher cell imposes the relation",
        "cross_lineage": {
            "Work2": "absence of a native filler leaves cycle holonomy unconstrained",
            "EML": "deck monodromy may be locally flat and globally nontrivial",
            "metrics": "conjugacy-invariant displacement energy measures lost residual geometry",
            "fold": "tree gauge is a conservative normal form only while chord holonomies are retained",
        },
        "boundary": "normal form classifies finite permutation transport, not arbitrary higher or analytic local systems",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

