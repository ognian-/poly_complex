"""Complete representative-groupoid orbits for Work-2-26 diamonds.

Work 2-26 tested six deterministic numberings of every rooted residual
diamond.  This module replaces that sample by the exact finite image of all
source numberings.  It does not measure ``n!`` lifted diamonds.  Instead it

* quotients total vertex orders by the label-preserving automorphism group of
  the canonical source;
* reconstructs the deterministic canonicalization of every first target from
  the complete automorphism orbit of one known canonical ordering;
* closes each source-order representative under the source automorphisms; and
* deduplicates the resulting joint root-correction/intermediate-automorphism
  vectors before any diamond curvature is measured; and
* closes each local state independently under the complete automorphism groups
  of the two intermediate canonical nodes, thereby allowing every valid
  postcomposition of either canonicalization map.

For a branch ``A`` the retained state is ``(c_A, u_A)``.  Here ``c_A`` is
``Phi(C_A) - Phi(after_A_lift)`` and ``u_A`` is the induced automorphism of
the canonical intermediate node.  It sends the base residual descriptor to
the parallel quotient edge selected by that representative.  The source-node
correction cancels around a diamond, so a boundary state has curvature

``(c_A-c_B) + (a(u_A residual_A)-a(u_B residual_B))``.

Scope remains the five frozen carriers, the two frozen policies, and the
1,878 exact-footprint length-two diamonds of Work 2-26.  This is an exhaustive
representative-numbering attack on those cells, not a construction of longer
resolutions or a global quotient complex.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha256
from itertools import permutations
from math import factorial

from apoly import phi_critical_coherence as crit
from apoly import phi_m as pm
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_z as pz


class PhiRepresentativeOrbitError(ValueError):
    """Fail-closed guard for the complete representative-state image."""


def _jsonable(value):
    if isinstance(value, tuple):
        return [_jsonable(item) for item in value]
    if isinstance(value, list):
        return [_jsonable(item) for item in value]
    return value


def _digest(payload) -> str:
    return sha256(
        json.dumps(payload, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _payload_difference(left, right) -> tuple:
    if len(left) != len(right):
        raise PhiRepresentativeOrbitError("payload lengths do not agree")
    return tuple(x - y for x, y in zip(left, right))


def _state_sort_key(value) -> str:
    return json.dumps(value, sort_keys=True, default=list)


@dataclass(frozen=True)
class _BranchPrep:
    step: tuple
    after: pm.CupCarrier
    target: pm.CupCarrier
    base_tau: tuple
    inverse_tau: tuple
    target_ordering: tuple
    canonical_ordering_orbit: tuple
    target_automorphisms: tuple
    target_automorphism_index: tuple
    face_value_tables: tuple
    target_phi: tuple


@dataclass(frozen=True)
class _BranchState:
    correction: tuple
    automorphism_index: int
    induced_map: tuple


@dataclass(frozen=True)
class _SourceAction:
    predecessor_step_index: int
    inverse_extension: tuple


@dataclass(frozen=True)
class _RepresentativeInventory:
    source: pm.CupCarrier
    policy: str
    steps: tuple
    certified_specs: tuple
    step_index: tuple
    preps: tuple
    source_automorphisms: tuple
    source_numberings: int
    source_ordering_orbits: int
    representative_states: tuple
    six_orderings: tuple
    six_states: tuple


def _face_value_tables(ring, carrier: pm.CupCarrier) -> tuple:
    labels = {
        vertex: ring.from_payload(tuple(payload))
        for vertex, payload in carrier.labels
    }
    rows = []
    for face in carrier.face_tuple:
        values = []
        for ordering in permutations(face):
            value = ring.unit()
            for vertex in ordering:
                value = ring.multiply(value, labels[vertex])
            values.append((tuple(ordering), tuple(ring.payload(value))))
        rows.append((tuple(face), tuple(values)))
    return tuple(rows)


def _renumbered_phi(face_value_tables, extension) -> tuple:
    extension = dict(extension)
    if not face_value_tables:
        raise PhiRepresentativeOrbitError("a branch target needs faces")
    payload_length = len(face_value_tables[0][1][0][1])
    total = [0] * payload_length
    for face, values in face_value_tables:
        table = dict(values)
        ordering = tuple(sorted(face, key=lambda vertex: extension[vertex]))
        payload = table[ordering]
        for index, coefficient in enumerate(payload):
            total[index] += coefficient
    return tuple(total)


def _prepare_branch(ring, source: pm.CupCarrier, step) -> _BranchPrep:
    after, _ = mg._apply_step(ring, source, step)
    target, tau_tuple = crit._canonicalize_fast(ring, after)
    tau = dict(zip(after.vertices, tau_tuple))
    inverse_tau = {image: vertex for vertex, image in tau.items()}
    _, after_ordering = mg._canonical_form_memo(
        after.face_tuple, after.labels
    )
    _, target_ordering = mg._canonical_form_memo(
        target.face_tuple, target.labels
    )
    after_automorphisms = tuple(
        dict(zip(after.vertices, automorphism))
        for automorphism in crit._transported_automorphisms(after)
    )
    ordering_orbit = tuple(sorted({
        tuple(automorphism[vertex] for vertex in after_ordering)
        for automorphism in after_automorphisms
    }))
    target_automorphisms = tuple(
        crit._transported_automorphisms(target)
    )
    target_index = tuple(
        (automorphism, index)
        for index, automorphism in enumerate(target_automorphisms)
    )
    return _BranchPrep(
        step=tuple(step), after=after, target=target,
        base_tau=tuple(tau[vertex] for vertex in after.vertices),
        inverse_tau=tuple(
            inverse_tau[vertex] for vertex in target.vertices
        ),
        target_ordering=tuple(target_ordering),
        canonical_ordering_orbit=ordering_orbit,
        target_automorphisms=target_automorphisms,
        target_automorphism_index=target_index,
        face_value_tables=_face_value_tables(ring, after),
        target_phi=tuple(ring.payload(target.phi_m())),
    )


def _branch_state(prep: _BranchPrep, source_vertices,
                  ordering) -> _BranchState:
    source_vertices = tuple(source_vertices)
    ordering = tuple(ordering)
    if sorted(ordering) != sorted(source_vertices):
        raise PhiRepresentativeOrbitError(
            "a representative ordering must permute the source vertices"
        )
    rank = {vertex: index for index, vertex in enumerate(ordering)}
    old = set(source_vertices)
    extension = {
        vertex: rank[vertex] if vertex in old else vertex
        for vertex in prep.after.vertices
    }
    if len(set(extension.values())) != len(extension):
        raise PhiRepresentativeOrbitError(
            "the source ordering did not extend bijectively over births"
        )

    # Every ordering of ``after`` that attains the canonical key differs from
    # the cached one by an automorphism.  The frozen canonical-form search
    # encounters class-respecting orderings lexicographically, so its selected
    # ordering on the numbered target is exactly this orbit minimum.
    lifted_ordering = min(
        tuple(extension[vertex] for vertex in candidate)
        for candidate in prep.canonical_ordering_orbit
    )
    tau_lift = {
        lifted_ordering[index]: prep.target_ordering[index]
        for index in range(len(lifted_ordering))
    }
    induced = {
        vertex: tau_lift[extension[vertex]]
        for vertex in prep.after.vertices
    }
    induced_tuple = tuple(
        induced[vertex] for vertex in prep.after.vertices
    )
    automorphism = tuple(
        induced[preimage]
        for preimage in prep.inverse_tau
    )
    target_index = dict(prep.target_automorphism_index)
    if automorphism not in target_index:
        raise PhiRepresentativeOrbitError(
            "an induced target map escaped the complete automorphism orbit"
        )
    lifted_phi = _renumbered_phi(
        prep.face_value_tables, extension.items()
    )
    correction = _payload_difference(prep.target_phi, lifted_phi)
    return _BranchState(
        correction=correction,
        automorphism_index=target_index[automorphism],
        induced_map=induced_tuple,
    )


def _source_actions(ring, source, steps, step_lookup, preps,
                    source_automorphisms) -> tuple:
    rows = []
    for automorphism_tuple in source_automorphisms:
        automorphism = dict(zip(source.vertices, automorphism_tuple))
        inverse = {image: vertex for vertex, image in automorphism.items()}
        action = []
        for step, prep in zip(steps, preps):
            predecessor = coh.transport_step(step, inverse)
            if predecessor not in step_lookup:
                raise PhiRepresentativeOrbitError(
                    "a source automorphism left the guarded root-step menu"
                )
            predecessor_index = step_lookup[predecessor]
            predecessor_after = preps[predecessor_index].after
            extension = crit._extend_birth_transport(
                ring, source, predecessor_after,
                source, prep.after, automorphism,
            )
            inverse_extension = {
                image: vertex for vertex, image in extension.items()
            }
            action.append(_SourceAction(
                predecessor_step_index=predecessor_index,
                inverse_extension=tuple(
                    inverse_extension[vertex]
                    for vertex in prep.after.vertices
                ),
            ))
        rows.append(tuple(action))
    return tuple(rows)


def _order_orbit_representatives(vertices, automorphisms):
    """Generate one lexicographic total order per automorphism orbit.

    This is an orbit-stabilizer transversal, not a filter over all ``n!``
    orders.  At a prefix, the pointwise stabilizer of that prefix acts on the
    remaining vertices; one least vertex from each of its orbits is appended,
    and recursion continues with the corresponding point stabilizer.
    """
    vertices = tuple(vertices)
    automorphisms = tuple(dict(auto) for auto in automorphisms)
    if not automorphisms:
        raise PhiRepresentativeOrbitError(
            "a source-order quotient needs the identity automorphism"
        )

    def build(prefix, remaining, stabilizer):
        if not remaining:
            yield tuple(prefix)
            return
        unseen = set(remaining)
        orbit_representatives = []
        while unseen:
            representative = min(unseen)
            orbit = {auto[representative] for auto in stabilizer}
            if not orbit <= set(remaining):
                raise PhiRepresentativeOrbitError(
                    "a prefix stabilizer left the remaining vertex set"
                )
            least = min(orbit)
            orbit_representatives.append(least)
            unseen -= orbit
        for vertex in sorted(orbit_representatives):
            next_stabilizer = tuple(
                auto for auto in stabilizer if auto[vertex] == vertex
            )
            if not next_stabilizer:
                raise PhiRepresentativeOrbitError(
                    "a point stabilizer lost the identity"
                )
            yield from build(
                prefix + (vertex,),
                tuple(item for item in remaining if item != vertex),
                next_stabilizer,
            )

    yield from build((), vertices, automorphisms)


_INVENTORY_CACHE = {}


def _inventory_cache_key(ring, source, policy):
    return (
        ring.name, tuple(source.face_tuple), tuple(source.labels), policy,
    )


def _representative_inventory(ring, carrier: pm.CupCarrier,
                              policy: str) -> _RepresentativeInventory:
    mg._require_ring(ring)
    mg._require_atom_labels(ring, carrier)
    mg.policy_element(ring, policy)
    source, _ = crit._canonicalize_fast(ring, carrier)
    key = _inventory_cache_key(ring, source, policy)
    if key in _INVENTORY_CACHE:
        return _INVENTORY_CACHE[key]
    critical = crit.critical_specs(ring, source, policy)

    steps = tuple(critical["steps"])
    step_lookup = {step: index for index, step in enumerate(steps)}
    preps = tuple(_prepare_branch(ring, source, step) for step in steps)
    source_automorphisms = tuple(
        crit._transported_automorphisms(source)
    )
    source_auto_maps = tuple(
        dict(zip(source.vertices, automorphism))
        for automorphism in source_automorphisms
    )
    actions = _source_actions(
        ring, source, steps, step_lookup, preps, source_automorphisms
    )

    state_vectors = set()
    orbit_representatives = 0
    for ordering in _order_orbit_representatives(
            source.vertices,
            tuple(auto.items() for auto in source_auto_maps)):
        orbit_representatives += 1
        base_states = tuple(
            _branch_state(prep, source.vertices, ordering)
            for prep in preps
        )
        for action in actions:
            vector = []
            for prep, item in zip(preps, action):
                predecessor_prep = preps[item.predecessor_step_index]
                predecessor_state = base_states[item.predecessor_step_index]
                predecessor_map = dict(zip(
                    predecessor_prep.after.vertices,
                    predecessor_state.induced_map,
                ))
                induced = {
                    vertex: predecessor_map[preimage]
                    for vertex, preimage in zip(
                        prep.after.vertices, item.inverse_extension
                    )
                }
                automorphism = tuple(
                    induced[preimage] for preimage in prep.inverse_tau
                )
                target_index = dict(prep.target_automorphism_index)
                if automorphism not in target_index:
                    raise PhiRepresentativeOrbitError(
                        "source closure escaped a target automorphism orbit"
                    )
                vector.append((
                    predecessor_state.correction,
                    target_index[automorphism],
                ))
            state_vectors.add(tuple(vector))

    source_numberings = factorial(len(source.vertices))
    expected_orbits, remainder = divmod(
        source_numberings, len(source_automorphisms)
    )
    if remainder or orbit_representatives != expected_orbits:
        raise PhiRepresentativeOrbitError(
            "source total orders did not split into free automorphism orbits"
        )

    six_orderings = coh.lift_orderings(source.vertices)
    six_states = tuple(
        tuple(
            (state.correction, state.automorphism_index)
            for state in (
                _branch_state(prep, source.vertices, ordering)
                for prep in preps
            )
        )
        for ordering in six_orderings
    )
    representative_states = tuple(sorted(
        state_vectors, key=_state_sort_key
    ))
    if any(state not in state_vectors for state in six_states):
        raise PhiRepresentativeOrbitError(
            "a declared six-lift state escaped the complete state image"
        )
    result = _RepresentativeInventory(
        source=source, policy=policy, steps=steps,
        certified_specs=tuple(critical["specs"]),
        step_index=tuple((step, index) for step, index in step_lookup.items()),
        preps=preps, source_automorphisms=source_automorphisms,
        source_numberings=source_numberings,
        source_ordering_orbits=orbit_representatives,
        representative_states=representative_states,
        six_orderings=six_orderings, six_states=six_states,
    )
    _INVENTORY_CACHE[key] = result
    return result


_RESIDUAL_EDGE_CACHE = {}


def _residual_edge(ring, target, step):
    key = (
        ring.name, tuple(target.face_tuple), tuple(target.labels), tuple(step),
    )
    if key not in _RESIDUAL_EDGE_CACHE:
        _RESIDUAL_EDGE_CACHE[key] = crit._edge_data(ring, target, step)
    return _RESIDUAL_EDGE_CACHE[key]


def _boundary_measurement(ring, prep_a, prep_b, residual_a,
                          residual_b, projected_state):
    correction_a, automorphism_a, correction_b, automorphism_b = \
        projected_state
    tau_a = dict(zip(prep_a.after.vertices, prep_a.base_tau))
    tau_b = dict(zip(prep_b.after.vertices, prep_b.base_tau))
    canonical_residual_a = coh.transport_step(residual_a, tau_a)
    canonical_residual_b = coh.transport_step(residual_b, tau_b)
    auto_a = dict(zip(
        prep_a.target.vertices,
        prep_a.target_automorphisms[automorphism_a],
    ))
    auto_b = dict(zip(
        prep_b.target.vertices,
        prep_b.target_automorphisms[automorphism_b],
    ))
    parallel_a = coh.transport_step(canonical_residual_a, auto_a)
    parallel_b = coh.transport_step(canonical_residual_b, auto_b)
    edge_a = _residual_edge(ring, prep_a.target, parallel_a)
    edge_b = _residual_edge(ring, prep_b.target, parallel_b)
    if (edge_a.target.face_tuple, edge_a.target.labels) != \
            (edge_b.target.face_tuple, edge_b.target.labels):
        raise PhiRepresentativeOrbitError(
            "a representative boundary lost its common quotient endpoint"
        )
    correction_difference = coh._add_payloads(
        ring, correction_a, coh._neg_payload(ring, correction_b)
    )
    residual_difference = coh._add_payloads(
        ring, edge_a.transition_anomaly,
        coh._neg_payload(ring, edge_b.transition_anomaly),
    )
    curvature = coh._add_payloads(
        ring, correction_difference, residual_difference
    )
    boundary = (
        correction_a, tuple(parallel_a),
        correction_b, tuple(parallel_b),
    )
    residual_pair = (tuple(parallel_a), tuple(parallel_b))
    return (
        boundary, residual_pair, correction_difference,
        residual_difference, curvature,
    )


@dataclass(frozen=True)
class RepresentativeOrbitRow:
    """The complete representative-state curvature orbit of one diamond."""

    carrier_name: str
    policy: str
    step_a: tuple
    step_b: tuple
    residual_a: tuple
    residual_b: tuple
    kind: str
    canonical_curvature: tuple
    six_lift_curvatures: tuple
    six_lift_varying: bool
    six_lift_ever_nonzero: bool
    six_lift_stable_nonzero: bool
    automorphism_states: int
    boundary_states: int
    residual_edge_pairs: int
    correction_difference_orbit: tuple
    residual_anomaly_difference_orbit: tuple
    curvature_orbit: tuple
    curvature_orbit_size: int
    curvature_contains_zero: bool
    complete_curvature_varying: bool
    complete_ever_nonzero: bool
    complete_singleton_nonzero: bool
    parallel_action_changes_curvature: bool
    correction_action_changes_curvature: bool
    six_lift_subset_complete: bool
    all_even: bool
    all_f2_zero: bool
    digest: str

    def _digest_input(self):
        return tuple(
            _jsonable(getattr(self, field))
            for field in self.__dataclass_fields__ if field != "digest"
        )

    def verifies(self, ring, start: pm.CupCarrier) -> bool:
        if self.digest != _digest(self._digest_input()):
            return False
        try:
            replay = measure_representative_orbit(
                ring, start, self.policy, self.step_a, self.step_b,
                self.residual_a, self.residual_b,
            )
        except (PhiRepresentativeOrbitError,
                crit.PhiCriticalCoherenceError,
                coh.PhiCoherenceError, mg.PhiMovegraphError,
                pz.PhiZError, pm.PhiMError):
            return False
        return replay.digest == self.digest


def measure_representative_orbit(ring, start: pm.CupCarrier, policy: str,
                                 step_a, step_b, residual_a,
                                 residual_b) -> RepresentativeOrbitRow:
    """Measure all finite representative states of one Work-2-26 cell."""
    inventory = _representative_inventory(ring, start, policy)
    step_a = tuple(step_a)
    step_b = tuple(step_b)
    residual_a = tuple(residual_a)
    residual_b = tuple(residual_b)
    step_lookup = dict(inventory.step_index)
    if step_a not in step_lookup or step_b not in step_lookup:
        raise PhiRepresentativeOrbitError(
            "a representative orbit needs two guarded root steps"
        )
    if crit._step_key(step_a) >= crit._step_key(step_b):
        raise PhiRepresentativeOrbitError(
            "root steps must retain the Work-2-26 pair order"
        )
    # This constructor is deliberately subordinate to the COMPLETE
    # Work-2-26 exact-footprint inventory cached above: reject an
    # endpoint-equal but uncertified pair before orbiting.
    if (step_a, step_b, residual_a, residual_b) not in \
            inventory.certified_specs:
        raise PhiRepresentativeOrbitError(
            "the supplied residual pair is not a Work-2-26 exact cell"
        )

    index_a = step_lookup[step_a]
    index_b = step_lookup[step_b]
    prep_a = inventory.preps[index_a]
    prep_b = inventory.preps[index_b]
    induced_projected = {
        (
            state[index_a][0], state[index_a][1],
            state[index_b][0], state[index_b][1],
        )
        for state in inventory.representative_states
    }
    # A canonicalization map may be postcomposed with ANY automorphism of its
    # canonical target.  The two intermediate choices are independent.  Once
    # a correction pair is known to be induced by a source representative,
    # this closure therefore replaces the two induced automorphism indices by
    # their full target groups.  Corrections stay fixed because the canonical
    # carrier itself does not change.
    correction_pairs = {
        (state[0], state[2]) for state in induced_projected
    }
    projected = {
        (correction_a, automorphism_a, correction_b, automorphism_b)
        for correction_a, correction_b in correction_pairs
        for automorphism_a in range(len(prep_a.target_automorphisms))
        for automorphism_b in range(len(prep_b.target_automorphisms))
    }
    measurements = tuple(
        _boundary_measurement(
            ring, prep_a, prep_b, residual_a, residual_b, state
        )
        for state in sorted(projected, key=_state_sort_key)
    )
    boundary_measurements = {}
    for measurement in measurements:
        boundary_measurements.setdefault(measurement[0], measurement)
    measurements = tuple(boundary_measurements.values())
    correction_orbit = tuple(sorted({
        measurement[2] for measurement in measurements
    }))
    residual_orbit = tuple(sorted({
        measurement[3] for measurement in measurements
    }))
    curvature_orbit = tuple(sorted({
        measurement[4] for measurement in measurements
    }))
    residual_pairs = {
        measurement[1] for measurement in measurements
    }
    by_correction = {}
    by_residual_pair = {}
    for measurement in measurements:
        by_correction.setdefault(measurement[2], set()).add(measurement[4])
        by_residual_pair.setdefault(measurement[1], set()).add(measurement[4])
    parallel_changes = any(
        len(values) > 1 for values in by_correction.values()
    )
    correction_changes = any(
        len(values) > 1 for values in by_residual_pair.values()
    )

    six_projected = tuple(
        (
            state[index_a][0], state[index_a][1],
            state[index_b][0], state[index_b][1],
        )
        for state in inventory.six_states
    )
    six_curvatures = tuple(
        _boundary_measurement(
            ring, prep_a, prep_b, residual_a, residual_b, state
        )[4]
        for state in six_projected
    )
    zero = coh._zero_payload(ring)
    six_subset = set(six_curvatures) <= set(curvature_orbit)
    parity_values = (
        *six_curvatures, *correction_orbit,
        *residual_orbit, *curvature_orbit,
    )
    all_even = all(coh._is_even(value) for value in parity_values)
    all_f2 = all(coh._is_f2_zero(ring, value) for value in parity_values)
    if not six_subset or not all_even or not all_f2:
        raise PhiRepresentativeOrbitError(
            "a complete representative orbit failed its control screens"
        )
    row = RepresentativeOrbitRow(
        carrier_name=start.name, policy=policy,
        step_a=step_a, step_b=step_b,
        residual_a=residual_a, residual_b=residual_b,
        kind=f"{step_a[0]}/{step_b[0]}->{residual_a[0]}/{residual_b[0]}",
        canonical_curvature=six_curvatures[0],
        six_lift_curvatures=six_curvatures,
        six_lift_varying=len(set(six_curvatures)) > 1,
        six_lift_ever_nonzero=any(
            value != zero for value in six_curvatures
        ),
        six_lift_stable_nonzero=(
            len(set(six_curvatures)) == 1 and six_curvatures[0] != zero
        ),
        automorphism_states=len(projected),
        boundary_states=len(measurements),
        residual_edge_pairs=len(residual_pairs),
        correction_difference_orbit=correction_orbit,
        residual_anomaly_difference_orbit=residual_orbit,
        curvature_orbit=curvature_orbit,
        curvature_orbit_size=len(curvature_orbit),
        curvature_contains_zero=zero in curvature_orbit,
        complete_curvature_varying=len(curvature_orbit) > 1,
        complete_ever_nonzero=any(value != zero for value in curvature_orbit),
        complete_singleton_nonzero=(
            len(curvature_orbit) == 1 and curvature_orbit[0] != zero
        ),
        parallel_action_changes_curvature=parallel_changes,
        correction_action_changes_curvature=correction_changes,
        six_lift_subset_complete=six_subset,
        all_even=all_even, all_f2_zero=all_f2,
        digest="pending",
    )
    object.__setattr__(row, "digest", _digest(row._digest_input()))
    return row


@dataclass(frozen=True)
class RepresentativeCensusRow:
    ring_name: str
    carrier_name: str
    policy: str
    root_edges: int
    diamonds: int
    source_vertices: int
    source_numberings: int
    source_automorphisms: int
    source_ordering_orbits: int
    representative_states: int
    six_lift_observations: int
    six_lift_varying: int
    six_lift_ever_nonzero: int
    six_lift_stable_nonzero: int
    complete_curvature_varying: int
    complete_ever_nonzero: int
    complete_contains_zero: int
    complete_singleton_nonzero: int
    stable_candidates_falsified_by_zero: int
    stable_candidates_surviving: int
    varying_controls_reproduced: int
    parallel_action_changes_curvature: int
    correction_action_changes_curvature: int
    max_automorphism_states: int
    max_boundary_states: int
    max_residual_edge_pairs: int
    curvature_orbit_sizes: tuple
    candidate_curvature_orbits: tuple
    all_six_lifts_contained: bool
    all_even: bool
    all_f2_zero: bool
    rows_replayed: int
    witness_digests: tuple
    digest: str

    def _digest_input(self):
        return tuple(
            _jsonable(getattr(self, field))
            for field in self.__dataclass_fields__ if field != "digest"
        )

    def verifies(self, ring, start: pm.CupCarrier) -> bool:
        if self.digest != _digest(self._digest_input()):
            return False
        try:
            replay = classify_representative_orbits(
                ring, start, self.policy, replay_rows=self.rows_replayed > 0
            )
        except (PhiRepresentativeOrbitError,
                crit.PhiCriticalCoherenceError,
                coh.PhiCoherenceError, mg.PhiMovegraphError,
                pz.PhiZError, pm.PhiMError):
            return False
        return replay.digest == self.digest


def classify_representative_orbits(ring, carrier: pm.CupCarrier,
                                   policy: str,
                                   replay_rows: bool = True):
    """Classify complete representative-state orbits for one frozen row."""
    inventory = _representative_inventory(ring, carrier, policy)
    rows = tuple(
        measure_representative_orbit(ring, carrier, policy, *spec)
        for spec in inventory.certified_specs
    )
    orbit_sizes = {}
    candidate_orbits = {}
    witnesses = []
    for row in rows:
        orbit_sizes[row.curvature_orbit_size] = \
            orbit_sizes.get(row.curvature_orbit_size, 0) + 1
        if row.six_lift_stable_nonzero:
            candidate_orbits[row.curvature_orbit] = \
                candidate_orbits.get(row.curvature_orbit, 0) + 1
        if (row.six_lift_stable_nonzero
                or row.complete_curvature_varying) and len(witnesses) < 12:
            witnesses.append(row.digest)
    replayed = 0
    if replay_rows:
        for row in rows:
            if not row.verifies(ring, carrier):
                raise PhiRepresentativeOrbitError(
                    "a representative-orbit row failed semantic replay"
                )
            replayed += 1
    six_varying = sum(row.six_lift_varying for row in rows)
    controls_reproduced = sum(
        row.six_lift_varying and row.complete_curvature_varying
        for row in rows
    )
    stable = sum(row.six_lift_stable_nonzero for row in rows)
    falsified = sum(
        row.six_lift_stable_nonzero and row.curvature_contains_zero
        for row in rows
    )
    surviving = sum(
        row.six_lift_stable_nonzero and row.complete_singleton_nonzero
        for row in rows
    )
    if controls_reproduced != six_varying or falsified + surviving > stable:
        raise PhiRepresentativeOrbitError(
            "the complete orbit lost a six-lift control classification"
        )
    result = RepresentativeCensusRow(
        ring_name=ring.name, carrier_name=carrier.name, policy=policy,
        root_edges=len(inventory.steps), diamonds=len(rows),
        source_vertices=len(inventory.source.vertices),
        source_numberings=inventory.source_numberings,
        source_automorphisms=len(inventory.source_automorphisms),
        source_ordering_orbits=inventory.source_ordering_orbits,
        representative_states=len(inventory.representative_states),
        six_lift_observations=sum(
            len(row.six_lift_curvatures) for row in rows
        ),
        six_lift_varying=six_varying,
        six_lift_ever_nonzero=sum(
            row.six_lift_ever_nonzero for row in rows
        ),
        six_lift_stable_nonzero=stable,
        complete_curvature_varying=sum(
            row.complete_curvature_varying for row in rows
        ),
        complete_ever_nonzero=sum(row.complete_ever_nonzero for row in rows),
        complete_contains_zero=sum(row.curvature_contains_zero for row in rows),
        complete_singleton_nonzero=sum(
            row.complete_singleton_nonzero for row in rows
        ),
        stable_candidates_falsified_by_zero=falsified,
        stable_candidates_surviving=surviving,
        varying_controls_reproduced=controls_reproduced,
        parallel_action_changes_curvature=sum(
            row.parallel_action_changes_curvature for row in rows
        ),
        correction_action_changes_curvature=sum(
            row.correction_action_changes_curvature for row in rows
        ),
        max_automorphism_states=max(
            (row.automorphism_states for row in rows), default=0
        ),
        max_boundary_states=max(
            (row.boundary_states for row in rows), default=0
        ),
        max_residual_edge_pairs=max(
            (row.residual_edge_pairs for row in rows), default=0
        ),
        curvature_orbit_sizes=tuple(sorted(orbit_sizes.items())),
        candidate_curvature_orbits=tuple(sorted(
            candidate_orbits.items(), key=lambda item: item[0]
        )),
        all_six_lifts_contained=all(
            row.six_lift_subset_complete for row in rows
        ),
        all_even=all(row.all_even for row in rows),
        all_f2_zero=all(row.all_f2_zero for row in rows),
        rows_replayed=replayed,
        witness_digests=tuple(witnesses), digest="pending",
    )
    if not all((result.all_six_lifts_contained,
                result.all_even, result.all_f2_zero)):
        raise PhiRepresentativeOrbitError(
            "a representative census failed a global screen"
        )
    object.__setattr__(result, "digest", _digest(result._digest_input()))
    return result


def representative_orbit_table(replay_rows: bool = True):
    """The complete ten-row representative-groupoid census."""
    ring = pz.torus_ring_z()
    rows = []
    for carrier in mg.movegraph_fixtures(ring):
        for policy in ("inert", "letter"):
            rows.append(classify_representative_orbits(
                ring, carrier, policy, replay_rows=replay_rows
            ))
    summary = {
        "ring": ring.name,
        "complex": (
            "complete source-order/intermediate-automorphism image of "
            "rooted exact-footprint residual diamonds"
        ),
        "rows": [
            {
                field: _jsonable(getattr(row, field))
                for field in row.__dataclass_fields__
            }
            for row in rows
        ],
    }
    summary["digest"] = _digest(summary)
    return summary
