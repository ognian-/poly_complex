"""Overlapping critical-pair coherence on the mesh quotient (Work 2-26).

Work 2-25 constructed the support-disjoint elementary squares.  This module
handles the next rooted slice: pairs of distinct legal root moves whose
closed supports OVERLAP.  No square, pentagon, or hexagon is assumed.  After
each first move every legal one-step continuation is enumerated.  A pair of
continuations is admitted as a residual diamond exactly when

* its old-vertex support is the surviving closed support of the opposite
  root move;
* any additional support vertices were born on that first branch; and
* the two raw endpoints are canonically equal as labeled meshes.

The endpoint isomorphism is explicit and independent of ``Phi``.  Among all
label-preserving endpoint isomorphisms, choose one maximizing preservation
of old-vertex and move-birth provenance, with a lexicographic tie-break.

Every admitted diamond receives the Work-2-25 transition/move/corrected
curvature, raw endpoint decode, endpoint permutation holonomy, four node
gauge shifts, and six transported source-numbering attacks.  A fixed
diamond's transition curvature is invariant under node 0-cochain shifts,
but source renumbering can transport a residual through a different
parallel quotient edge.  The two notions are therefore recorded separately.

Scope is rooted depth two at the five frozen carriers under both frozen
policies.  Longer resolutions, unresolved overlaps, higher coherence, and
all-numbering invariance are outside this constructor.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations

from apoly import phi_m as pm
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_z as pz


class PhiCriticalCoherenceError(ValueError):
    """Fail-closed guard for the rooted overlapping critical-pair slice."""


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


def _zero(ring) -> tuple:
    return coh._zero_payload(ring)


def _node(carrier: pm.CupCarrier) -> str:
    return coh._node_digest(carrier.face_tuple, carrier.labels)


def _step_key(step) -> str:
    return json.dumps(step, sort_keys=True, default=list)


def _canonicalize_fast(ring, carrier: pm.CupCarrier):
    """Work-2-25 canonicalization with the frozen memoized form cache."""
    key, _ = mg._canonical_form_memo(carrier.face_tuple, carrier.labels)
    faces, labels = key
    canonical = pm.CupCarrier(
        ring, carrier.name + " (canonical)", tuple(range(len(labels))),
        tuple(faces), tuple(labels), carrier.closed,
    )
    tau = mg.transporting_renumbering(
        carrier.face_tuple, carrier.labels,
        canonical.face_tuple, canonical.labels,
    )
    if len(set(tau)) != len(tau):
        raise PhiCriticalCoherenceError(
            "memoized canonicalization did not return a bijection"
        )
    return canonical, tuple(tau)


def _edge_data(ring, canonical_source, step):
    """Work-2-25 edge measurement with memoized canonicality checks."""
    if (canonical_source.face_tuple, canonical_source.labels) != \
            mg._canonical_key_memo(
                canonical_source.face_tuple, canonical_source.labels
            ) or canonical_source.vertices != tuple(
                range(len(canonical_source.vertices))
            ):
        raise PhiCriticalCoherenceError(
            "a critical quotient edge must start at a canonical node"
        )
    raw_target, certificate = mg._apply_step(ring, canonical_source, step)
    target, tau = _canonicalize_fast(ring, raw_target)
    decoded, eps_entries, flips = coh._decode_isomorphism(
        ring, raw_target, target, tau
    )
    transition = coh._difference(
        ring, ring.payload(target.phi_m()), ring.payload(raw_target.phi_m())
    )
    if decoded != transition:
        raise PhiCriticalCoherenceError("memoized edge decode mismatch")
    quotient_change = coh._difference(
        ring, ring.payload(target.phi_m()),
        ring.payload(canonical_source.phi_m()),
    )
    move_defect = tuple(certificate.defect)
    if coh._add_payloads(ring, move_defect, transition) != quotient_change:
        raise PhiCriticalCoherenceError(
            "memoized edge lost the corrected quotient identity"
        )
    if not coh._is_even(transition) or not coh._is_f2_zero(ring, transition):
        raise PhiCriticalCoherenceError(
            "memoized edge escaped the even/F2 kernel"
        )
    return coh._EdgeData(
        source=canonical_source, raw_target=raw_target, target=target,
        target_tau=tuple(tau), certificate=certificate,
        move_defect=move_defect, transition_anomaly=transition,
        quotient_change=quotient_change, per_face_eps=eps_entries,
        signflip_faces=flips,
    )


def _require_policy_step(ring, policy: str, step) -> None:
    if step[0] not in ("1-3", "2-2", "3-1"):
        raise PhiCriticalCoherenceError(f"unknown residual step {step[0]!r}")
    if step[0] == "1-3":
        expected = tuple(ring.payload(mg.policy_element(ring, policy)))
        if tuple(step[2]) != expected:
            raise PhiCriticalCoherenceError(
                "a critical-pair step does not carry its declared policy"
            )


@dataclass(frozen=True)
class ResidualFootprint:
    """Birth-aware certificate that a continuation is a residual."""

    residual_support: tuple
    actual_old_support: tuple
    expected_old_support: tuple
    born_support: tuple
    first_move_births: tuple
    critical_union: tuple
    certified: bool


def residual_footprint(source: pm.CupCarrier, after_first: pm.CupCarrier,
                       opposite_support, residual) -> ResidualFootprint:
    """Certify the exact old/born support rule for one residual branch."""
    try:
        support = set(coh.step_support(after_first, residual))
    except (coh.PhiCoherenceError, mg.PhiMovegraphError,
            pz.PhiZError, pm.PhiMError) as exc:
        raise PhiCriticalCoherenceError("a residual step must be legal") from exc
    old = set(source.vertices)
    after_vertices = set(after_first.vertices)
    opposite = set(opposite_support)
    births = after_vertices - old
    actual_old = support & old
    expected_old = opposite & after_vertices
    born_support = support - old
    critical_union = opposite | actual_old
    certified = actual_old == expected_old and born_support <= births
    return ResidualFootprint(
        residual_support=tuple(sorted(support)),
        actual_old_support=tuple(sorted(actual_old)),
        expected_old_support=tuple(sorted(expected_old)),
        born_support=tuple(sorted(born_support)),
        first_move_births=tuple(sorted(births)),
        critical_union=tuple(sorted(critical_union)),
        certified=certified,
    )


def _strict_residual_footprint(source, after_first, support_first,
                               support_other, residual) -> ResidualFootprint:
    footprint = residual_footprint(
        source, after_first, support_other, residual
    )
    allowed = set(support_first) | set(support_other) \
        | set(footprint.first_move_births)
    certified = footprint.certified \
        and set(footprint.residual_support) <= allowed
    return ResidualFootprint(
        residual_support=footprint.residual_support,
        actual_old_support=footprint.actual_old_support,
        expected_old_support=footprint.expected_old_support,
        born_support=footprint.born_support,
        first_move_births=footprint.first_move_births,
        critical_union=tuple(sorted(set(support_first) | set(support_other))),
        certified=certified,
    )


@dataclass(frozen=True)
class _Continuation:
    residual: tuple
    final: pm.CupCarrier
    final_key: tuple
    footprint: ResidualFootprint


def _continuations(ring, source, policy, first, support_first,
                   opposite_support):
    after_first, _ = mg._apply_step(ring, source, first)
    rows = []
    for residual, _ in mg.enumerate_steps(ring, after_first, policy):
        footprint = _strict_residual_footprint(
            source, after_first, support_first, opposite_support, residual
        )
        if not footprint.certified:
            continue
        final, _ = mg._apply_step(ring, after_first, residual)
        rows.append(_Continuation(
            residual=tuple(residual), final=final,
            final_key=mg._canonical_key_memo(
                final.face_tuple, final.labels
            ),
            footprint=footprint,
        ))
    return after_first, tuple(rows)


def _resolution_candidates(ring, source, policy, step_a, step_b):
    support_a = coh.step_support(source, step_a)
    support_b = coh.step_support(source, step_b)
    if set(support_a).isdisjoint(support_b):
        raise PhiCriticalCoherenceError(
            "a critical pair needs overlapping closed supports"
        )
    after_a, branch_a = _continuations(
        ring, source, policy, step_a, support_a, support_b
    )
    after_b, branch_b = _continuations(
        ring, source, policy, step_b, support_b, support_a
    )
    by_a = {}
    by_b = {}
    for item in branch_a:
        by_a.setdefault(item.final_key, []).append(item)
    for item in branch_b:
        by_b.setdefault(item.final_key, []).append(item)
    candidates = []
    for key in sorted(set(by_a) & set(by_b), key=str):
        for item_a in by_a[key]:
            for item_b in by_b[key]:
                candidates.append((
                    item_a.residual, item_b.residual,
                    item_a.footprint, item_b.footprint,
                ))
    candidates.sort(key=lambda item: (_step_key(item[0]), _step_key(item[1])))
    return after_a, after_b, tuple(candidates)


def critical_specs(ring, carrier: pm.CupCarrier, policy: str):
    """All admitted rooted overlapping diamonds, with pair census data."""
    mg._require_ring(ring)
    mg._require_atom_labels(ring, carrier)
    mg.policy_element(ring, policy)
    source, _ = _canonicalize_fast(ring, carrier)
    steps = tuple(step for step, _ in mg.enumerate_steps(ring, source, policy))
    old = set(source.vertices)
    branch_inventory = {}
    for first in steps:
        after, _ = mg._apply_step(ring, source, first)
        births = set(after.vertices) - old
        continuations = []
        for residual, _ in mg.enumerate_steps(ring, after, policy):
            support = set(coh.step_support(after, residual))
            final, _ = mg._apply_step(ring, after, residual)
            continuations.append((
                tuple(residual), support, births,
                mg._canonical_key_memo(final.face_tuple, final.labels),
            ))
        branch_inventory[tuple(first)] = (after, tuple(continuations))
    specs = []
    overlapping = []
    resolved = []
    pair_kinds = {}
    resolved_kinds = {}
    resolution_counts = {}
    for step_a, step_b in combinations(steps, 2):
        support_a = coh.step_support(source, step_a)
        support_b = coh.step_support(source, step_b)
        if set(support_a).isdisjoint(support_b):
            continue
        pair = (tuple(step_a), tuple(step_b))
        overlapping.append(pair)
        pair_kind = f"{step_a[0]}/{step_b[0]}"
        pair_kinds[pair_kind] = pair_kinds.get(pair_kind, 0) + 1
        after_a, branch_a = branch_inventory[tuple(step_a)]
        after_b, branch_b = branch_inventory[tuple(step_b)]
        by_a = {}
        by_b = {}
        for residual, support, births, endpoint in branch_a:
            actual_old = support & old
            expected_old = set(support_b) & set(after_a.vertices)
            allowed = set(support_a) | set(support_b) | births
            if actual_old == expected_old and support - old <= births \
                    and support <= allowed:
                by_a.setdefault(endpoint, []).append(residual)
        for residual, support, births, endpoint in branch_b:
            actual_old = support & old
            expected_old = set(support_a) & set(after_b.vertices)
            allowed = set(support_a) | set(support_b) | births
            if actual_old == expected_old and support - old <= births \
                    and support <= allowed:
                by_b.setdefault(endpoint, []).append(residual)
        candidates = []
        for endpoint in sorted(set(by_a) & set(by_b), key=str):
            for residual_a in by_a[endpoint]:
                for residual_b in by_b[endpoint]:
                    candidates.append((residual_a, residual_b))
        candidates.sort(key=lambda item: (
            _step_key(item[0]), _step_key(item[1])
        ))
        resolution_counts[pair] = len(candidates)
        if candidates:
            resolved.append(pair)
            resolved_kinds[pair_kind] = resolved_kinds.get(pair_kind, 0) + 1
        for residual_a, residual_b in candidates:
            specs.append((pair[0], pair[1], residual_a, residual_b))
    return {
        "source": source,
        "steps": steps,
        "overlapping_pairs": tuple(overlapping),
        "resolved_pairs": tuple(resolved),
        "pair_kinds": tuple(sorted(pair_kinds.items())),
        "resolved_pair_kinds": tuple(sorted(resolved_kinds.items())),
        "resolution_counts": tuple(
            (pair, resolution_counts[pair]) for pair in overlapping
        ),
        "specs": tuple(specs),
    }


def _vertex_provenance(source, after_first, final, first_token,
                       residual_token):
    old = set(source.vertices)
    born_first = set(after_first.vertices) - old
    born_residual = set(final.vertices) - set(after_first.vertices)
    provenance = {}
    for vertex in final.vertices:
        if vertex in old:
            provenance[vertex] = ("old", vertex)
        elif vertex in born_first:
            provenance[vertex] = ("move", first_token)
        elif vertex in born_residual:
            provenance[vertex] = ("move", residual_token)
        else:
            raise PhiCriticalCoherenceError(
                "a final vertex lacks old/birth provenance"
            )
    return provenance


_CANONICAL_AUTOMORPHISM_CACHE = {}


def _transported_automorphisms(carrier):
    """All automorphisms, cached on the canonical mesh then transported."""
    key, _ = mg._canonical_form_memo(carrier.face_tuple, carrier.labels)
    faces, labels = key
    vertices = tuple(range(len(labels)))
    if key not in _CANONICAL_AUTOMORPHISM_CACHE:
        _CANONICAL_AUTOMORPHISM_CACHE[key] = (vertices,) + \
            mg.automorphism_maps(faces, labels, limit=200000)
    canonical_automorphisms = _CANONICAL_AUTOMORPHISM_CACHE[key]
    canonical = pm.CupCarrier(
        carrier.algebra, carrier.name + " (automorphism canonical)",
        vertices, faces, labels, carrier.closed,
    )
    tau_tuple = mg.transporting_renumbering(
        carrier.face_tuple, carrier.labels,
        canonical.face_tuple, canonical.labels,
    )
    tau = dict(zip(carrier.vertices, tau_tuple))
    inverse = {target: source for source, target in tau.items()}
    transported = []
    for automorphism in canonical_automorphisms:
        auto = dict(zip(vertices, automorphism))
        transported.append(tuple(
            inverse[auto[tau[vertex]]] for vertex in carrier.vertices
        ))
    return tuple(transported)


def provenance_endpoint_isomorphism(source, after_a, final_ab,
                                    after_b, final_ba):
    """Choose a deterministic endpoint isomorphism without consulting Phi."""
    try:
        base_tuple = mg.transporting_renumbering(
            final_ab.face_tuple, final_ab.labels,
            final_ba.face_tuple, final_ba.labels,
        )
    except mg.PhiMovegraphError as exc:
        raise PhiCriticalCoherenceError(
            "residual branches lack a common endpoint class"
        ) from exc
    vertices_ab = tuple(final_ab.vertices)
    vertices_ba = tuple(final_ba.vertices)
    base = dict(zip(vertices_ab, base_tuple))
    provenance_ab = _vertex_provenance(
        source, after_a, final_ab, "A", "B"
    )
    provenance_ba = _vertex_provenance(
        source, after_b, final_ba, "B", "A"
    )
    automorphisms = _transported_automorphisms(final_ba)
    candidates = []
    for automorphism in automorphisms:
        auto = dict(zip(vertices_ba, automorphism))
        mapping = tuple(auto[base[vertex]] for vertex in vertices_ab)
        table = dict(zip(vertices_ab, mapping))
        preserved = sum(
            provenance_ab[vertex] == provenance_ba[table[vertex]]
            for vertex in vertices_ab
        )
        old_fixed = sum(
            provenance_ab[vertex][0] == "old"
            and provenance_ab[vertex] == provenance_ba[table[vertex]]
            for vertex in vertices_ab
        )
        birth_matched = sum(
            provenance_ab[vertex][0] == "move"
            and provenance_ab[vertex] == provenance_ba[table[vertex]]
            for vertex in vertices_ab
        )
        candidates.append(((preserved, old_fixed, birth_matched), mapping))
    if not candidates:
        raise PhiCriticalCoherenceError("no endpoint isomorphism candidate")
    best_score = max(score for score, _ in candidates)
    best_mapping = min(mapping for score, mapping in candidates
                       if score == best_score)
    coh._decode_isomorphism(ring=source.algebra, source=final_ab,
                            target=final_ba, mapping=best_mapping)
    return best_mapping, best_score, len(candidates)


def _extend_birth_transport(ring, source, after, lift, after_lift, rho):
    """Extend a source renumbering over the unique births of a first move."""
    old = set(source.vertices)
    rho_table = dict(rho)
    mapping = {
        vertex: rho_table[vertex]
        for vertex in after.vertices if vertex in old
    }
    births = sorted(set(after.vertices) - old)
    lift_births = sorted(set(after_lift.vertices) - set(lift.vertices))
    if len(births) != len(lift_births):
        raise PhiCriticalCoherenceError(
            "transported first moves have different birth counts"
        )
    mapping.update(zip(births, lift_births))
    tuple_map = tuple(mapping[vertex] for vertex in after.vertices)
    coh._decode_isomorphism(ring, after, after_lift, tuple_map)
    return mapping


def _lift_first_edge(ring, canonical_source, lift, after_lift,
                     certificate):
    target, tau = _canonicalize_fast(ring, after_lift)
    source_correction = coh._difference(
        ring, ring.payload(canonical_source.phi_m()),
        ring.payload(lift.phi_m()),
    )
    target_correction = coh._difference(
        ring, ring.payload(target.phi_m()), ring.payload(after_lift.phi_m())
    )
    transition = coh._difference(ring, target_correction, source_correction)
    quotient_change = coh._difference(
        ring, ring.payload(target.phi_m()),
        ring.payload(canonical_source.phi_m()),
    )
    if coh._add_payloads(ring, certificate.defect, transition) != quotient_change:
        raise PhiCriticalCoherenceError(
            "a lifted first edge failed its corrected quotient identity"
        )
    return target, tuple(tau), tuple(certificate.defect), transition, quotient_change


@dataclass(frozen=True)
class _LiftDiamond:
    transition_curvature: tuple
    move_curvature: tuple
    corrected_curvature: tuple
    raw_discrepancy: tuple
    raw_signflip_faces: int
    holonomy_cycle_type: tuple
    holonomy_value: tuple
    holonomy_signflip_faces: int
    final_node: str


def _measure_lift(ring, source, policy, step_a, step_b,
                  residual_a, residual_b, after_a, after_b, ordering):
    lift, rho_tuple = coh.renumber_lift(ring, source, ordering)
    rho = dict(zip(source.vertices, rho_tuple))
    lifted_a = coh.transport_step(step_a, rho)
    lifted_b = coh.transport_step(step_b, rho)
    lifted_after_a, certificate_a = mg._apply_step(ring, lift, lifted_a)
    lifted_after_b, certificate_b = mg._apply_step(ring, lift, lifted_b)
    map_a = _extend_birth_transport(
        ring, source, after_a, lift, lifted_after_a, rho
    )
    map_b = _extend_birth_transport(
        ring, source, after_b, lift, lifted_after_b, rho
    )
    lifted_residual_a = coh.transport_step(residual_a, map_a)
    lifted_residual_b = coh.transport_step(residual_b, map_b)
    lifted_support_a = coh.step_support(lift, lifted_a)
    lifted_support_b = coh.step_support(lift, lifted_b)
    footprint_a = _strict_residual_footprint(
        lift, lifted_after_a, lifted_support_a, lifted_support_b,
        lifted_residual_a,
    )
    footprint_b = _strict_residual_footprint(
        lift, lifted_after_b, lifted_support_b, lifted_support_a,
        lifted_residual_b,
    )
    if not footprint_a.certified or not footprint_b.certified:
        raise PhiCriticalCoherenceError(
            "a numbered lift lost its residual-footprint certificate"
        )
    final_ab, certificate_residual_a = mg._apply_step(
        ring, lifted_after_a, lifted_residual_a
    )
    final_ba, certificate_residual_b = mg._apply_step(
        ring, lifted_after_b, lifted_residual_b
    )
    endpoint_map, _, _ = provenance_endpoint_isomorphism(
        lift, lifted_after_a, final_ab, lifted_after_b, final_ba
    )
    raw_discrepancy, _, raw_flips = coh._decode_isomorphism(
        ring, final_ab, final_ba, endpoint_map
    )

    canonical_a, tau_a, defect_a, transition_a, change_a = \
        _lift_first_edge(
            ring, source, lift, lifted_after_a, certificate_a
        )
    canonical_b, tau_b, defect_b, transition_b, change_b = \
        _lift_first_edge(
            ring, source, lift, lifted_after_b, certificate_b
        )
    canonical_residual_a = coh.transport_step(
        lifted_residual_a,
        dict(zip(lifted_after_a.vertices, tau_a)),
    )
    canonical_residual_b = coh.transport_step(
        lifted_residual_b,
        dict(zip(lifted_after_b.vertices, tau_b)),
    )
    edge_residual_a = _edge_data(
        ring, canonical_a, canonical_residual_a
    )
    edge_residual_b = _edge_data(
        ring, canonical_b, canonical_residual_b
    )
    if (edge_residual_a.target.face_tuple, edge_residual_a.target.labels) != \
            (edge_residual_b.target.face_tuple, edge_residual_b.target.labels):
        raise PhiCriticalCoherenceError(
            "a numbered lift changed the quotient diamond endpoint"
        )
    transition_curvature = coh._add_payloads(
        ring, transition_a, edge_residual_a.transition_anomaly,
        coh._neg_payload(ring, transition_b),
        coh._neg_payload(ring, edge_residual_b.transition_anomaly),
    )
    move_curvature = coh._add_payloads(
        ring, defect_a, edge_residual_a.move_defect,
        coh._neg_payload(ring, defect_b),
        coh._neg_payload(ring, edge_residual_b.move_defect),
    )
    corrected_curvature = coh._add_payloads(
        ring, change_a, edge_residual_a.quotient_change,
        coh._neg_payload(ring, change_b),
        coh._neg_payload(ring, edge_residual_b.quotient_change),
    )
    if corrected_curvature != _zero(ring) or coh._add_payloads(
            ring, transition_curvature, move_curvature) != _zero(ring):
        raise PhiCriticalCoherenceError(
            "a numbered lift lost curvature cancellation"
        )

    canonical_ab, tau_ab = _canonicalize_fast(ring, final_ab)
    canonical_ba, tau_ba = _canonicalize_fast(ring, final_ba)
    map_ab = dict(zip(final_ab.vertices, tau_ab))
    map_ba = dict(zip(final_ba.vertices, tau_ba))
    explicit = dict(zip(final_ab.vertices, endpoint_map))
    inverse_ab = {target: original for original, target in map_ab.items()}
    holonomy = tuple(
        map_ba[explicit[inverse_ab[vertex]]]
        for vertex in canonical_ab.vertices
    )
    holonomy_value, _, holonomy_flips = coh._decode_isomorphism(
        ring, canonical_ab, canonical_ba, holonomy
    )
    values = (
        transition_curvature, move_curvature, corrected_curvature,
        raw_discrepancy, holonomy_value,
    )
    if not all(coh._is_even(value) and coh._is_f2_zero(ring, value)
               for value in values):
        raise PhiCriticalCoherenceError(
            "a numbered critical diamond escaped the even/F2 kernel"
        )
    return _LiftDiamond(
        transition_curvature=transition_curvature,
        move_curvature=move_curvature,
        corrected_curvature=corrected_curvature,
        raw_discrepancy=raw_discrepancy,
        raw_signflip_faces=raw_flips,
        holonomy_cycle_type=coh._cycle_type(
            holonomy, canonical_ab.vertices
        ),
        holonomy_value=holonomy_value,
        holonomy_signflip_faces=holonomy_flips,
        final_node=_node(canonical_ab),
    )


@dataclass(frozen=True)
class CriticalDiamondRow:
    carrier_name: str
    policy: str
    step_a: tuple
    step_b: tuple
    residual_a: tuple
    residual_b: tuple
    kind: str
    support_a: tuple
    support_b: tuple
    residual_footprint_a: tuple
    residual_footprint_b: tuple
    residual_old_a: tuple
    residual_old_b: tuple
    residual_born_a: tuple
    residual_born_b: tuple
    source_node: str
    final_node: str
    boundary_transition_anomalies: tuple
    boundary_move_defects: tuple
    boundary_quotient_changes: tuple
    transition_curvature: tuple
    move_curvature: tuple
    corrected_curvature: tuple
    raw_defect_curvature: tuple
    endpoint_isomorphism: tuple
    endpoint_provenance_score: tuple
    endpoint_isomorphism_choices: int
    raw_discrepancy: tuple
    raw_per_face_eps: tuple
    raw_signflip_faces: int
    endpoint_holonomy: tuple
    endpoint_holonomy_identity: bool
    endpoint_holonomy_cycle_type: tuple
    endpoint_holonomy_value: tuple
    endpoint_holonomy_signflip_faces: int
    source_lift_orderings: tuple
    source_lift_transition_curvatures: tuple
    source_lift_move_curvatures: tuple
    source_lift_raw_discrepancies: tuple
    source_lift_raw_signflip_faces: tuple
    source_lift_holonomy_cycle_types: tuple
    source_lift_holonomy_values: tuple
    source_lift_holonomy_signflip_faces: tuple
    source_lift_curvature_invariant: bool
    source_lift_curvature_ever_nonzero: bool
    source_lift_curvature_stable_nonzero: bool
    source_lift_holonomy_cycle_invariant: bool
    gauge_shift_checks: int
    gauge_shift_invariant: bool
    all_even: bool
    all_f2_zero: bool
    digest: str

    def _digest_input(self):
        return (
            self.carrier_name, self.policy,
            _jsonable(self.step_a), _jsonable(self.step_b),
            _jsonable(self.residual_a), _jsonable(self.residual_b), self.kind,
            self.support_a, self.support_b,
            self.residual_footprint_a, self.residual_footprint_b,
            self.residual_old_a, self.residual_old_b,
            self.residual_born_a, self.residual_born_b,
            self.source_node, self.final_node,
            _jsonable(self.boundary_transition_anomalies),
            _jsonable(self.boundary_move_defects),
            _jsonable(self.boundary_quotient_changes),
            _jsonable(self.transition_curvature),
            _jsonable(self.move_curvature),
            _jsonable(self.corrected_curvature),
            _jsonable(self.raw_defect_curvature),
            self.endpoint_isomorphism, self.endpoint_provenance_score,
            self.endpoint_isomorphism_choices,
            _jsonable(self.raw_discrepancy), self.raw_per_face_eps,
            self.raw_signflip_faces, self.endpoint_holonomy,
            self.endpoint_holonomy_identity,
            self.endpoint_holonomy_cycle_type,
            _jsonable(self.endpoint_holonomy_value),
            self.endpoint_holonomy_signflip_faces,
            self.source_lift_orderings,
            _jsonable(self.source_lift_transition_curvatures),
            _jsonable(self.source_lift_move_curvatures),
            _jsonable(self.source_lift_raw_discrepancies),
            self.source_lift_raw_signflip_faces,
            self.source_lift_holonomy_cycle_types,
            _jsonable(self.source_lift_holonomy_values),
            self.source_lift_holonomy_signflip_faces,
            self.source_lift_curvature_invariant,
            self.source_lift_curvature_ever_nonzero,
            self.source_lift_curvature_stable_nonzero,
            self.source_lift_holonomy_cycle_invariant,
            self.gauge_shift_checks, self.gauge_shift_invariant,
            self.all_even, self.all_f2_zero,
        )

    def verifies(self, ring, start: pm.CupCarrier) -> bool:
        if self.digest != _digest(self._digest_input()):
            return False
        try:
            replay = measure_critical_diamond(
                ring, start, self.policy, self.step_a, self.step_b,
                self.residual_a, self.residual_b,
            )
        except (PhiCriticalCoherenceError, coh.PhiCoherenceError,
                mg.PhiMovegraphError, pz.PhiZError, pm.PhiMError):
            return False
        return replay.digest == self.digest


def measure_critical_diamond(ring, start: pm.CupCarrier, policy: str,
                             step_a, step_b, residual_a,
                             residual_b) -> CriticalDiamondRow:
    """Measure one explicitly supplied birth-certified overlap diamond."""
    mg._require_ring(ring)
    mg._require_atom_labels(ring, start)
    mg.policy_element(ring, policy)
    source, _ = _canonicalize_fast(ring, start)
    step_a = tuple(step_a)
    step_b = tuple(step_b)
    residual_a = tuple(residual_a)
    residual_b = tuple(residual_b)
    for step in (step_a, step_b, residual_a, residual_b):
        _require_policy_step(ring, policy, step)
    if _step_key(step_a) >= _step_key(step_b):
        raise PhiCriticalCoherenceError(
            "critical root steps must use deterministic unordered-pair order"
        )
    support_a = coh.step_support(source, step_a)
    support_b = coh.step_support(source, step_b)
    if set(support_a).isdisjoint(support_b):
        raise PhiCriticalCoherenceError(
            "a critical pair needs overlapping closed supports"
        )
    after_a, certificate_a = mg._apply_step(ring, source, step_a)
    after_b, certificate_b = mg._apply_step(ring, source, step_b)
    footprint_a = _strict_residual_footprint(
        source, after_a, support_a, support_b, residual_a
    )
    footprint_b = _strict_residual_footprint(
        source, after_b, support_b, support_a, residual_b
    )
    if not footprint_a.certified or not footprint_b.certified:
        raise PhiCriticalCoherenceError(
            "a residual failed the exact old/birth footprint certificate"
        )
    final_ab, certificate_residual_a = mg._apply_step(
        ring, after_a, residual_a
    )
    final_ba, certificate_residual_b = mg._apply_step(
        ring, after_b, residual_b
    )
    if mg.canonical_key(final_ab.face_tuple, final_ab.labels) != \
            mg.canonical_key(final_ba.face_tuple, final_ba.labels):
        raise PhiCriticalCoherenceError(
            "the certified residual branches have different endpoints"
        )
    endpoint_map, endpoint_score, endpoint_choices = \
        provenance_endpoint_isomorphism(
            source, after_a, final_ab, after_b, final_ba
        )
    raw_discrepancy, raw_eps, raw_flips = coh._decode_isomorphism(
        ring, final_ab, final_ba, endpoint_map
    )
    raw_defect_curvature = coh._add_payloads(
        ring, certificate_a.defect, certificate_residual_a.defect,
        coh._neg_payload(ring, certificate_b.defect),
        coh._neg_payload(ring, certificate_residual_b.defect),
    )
    if coh._add_payloads(ring, raw_defect_curvature, raw_discrepancy) != \
            _zero(ring):
        raise PhiCriticalCoherenceError(
            "raw path defects do not match endpoint discrepancy"
        )

    edge_a = _edge_data(ring, source, step_a)
    edge_b = _edge_data(ring, source, step_b)
    canonical_residual_a = coh.transport_step(
        residual_a, dict(zip(after_a.vertices, edge_a.target_tau))
    )
    canonical_residual_b = coh.transport_step(
        residual_b, dict(zip(after_b.vertices, edge_b.target_tau))
    )
    edge_residual_a = _edge_data(
        ring, edge_a.target, canonical_residual_a
    )
    edge_residual_b = _edge_data(
        ring, edge_b.target, canonical_residual_b
    )
    if (edge_residual_a.target.face_tuple, edge_residual_a.target.labels) != \
            (edge_residual_b.target.face_tuple, edge_residual_b.target.labels):
        raise PhiCriticalCoherenceError(
            "canonical residual branches have different quotient endpoints"
        )
    anomalies = (
        edge_a.transition_anomaly, edge_residual_a.transition_anomaly,
        edge_b.transition_anomaly, edge_residual_b.transition_anomaly,
    )
    defects = (
        edge_a.move_defect, edge_residual_a.move_defect,
        edge_b.move_defect, edge_residual_b.move_defect,
    )
    changes = (
        edge_a.quotient_change, edge_residual_a.quotient_change,
        edge_b.quotient_change, edge_residual_b.quotient_change,
    )
    transition_curvature = coh._add_payloads(
        ring, anomalies[0], anomalies[1],
        coh._neg_payload(ring, anomalies[2]),
        coh._neg_payload(ring, anomalies[3]),
    )
    move_curvature = coh._add_payloads(
        ring, defects[0], defects[1],
        coh._neg_payload(ring, defects[2]),
        coh._neg_payload(ring, defects[3]),
    )
    corrected_curvature = coh._add_payloads(
        ring, changes[0], changes[1],
        coh._neg_payload(ring, changes[2]),
        coh._neg_payload(ring, changes[3]),
    )
    if corrected_curvature != _zero(ring) or coh._add_payloads(
            ring, transition_curvature, move_curvature) != _zero(ring):
        raise PhiCriticalCoherenceError(
            "critical quotient curvature failed exact cancellation"
        )

    canonical_ab, tau_ab = _canonicalize_fast(ring, final_ab)
    canonical_ba, tau_ba = _canonicalize_fast(ring, final_ba)
    map_ab = dict(zip(final_ab.vertices, tau_ab))
    map_ba = dict(zip(final_ba.vertices, tau_ba))
    explicit = dict(zip(final_ab.vertices, endpoint_map))
    inverse_ab = {target: original for original, target in map_ab.items()}
    holonomy = tuple(
        map_ba[explicit[inverse_ab[vertex]]]
        for vertex in canonical_ab.vertices
    )
    holonomy_value, _, holonomy_flips = coh._decode_isomorphism(
        ring, canonical_ab, canonical_ba, holonomy
    )
    holonomy_cycle = coh._cycle_type(holonomy, canonical_ab.vertices)

    orderings = coh.lift_orderings(source.vertices)
    lifts = tuple(
        _measure_lift(
            ring, source, policy, step_a, step_b,
            residual_a, residual_b, after_a, after_b, ordering,
        )
        for ordering in orderings
    )
    final_node = _node(canonical_ab)
    if any(lift.final_node != final_node for lift in lifts):
        raise PhiCriticalCoherenceError(
            "a numbered lift changed the critical endpoint node"
        )
    lift_transition = tuple(lift.transition_curvature for lift in lifts)
    lift_move = tuple(lift.move_curvature for lift in lifts)
    lift_raw = tuple(lift.raw_discrepancy for lift in lifts)
    lift_raw_flips = tuple(lift.raw_signflip_faces for lift in lifts)
    lift_cycles = tuple(lift.holonomy_cycle_type for lift in lifts)
    lift_holonomy_values = tuple(lift.holonomy_value for lift in lifts)
    lift_holonomy_flips = tuple(
        lift.holonomy_signflip_faces for lift in lifts
    )
    if lift_transition[0] != transition_curvature:
        raise PhiCriticalCoherenceError(
            "identity source lift changed canonical curvature"
        )
    if lift_cycles[0] != holonomy_cycle:
        raise PhiCriticalCoherenceError(
            "identity source lift changed endpoint holonomy"
        )

    zero = _zero(ring)
    shift_sets = (
        (zero, zero, zero, zero),
        (zero, anomalies[0], anomalies[2],
         coh._add_payloads(ring, anomalies[0], anomalies[1])),
        (defects[0], defects[1], defects[2], defects[3]),
        (changes[0], changes[1], changes[2], changes[3]),
    )
    gauge_curvatures = tuple(
        coh._gauge_curvature(ring, anomalies, shifts)
        for shifts in shift_sets
    )
    gauge_invariant = all(
        value == transition_curvature for value in gauge_curvatures
    )
    if not gauge_invariant:
        raise PhiCriticalCoherenceError(
            "fixed-diamond curvature changed under a node gauge shift"
        )
    parity_values = (
        transition_curvature, move_curvature, corrected_curvature,
        raw_defect_curvature, raw_discrepancy, holonomy_value,
        *lift_transition, *lift_move, *lift_raw, *lift_holonomy_values,
    )
    all_even = all(coh._is_even(value) for value in parity_values)
    all_f2 = all(coh._is_f2_zero(ring, value) for value in parity_values)
    if not all_even or not all_f2:
        raise PhiCriticalCoherenceError(
            "critical-diamond data escaped the even/F2 kernel"
        )
    invariant = len(set(lift_transition)) == 1
    ever_nonzero = any(value != zero for value in lift_transition)
    stable_nonzero = invariant and transition_curvature != zero
    row = CriticalDiamondRow(
        carrier_name=start.name, policy=policy,
        step_a=step_a, step_b=step_b,
        residual_a=residual_a, residual_b=residual_b,
        kind=f"{step_a[0]}/{step_b[0]}->{residual_a[0]}/{residual_b[0]}",
        support_a=tuple(support_a), support_b=tuple(support_b),
        residual_footprint_a=footprint_a.residual_support,
        residual_footprint_b=footprint_b.residual_support,
        residual_old_a=footprint_a.actual_old_support,
        residual_old_b=footprint_b.actual_old_support,
        residual_born_a=footprint_a.born_support,
        residual_born_b=footprint_b.born_support,
        source_node=_node(source), final_node=final_node,
        boundary_transition_anomalies=anomalies,
        boundary_move_defects=defects,
        boundary_quotient_changes=changes,
        transition_curvature=transition_curvature,
        move_curvature=move_curvature,
        corrected_curvature=corrected_curvature,
        raw_defect_curvature=raw_defect_curvature,
        endpoint_isomorphism=endpoint_map,
        endpoint_provenance_score=endpoint_score,
        endpoint_isomorphism_choices=endpoint_choices,
        raw_discrepancy=raw_discrepancy,
        raw_per_face_eps=raw_eps, raw_signflip_faces=raw_flips,
        endpoint_holonomy=holonomy,
        endpoint_holonomy_identity=all(
            vertex == image for vertex, image
            in zip(canonical_ab.vertices, holonomy)
        ),
        endpoint_holonomy_cycle_type=holonomy_cycle,
        endpoint_holonomy_value=holonomy_value,
        endpoint_holonomy_signflip_faces=holonomy_flips,
        source_lift_orderings=orderings,
        source_lift_transition_curvatures=lift_transition,
        source_lift_move_curvatures=lift_move,
        source_lift_raw_discrepancies=lift_raw,
        source_lift_raw_signflip_faces=lift_raw_flips,
        source_lift_holonomy_cycle_types=lift_cycles,
        source_lift_holonomy_values=lift_holonomy_values,
        source_lift_holonomy_signflip_faces=lift_holonomy_flips,
        source_lift_curvature_invariant=invariant,
        source_lift_curvature_ever_nonzero=ever_nonzero,
        source_lift_curvature_stable_nonzero=stable_nonzero,
        source_lift_holonomy_cycle_invariant=len(set(lift_cycles)) == 1,
        gauge_shift_checks=len(gauge_curvatures),
        gauge_shift_invariant=gauge_invariant,
        all_even=all_even, all_f2_zero=all_f2,
        digest="pending",
    )
    object.__setattr__(row, "digest", _digest(row._digest_input()))
    return row


@dataclass(frozen=True)
class CriticalCensusRow:
    ring_name: str
    carrier_name: str
    policy: str
    witness_limit: int
    root_edges: int
    overlapping_pairs: int
    overlap_pair_kinds: tuple
    resolvable_pairs: int
    resolved_pair_kinds: tuple
    unresolved_pairs: int
    multi_resolution_pairs: int
    max_resolutions_per_pair: int
    resolution_cells: int
    resolution_kinds: tuple
    canonical_transition_nonzero: int
    canonical_transition_values: tuple
    canonical_move_nonzero: int
    raw_discrepancy_nonzero: int
    raw_sign_active: int
    endpoint_holonomy_nonidentity: int
    endpoint_holonomy_cycles: tuple
    endpoint_holonomy_value_nonzero: int
    endpoint_holonomy_sign_active: int
    source_lift_observations: int
    source_lift_curvature_varying: int
    source_lift_curvature_ever_nonzero: int
    source_lift_curvature_stable_nonzero: int
    source_lift_stable_values: tuple
    source_lift_raw_nonzero: int
    source_lift_raw_sign_active: int
    source_lift_holonomy_cycle_varying: int
    source_lift_holonomy_value_nonzero: int
    source_lift_holonomy_sign_active: int
    gauge_shift_checks: int
    all_corrected_zero: bool
    all_gauge_invariant: bool
    all_even: bool
    all_f2_zero: bool
    diamonds_replayed: int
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
            replay = classify_critical_coherence(
                ring, start, self.policy, witness_limit=self.witness_limit,
                replay_rows=self.diamonds_replayed > 0,
            )
        except (PhiCriticalCoherenceError, coh.PhiCoherenceError,
                mg.PhiMovegraphError, pz.PhiZError, pm.PhiMError):
            return False
        return replay.digest == self.digest


def classify_critical_coherence(ring, carrier: pm.CupCarrier, policy: str,
                                witness_limit: int = 8,
                                replay_rows: bool = True):
    """Classify every admitted rooted overlapping residual diamond."""
    if witness_limit < 0:
        raise PhiCriticalCoherenceError("witness limit must be nonnegative")
    inventory = critical_specs(ring, carrier, policy)
    rows = [
        measure_critical_diamond(
            ring, carrier, policy, step_a, step_b, residual_a, residual_b
        )
        for step_a, step_b, residual_a, residual_b in inventory["specs"]
    ]
    zero = _zero(ring)
    kinds = {}
    transition_values = {}
    stable_values = {}
    canonical_transition_nonzero = 0
    canonical_move_nonzero = 0
    raw_nonzero = 0
    raw_sign = 0
    holonomy_nonidentity = 0
    holonomy_cycles = {}
    holonomy_value_nonzero = 0
    holonomy_sign = 0
    lift_observations = 0
    lift_varying = 0
    lift_ever = 0
    lift_stable = 0
    lift_raw_nonzero = 0
    lift_raw_sign = 0
    lift_cycle_varying = 0
    lift_holonomy_nonzero = 0
    lift_holonomy_sign = 0
    gauge_checks = 0
    all_corrected = True
    all_gauge = True
    all_even = True
    all_f2 = True
    witnesses = []
    for row in rows:
        kinds[row.kind] = kinds.get(row.kind, 0) + 1
        transition_values[row.transition_curvature] = \
            transition_values.get(row.transition_curvature, 0) + 1
        canonical_transition_nonzero += row.transition_curvature != zero
        canonical_move_nonzero += row.move_curvature != zero
        raw_nonzero += row.raw_discrepancy != zero
        raw_sign += row.raw_signflip_faces > 0
        holonomy_nonidentity += not row.endpoint_holonomy_identity
        holonomy_cycles[row.endpoint_holonomy_cycle_type] = \
            holonomy_cycles.get(row.endpoint_holonomy_cycle_type, 0) + 1
        holonomy_value_nonzero += row.endpoint_holonomy_value != zero
        holonomy_sign += row.endpoint_holonomy_signflip_faces > 0
        lift_observations += len(row.source_lift_transition_curvatures)
        lift_varying += not row.source_lift_curvature_invariant
        lift_ever += row.source_lift_curvature_ever_nonzero
        lift_stable += row.source_lift_curvature_stable_nonzero
        if row.source_lift_curvature_stable_nonzero:
            stable_values[row.transition_curvature] = \
                stable_values.get(row.transition_curvature, 0) + 1
        lift_raw_nonzero += any(
            value != zero for value in row.source_lift_raw_discrepancies
        )
        lift_raw_sign += any(row.source_lift_raw_signflip_faces)
        lift_cycle_varying += not row.source_lift_holonomy_cycle_invariant
        lift_holonomy_nonzero += any(
            value != zero for value in row.source_lift_holonomy_values
        )
        lift_holonomy_sign += any(
            row.source_lift_holonomy_signflip_faces
        )
        gauge_checks += row.gauge_shift_checks
        all_corrected = all_corrected \
            and row.corrected_curvature == zero \
            and all(
                coh._add_payloads(ring, transition, move) == zero
                for transition, move in zip(
                    row.source_lift_transition_curvatures,
                    row.source_lift_move_curvatures,
                )
            )
        all_gauge = all_gauge and row.gauge_shift_invariant
        all_even = all_even and row.all_even
        all_f2 = all_f2 and row.all_f2_zero
        if (row.transition_curvature != zero
                or not row.source_lift_curvature_invariant
                or not row.endpoint_holonomy_identity) \
                and len(witnesses) < witness_limit:
            witnesses.append(row.digest)

    replayed = 0
    if replay_rows:
        for row in rows:
            if not row.verifies(ring, carrier):
                raise PhiCriticalCoherenceError(
                    "a critical diamond failed complete public replay"
                )
            replayed += 1
    counts = [count for _, count in inventory["resolution_counts"]]
    result = CriticalCensusRow(
        ring_name=ring.name, carrier_name=carrier.name, policy=policy,
        witness_limit=witness_limit,
        root_edges=len(inventory["steps"]),
        overlapping_pairs=len(inventory["overlapping_pairs"]),
        overlap_pair_kinds=inventory["pair_kinds"],
        resolvable_pairs=len(inventory["resolved_pairs"]),
        resolved_pair_kinds=inventory["resolved_pair_kinds"],
        unresolved_pairs=len(inventory["overlapping_pairs"])
        - len(inventory["resolved_pairs"]),
        multi_resolution_pairs=sum(count > 1 for count in counts),
        max_resolutions_per_pair=max(counts, default=0),
        resolution_cells=len(rows),
        resolution_kinds=tuple(sorted(kinds.items())),
        canonical_transition_nonzero=canonical_transition_nonzero,
        canonical_transition_values=tuple(sorted(
            transition_values.items(), key=lambda item: item[0]
        )),
        canonical_move_nonzero=canonical_move_nonzero,
        raw_discrepancy_nonzero=raw_nonzero,
        raw_sign_active=raw_sign,
        endpoint_holonomy_nonidentity=holonomy_nonidentity,
        endpoint_holonomy_cycles=tuple(sorted(
            holonomy_cycles.items(), key=lambda item: item[0]
        )),
        endpoint_holonomy_value_nonzero=holonomy_value_nonzero,
        endpoint_holonomy_sign_active=holonomy_sign,
        source_lift_observations=lift_observations,
        source_lift_curvature_varying=lift_varying,
        source_lift_curvature_ever_nonzero=lift_ever,
        source_lift_curvature_stable_nonzero=lift_stable,
        source_lift_stable_values=tuple(sorted(
            stable_values.items(), key=lambda item: item[0]
        )),
        source_lift_raw_nonzero=lift_raw_nonzero,
        source_lift_raw_sign_active=lift_raw_sign,
        source_lift_holonomy_cycle_varying=lift_cycle_varying,
        source_lift_holonomy_value_nonzero=lift_holonomy_nonzero,
        source_lift_holonomy_sign_active=lift_holonomy_sign,
        gauge_shift_checks=gauge_checks,
        all_corrected_zero=all_corrected,
        all_gauge_invariant=all_gauge,
        all_even=all_even, all_f2_zero=all_f2,
        diamonds_replayed=replayed,
        witness_digests=tuple(witnesses), digest="pending",
    )
    if not all((all_corrected, all_gauge, all_even, all_f2)):
        raise PhiCriticalCoherenceError("a critical census screen failed")
    object.__setattr__(result, "digest", _digest(result._digest_input()))
    return result


def critical_coherence_table(witness_limit: int = 8,
                             replay_rows: bool = True):
    """The ten rooted carrier/policy overlap-critical census rows."""
    ring = pz.torus_ring_z()
    rows = []
    for carrier in mg.movegraph_fixtures(ring):
        for policy in ("inert", "letter"):
            rows.append(classify_critical_coherence(
                ring, carrier, policy, witness_limit=witness_limit,
                replay_rows=replay_rows,
            ))
    summary = {
        "ring": ring.name,
        "complex": "rooted exact-footprint overlapping residual diamonds",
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
