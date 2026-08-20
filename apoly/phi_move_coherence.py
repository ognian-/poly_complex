"""Elementary commuting squares on the canonical mesh quotient (Work 2-25).

Work 2-24 showed that the path-bucket discrepancy is exact because paths
still carry the global endpoint potential ``Phi``.  This module removes
paths from the node type.  A node is a canonical labeled-mesh class, an
edge is a guarded move from its canonical representative, and a 2-cell is
generated only from a pair of moves with DISJOINT CLOSED SUPPORTS whose two
orders replay and have canonically equal endpoints.

For a canonical quotient edge ``C --m--> raw(T) -> C'`` the transition
anomaly is

    a(m) = Phi(C') - Phi(raw(T)).

For an arbitrary numbered lift ``L`` of ``C`` it is the difference of the
two lift corrections,

    a_L(m) = [Phi(C') - Phi(raw(T_L))] - [Phi(C) - Phi(L)],

and the fail-closed identity is

    move_defect_L + a_L(m) = Phi(C') - Phi(C).

Thus edge anomalies need not be lift-invariant.  The gauge-invariant datum
available on an elementary square is their oriented coboundary.  The module
also constructs the natural interchange isomorphism between the two raw
endpoints (fresh vertices are matched by which move created them), computes
its canonical endpoint holonomy, and decodes every discrepancy face by
face with Work 2-23's generator-identity Koszul convention.

Scope is deliberately rooted and bounded: all guarded edges and all
support-disjoint pairs at each of the five frozen starting fixtures, under
both label policies.  Overlapping critical pairs, pentagons, hexagons and
deeper quotient exploration are not constructed here.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations

from apoly import phi_m as pm
from apoly import phi_movegraph as mg
from apoly import phi_z as pz


class PhiCoherenceError(ValueError):
    """Fail-closed guard for the elementary quotient-coherence slice."""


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


def _element(ring, payload):
    return ring.from_payload(tuple(payload))


def _payload(ring, element) -> tuple:
    return tuple(ring.payload(element))


def _zero_payload(ring) -> tuple:
    return _payload(ring, ring.zero())


def _add_payloads(ring, *payloads) -> tuple:
    value = ring.zero()
    for item in payloads:
        value = ring.add(value, _element(ring, item))
    return _payload(ring, value)


def _neg_payload(ring, payload) -> tuple:
    return _payload(ring, ring.negate(_element(ring, payload)))


def _difference(ring, target, source) -> tuple:
    return _add_payloads(ring, target, _neg_payload(ring, source))


def _is_even(payload) -> bool:
    return all(coefficient % 2 == 0 for coefficient in payload)


def _is_f2_zero(ring, payload) -> bool:
    return ring.mod2_reduce(_element(ring, payload)).is_zero


def _node_digest(faces, labels) -> str:
    return _digest((_jsonable(tuple(faces)), _jsonable(tuple(labels))))


def canonicalize_carrier(ring, carrier: pm.CupCarrier):
    """Return ``(canonical carrier, tau)`` with ``tau: old -> canonical``."""
    mg._require_ring(ring)
    mg._require_atom_labels(ring, carrier)
    key, _ = mg.canonical_form(carrier.face_tuple, carrier.labels)
    faces, labels = key
    vertices = tuple(range(len(labels)))
    canonical = pm.CupCarrier(
        ring, carrier.name + " (canonical)", vertices,
        tuple(faces), tuple(labels), carrier.closed,
    )
    tau_tuple = mg.transporting_renumbering(
        carrier.face_tuple, carrier.labels,
        canonical.face_tuple, canonical.labels,
    )
    tau = dict(zip(carrier.vertices, tau_tuple))
    if set(tau) != set(carrier.vertices) or set(tau.values()) != set(vertices):
        raise PhiCoherenceError("canonicalization did not produce a bijection")
    return canonical, tuple(tau_tuple)


def _is_canonical(carrier: pm.CupCarrier) -> bool:
    key = mg.canonical_key(carrier.face_tuple, carrier.labels)
    return key == (carrier.face_tuple, carrier.labels) \
        and carrier.vertices == tuple(range(len(carrier.vertices)))


def transport_step(step, vertex_map):
    """Transport a frozen move descriptor through a vertex bijection."""
    mapping = dict(vertex_map)
    kind = step[0]
    try:
        if kind == "1-3":
            return (
                "1-3",
                pm.canonical_face(tuple(mapping[v] for v in step[1])),
                tuple(step[2]),
            )
        if kind == "2-2":
            return ("2-2", tuple(sorted(mapping[v] for v in step[1])))
        if kind == "3-1":
            return ("3-1", mapping[step[1]])
    except KeyError as exc:
        raise PhiCoherenceError("a transported step references an absent vertex") \
            from exc
    raise PhiCoherenceError(f"unknown step kind {kind!r}")


def step_support(carrier: pm.CupCarrier, step) -> tuple[int, ...]:
    """Closed vertex support of a legal local move descriptor."""
    # Legality is the frozen constructor's verdict, not inferred here.
    try:
        mg._apply_step(carrier.algebra, carrier, step)
    except (mg.PhiMovegraphError, pz.PhiZError, pm.PhiMError) as exc:
        raise PhiCoherenceError("step support needs a legal guarded move") from exc
    kind = step[0]
    if kind == "1-3":
        support = set(step[1])
    elif kind == "2-2":
        edge = set(step[1])
        incident = [face for face in carrier.face_tuple if edge <= set(face)]
        support = {vertex for face in incident for vertex in face}
    elif kind == "3-1":
        vertex = step[1]
        incident = [face for face in carrier.face_tuple if vertex in face]
        support = {item for face in incident for item in face}
    else:
        raise PhiCoherenceError(f"unknown step kind {kind!r}")
    if not support:
        raise PhiCoherenceError("a legal move cannot have empty closed support")
    return tuple(sorted(support))


def independent_steps(carrier: pm.CupCarrier, step_a, step_b) -> bool:
    """The declared elementary-square criterion: disjoint closed supports."""
    if tuple(step_a) == tuple(step_b):
        return False
    return set(step_support(carrier, step_a)).isdisjoint(
        step_support(carrier, step_b)
    )


def lift_orderings(vertices) -> tuple[tuple[int, ...], ...]:
    """Six deterministic numbered lifts (duplicates removed for tiny sets)."""
    values = list(vertices)
    if not values:
        raise PhiCoherenceError("a lift needs a nonempty vertex set")
    candidates = (
        tuple(values),
        tuple(reversed(values)),
        tuple(values[1:] + values[:1]),
        tuple(values[2:] + values[:2]),
        tuple(values[::2] + values[1::2]),
        tuple(values[1::2] + values[::2]),
    )
    unique = []
    for ordering in candidates:
        if sorted(ordering) != sorted(values):
            raise PhiCoherenceError("a lift ordering is not a vertex permutation")
        if ordering not in unique:
            unique.append(ordering)
    return tuple(unique)


def renumber_lift(ring, carrier: pm.CupCarrier, ordering):
    """Travel faces and labels to a numbered lift; return ``(lift, old->new)``."""
    if sorted(ordering) != list(carrier.vertices):
        raise PhiCoherenceError("lift ordering must permute the source vertices")
    rank = {vertex: position for position, vertex in enumerate(ordering)}
    faces = tuple(sorted(
        pm.canonical_face(tuple(rank[vertex] for vertex in face))
        for face in carrier.face_tuple
    ))
    labels = tuple(sorted(
        (rank[vertex], tuple(payload)) for vertex, payload in carrier.labels
    ))
    lift = pm.CupCarrier(
        ring, carrier.name + " (numbered lift)",
        tuple(range(len(ordering))), faces, labels, carrier.closed,
    )
    if mg.canonical_key(lift.face_tuple, lift.labels) != \
            mg.canonical_key(carrier.face_tuple, carrier.labels):
        raise PhiCoherenceError("renumbering left the canonical mesh class")
    return lift, tuple(rank[vertex] for vertex in carrier.vertices)


@dataclass(frozen=True)
class _EdgeData:
    source: pm.CupCarrier
    raw_target: pm.CupCarrier
    target: pm.CupCarrier
    target_tau: tuple
    certificate: object
    move_defect: tuple
    transition_anomaly: tuple
    quotient_change: tuple
    per_face_eps: tuple
    signflip_faces: int


def _decode_isomorphism(ring, source, target, mapping):
    """Decode ``Phi(target)-Phi(source)`` along an explicit isomorphism."""
    source_vertices = source.vertices
    tau = dict(zip(source_vertices, tuple(mapping)))
    if set(tau.values()) != set(target.vertices):
        raise PhiCoherenceError("the decode map must be a vertex bijection")
    target_faces = set(target.face_tuple)
    target_labels = dict(target.labels)
    decoded = ring.zero()
    eps_entries = []
    flips = 0
    for vertex, payload in source.labels:
        if tuple(target_labels[tau[vertex]]) != tuple(payload):
            raise PhiCoherenceError("the decode map does not preserve labels")
    for face in source.face_tuple:
        image = pm.canonical_face(tuple(tau[vertex] for vertex in face))
        if image not in target_faces:
            raise PhiCoherenceError("the decode map does not preserve faces")
        eps, fold_source, _ = mg._decode_face(
            ring, source, target, face, image
        )
        decoded = ring.add(decoded, ring._scale(fold_source, eps - 1))
        eps_entries.append((tuple(face), tuple(image), eps))
        flips += eps == -1
    discrepancy = ring.add(target.phi_m(), ring.negate(source.phi_m()))
    if decoded != discrepancy:
        raise PhiCoherenceError("the per-face decode lost the total discrepancy")
    return _payload(ring, decoded), tuple(eps_entries), flips


def _edge_data(ring, canonical_source, step) -> _EdgeData:
    if not _is_canonical(canonical_source):
        raise PhiCoherenceError("a quotient edge must start at its canonical node")
    raw_target, certificate = mg._apply_step(ring, canonical_source, step)
    target, tau_tuple = canonicalize_carrier(ring, raw_target)
    decoded, eps_entries, flips = _decode_isomorphism(
        ring, raw_target, target, tau_tuple
    )
    move_defect = tuple(certificate.defect)
    transition = _difference(
        ring, ring.payload(target.phi_m()), ring.payload(raw_target.phi_m())
    )
    if decoded != transition:
        raise PhiCoherenceError("edge transition decode mismatch")
    quotient_change = _difference(
        ring, ring.payload(target.phi_m()), ring.payload(canonical_source.phi_m())
    )
    if _add_payloads(ring, move_defect, transition) != quotient_change:
        raise PhiCoherenceError("move defect plus transition must be quotient change")
    if not _is_even(transition) or not _is_f2_zero(ring, transition):
        raise PhiCoherenceError("an edge transition escaped the even/F2 kernel")
    return _EdgeData(
        source=canonical_source, raw_target=raw_target, target=target,
        target_tau=tuple(tau_tuple), certificate=certificate,
        move_defect=move_defect, transition_anomaly=transition,
        quotient_change=quotient_change, per_face_eps=eps_entries,
        signflip_faces=flips,
    )


def _edge_lift_profile(ring, canonical_source, policy, step, target_digest):
    expected_label = tuple(ring.payload(mg.policy_element(ring, policy)))
    if step[0] == "1-3" and tuple(step[2]) != expected_label:
        raise PhiCoherenceError("a 1-3 edge does not carry its declared policy")
    values = []
    corrected = []
    orderings = lift_orderings(canonical_source.vertices)
    source_phi = ring.payload(canonical_source.phi_m())
    target_phi = None
    for ordering in orderings:
        lift, rho_tuple = renumber_lift(ring, canonical_source, ordering)
        rho = dict(zip(canonical_source.vertices, rho_tuple))
        lifted_step = transport_step(step, rho)
        raw_target, certificate = mg._apply_step(ring, lift, lifted_step)
        target, _ = canonicalize_carrier(ring, raw_target)
        if _node_digest(target.face_tuple, target.labels) != target_digest:
            raise PhiCoherenceError("a numbered lift changed the quotient target")
        if target_phi is None:
            target_phi = ring.payload(target.phi_m())
        source_correction = _difference(
            ring, source_phi, ring.payload(lift.phi_m())
        )
        target_correction = _difference(
            ring, ring.payload(target.phi_m()), ring.payload(raw_target.phi_m())
        )
        transition = _difference(ring, target_correction, source_correction)
        quotient_change = _difference(ring, target_phi, source_phi)
        corrected_value = _add_payloads(ring, certificate.defect, transition)
        if corrected_value != quotient_change:
            raise PhiCoherenceError("a lift failed the corrected-edge identity")
        if not _is_even(transition) or not _is_f2_zero(ring, transition):
            raise PhiCoherenceError("a lift transition escaped the even/F2 kernel")
        values.append(transition)
        corrected.append(corrected_value)
    if not values:
        raise PhiCoherenceError("an edge needs at least one numbered lift")
    return tuple(orderings), tuple(values), tuple(corrected)


@dataclass(frozen=True)
class QuotientEdgeRow:
    carrier_name: str
    policy: str
    step: tuple
    source_node: str
    target_node: str
    move_defect: tuple
    transition_anomaly: tuple
    quotient_change: tuple
    transition_even: bool
    transition_f2_zero: bool
    target_tau: tuple
    per_face_eps: tuple
    signflip_faces: int
    lift_orderings: tuple
    lift_transition_values: tuple
    lift_distinct_values: int
    lift_varying: bool
    lift_any_nonzero: bool
    all_lifts_corrected: bool
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.carrier_name, self.policy, _jsonable(self.step),
            self.source_node, self.target_node,
            _jsonable(self.move_defect), _jsonable(self.transition_anomaly),
            _jsonable(self.quotient_change), self.transition_even,
            self.transition_f2_zero, self.target_tau, self.per_face_eps,
            self.signflip_faces, self.lift_orderings,
            _jsonable(self.lift_transition_values), self.lift_distinct_values,
            self.lift_varying, self.lift_any_nonzero,
            self.all_lifts_corrected,
        )

    def verifies(self, ring, start: pm.CupCarrier) -> bool:
        if self.digest != _digest(self._digest_input()):
            return False
        try:
            row = measure_quotient_edge(ring, start, self.policy, self.step)
        except (PhiCoherenceError, mg.PhiMovegraphError, pz.PhiZError, pm.PhiMError):
            return False
        return row.digest == self.digest


def measure_quotient_edge(ring, start: pm.CupCarrier, policy: str,
                          step) -> QuotientEdgeRow:
    """Measure one guarded edge from the canonical representative of start."""
    mg._require_ring(ring)
    mg._require_atom_labels(ring, start)
    expected_label = tuple(ring.payload(mg.policy_element(ring, policy)))
    canonical_source, _ = canonicalize_carrier(ring, start)
    step = tuple(step)
    if step[0] == "1-3" and tuple(step[2]) != expected_label:
        raise PhiCoherenceError("a 1-3 edge does not carry its declared policy")
    data = _edge_data(ring, canonical_source, step)
    source_node = _node_digest(
        canonical_source.face_tuple, canonical_source.labels
    )
    target_node = _node_digest(data.target.face_tuple, data.target.labels)
    orderings, lift_values, lift_corrected = _edge_lift_profile(
        ring, canonical_source, policy, step, target_node
    )
    distinct = len(set(lift_values))
    row = QuotientEdgeRow(
        carrier_name=start.name, policy=policy, step=step,
        source_node=source_node, target_node=target_node,
        move_defect=data.move_defect,
        transition_anomaly=data.transition_anomaly,
        quotient_change=data.quotient_change,
        transition_even=_is_even(data.transition_anomaly),
        transition_f2_zero=_is_f2_zero(ring, data.transition_anomaly),
        target_tau=data.target_tau, per_face_eps=data.per_face_eps,
        signflip_faces=data.signflip_faces,
        lift_orderings=orderings, lift_transition_values=lift_values,
        lift_distinct_values=distinct, lift_varying=distinct > 1,
        lift_any_nonzero=any(value != _zero_payload(ring) for value in lift_values),
        all_lifts_corrected=len(set(lift_corrected)) == 1
        and lift_corrected[0] == data.quotient_change,
        digest="pending",
    )
    if not row.all_lifts_corrected:
        raise PhiCoherenceError("not every numbered lift corrected to one edge value")
    object.__setattr__(row, "digest", _digest(row._digest_input()))
    return row


def _natural_interchange(source, after_a, final_ab, after_b, final_ba):
    """Map raw ``AB`` to raw ``BA``, matching fresh vertices by creator."""
    old = set(source.vertices)
    surviving_ab = old & set(final_ab.vertices)
    surviving_ba = old & set(final_ba.vertices)
    if surviving_ab != surviving_ba:
        raise PhiCoherenceError("the two orders retain different old vertices")
    mapping = {vertex: vertex for vertex in surviving_ab}
    born_a_ab = sorted(set(after_a.vertices) - old)
    born_b_ab = sorted(set(final_ab.vertices) - set(after_a.vertices))
    born_b_ba = sorted(set(after_b.vertices) - old)
    born_a_ba = sorted(set(final_ba.vertices) - set(after_b.vertices))
    if len(born_a_ab) != len(born_a_ba) or len(born_b_ab) != len(born_b_ba):
        raise PhiCoherenceError("the two orders disagree on move births")
    mapping.update(zip(born_a_ab, born_a_ba))
    mapping.update(zip(born_b_ab, born_b_ba))
    if set(mapping) != set(final_ab.vertices) or \
            set(mapping.values()) != set(final_ba.vertices):
        raise PhiCoherenceError("natural interchange is not a bijection")
    return tuple(mapping[vertex] for vertex in final_ab.vertices)


@dataclass(frozen=True)
class _RawSquare:
    after_a: pm.CupCarrier
    final_ab: pm.CupCarrier
    after_b: pm.CupCarrier
    final_ba: pm.CupCarrier
    interchange: tuple
    discrepancy: tuple
    per_face_eps: tuple
    signflip_faces: int


def _raw_square(ring, source, step_a, step_b) -> _RawSquare:
    after_a, _ = mg._apply_step(ring, source, step_a)
    final_ab, _ = mg._apply_step(ring, after_a, step_b)
    after_b, _ = mg._apply_step(ring, source, step_b)
    final_ba, _ = mg._apply_step(ring, after_b, step_a)
    key_ab = mg.canonical_key(final_ab.face_tuple, final_ab.labels)
    key_ba = mg.canonical_key(final_ba.face_tuple, final_ba.labels)
    if key_ab != key_ba:
        raise PhiCoherenceError("the two disjoint move orders do not commute")
    interchange = _natural_interchange(
        source, after_a, final_ab, after_b, final_ba
    )
    decoded, eps_entries, flips = _decode_isomorphism(
        ring, final_ab, final_ba, interchange
    )
    discrepancy = _difference(
        ring, ring.payload(final_ba.phi_m()), ring.payload(final_ab.phi_m())
    )
    if decoded != discrepancy:
        raise PhiCoherenceError("raw square decode mismatch")
    if not _is_even(discrepancy) or not _is_f2_zero(ring, discrepancy):
        raise PhiCoherenceError("raw square discrepancy escaped the parity kernel")
    return _RawSquare(
        after_a=after_a, final_ab=final_ab,
        after_b=after_b, final_ba=final_ba,
        interchange=interchange, discrepancy=discrepancy,
        per_face_eps=eps_entries, signflip_faces=flips,
    )


def _cycle_type(mapping, vertices) -> tuple[int, ...]:
    table = dict(zip(vertices, mapping))
    if set(table.values()) != set(vertices):
        raise PhiCoherenceError("cycle type needs a permutation")
    seen = set()
    lengths = []
    for vertex in vertices:
        if vertex in seen:
            continue
        current = vertex
        length = 0
        while current not in seen:
            seen.add(current)
            length += 1
            current = table[current]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def _gauge_curvature(ring, boundary, shifts):
    """Coboundary after ``a(e) -> a(e)+h(target)-h(source)``."""
    a_a, a_b_after_a, a_b, a_a_after_b = boundary
    h_source, h_a, h_b, h_target = shifts
    gauged_a = _add_payloads(ring, a_a, h_a, _neg_payload(ring, h_source))
    gauged_b_after_a = _add_payloads(
        ring, a_b_after_a, h_target, _neg_payload(ring, h_a)
    )
    gauged_b = _add_payloads(ring, a_b, h_b, _neg_payload(ring, h_source))
    gauged_a_after_b = _add_payloads(
        ring, a_a_after_b, h_target, _neg_payload(ring, h_b)
    )
    return _add_payloads(
        ring, gauged_a, gauged_b_after_a,
        _neg_payload(ring, gauged_b), _neg_payload(ring, gauged_a_after_b),
    )


@dataclass(frozen=True)
class CommutingSquareRow:
    carrier_name: str
    policy: str
    step_a: tuple
    step_b: tuple
    support_a: tuple
    support_b: tuple
    kind: str
    source_node: str
    final_node: str
    boundary_edge_nodes: tuple
    boundary_transition_anomalies: tuple
    boundary_move_defects: tuple
    boundary_quotient_changes: tuple
    transition_path_ab: tuple
    transition_path_ba: tuple
    transition_curvature: tuple
    move_defect_curvature: tuple
    corrected_curvature: tuple
    raw_interchange: tuple
    raw_discrepancy: tuple
    raw_per_face_eps: tuple
    raw_signflip_faces: int
    endpoint_holonomy: tuple
    endpoint_holonomy_identity: bool
    endpoint_holonomy_cycle_type: tuple
    endpoint_holonomy_signflip_faces: int
    endpoint_holonomy_value: tuple
    source_lift_orderings: tuple
    source_lift_curvatures: tuple
    source_lift_signflip_faces: tuple
    source_lift_invariant: bool
    gauge_shift_checks: int
    gauge_shift_invariant: bool
    all_even: bool
    all_f2_zero: bool
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.carrier_name, self.policy,
            _jsonable(self.step_a), _jsonable(self.step_b),
            self.support_a, self.support_b, self.kind,
            self.source_node, self.final_node, self.boundary_edge_nodes,
            _jsonable(self.boundary_transition_anomalies),
            _jsonable(self.boundary_move_defects),
            _jsonable(self.boundary_quotient_changes),
            _jsonable(self.transition_path_ab),
            _jsonable(self.transition_path_ba),
            _jsonable(self.transition_curvature),
            _jsonable(self.move_defect_curvature),
            _jsonable(self.corrected_curvature), self.raw_interchange,
            _jsonable(self.raw_discrepancy), self.raw_per_face_eps,
            self.raw_signflip_faces, self.endpoint_holonomy,
            self.endpoint_holonomy_identity,
            self.endpoint_holonomy_cycle_type,
            self.endpoint_holonomy_signflip_faces,
            _jsonable(self.endpoint_holonomy_value),
            self.source_lift_orderings,
            _jsonable(self.source_lift_curvatures),
            self.source_lift_signflip_faces,
            self.source_lift_invariant, self.gauge_shift_checks,
            self.gauge_shift_invariant, self.all_even, self.all_f2_zero,
        )

    def verifies(self, ring, start: pm.CupCarrier) -> bool:
        if self.digest != _digest(self._digest_input()):
            return False
        try:
            row = measure_commuting_square(
                ring, start, self.policy, self.step_a, self.step_b
            )
        except (PhiCoherenceError, mg.PhiMovegraphError, pz.PhiZError, pm.PhiMError):
            return False
        return row.digest == self.digest


def measure_commuting_square(ring, start: pm.CupCarrier, policy: str,
                             step_a, step_b) -> CommutingSquareRow:
    """Measure one support-disjoint elementary square on the quotient."""
    mg._require_ring(ring)
    mg._require_atom_labels(ring, start)
    expected_label = tuple(ring.payload(mg.policy_element(ring, policy)))
    canonical_source, _ = canonicalize_carrier(ring, start)
    step_a, step_b = tuple(step_a), tuple(step_b)
    for step in (step_a, step_b):
        if step[0] == "1-3" and tuple(step[2]) != expected_label:
            raise PhiCoherenceError("a square step does not carry its policy label")
    support_a = step_support(canonical_source, step_a)
    support_b = step_support(canonical_source, step_b)
    if not set(support_a).isdisjoint(support_b):
        raise PhiCoherenceError("an elementary square needs disjoint closed supports")

    raw = _raw_square(ring, canonical_source, step_a, step_b)
    edge_a = _edge_data(ring, canonical_source, step_a)
    tau_a = dict(zip(edge_a.raw_target.vertices, edge_a.target_tau))
    step_b_after_a = transport_step(step_b, tau_a)
    edge_b_after_a = _edge_data(ring, edge_a.target, step_b_after_a)
    edge_b = _edge_data(ring, canonical_source, step_b)
    tau_b = dict(zip(edge_b.raw_target.vertices, edge_b.target_tau))
    step_a_after_b = transport_step(step_a, tau_b)
    edge_a_after_b = _edge_data(ring, edge_b.target, step_a_after_b)
    final_key_ab = (edge_b_after_a.target.face_tuple, edge_b_after_a.target.labels)
    final_key_ba = (edge_a_after_b.target.face_tuple, edge_a_after_b.target.labels)
    if final_key_ab != final_key_ba:
        raise PhiCoherenceError("quotient square branches have different targets")

    boundary_anomalies = (
        edge_a.transition_anomaly, edge_b_after_a.transition_anomaly,
        edge_b.transition_anomaly, edge_a_after_b.transition_anomaly,
    )
    boundary_defects = (
        edge_a.move_defect, edge_b_after_a.move_defect,
        edge_b.move_defect, edge_a_after_b.move_defect,
    )
    boundary_changes = (
        edge_a.quotient_change, edge_b_after_a.quotient_change,
        edge_b.quotient_change, edge_a_after_b.quotient_change,
    )
    transition_ab = _add_payloads(
        ring, edge_a.transition_anomaly, edge_b_after_a.transition_anomaly
    )
    transition_ba = _add_payloads(
        ring, edge_b.transition_anomaly, edge_a_after_b.transition_anomaly
    )
    transition_curvature = _difference(ring, transition_ab, transition_ba)
    defect_curvature = _add_payloads(
        ring, edge_a.move_defect, edge_b_after_a.move_defect,
        _neg_payload(ring, edge_b.move_defect),
        _neg_payload(ring, edge_a_after_b.move_defect),
    )
    corrected_curvature = _add_payloads(
        ring, boundary_changes[0], boundary_changes[1],
        _neg_payload(ring, boundary_changes[2]),
        _neg_payload(ring, boundary_changes[3]),
    )
    if corrected_curvature != _zero_payload(ring):
        raise PhiCoherenceError("corrected quotient changes did not telescope")
    if _add_payloads(ring, transition_curvature, defect_curvature) != \
            _zero_payload(ring):
        raise PhiCoherenceError("transition and move curvatures must cancel")

    canonical_ab, tau_ab_tuple = canonicalize_carrier(ring, raw.final_ab)
    canonical_ba, tau_ba_tuple = canonicalize_carrier(ring, raw.final_ba)
    if (canonical_ab.face_tuple, canonical_ab.labels) != \
            (canonical_ba.face_tuple, canonical_ba.labels):
        raise PhiCoherenceError("raw endpoints lack a shared canonical target")
    tau_ab = dict(zip(raw.final_ab.vertices, tau_ab_tuple))
    tau_ba = dict(zip(raw.final_ba.vertices, tau_ba_tuple))
    interchange = dict(zip(raw.final_ab.vertices, raw.interchange))
    inverse_ab = {target: source for source, target in tau_ab.items()}
    holonomy = tuple(
        tau_ba[interchange[inverse_ab[vertex]]]
        for vertex in canonical_ab.vertices
    )
    holonomy_value, _, holonomy_flips = _decode_isomorphism(
        ring, canonical_ab, canonical_ba, holonomy
    )
    cycle_type = _cycle_type(holonomy, canonical_ab.vertices)

    lift_curvatures = []
    lift_signflips = []
    orderings = lift_orderings(canonical_source.vertices)
    final_node = _node_digest(canonical_ab.face_tuple, canonical_ab.labels)
    for ordering in orderings:
        lift, rho_tuple = renumber_lift(ring, canonical_source, ordering)
        rho = dict(zip(canonical_source.vertices, rho_tuple))
        lifted_a = transport_step(step_a, rho)
        lifted_b = transport_step(step_b, rho)
        lifted_raw = _raw_square(ring, lift, lifted_a, lifted_b)
        lifted_canonical, _ = canonicalize_carrier(ring, lifted_raw.final_ab)
        if _node_digest(lifted_canonical.face_tuple, lifted_canonical.labels) != \
                final_node:
            raise PhiCoherenceError("a source lift changed the square target")
        lift_curvatures.append(lifted_raw.discrepancy)
        lift_signflips.append(lifted_raw.signflip_faces)

    zero = _zero_payload(ring)
    shift_sets = (
        (zero, zero, zero, zero),
        (zero, boundary_anomalies[0], boundary_anomalies[2], transition_ab),
        (boundary_defects[0], boundary_defects[1],
         boundary_defects[2], boundary_defects[3]),
        (boundary_changes[0], boundary_changes[1],
         boundary_changes[2], boundary_changes[3]),
    )
    gauge_curvatures = tuple(
        _gauge_curvature(ring, boundary_anomalies, shifts)
        for shifts in shift_sets
    )
    gauge_invariant = all(value == transition_curvature
                          for value in gauge_curvatures)
    if not gauge_invariant:
        raise PhiCoherenceError("square curvature changed under a node gauge shift")

    parity_payloads = (
        transition_curvature, defect_curvature, corrected_curvature,
        raw.discrepancy, holonomy_value, *lift_curvatures,
    )
    all_even = all(_is_even(value) for value in parity_payloads)
    all_f2 = all(_is_f2_zero(ring, value) for value in parity_payloads)
    if not all_even or not all_f2:
        raise PhiCoherenceError("a square value escaped the even/F2 kernel")
    row = CommutingSquareRow(
        carrier_name=start.name, policy=policy,
        step_a=step_a, step_b=step_b,
        support_a=support_a, support_b=support_b,
        kind=f"{step_a[0]}/{step_b[0]}",
        source_node=_node_digest(canonical_source.face_tuple, canonical_source.labels),
        final_node=final_node,
        boundary_edge_nodes=(
            _node_digest(edge_a.target.face_tuple, edge_a.target.labels),
            _node_digest(edge_b_after_a.target.face_tuple,
                         edge_b_after_a.target.labels),
            _node_digest(edge_b.target.face_tuple, edge_b.target.labels),
            _node_digest(edge_a_after_b.target.face_tuple,
                         edge_a_after_b.target.labels),
        ),
        boundary_transition_anomalies=boundary_anomalies,
        boundary_move_defects=boundary_defects,
        boundary_quotient_changes=boundary_changes,
        transition_path_ab=transition_ab,
        transition_path_ba=transition_ba,
        transition_curvature=transition_curvature,
        move_defect_curvature=defect_curvature,
        corrected_curvature=corrected_curvature,
        raw_interchange=raw.interchange,
        raw_discrepancy=raw.discrepancy,
        raw_per_face_eps=raw.per_face_eps,
        raw_signflip_faces=raw.signflip_faces,
        endpoint_holonomy=holonomy,
        endpoint_holonomy_identity=all(
            vertex == image for vertex, image
            in zip(canonical_ab.vertices, holonomy)
        ),
        endpoint_holonomy_cycle_type=cycle_type,
        endpoint_holonomy_signflip_faces=holonomy_flips,
        endpoint_holonomy_value=holonomy_value,
        source_lift_orderings=orderings,
        source_lift_curvatures=tuple(lift_curvatures),
        source_lift_signflip_faces=tuple(lift_signflips),
        source_lift_invariant=len(set(lift_curvatures)) == 1,
        gauge_shift_checks=len(gauge_curvatures),
        gauge_shift_invariant=gauge_invariant,
        all_even=all_even, all_f2_zero=all_f2,
        digest="pending",
    )
    object.__setattr__(row, "digest", _digest(row._digest_input()))
    return row


@dataclass(frozen=True)
class CoherenceCensusRow:
    ring_name: str
    carrier_name: str
    policy: str
    witness_limit: int
    quotient_nodes: int
    root_edges: int
    edge_counts_by_kind: tuple
    parallel_target_groups: int
    max_parallel_edges: int
    canonical_anomaly_nonzero: int
    canonical_anomaly_values: tuple
    canonical_sign_active_edges: int
    lift_observations: int
    lift_varying_edges: int
    lift_any_nonzero_edges: int
    lift_distinct_profile: tuple
    all_edges_corrected: bool
    independent_pairs: int
    square_counts_by_kind: tuple
    boundary_anomaly_active_squares: int
    transition_curvature_nonzero: int
    move_curvature_nonzero: int
    raw_curvature_nonzero: int
    raw_sign_active_squares: int
    raw_signflip_faces: int
    corrected_curvature_nonzero: int
    endpoint_holonomy_nonidentity: int
    endpoint_holonomy_sign_active: int
    source_lift_curvature_nonzero: int
    source_lift_curvature_varying: int
    source_lift_sign_active: int
    source_lift_signflip_faces: int
    gauge_shift_checks: int
    all_gauge_invariant: bool
    all_even: bool
    all_f2_zero: bool
    edges_replayed: int
    squares_replayed: int
    witness_digests: tuple
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.ring_name, self.carrier_name, self.policy, self.witness_limit,
            self.quotient_nodes, self.root_edges, self.edge_counts_by_kind,
            self.parallel_target_groups, self.max_parallel_edges,
            self.canonical_anomaly_nonzero,
            _jsonable(self.canonical_anomaly_values),
            self.canonical_sign_active_edges, self.lift_observations,
            self.lift_varying_edges, self.lift_any_nonzero_edges,
            self.lift_distinct_profile, self.all_edges_corrected,
            self.independent_pairs, self.square_counts_by_kind,
            self.boundary_anomaly_active_squares,
            self.transition_curvature_nonzero, self.move_curvature_nonzero,
            self.raw_curvature_nonzero, self.raw_sign_active_squares,
            self.raw_signflip_faces, self.corrected_curvature_nonzero,
            self.endpoint_holonomy_nonidentity,
            self.endpoint_holonomy_sign_active,
            self.source_lift_curvature_nonzero,
            self.source_lift_curvature_varying,
            self.source_lift_sign_active, self.source_lift_signflip_faces,
            self.gauge_shift_checks,
            self.all_gauge_invariant, self.all_even, self.all_f2_zero,
            self.edges_replayed, self.squares_replayed,
            self.witness_digests,
        )

    def verifies(self, ring, carrier: pm.CupCarrier) -> bool:
        if self.digest != _digest(self._digest_input()):
            return False
        try:
            row = classify_coherence(
                ring, carrier, self.policy, witness_limit=self.witness_limit
            )
        except (PhiCoherenceError, mg.PhiMovegraphError, pz.PhiZError, pm.PhiMError):
            return False
        return row.digest == self.digest


def classify_coherence(ring, carrier: pm.CupCarrier, policy: str,
                       witness_limit: int = 8) -> CoherenceCensusRow:
    """All rooted quotient edges and support-disjoint elementary squares."""
    mg._require_ring(ring)
    mg._require_atom_labels(ring, carrier)
    mg.policy_element(ring, policy)
    if witness_limit < 0:
        raise PhiCoherenceError("witness limit must be nonnegative")
    source, _ = canonicalize_carrier(ring, carrier)
    steps = tuple(step for step, _ in mg.enumerate_steps(ring, source, policy))
    edges = [measure_quotient_edge(ring, carrier, policy, step) for step in steps]
    edge_kinds = {}
    targets = {}
    anomaly_values = {}
    anomaly_nonzero = 0
    sign_active = 0
    lift_observations = 0
    lift_varying = 0
    lift_any_nonzero = 0
    distinct_profile = {}
    all_corrected = True
    witnesses = []
    for edge in edges:
        edge_kinds[edge.step[0]] = edge_kinds.get(edge.step[0], 0) + 1
        targets.setdefault(edge.target_node, []).append(edge)
        anomaly_values[edge.transition_anomaly] = \
            anomaly_values.get(edge.transition_anomaly, 0) + 1
        anomaly_nonzero += edge.transition_anomaly != _zero_payload(ring)
        sign_active += edge.signflip_faces > 0
        lift_observations += len(edge.lift_transition_values)
        lift_varying += edge.lift_varying
        lift_any_nonzero += edge.lift_any_nonzero
        distinct_profile[edge.lift_distinct_values] = \
            distinct_profile.get(edge.lift_distinct_values, 0) + 1
        all_corrected = all_corrected and edge.all_lifts_corrected
        if (edge.transition_anomaly != _zero_payload(ring) or edge.lift_varying) \
                and len(witnesses) < witness_limit:
            witnesses.append(edge.digest)
    parallel_groups = sum(len(group) > 1 for group in targets.values())
    max_parallel = max((len(group) for group in targets.values()), default=0)

    pairs = []
    for step_a, step_b in combinations(steps, 2):
        if independent_steps(source, step_a, step_b):
            pairs.append((step_a, step_b))
    squares = [
        measure_commuting_square(ring, carrier, policy, step_a, step_b)
        for step_a, step_b in pairs
    ]
    square_kinds = {}
    boundary_active = 0
    transition_nonzero = 0
    move_nonzero = 0
    raw_nonzero = 0
    raw_sign_active = 0
    raw_signflips = 0
    corrected_nonzero = 0
    holonomy_nonidentity = 0
    holonomy_sign_active = 0
    lift_nonzero = 0
    lift_varying_squares = 0
    lift_sign_active = 0
    lift_signflips = 0
    gauge_checks = 0
    all_gauge = True
    all_even = True
    all_f2 = True
    for square in squares:
        square_kinds[square.kind] = square_kinds.get(square.kind, 0) + 1
        boundary_active += any(
            value != _zero_payload(ring)
            for value in square.boundary_transition_anomalies
        )
        transition_nonzero += square.transition_curvature != _zero_payload(ring)
        move_nonzero += square.move_defect_curvature != _zero_payload(ring)
        raw_nonzero += square.raw_discrepancy != _zero_payload(ring)
        raw_sign_active += square.raw_signflip_faces > 0
        raw_signflips += square.raw_signflip_faces
        corrected_nonzero += square.corrected_curvature != _zero_payload(ring)
        holonomy_nonidentity += not square.endpoint_holonomy_identity
        holonomy_sign_active += square.endpoint_holonomy_signflip_faces > 0
        lift_nonzero += any(
            value != _zero_payload(ring) for value in square.source_lift_curvatures
        )
        lift_varying_squares += not square.source_lift_invariant
        lift_sign_active += any(square.source_lift_signflip_faces)
        lift_signflips += sum(square.source_lift_signflip_faces)
        gauge_checks += square.gauge_shift_checks
        all_gauge = all_gauge and square.gauge_shift_invariant
        all_even = all_even and square.all_even
        all_f2 = all_f2 and square.all_f2_zero
        if any((square.transition_curvature != _zero_payload(ring),
                not square.endpoint_holonomy_identity,
                not square.source_lift_invariant)) and \
                len(witnesses) < witness_limit:
            witnesses.append(square.digest)

    # Every row is small enough for a complete replay.  This is deliberately
    # redundant: it tests the public sealed constructors, not cached internals.
    for edge in edges:
        if not edge.verifies(ring, carrier):
            raise PhiCoherenceError("a quotient edge failed complete replay")
    for square in squares:
        if not square.verifies(ring, carrier):
            raise PhiCoherenceError("an elementary square failed complete replay")
    if not all_corrected or not all_gauge or not all_even or not all_f2:
        raise PhiCoherenceError("a coherence census screen failed")
    result = CoherenceCensusRow(
        ring_name=ring.name, carrier_name=carrier.name, policy=policy,
        witness_limit=witness_limit,
        quotient_nodes=1 + len(targets), root_edges=len(edges),
        edge_counts_by_kind=tuple(sorted(edge_kinds.items())),
        parallel_target_groups=parallel_groups,
        max_parallel_edges=max_parallel,
        canonical_anomaly_nonzero=anomaly_nonzero,
        canonical_anomaly_values=tuple(sorted(
            anomaly_values.items(), key=lambda item: item[0]
        )),
        canonical_sign_active_edges=sign_active,
        lift_observations=lift_observations,
        lift_varying_edges=lift_varying,
        lift_any_nonzero_edges=lift_any_nonzero,
        lift_distinct_profile=tuple(sorted(distinct_profile.items())),
        all_edges_corrected=all_corrected,
        independent_pairs=len(pairs),
        square_counts_by_kind=tuple(sorted(square_kinds.items())),
        boundary_anomaly_active_squares=boundary_active,
        transition_curvature_nonzero=transition_nonzero,
        move_curvature_nonzero=move_nonzero,
        raw_curvature_nonzero=raw_nonzero,
        raw_sign_active_squares=raw_sign_active,
        raw_signflip_faces=raw_signflips,
        corrected_curvature_nonzero=corrected_nonzero,
        endpoint_holonomy_nonidentity=holonomy_nonidentity,
        endpoint_holonomy_sign_active=holonomy_sign_active,
        source_lift_curvature_nonzero=lift_nonzero,
        source_lift_curvature_varying=lift_varying_squares,
        source_lift_sign_active=lift_sign_active,
        source_lift_signflip_faces=lift_signflips,
        gauge_shift_checks=gauge_checks,
        all_gauge_invariant=all_gauge,
        all_even=all_even, all_f2_zero=all_f2,
        edges_replayed=len(edges), squares_replayed=len(squares),
        witness_digests=tuple(witnesses), digest="pending",
    )
    object.__setattr__(result, "digest", _digest(result._digest_input()))
    return result


def coherence_table(witness_limit: int = 8) -> dict:
    """The ten rooted frozen carrier/policy quotient-coherence rows."""
    ring = pz.torus_ring_z()
    rows = []
    for carrier in mg.movegraph_fixtures(ring):
        for policy in ("inert", "letter"):
            rows.append(classify_coherence(
                ring, carrier, policy, witness_limit=witness_limit
            ))
    summary = {
        "ring": ring.name,
        "complex": "rooted canonical quotient with support-disjoint squares",
        "rows": [
            {
                "carrier": row.carrier_name, "policy": row.policy,
                "witness_limit": row.witness_limit,
                "quotient_nodes": row.quotient_nodes,
                "root_edges": row.root_edges,
                "edge_counts_by_kind": row.edge_counts_by_kind,
                "parallel_target_groups": row.parallel_target_groups,
                "max_parallel_edges": row.max_parallel_edges,
                "canonical_anomaly_nonzero": row.canonical_anomaly_nonzero,
                "canonical_anomaly_values": row.canonical_anomaly_values,
                "canonical_sign_active_edges": row.canonical_sign_active_edges,
                "lift_observations": row.lift_observations,
                "lift_varying_edges": row.lift_varying_edges,
                "lift_any_nonzero_edges": row.lift_any_nonzero_edges,
                "lift_distinct_profile": row.lift_distinct_profile,
                "all_edges_corrected": row.all_edges_corrected,
                "independent_pairs": row.independent_pairs,
                "square_counts_by_kind": row.square_counts_by_kind,
                "boundary_anomaly_active_squares":
                    row.boundary_anomaly_active_squares,
                "transition_curvature_nonzero":
                    row.transition_curvature_nonzero,
                "move_curvature_nonzero": row.move_curvature_nonzero,
                "raw_curvature_nonzero": row.raw_curvature_nonzero,
                "raw_sign_active_squares": row.raw_sign_active_squares,
                "raw_signflip_faces": row.raw_signflip_faces,
                "corrected_curvature_nonzero":
                    row.corrected_curvature_nonzero,
                "endpoint_holonomy_nonidentity":
                    row.endpoint_holonomy_nonidentity,
                "endpoint_holonomy_sign_active":
                    row.endpoint_holonomy_sign_active,
                "source_lift_curvature_nonzero":
                    row.source_lift_curvature_nonzero,
                "source_lift_curvature_varying":
                    row.source_lift_curvature_varying,
                "source_lift_sign_active": row.source_lift_sign_active,
                "source_lift_signflip_faces":
                    row.source_lift_signflip_faces,
                "gauge_shift_checks": row.gauge_shift_checks,
                "all_gauge_invariant": row.all_gauge_invariant,
                "all_even": row.all_even,
                "all_f2_zero": row.all_f2_zero,
                "edges_replayed": row.edges_replayed,
                "squares_replayed": row.squares_replayed,
                "digest": row.digest,
            }
            for row in rows
        ],
    }
    summary["digest"] = _digest(summary)
    return summary
