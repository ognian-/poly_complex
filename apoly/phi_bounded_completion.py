"""Bounded completion of the grid critical pairs and polygon syzygies.

This is the final declared finite P6 completion cut following
:mod:`apoly.phi_long_resolutions`.  The 36 residual grid pairs are first
quotiented by the complete automorphism group of their canonical source.
For each resulting representative, both branches are searched through
residual depth three in the already-declared closed one-ring.  Endpoint
matching ignores curvature values, retains every witness at the first
bidirectional depth, and excludes source returns and adjacent quotient-node
backtracks.

Complete representative corrections and quotient-edge transitions are then
used to classify the new polygon relations.  Only orientable singleton
coefficient orbits are adjoined.  Finally, relations among all stable long
polygons are first constructed as integral fundamental cycles in their
directed path graph.  These are genuine signed relations because path
occurrences cancel before edge incidence is consulted.  The smallest
two-polygon / three-square boundary matches are also enumerated as prism
controls.  A deterministic unit-pivot elimination then completes these
geometric subfamilies to an explicit integral basis of the measured
``partial_2`` kernel.  Exact ranks and the integral obstruction class are
recomputed after adjoining that basis while preserving the four old cubes.

The construction is exhaustive only for the frozen 36 inputs, residual
depth at most three, the existing closed one-ring, and the declared
polygon-cycle / five-face prism higher-relation families.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import combinations, product
import gc

from apoly import phi_critical_coherence as crit
from apoly import phi_critical_complex as cpx
from apoly import phi_long_resolutions as lr
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_representative_orbits as rep
from apoly import phi_z as pz


class PhiBoundedCompletionError(ValueError):
    """Fail-closed guard for the bounded depth-three completion."""


@dataclass(frozen=True)
class _QuotientPath:
    edges: tuple
    anomaly: tuple
    endpoint: str
    depth: int
    certificate_digests: tuple


@dataclass(frozen=True)
class _OrbitCompletion:
    carrier_name: str
    policy: str
    source: object
    step_a: tuple
    step_b: tuple
    multiplicity: int
    member_pairs: tuple
    member_transports: tuple
    allowed_old: tuple
    minimal_total_depth: int
    minimal_max_depth: int
    path_pairs: tuple
    branch_a_profile: tuple
    branch_b_profile: tuple


@dataclass(frozen=True)
class _SearchData:
    input_pairs: tuple
    orbit_completions: tuple
    pair_orbits: tuple
    base_menu_entries: int
    subset_orbit_entries: int


@dataclass(frozen=True)
class _CompletionData:
    search: _SearchData
    relation_values: tuple
    stable_relations: tuple
    varying_relations: tuple
    orientation_fixed_relations: tuple
    raw_relation_presentations: int
    weighted_relation_presentations: int
    base_complex: object
    completed_complex: object
    polygon_graph_profile: tuple
    polygon_cycle_rows: tuple
    kernel_completion_rows: tuple
    kernel_boundary_rank: int
    prism_rows: tuple
    algebra: tuple


_BASE_MENU_CACHE = {}
_SUBSET_ORBIT_CACHE = {}


def _quotient_path_key(path):
    return cpx._sort_key((
        path.edges, path.anomaly, path.endpoint, path.depth,
        path.certificate_digests,
    ))


def _add_payloads(ring, *payloads):
    total = coh._zero_payload(ring)
    for payload in payloads:
        total = coh._add_payloads(ring, total, payload)
    return total


def _pair_key(pair):
    return tuple(sorted((tuple(pair[0]), tuple(pair[1])), key=crit._step_key))


def _transport_pair(pair, vertex_map):
    return _pair_key(tuple(
        coh.transport_step(step, vertex_map) for step in pair
    ))


def _pair_orbit_key(source, pair):
    return min((
        _transport_pair(pair, dict(zip(source.vertices, automorphism)))
        for automorphism in crit._transported_automorphisms(source)
    ), key=cpx._sort_key)


def _pair_orbits(pairs):
    grouped = {}
    for pair in pairs:
        key = (
            pair.carrier_name, pair.policy,
            _pair_orbit_key(pair.source, (pair.step_a, pair.step_b)),
        )
        grouped.setdefault(key, []).append(pair)
    rows = []
    for key in sorted(grouped, key=cpx._sort_key):
        members = tuple(sorted(grouped[key], key=lambda item: cpx._sort_key(
            _pair_key((item.step_a, item.step_b))
        )))
        source = members[0].source
        representative = key[2]
        transports = []
        for member in members:
            target = _pair_key((member.step_a, member.step_b))
            witnesses = tuple(
                tuple(automorphism)
                for automorphism in crit._transported_automorphisms(source)
                if _transport_pair(
                    representative,
                    dict(zip(source.vertices, automorphism)),
                ) == target
            )
            if not witnesses:
                raise PhiBoundedCompletionError(
                    "a root-pair orbit member lacks an automorphism witness"
                )
            transports.append(min(witnesses))
        rows.append((
            key[0], key[1], source, representative, members,
            tuple(transports),
        ))
    return tuple(rows)


def _subset_orbit(carrier, subset):
    subset = tuple(sorted(subset))
    key = (cpx._node_key(carrier), subset)
    if key not in _SUBSET_ORBIT_CACHE:
        _SUBSET_ORBIT_CACHE[key] = min(
            tuple(sorted(dict(zip(carrier.vertices, automorphism))[vertex]
                         for vertex in subset))
            for automorphism in crit._transported_automorphisms(carrier)
        )
    return _SUBSET_ORBIT_CACHE[key]


def _base_menu(ring, carrier, policy):
    """All quotient transitions from one exact canonical carrier.

    Curvature is carried for later relation measurement, but neither the
    anomaly nor its coefficient participates in frontier state keys,
    endpoint matching, or minimal-depth selection.
    """
    key = (ring.name, cpx._node_key(carrier), policy)
    if key not in _BASE_MENU_CACHE:
        rows = {}
        for step, certificate in mg.enumerate_steps(ring, carrier, policy):
            edge, data = cpx._edge_orbit(ring, carrier, step)
            tau = dict(zip(data.raw_target.vertices, data.target_tau))
            support = tuple(sorted(coh.step_support(carrier, step)))
            row = (
                edge.key(), data.target, tuple(sorted(tau.items())), support,
                tuple(data.transition_anomaly), certificate.digest,
            )
            # Automorphic raw descriptors can represent exactly the same
            # quotient transition.  Certificate identity and anomaly are
            # retained in the key, so only semantically identical copies
            # disappear.
            rows[(row[0], row[2], row[3], row[4], row[5])] = row
        _BASE_MENU_CACHE[key] = tuple(sorted(
            rows.values(),
            key=lambda row: cpx._sort_key((row[0],) + row[2:]),
        ))
    return _BASE_MENU_CACHE[key]


def _root_state(ring, source, step, expected):
    edge, data = cpx._edge_orbit(ring, source, step)
    tau = dict(zip(data.raw_target.vertices, data.target_tau))
    remaining = _subset_orbit(
        data.target, tuple(tau[vertex] for vertex in expected)
    )
    return edge, data, remaining


def _branch_frontier(ring, source, policy, first_step, expected,
                     max_depth=3):
    if max_depth != 3:
        raise PhiBoundedCompletionError(
            "this completion cut fixes residual depth at three"
        )
    root_edge, first_data, remaining = _root_state(
        ring, source, first_step, expected
    )
    root_id = cpx._node_id(source)
    start_id = cpx._node_id(first_data.target)
    # A state holds every distinct quotient path reaching the same carrier,
    # outstanding-support orbit, and previous node.  This shares menus while
    # retaining all path witnesses.
    start_path = _QuotientPath(
        edges=(), anomaly=coh._zero_payload(ring), endpoint=start_id,
        depth=0, certificate_digests=(),
    )
    states = {
        (cpx._node_key(first_data.target), remaining, root_id):
            (first_data.target, (start_path,))
    }
    accepted = []
    profile = []
    for depth in range(1, max_depth + 1):
        following = {}
        raw_paths = 0
        for (_, outstanding, previous), (current, paths) in states.items():
            for edge_key, target, tau_items, support, anomaly, digest \
                    in _base_menu(ring, current, policy):
                target_id = cpx._node_id(target)
                if target_id == root_id or target_id == previous:
                    continue
                tau = dict(tau_items)
                residual = set(outstanding) - set(support)
                if any(vertex not in tau for vertex in residual):
                    raise PhiBoundedCompletionError(
                        "an uncovered required vertex disappeared"
                    )
                next_outstanding = _subset_orbit(
                    target, tuple(tau[vertex] for vertex in residual)
                )
                state_key = (
                    cpx._node_key(target), next_outstanding,
                    cpx._node_id(current),
                )
                if state_key not in following:
                    following[state_key] = (target, {})
                path_map = following[state_key][1]
                for path in paths:
                    next_path = _QuotientPath(
                        edges=path.edges + (edge_key,),
                        anomaly=_add_payloads(ring, path.anomaly, anomaly),
                        endpoint=target_id, depth=depth,
                        certificate_digests=(
                            path.certificate_digests + (digest,)
                        ),
                    )
                    path_map[(
                        next_path.edges, next_path.anomaly,
                        next_path.certificate_digests,
                    )] = next_path
                    raw_paths += 1
        normalized = {}
        for key, (carrier, path_map) in following.items():
            paths = tuple(sorted(
                path_map.values(), key=_quotient_path_key
            ))
            normalized[key] = (carrier, paths)
            if not key[1]:
                accepted.extend(paths)
        states = normalized
        profile.append((depth, len(states), raw_paths, len(accepted)))
    return tuple(sorted(
        set(accepted), key=_quotient_path_key
    )), tuple(profile)


def _minimal_path_pairs(paths_a, paths_b):
    by_a = {}
    by_b = {}
    for path in paths_a:
        by_a.setdefault(path.endpoint, []).append(path)
    for path in paths_b:
        by_b.setdefault(path.endpoint, []).append(path)
    candidates = []
    for endpoint in sorted(set(by_a) & set(by_b)):
        for path_a, path_b in product(by_a[endpoint], by_b[endpoint]):
            candidates.append((
                path_a.depth + path_b.depth,
                max(path_a.depth, path_b.depth), path_a, path_b,
            ))
    if not candidates:
        return ()
    minimum = min((row[0], row[1]) for row in candidates)
    return tuple(sorted({
        (path_a, path_b)
        for total, maximum, path_a, path_b in candidates
        if (total, maximum) == minimum
    }, key=lambda pair: (
        _quotient_path_key(pair[0]), _quotient_path_key(pair[1])
    )))


@lru_cache(maxsize=1)
def _search_data() -> _SearchData:
    predecessor = lr._search_data()
    misses = tuple(
        pair for pair in predecessor.pairs
        if pair.tier == "bounded_unresolved"
    )
    if len(misses) != 36:
        raise PhiBoundedCompletionError(
            "the Work-2-29 bounded-miss census moved"
        )
    if any(set(pair.allowed_old) != set(pair.source.vertices)
           for pair in misses):
        raise PhiBoundedCompletionError(
            "the closed one-ring no longer exhausts a grid source"
        )
    ring = pz.torus_ring_z()
    completions = []
    orbit_rows = _pair_orbits(misses)
    for carrier_name, policy, source, representative, members, transports \
            in orbit_rows:
        step_a, step_b = representative
        raw_a = mg._apply_step(ring, source, step_a)[0]
        raw_b = mg._apply_step(ring, source, step_b)[0]
        support_a = set(coh.step_support(source, step_a))
        support_b = set(coh.step_support(source, step_b))
        expected_a = tuple(sorted(support_b & set(raw_a.vertices)))
        expected_b = tuple(sorted(support_a & set(raw_b.vertices)))
        paths_a, profile_a = _branch_frontier(
            ring, source, policy, step_a, expected_a
        )
        paths_b, profile_b = _branch_frontier(
            ring, source, policy, step_b, expected_b
        )
        path_pairs = _minimal_path_pairs(paths_a, paths_b)
        if not path_pairs:
            raise PhiBoundedCompletionError(
                "a grid pair remains unresolved at the declared bound"
            )
        total = path_pairs[0][0].depth + path_pairs[0][1].depth
        maximum = max(path_pairs[0][0].depth, path_pairs[0][1].depth)
        if any((a.depth + b.depth, max(a.depth, b.depth))
               != (total, maximum) for a, b in path_pairs):
            raise PhiBoundedCompletionError(
                "the first-depth witness stratum is not homogeneous"
            )
        completions.append(_OrbitCompletion(
            carrier_name=carrier_name, policy=policy, source=source,
            step_a=step_a, step_b=step_b, multiplicity=len(members),
            member_pairs=tuple(
                _pair_key((item.step_a, item.step_b)) for item in members
            ),
            member_transports=transports,
            allowed_old=tuple(source.vertices),
            minimal_total_depth=total, minimal_max_depth=maximum,
            path_pairs=path_pairs, branch_a_profile=profile_a,
            branch_b_profile=profile_b,
        ))
    if len(completions) != 6 or any(row.multiplicity != 6
                                    for row in completions):
        raise PhiBoundedCompletionError(
            "the 36 grid pairs no longer form six six-element orbits"
        )
    return _SearchData(
        input_pairs=misses, orbit_completions=tuple(completions),
        pair_orbits=tuple(
            (row.carrier_name, row.policy, row.step_a, row.step_b,
             row.multiplicity)
            for row in completions
        ),
        base_menu_entries=len(_BASE_MENU_CACHE),
        subset_orbit_entries=len(_SUBSET_ORBIT_CACHE),
    )


def _relation_orbits(search):
    ring = pz.torus_ring_z()
    values = {}
    presentations = Counter()
    fixed = set()
    inventory_cache = {}
    for completion in search.orbit_completions:
        inventory_key = (completion.carrier_name, completion.policy)
        if inventory_key not in inventory_cache:
            inventory_cache[inventory_key] = rep._representative_inventory(
                ring, completion.source, completion.policy
            )
        corrections = lr._correction_differences(
            ring, inventory_cache[inventory_key],
            completion.step_a, completion.step_b,
        )
        root_a = cpx._edge_orbit(
            ring, completion.source, completion.step_a
        )[0].key()
        root_b = cpx._edge_orbit(
            ring, completion.source, completion.step_b
        )[0].key()
        for path_a, path_b in completion.path_pairs:
            relation, orientation = lr._oriented_relation(
                (root_a,) + path_a.edges,
                (root_b,) + path_b.edges,
            )
            presentations[relation] += completion.multiplicity
            if orientation == 0:
                fixed.add(relation)
            anomaly_difference = _add_payloads(
                ring, path_a.anomaly,
                coh._neg_payload(ring, path_b.anomaly),
            )
            cell_values = values.setdefault(relation, set())
            for correction in corrections:
                coefficient = cpx._curvature_unit(
                    ring, _add_payloads(
                        ring, correction, anomaly_difference
                    )
                )
                if orientation:
                    cell_values.add(orientation * coefficient)
                else:
                    cell_values.update((coefficient, -coefficient))
    return values, presentations, fixed


def _classify_relations(search):
    values, presentations, fixed = _relation_orbits(search)
    stable = []
    varying = []
    orientation_fixed = []
    for relation in sorted(values, key=cpx._sort_key):
        orbit = tuple(sorted(values[relation]))
        if relation in fixed:
            if tuple(sorted(-value for value in orbit)) != orbit:
                raise PhiBoundedCompletionError(
                    "an orientation-fixed value orbit is not sign closed"
                )
            orientation_fixed.append((relation, orbit))
        elif len(orbit) == 1:
            stable.append((relation, orbit[0]))
        else:
            varying.append((relation, orbit))
    return (
        tuple((relation, tuple(sorted(values[relation])))
              for relation in sorted(values, key=cpx._sort_key)),
        tuple(stable), tuple(varying), tuple(orientation_fixed),
        sum(presentations.values()),
    )


def _combine_stable_relations(old, new):
    combined = {}
    for relation, coefficient in tuple(old) + tuple(new):
        if relation in combined and combined[relation] != coefficient:
            raise PhiBoundedCompletionError(
                "a stable relation acquired two coefficients"
            )
        combined[relation] = coefficient
    return tuple(sorted(combined.items(), key=lambda item: cpx._sort_key(
        item[0]
    )))


def _polygon_fundamental_cycles(complex_data):
    polygon_indices = tuple(
        index for index, kind in enumerate(complex_data.cell_kinds)
        if kind == "long_relation"
    )
    adjacency = {}
    endpoints = {}
    for cell_index in polygon_indices:
        left, right = complex_data.cells[cell_index]
        endpoints[cell_index] = (left, right)
        adjacency.setdefault(left, []).append((right, cell_index))
        adjacency.setdefault(right, []).append((left, cell_index))
    for node in adjacency:
        adjacency[node].sort(key=lambda item: (
            cpx._sort_key(item[0]), item[1]
        ))

    parent = {}
    parent_edge = {}
    depth = {}
    component = {}
    tree_edges = set()
    component_count = 0
    for root in sorted(adjacency, key=cpx._sort_key):
        if root in parent:
            continue
        component_count += 1
        parent[root] = None
        depth[root] = 0
        component[root] = component_count
        queue = deque((root,))
        while queue:
            current = queue.popleft()
            for target, edge_index in adjacency[current]:
                if target in parent:
                    continue
                parent[target] = current
                parent_edge[target] = edge_index
                depth[target] = depth[current] + 1
                component[target] = component_count
                tree_edges.add(edge_index)
                queue.append(target)

    def tree_route(start, finish):
        left = start
        right = finish
        up_left = []
        up_right = []
        while depth[left] > depth[right]:
            up_left.append((left, parent[left], parent_edge[left]))
            left = parent[left]
        while depth[right] > depth[left]:
            up_right.append((right, parent[right], parent_edge[right]))
            right = parent[right]
        while left != right:
            up_left.append((left, parent[left], parent_edge[left]))
            up_right.append((right, parent[right], parent_edge[right]))
            left = parent[left]
            right = parent[right]
        route = list(up_left)
        route.extend(
            (parent_node, child, edge_index)
            for child, parent_node, edge_index in reversed(up_right)
        )
        return tuple(route)

    cycle_rows = []
    descriptors = []
    for chord in polygon_indices:
        if chord in tree_edges:
            continue
        left, right = endpoints[chord]
        if component[left] != component[right]:
            raise PhiBoundedCompletionError(
                "a polygon edge crossed path-graph components"
            )
        row = Counter({chord: 1})
        # The chord has path-boundary +left-right.  A tree route from
        # right to left contributes +right-left and cancels it.
        for start, finish, edge_index in tree_route(right, left):
            edge_left, edge_right = endpoints[edge_index]
            if (start, finish) == (edge_left, edge_right):
                row[edge_index] += 1
            elif (start, finish) == (edge_right, edge_left):
                row[edge_index] -= 1
            else:
                raise PhiBoundedCompletionError(
                    "a tree route lost its oriented polygon edge"
                )
        sparse = tuple(sorted(
            (index, coefficient) for index, coefficient in row.items()
            if coefficient
        ))
        edge_boundary = Counter()
        for cell_index, coefficient in sparse:
            for edge_index, incidence in complex_data.boundary_2[cell_index]:
                edge_boundary[edge_index] += coefficient * incidence
        if any(edge_boundary.values()):
            raise PhiBoundedCompletionError(
                "a polygon fundamental cycle has nonzero edge boundary"
            )
        cycle_rows.append(sparse)
        descriptors.append(("polygon_cycle", sparse))

    expected = (
        len(polygon_indices) - len(adjacency) + component_count
    )
    if len(cycle_rows) != expected:
        raise PhiBoundedCompletionError(
            "the polygon cycle rank disagrees with its spanning forest"
        )

    # Smallest overlapping-filling controls in the path multigraph.
    parallel = Counter()
    for cell_index, (left, right) in endpoints.items():
        parallel[tuple(sorted((left, right), key=cpx._sort_key))] += 1
    two_cycles = sum(count * (count - 1) // 2
                     for count in parallel.values())
    simple_neighbors = {
        node: {target for target, _ in rows if target != node}
        for node, rows in adjacency.items()
    }
    triangles = 0
    ordered_nodes = sorted(adjacency, key=cpx._sort_key)
    position = {node: index for index, node in enumerate(ordered_nodes)}
    for left in ordered_nodes:
        for middle in simple_neighbors[left]:
            if position[middle] <= position[left]:
                continue
            for right in simple_neighbors[left] & simple_neighbors[middle]:
                if position[right] <= position[middle]:
                    continue
                counts = (
                    parallel[tuple(sorted((left, middle), key=cpx._sort_key))],
                    parallel[tuple(sorted((middle, right), key=cpx._sort_key))],
                    parallel[tuple(sorted((left, right), key=cpx._sort_key))],
                )
                triangles += counts[0] * counts[1] * counts[2]
    profile = (
        ("path_vertices", len(adjacency)),
        ("polygon_edges", len(polygon_indices)),
        ("components", component_count),
        ("cycle_rank", len(cycle_rows)),
        ("parallel_two_cycles", two_cycles),
        ("triangle_cycles", triangles),
        ("basis_support_profile", tuple(sorted(Counter(
            len(row) for row in cycle_rows
        ).items()))),
    )
    return tuple(cycle_rows), tuple(descriptors), profile


def _sparse_sum(boundaries, terms):
    result = Counter()
    for index, coefficient in terms:
        for edge, incidence in boundaries[index]:
            result[edge] += coefficient * incidence
    return tuple(sorted(
        (edge, coefficient) for edge, coefficient in result.items()
        if coefficient
    ))


def _neg_sparse(row):
    return tuple((index, -coefficient) for index, coefficient in row)


def _normalize_relation_row(row):
    row = tuple(sorted((index, coefficient) for index, coefficient in row
                       if coefficient))
    if row and row[0][1] < 0:
        return tuple((index, -coefficient) for index, coefficient in row)
    return row


def _small_prism_relations(complex_data):
    """Enumerate exact two-polygon / three-square five-face controls."""
    squares = tuple(
        index for index, kind in enumerate(complex_data.cell_kinds)
        if kind == "square"
    )
    polygons = tuple(
        index for index, kind in enumerate(complex_data.cell_kinds)
        if kind == "long_relation"
    )
    square_sums = {}
    for triple in combinations(squares, 3):
        for signs in product((1, -1), repeat=3):
            terms = tuple(zip(triple, signs))
            boundary = _sparse_sum(complex_data.boundary_2, terms)
            square_sums.setdefault(boundary, []).append(terms)
    relations = set()
    for left, right in combinations(polygons, 2):
        for sign in (1, -1):
            polygon_terms = ((left, 1), (right, sign))
            needed = _neg_sparse(_sparse_sum(
                complex_data.boundary_2, polygon_terms
            ))
            for square_terms in square_sums.get(needed, ()):
                row = _normalize_relation_row(
                    polygon_terms + square_terms
                )
                if len(row) == 5:
                    relations.add(row)
    result = tuple(sorted(relations, key=cpx._sort_key))
    for row in result:
        if _sparse_sum(complex_data.boundary_2, row):
            raise PhiBoundedCompletionError(
                "a prism control has nonzero edge boundary"
            )
    return result


def _integral_kernel_basis(complex_data):
    """Integral kernel basis from deterministic unit-pivot elimination.

    Each 2-cell begins with its own unit coordinate.  Boundary elimination
    uses only addition by integral multiples and sign changes; every new
    image pivot is required to be a unit.  The dependent combinations are
    therefore an explicit integral basis of ``ker(partial_2)`` for this
    saturated fixture, not a rational nullspace rescaled after the fact.
    """
    pivots = {}
    relations = []
    for cell_index, sparse in enumerate(complex_data.boundary_2):
        boundary = Counter(dict(sparse))
        combination = Counter({cell_index: 1})
        while boundary:
            old_pivots = sorted(set(boundary) & set(pivots))
            if old_pivots:
                pivot = old_pivots[0]
                factor = boundary[pivot]
                basis_boundary, basis_combination = pivots[pivot]
                for index, value in basis_boundary.items():
                    boundary[index] -= factor * value
                    if not boundary[index]:
                        del boundary[index]
                for index, value in basis_combination.items():
                    combination[index] -= factor * value
                    if not combination[index]:
                        del combination[index]
                continue
            units = sorted(index for index, value in boundary.items()
                           if abs(value) == 1)
            if not units:
                raise PhiBoundedCompletionError(
                    "integral kernel elimination needs a nonunit pivot"
                )
            pivot = units[0]
            if boundary[pivot] < 0:
                boundary = Counter({index: -value
                                    for index, value in boundary.items()})
                combination = Counter({index: -value
                                       for index, value
                                       in combination.items()})
            pivots[pivot] = (boundary, combination)
            break
        else:
            row = _normalize_relation_row(tuple(combination.items()))
            if not row or _sparse_sum(complex_data.boundary_2, row):
                raise PhiBoundedCompletionError(
                    "unit elimination produced a malformed kernel row"
                )
            relations.append(row)
    return tuple(relations), len(pivots)


def _adjoin_kernel_completion(base, kernel_basis):
    old_rows = {
        _normalize_relation_row(row): row for row in base.boundary_3
    }
    completion_rows = tuple(
        row for row in kernel_basis if row not in old_rows
    )
    if len(old_rows) != len(base.boundary_3) \
            or len(completion_rows) + len(old_rows) != len(kernel_basis):
        raise PhiBoundedCompletionError(
            "the integral kernel basis did not contain every old cube"
        )
    descriptors = tuple(
        ("integral_kernel_relation", row) for row in completion_rows
    )
    completed = replace(
        base,
        cubes=base.cubes + descriptors,
        boundary_3=base.boundary_3 + completion_rows,
    )
    for row in completed.boundary_3:
        if _sparse_sum(completed.boundary_2, row):
            raise PhiBoundedCompletionError(
                "the completed complex broke d2*d3"
            )
    return completed, completion_rows


def _completed_algebra(base, completed, predecessor_algebra,
                       boundary_rank, kernel_rank):
    """Reuse unchanged d2 Smith data and exactly certify the new d3.

    The predecessor already computed Smith form, a determinant-one rank
    minor, and an explicit integral primitive for this exact ``d2`` and
    obstruction.  Unit-pivot elimination above independently reproduces its
    rank and constructs a full integral kernel basis.  Thus the completed
    ``d3`` has exact rank ``kernel_rank`` without a redundant second Smith
    pass over the unchanged large matrix.
    """
    algebra = dict(predecessor_algebra)
    if boundary_rank != algebra["boundary_2_rank"]:
        raise PhiBoundedCompletionError(
            "unit elimination disagrees with the predecessor exact rank"
        )
    if completed.boundary_2 != base.boundary_2 \
            or completed.obstruction != base.obstruction:
        raise PhiBoundedCompletionError(
            "higher completion changed d2 or the obstruction"
        )
    closed_values = tuple(
        sum(coefficient * completed.obstruction[index]
            for index, coefficient in row)
        for row in completed.boundary_3
    )
    if any(closed_values):
        raise PhiBoundedCompletionError(
            "the obstruction is nonzero on a completed kernel relation"
        )
    rank_1 = algebra["boundary_1_rank"]
    betti = (
        len(completed.nodes) - rank_1,
        len(completed.edges) - rank_1 - boundary_rank,
        len(completed.cells) - boundary_rank - kernel_rank,
        len(completed.cubes) - kernel_rank,
    )
    algebra.update({
        "boundary_2_rank": boundary_rank,
        "boundary_3_rank": kernel_rank,
        "betti_0_to_3": betti,
        "obstruction_closed": True,
        "obstruction_3cell_values": closed_values,
    })
    return algebra


@lru_cache(maxsize=1)
def _completion_data() -> _CompletionData:
    search = _search_data()
    relation_values, stable, varying, fixed, weighted_presentations = \
        _classify_relations(search)
    # Only 48 minimal quotient witnesses survive.  The much larger depth-3
    # frontier menus have served their purpose and are not part of the
    # sealed result.
    _BASE_MENU_CACHE.clear()
    _SUBSET_ORBIT_CACHE.clear()
    gc.collect()
    old = lr._relation_data()
    predecessor_algebra = old.algebra
    old_stable = old.stable_relations
    if stable:
        raise PhiBoundedCompletionError(
            "the frozen depth-three sector unexpectedly acquired a free cell"
        )
    combined = _combine_stable_relations(old_stable, stable)
    if combined != old_stable:
        raise PhiBoundedCompletionError(
            "the stable relation prefix changed without a free new cell"
        )
    base = old.augmented_complex
    # Release predecessor frontier/presentation material before higher
    # construction.  The immutable exact algebra certificate and augmented
    # complex above are the only predecessor outputs consumed below.
    del old
    lr._relation_data.cache_clear()
    lr._search_data.cache_clear()
    lr._FRONTIER_CACHE.clear()
    lr._CHILD_CACHE.clear()
    lr._BRANCH_VARIANT_CACHE.clear()
    rep._INVENTORY_CACHE.clear()
    rep._RESIDUAL_EDGE_CACHE.clear()
    gc.collect()
    cycle_rows, _, graph_profile = \
        _polygon_fundamental_cycles(base)
    prism_rows = _small_prism_relations(base)
    kernel_basis, kernel_boundary_rank = _integral_kernel_basis(base)
    completed, kernel_completion_rows = _adjoin_kernel_completion(
        base, kernel_basis
    )
    algebra = tuple(sorted(_completed_algebra(
        base, completed, predecessor_algebra,
        kernel_boundary_rank, len(kernel_basis),
    ).items()))
    return _CompletionData(
        search=search, relation_values=relation_values,
        stable_relations=stable, varying_relations=varying,
        orientation_fixed_relations=fixed,
        raw_relation_presentations=sum(
            len(row.path_pairs) for row in search.orbit_completions
        ),
        weighted_relation_presentations=weighted_presentations,
        base_complex=base, completed_complex=completed,
        polygon_graph_profile=graph_profile,
        polygon_cycle_rows=cycle_rows,
        kernel_completion_rows=kernel_completion_rows,
        kernel_boundary_rank=kernel_boundary_rank,
        prism_rows=prism_rows,
        algebra=algebra,
    )


def bounded_completion_table() -> dict:
    """Return the sealed depth-three and higher-coherence census."""
    data = _completion_data()
    search = data.search
    depth_profile = Counter(
        (row.minimal_total_depth, row.minimal_max_depth)
        for row in search.orbit_completions
    )
    witness_profile = Counter(
        len(row.path_pairs) for row in search.orbit_completions
    )
    stable_profile = Counter(
        coefficient for _, coefficient in data.stable_relations
    )
    obstruction_profile = Counter(data.completed_complex.obstruction)
    algebra = dict(data.algebra)
    table = {
        "predecessor_bounded_misses": len(search.input_pairs),
        "closed_one_ring_exhausts_source_pairs": sum(
            set(pair.allowed_old) == set(pair.source.vertices)
            for pair in search.input_pairs
        ),
        "declared_two_ring_additional_vertices": 0,
        "root_pair_orbits": len(search.orbit_completions),
        "root_pair_orbit_size_profile": tuple(sorted(Counter(
            row.multiplicity for row in search.orbit_completions
        ).items())),
        "pair_orbits": search.pair_orbits,
        "search_residual_depth_bound": 3,
        "resolved_pair_orbits": sum(bool(row.path_pairs)
                                    for row in search.orbit_completions),
        "resolved_input_pairs": sum(row.multiplicity
                                    for row in search.orbit_completions),
        "remaining_bounded_misses": sum(
            row.multiplicity for row in search.orbit_completions
            if not row.path_pairs
        ),
        "minimal_depth_profile": tuple(sorted(depth_profile.items())),
        "orbit_witness_multiplicity_profile": tuple(sorted(
            witness_profile.items()
        )),
        "orbit_representative_minimal_witnesses": (
            data.raw_relation_presentations
        ),
        "weighted_minimal_witnesses": sum(
            row.multiplicity * len(row.path_pairs)
            for row in search.orbit_completions
        ),
        "branch_frontier_profiles": tuple(
            (row.carrier_name, row.policy, row.step_a, row.step_b,
             row.branch_a_profile, row.branch_b_profile)
            for row in search.orbit_completions
        ),
        "base_menu_entries": search.base_menu_entries,
        "subset_orbit_entries": search.subset_orbit_entries,
        "new_global_relation_orbits": len(data.relation_values),
        "new_stable_relation_orbits": len(data.stable_relations),
        "new_varying_relation_orbits": len(data.varying_relations),
        "new_orientation_fixed_relation_orbits": len(
            data.orientation_fixed_relations
        ),
        "new_stable_coefficient_profile": tuple(sorted(
            stable_profile.items()
        )),
        "new_varying_orbit_sizes": tuple(sorted(Counter(
            len(orbit) for _, orbit in data.varying_relations
        ).items())),
        "new_varying_value_profile": tuple(sorted(Counter(
            orbit for _, orbit in data.varying_relations
        ).items())),
        "new_weighted_relation_presentations": (
            data.weighted_relation_presentations
        ),
        "new_nonzero_stable_relations": sum(
            coefficient != 0 for _, coefficient in data.stable_relations
        ),
        "obstruction_coefficient_unit": "2*alpha*beta",
        "polygon_graph_profile": data.polygon_graph_profile,
        "polygon_cycle_relations": len(data.polygon_cycle_rows),
        "integral_kernel_boundary_rank": data.kernel_boundary_rank,
        "integral_kernel_rank": (
            len(data.kernel_completion_rows)
            + len(data.base_complex.boundary_3)
        ),
        "kernel_completion_relations": len(
            data.kernel_completion_rows
        ),
        "kernel_completion_support_profile": tuple(sorted(Counter(
            len(row) for row in data.kernel_completion_rows
        ).items())),
        "kernel_completion_max_abs": max(
            (abs(value) for row in data.kernel_completion_rows
            for _, value in row), default=0
        ),
        "kernel_completion_all_touch_polygon": all(
            any(data.base_complex.cell_kinds[index] == "long_relation"
                for index, _ in row)
            for row in data.kernel_completion_rows
        ),
        "small_two_polygon_three_square_prisms": len(data.prism_rows),
        "prism_support_profile": tuple(sorted(Counter(
            len(row) for row in data.prism_rows
        ).items())),
        "base_nodes": len(data.base_complex.nodes),
        "base_edges": len(data.base_complex.edges),
        "base_two_cells": len(data.base_complex.cells),
        "precompletion_three_cells": len(data.base_complex.cubes),
        "completed_nodes": len(data.completed_complex.nodes),
        "completed_edges": len(data.completed_complex.edges),
        "completed_two_cells": len(data.completed_complex.cells),
        "completed_three_cells": len(data.completed_complex.cubes),
        "completed_obstruction_profile": tuple(sorted(
            obstruction_profile.items()
        )),
        "completed_obstruction_support": sum(
            coefficient != 0
            for coefficient in data.completed_complex.obstruction
        ),
        **algebra,
    }
    table["relation_digest"] = cpx._digest(data.relation_values)
    table["polygon_cycle_digest"] = cpx._digest(data.polygon_cycle_rows)
    table["kernel_completion_digest"] = cpx._digest(
        data.kernel_completion_rows
    )
    table["prism_digest"] = cpx._digest(data.prism_rows)
    table["boundary_2_digest"] = cpx._digest(
        data.completed_complex.boundary_2
    )
    table["boundary_3_digest"] = cpx._digest(
        data.completed_complex.boundary_3
    )
    table["obstruction_digest"] = cpx._digest(
        data.completed_complex.obstruction
    )
    table["digest"] = cpx._digest(tuple(sorted(table.items())))
    return table


def verifies_bounded_completion_table(table) -> bool:
    if not isinstance(table, dict) or "digest" not in table:
        return False
    body = {key: value for key, value in table.items() if key != "digest"}
    if table["digest"] != cpx._digest(tuple(sorted(body.items()))):
        return False
    try:
        return table == bounded_completion_table()
    except (PhiBoundedCompletionError, lr.PhiLongResolutionError,
            cpx.PhiCriticalComplexError,
            rep.PhiRepresentativeOrbitError,
            crit.PhiCriticalCoherenceError, coh.PhiCoherenceError,
            mg.PhiMovegraphError, pz.PhiZError):
        return False
