"""Minimal longer resolutions of the 378 Work-2-26 unresolved pairs.

This module takes the first strict bounded extension of the predecessor's
length-two residual search.  From each of the two first-move targets it
enumerates continuation paths of residual depth at most two, quotients
endpoints by exact canonical labeled-mesh keys, and retains every path pair
at the first common bidirectional depth.

Two support tiers are kept separate.  The ``exact`` tier permits only the
surviving old support of the opposite root move (plus vertices born along
the current branch).  For pairs with no exact-tier meeting, ``one_ring``
permits old vertices in the closed source one-ring of the two root supports,
while requiring the path to cover the surviving opposite support.  Paths
returning to the root or immediately backtracking in the canonical graph are
rejected, so inverse cancellations do not count as coherence.

Every minimal relation is then transported to the global directed edge
orbits of :mod:`apoly.phi_critical_complex`.  Complete source-order correction
pairs and independent automorphisms at both intermediate nodes close its
representative/canonicalization orbit.  Stable oriented relations are
adjoined to the Work-2-28 sparse complex and its exact ranks and integral
obstruction class are recomputed.  The construction is exhaustive only at
the declared residual-depth/support bounds.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import product

from apoly import phi_critical_coherence as crit
from apoly import phi_critical_complex as cpx
from apoly import phi_m as pm
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_representative_orbits as rep
from apoly import phi_z as pz


class PhiLongResolutionError(ValueError):
    """Fail-closed guard for the bounded longer-resolution search."""


@dataclass(frozen=True)
class _Path:
    steps: tuple
    endpoint_key: tuple
    coverage: tuple
    node_history: tuple
    certificate_digests: tuple


@dataclass(frozen=True)
class _PairResolution:
    carrier_name: str
    policy: str
    source: pm.CupCarrier
    step_a: tuple
    step_b: tuple
    tier: str
    expected_a: tuple
    expected_b: tuple
    allowed_old: tuple
    minimal_total_depth: int | None
    minimal_max_depth: int | None
    path_pairs: tuple
    endpoint_orbits: int


@dataclass(frozen=True)
class _SearchData:
    rows: tuple
    pairs: tuple
    frontier_cache_entries: int
    child_cache_entries: int


@dataclass(frozen=True)
class _RelationData:
    search: _SearchData
    relation_values: tuple
    stable_relations: tuple
    varying_relations: tuple
    orientation_fixed_relations: tuple
    orientation_fixed_presentations: int
    raw_relation_presentations: int
    branch_variant_states: int
    augmented_complex: object
    algebra: tuple


_CHILD_CACHE = {}
_FRONTIER_CACHE = {}
_BRANCH_VARIANT_CACHE = {}


def _carrier_from_certificate(ring, carrier, certificate):
    return pm.CupCarrier(
        ring, carrier.name + "'", certificate.vertices_after,
        certificate.faces_after, certificate.labels_after,
        certificate.closed,
    )


def _children(ring, carrier, policy):
    key = (ring.name, mg._mesh_key(carrier), policy)
    if key not in _CHILD_CACHE:
        rows = []
        for step, certificate in mg.enumerate_steps(ring, carrier, policy):
            after = _carrier_from_certificate(ring, carrier, certificate)
            rows.append((
                tuple(step), after,
                tuple(coh.step_support(carrier, step)),
                certificate.digest,
            ))
        _CHILD_CACHE[key] = tuple(rows)
    return _CHILD_CACHE[key]


def _known_child(ring, carrier, policy, step):
    for candidate, after, _, _ in _children(ring, carrier, policy):
        if candidate == tuple(step):
            return after
    raise PhiLongResolutionError("a recorded path step is no longer legal")


def _canonical_key(carrier):
    return mg._canonical_key_memo(carrier.face_tuple, carrier.labels)


def _branch_frontier(ring, source, after_first, policy, allowed_old,
                     max_depth=2):
    key = (
        ring.name, mg._mesh_key(source), mg._mesh_key(after_first), policy,
        tuple(sorted(allowed_old)), max_depth,
    )
    if key in _FRONTIER_CACHE:
        return _FRONTIER_CACHE[key]
    if max_depth != 2:
        raise PhiLongResolutionError("this cut fixes residual depth at two")
    root_vertices = set(source.vertices)
    source_key = _canonical_key(source)
    start_key = _canonical_key(after_first)
    level = ((
        after_first, (), frozenset(), (source_key, start_key), (),
    ),)
    paths = []
    frontier_sizes = []
    for _ in range(max_depth):
        following = []
        for current, steps, coverage, history, digests in level:
            for step, after, support, digest in _children(
                    ring, current, policy):
                old_support = set(support) & root_vertices
                if not old_support <= set(allowed_old):
                    continue
                endpoint = _canonical_key(after)
                # Do not admit the inverse/root roundtrip, or an adjacent
                # canonical backtrack later in the continuation.
                if endpoint == source_key \
                        or (len(history) >= 2 and endpoint == history[-2]):
                    continue
                item = (
                    after, steps + (step,), coverage | old_support,
                    history + (endpoint,), digests + (digest,),
                )
                following.append(item)
                paths.append(_Path(
                    steps=item[1], endpoint_key=endpoint,
                    coverage=tuple(sorted(item[2])),
                    node_history=item[3], certificate_digests=item[4],
                ))
        frontier_sizes.append(len(following))
        level = tuple(following)
    result = (tuple(paths), tuple(frontier_sizes))
    _FRONTIER_CACHE[key] = result
    return result


def _accepted_paths(paths, expected):
    expected = set(expected)
    return tuple(path for path in paths
                 if expected <= set(path.coverage))


def _minimal_path_pairs(paths_a, paths_b):
    by_a = {}
    by_b = {}
    for path in paths_a:
        by_a.setdefault(path.endpoint_key, []).append(path)
    for path in paths_b:
        by_b.setdefault(path.endpoint_key, []).append(path)
    candidates = []
    for endpoint in sorted(set(by_a) & set(by_b), key=str):
        for path_a, path_b in product(by_a[endpoint], by_b[endpoint]):
            total = len(path_a.steps) + len(path_b.steps)
            maximum = max(len(path_a.steps), len(path_b.steps))
            candidates.append((total, maximum, path_a, path_b))
    if not candidates:
        return ()
    minimum = min((row[0], row[1]) for row in candidates)
    return tuple(
        (path_a, path_b) for total, maximum, path_a, path_b in candidates
        if (total, maximum) == minimum
    )


def _one_ring(source, support):
    support = set(support)
    result = set(support)
    for face in source.face_tuple:
        if set(face) & support:
            result.update(face)
    return tuple(sorted(result))


@lru_cache(maxsize=1)
def _search_data() -> _SearchData:
    ring = pz.torus_ring_z()
    rows = []
    results = []
    for carrier in mg.movegraph_fixtures(ring):
        for policy in ("inert", "letter"):
            critical = crit.critical_specs(ring, carrier, policy)
            source = critical["source"]
            resolved = set(critical["resolved_pairs"])
            unresolved = tuple(
                pair for pair in critical["overlapping_pairs"]
                if pair not in resolved
            )
            first_steps = {step for pair in unresolved for step in pair}
            after_first = {
                step: mg._apply_step(ring, source, step)[0]
                for step in first_steps
            }
            row_counts = Counter()
            row_path_pairs = 0
            for step_a, step_b in unresolved:
                support_a = set(coh.step_support(source, step_a))
                support_b = set(coh.step_support(source, step_b))
                after_a = after_first[step_a]
                after_b = after_first[step_b]
                expected_a = support_b & set(after_a.vertices)
                expected_b = support_a & set(after_b.vertices)

                frontier_a, _ = _branch_frontier(
                    ring, source, after_a, policy, expected_a
                )
                frontier_b, _ = _branch_frontier(
                    ring, source, after_b, policy, expected_b
                )
                paths_a = _accepted_paths(frontier_a, expected_a)
                paths_b = _accepted_paths(frontier_b, expected_b)
                path_pairs = _minimal_path_pairs(paths_a, paths_b)
                tier = "exact"
                allowed = tuple(sorted(expected_a | expected_b))

                if not path_pairs:
                    allowed = _one_ring(source, support_a | support_b)
                    frontier_a, _ = _branch_frontier(
                        ring, source, after_a, policy, allowed
                    )
                    frontier_b, _ = _branch_frontier(
                        ring, source, after_b, policy, allowed
                    )
                    paths_a = _accepted_paths(frontier_a, expected_a)
                    paths_b = _accepted_paths(frontier_b, expected_b)
                    path_pairs = _minimal_path_pairs(paths_a, paths_b)
                    tier = "one_ring"

                if path_pairs:
                    total_depth = len(path_pairs[0][0].steps) \
                        + len(path_pairs[0][1].steps)
                    max_depth = max(
                        len(path_pairs[0][0].steps),
                        len(path_pairs[0][1].steps),
                    )
                    endpoints = len({
                        pair[0].endpoint_key for pair in path_pairs
                    })
                    row_counts[tier] += 1
                    row_path_pairs += len(path_pairs)
                else:
                    total_depth = None
                    max_depth = None
                    endpoints = 0
                    tier = "bounded_unresolved"
                    row_counts[tier] += 1
                results.append(_PairResolution(
                    carrier_name=carrier.name, policy=policy,
                    source=source, step_a=tuple(step_a), step_b=tuple(step_b),
                    tier=tier, expected_a=tuple(sorted(expected_a)),
                    expected_b=tuple(sorted(expected_b)),
                    allowed_old=tuple(allowed),
                    minimal_total_depth=total_depth,
                    minimal_max_depth=max_depth,
                    path_pairs=path_pairs, endpoint_orbits=endpoints,
                ))
            rows.append((
                carrier.name, policy, len(unresolved),
                tuple(sorted(row_counts.items())), row_path_pairs,
            ))
    if len(results) != 378:
        raise PhiLongResolutionError("the unresolved-pair census moved")
    return _SearchData(
        rows=tuple(rows), pairs=tuple(results),
        frontier_cache_entries=len(_FRONTIER_CACHE),
        child_cache_entries=len(_CHILD_CACHE),
    )


def _add_payloads(ring, *payloads):
    total = coh._zero_payload(ring)
    for payload in payloads:
        total = coh._add_payloads(ring, total, payload)
    return total


def _branch_variants(ring, source, policy, first_step, path_steps):
    key = (
        ring.name, cpx._node_key(source), policy,
        tuple(first_step), tuple(path_steps),
    )
    if key in _BRANCH_VARIANT_CACHE:
        return _BRANCH_VARIANT_CACHE[key]
    inventory = rep._representative_inventory(ring, source, policy)
    step_index = dict(inventory.step_index)
    if tuple(first_step) not in step_index:
        raise PhiLongResolutionError("a branch root step left the inventory")
    prep = inventory.preps[step_index[tuple(first_step)]]
    current = ((
        prep.after, prep.target,
        tuple(prep.base_tau), (), coh._zero_payload(ring),
    ),)
    for raw_step in path_steps:
        following = {}
        for raw_source, canonical_source, map_tuple, edges, anomaly in current:
            base_map = dict(zip(raw_source.vertices, map_tuple))
            for automorphism in crit._transported_automorphisms(
                    canonical_source):
                auto = dict(zip(canonical_source.vertices, automorphism))
                transported_map = {
                    vertex: auto[base_map[vertex]]
                    for vertex in raw_source.vertices
                }
                canonical_step = coh.transport_step(raw_step, transported_map)
                edge, edge_data = cpx._edge_orbit(
                    ring, canonical_source, canonical_step
                )
                raw_target = _known_child(
                    ring, raw_source, policy, raw_step
                )
                extension = crit._extend_birth_transport(
                    ring, raw_source, raw_target,
                    canonical_source, edge_data.raw_target, transported_map,
                )
                tau = dict(zip(
                    edge_data.raw_target.vertices, edge_data.target_tau
                ))
                next_map = tuple(
                    tau[extension[vertex]] for vertex in raw_target.vertices
                )
                row = (
                    raw_target, edge_data.target, next_map,
                    edges + (edge.key(),),
                    _add_payloads(ring, anomaly,
                                  edge_data.transition_anomaly),
                )
                state_key = (row[2], row[3], row[4])
                following[state_key] = row
        current = tuple(following.values())
    result = tuple(sorted({
        (row[3], row[4]) for row in current
    }, key=cpx._sort_key))
    _BRANCH_VARIANT_CACHE[key] = result
    return result


def _oriented_relation(left, right):
    presentation = (tuple(left), tuple(right))
    reversed_presentation = (tuple(right), tuple(left))
    if presentation == reversed_presentation:
        return presentation, 0
    if cpx._sort_key(presentation) <= cpx._sort_key(reversed_presentation):
        return presentation, 1
    return reversed_presentation, -1


def _relation_boundary(relation):
    row = Counter(relation[0])
    row.subtract(relation[1])
    return tuple(sorted(
        ((edge, coefficient) for edge, coefficient in row.items()
         if coefficient), key=lambda item: cpx._sort_key(item[0])
    ))


def _correction_differences(ring, inventory, step_a, step_b):
    lookup = dict(inventory.step_index)
    index_a = lookup[tuple(step_a)]
    index_b = lookup[tuple(step_b)]
    return tuple(sorted({
        _add_payloads(
            ring, state[index_a][0],
            coh._neg_payload(ring, state[index_b][0]),
        )
        for state in inventory.representative_states
    }))


def _relation_orbits(search):
    ring = pz.torus_ring_z()
    values = {}
    presentations = Counter()
    fixed = set()
    variant_states = 0
    inventory_cache = {}
    for pair in search.pairs:
        if not pair.path_pairs:
            continue
        inventory_key = (pair.carrier_name, pair.policy)
        if inventory_key not in inventory_cache:
            inventory_cache[inventory_key] = rep._representative_inventory(
                ring, pair.source, pair.policy
            )
        inventory = inventory_cache[inventory_key]
        corrections = _correction_differences(
            ring, inventory, pair.step_a, pair.step_b
        )
        root_a = cpx._edge_orbit(ring, pair.source, pair.step_a)[0].key()
        root_b = cpx._edge_orbit(ring, pair.source, pair.step_b)[0].key()
        for path_a, path_b in pair.path_pairs:
            variants_a = _branch_variants(
                ring, pair.source, pair.policy,
                pair.step_a, path_a.steps,
            )
            variants_b = _branch_variants(
                ring, pair.source, pair.policy,
                pair.step_b, path_b.steps,
            )
            variant_states += len(variants_a) * len(variants_b)
            for (edges_a, anomaly_a), (edges_b, anomaly_b) in product(
                    variants_a, variants_b):
                relation, orientation = _oriented_relation(
                    (root_a,) + edges_a, (root_b,) + edges_b
                )
                presentations[relation] += 1
                if orientation == 0:
                    fixed.add(relation)
                cell_values = values.setdefault(relation, set())
                anomaly_difference = _add_payloads(
                    ring, anomaly_a, coh._neg_payload(ring, anomaly_b)
                )
                for correction in corrections:
                    curvature = _add_payloads(
                        ring, correction, anomaly_difference
                    )
                    coefficient = cpx._curvature_unit(ring, curvature)
                    if orientation:
                        cell_values.add(orientation * coefficient)
                    else:
                        # Branch exchange fixes this polygon presentation but
                        # reverses its orientation.  Close the value orbit
                        # under that stabilizer instead of choosing a sign.
                        cell_values.update((coefficient, -coefficient))
    return values, presentations, fixed, variant_states


def _augment_complex(stable_relations):
    old = cpx._build_complex()
    relation_keys = tuple(relation for relation, _ in stable_relations)
    relation_boundaries = {
        relation: _relation_boundary(relation) for relation in relation_keys
    }
    edges = tuple(sorted(
        set(old.edges) | {
            edge for boundary in relation_boundaries.values()
            for edge, _ in boundary
        }, key=cpx._sort_key
    ))
    edge_index = {edge: index for index, edge in enumerate(edges)}
    old_boundaries = tuple(
        cpx._sparse_boundary(cell, edge_index) for cell in old.cells
    )
    new_boundaries = []
    for relation in relation_keys:
        row = tuple(sorted(
            (edge_index[edge], coefficient)
            for edge, coefficient in relation_boundaries[relation]
        ))
        new_boundaries.append(row)
    nodes = tuple(sorted({node for edge in edges for node in edge[:2]}))
    augmented = replace(
        old, nodes=nodes, edges=edges,
        cells=old.cells + relation_keys,
        cell_kinds=old.cell_kinds + ("long_relation",) * len(relation_keys),
        obstruction=old.obstruction
        + tuple(coefficient for _, coefficient in stable_relations),
        boundary_2=old_boundaries + tuple(new_boundaries),
    )
    # Every polygon is a directed cycle before exact algebra is consulted.
    node_index = {node: index for index, node in enumerate(nodes)}
    for row in augmented.boundary_2:
        node_boundary = Counter()
        for edge_position, coefficient in row:
            edge = edges[edge_position]
            node_boundary[node_index[edge[0]]] -= coefficient
            node_boundary[node_index[edge[1]]] += coefficient
        if any(node_boundary.values()):
            raise PhiLongResolutionError("augmentation broke d1*d2")
    # Existing cube relations use the unchanged prefix of old 2-cells.
    for row in augmented.boundary_3:
        edge_boundary = Counter()
        for cell_index, coefficient in row:
            for edge_index_value, incidence in augmented.boundary_2[cell_index]:
                edge_boundary[edge_index_value] += coefficient * incidence
        if any(edge_boundary.values()):
            raise PhiLongResolutionError("augmentation broke d2*d3")
    return augmented


@lru_cache(maxsize=1)
def _relation_data() -> _RelationData:
    search = _search_data()
    values, presentations, fixed, variant_states = _relation_orbits(search)
    stable = []
    varying = []
    orientation_fixed = []
    for relation in sorted(values, key=cpx._sort_key):
        orbit = tuple(sorted(values[relation]))
        if relation in fixed:
            orientation_fixed.append((relation, orbit))
        elif len(orbit) == 1:
            stable.append((relation, orbit[0]))
        else:
            varying.append((relation, orbit))
    if any(tuple(sorted(-value for value in orbit)) != orbit
           for _, orbit in orientation_fixed):
        raise PhiLongResolutionError(
            "an orientation-fixed value orbit is not sign closed"
        )
    if (len(stable) + len(varying) + len(orientation_fixed)
            != len(values)):
        raise PhiLongResolutionError("relation descent classes overlap")
    augmented = _augment_complex(tuple(stable))
    algebra = tuple(sorted(cpx._exact_algebra(augmented).items()))
    return _RelationData(
        search=search,
        relation_values=tuple(
            (relation, tuple(sorted(values[relation])))
            for relation in sorted(values, key=cpx._sort_key)
        ),
        stable_relations=tuple(stable),
        varying_relations=tuple(varying),
        orientation_fixed_relations=tuple(orientation_fixed),
        orientation_fixed_presentations=sum(
            presentations[relation] for relation in fixed
        ),
        raw_relation_presentations=sum(presentations.values()),
        branch_variant_states=variant_states,
        augmented_complex=augmented, algebra=algebra,
    )


def long_resolution_table() -> dict:
    """Return the sealed bounded-search, relation, and class census."""
    data = _relation_data()
    search = data.search
    tier_counts = Counter(pair.tier for pair in search.pairs)
    depth_counts = Counter(
        (pair.tier, pair.minimal_total_depth, pair.minimal_max_depth)
        for pair in search.pairs if pair.path_pairs
    )
    raw_path_pairs = sum(len(pair.path_pairs) for pair in search.pairs)
    endpoint_orbits = sum(pair.endpoint_orbits for pair in search.pairs)
    tier_kind_profile = Counter(
        (pair.tier, f"{pair.step_a[0]}/{pair.step_b[0]}")
        for pair in search.pairs
    )
    path_pair_multiplicities = Counter(
        len(pair.path_pairs) for pair in search.pairs if pair.path_pairs
    )
    one_ring_sizes = Counter(
        len(pair.allowed_old) for pair in search.pairs
        if pair.tier == "one_ring"
    )
    stable_profile = Counter(
        coefficient for _, coefficient in data.stable_relations
    )
    varying_sizes = Counter(
        len(orbit) for _, orbit in data.varying_relations
    )
    algebra = dict(data.algebra)
    obstruction_profile = Counter(data.augmented_complex.obstruction)
    table = {
        "search_residual_depth_bound": 2,
        "unresolved_input_pairs": len(search.pairs),
        "exact_resolved_pairs": tier_counts["exact"],
        "one_ring_resolved_pairs": tier_counts["one_ring"],
        "bounded_unresolved_pairs": tier_counts["bounded_unresolved"],
        "depth_profile": tuple(sorted(depth_counts.items())),
        "tier_kind_profile": tuple(sorted(tier_kind_profile.items())),
        "path_pair_multiplicity_profile": tuple(sorted(
            path_pair_multiplicities.items()
        )),
        "one_ring_size_profile": tuple(sorted(one_ring_sizes.items())),
        "raw_minimal_path_pairs": raw_path_pairs,
        "minimal_endpoint_orbits": endpoint_orbits,
        "row_profile": search.rows,
        "frontier_cache_entries": search.frontier_cache_entries,
        "child_cache_entries": search.child_cache_entries,
        "raw_relation_presentations": data.raw_relation_presentations,
        "branch_variant_states": data.branch_variant_states,
        "branch_variant_cache_entries": len(_BRANCH_VARIANT_CACHE),
        "global_relation_orbits": len(data.relation_values),
        "stable_relation_orbits": len(data.stable_relations),
        "varying_relation_orbits": len(data.varying_relations),
        "orientation_fixed_relation_orbits": len(
            data.orientation_fixed_relations
        ),
        "orientation_fixed_presentations": (
            data.orientation_fixed_presentations
        ),
        "orientation_fixed_zero_relation_orbits": sum(
            orbit == (0,) for _, orbit in data.orientation_fixed_relations
        ),
        "orientation_fixed_nonzero_relation_orbits": sum(
            orbit != (0,) for _, orbit in data.orientation_fixed_relations
        ),
        "orientation_fixed_orbit_sizes": tuple(sorted(Counter(
            len(orbit) for _, orbit in data.orientation_fixed_relations
        ).items())),
        "stable_relation_coefficient_profile": tuple(sorted(
            stable_profile.items()
        )),
        "varying_relation_orbit_sizes": tuple(sorted(
            varying_sizes.items()
        )),
        "new_nonzero_stable_relations": sum(
            coefficient != 0 for _, coefficient in data.stable_relations
        ),
        "obstruction_coefficient_unit": "2*alpha*beta",
        "augmented_obstruction_profile": tuple(sorted(
            obstruction_profile.items()
        )),
        "augmented_obstruction_support": sum(
            coefficient != 0
            for coefficient in data.augmented_complex.obstruction
        ),
        "augmented_nodes": len(data.augmented_complex.nodes),
        "augmented_edges": len(data.augmented_complex.edges),
        "augmented_two_cells": len(data.augmented_complex.cells),
        "augmented_three_cells": len(data.augmented_complex.cubes),
        **algebra,
    }
    table["relation_digest"] = cpx._digest(data.relation_values)
    table["boundary_2_digest"] = cpx._digest(
        data.augmented_complex.boundary_2
    )
    table["obstruction_digest"] = cpx._digest(
        data.augmented_complex.obstruction
    )
    table["digest"] = cpx._digest(tuple(sorted(table.items())))
    return table


def verifies_long_resolution_table(table) -> bool:
    if not isinstance(table, dict) or "digest" not in table:
        return False
    body = {key: value for key, value in table.items() if key != "digest"}
    if table["digest"] != cpx._digest(tuple(sorted(body.items()))):
        return False
    try:
        return table == long_resolution_table()
    except (PhiLongResolutionError, cpx.PhiCriticalComplexError,
            rep.PhiRepresentativeOrbitError,
            crit.PhiCriticalCoherenceError, coh.PhiCoherenceError,
            mg.PhiMovegraphError, pz.PhiZError, pm.PhiMError):
        return False
