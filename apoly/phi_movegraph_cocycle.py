"""Exactness of the path-discrepancy cochain (Work 2-24).

Work 2-23 built the canonical-endpoint move graph and measured the
ring-valued discrepancy

    d(p, q) = Phi(end(q)) - Phi(end(p))

on pairs of paths in one canonical bucket.  This module supplies the next
2-dimensional layer.  A bucket with ``n`` path records is treated as the
2-skeleton of an ``(n - 1)``-simplex: every pair is a relation edge and
every triple is a relation triangle.  This is the FLAG COMPLEX OF THE
DECLARED BUCKET RELATION, not a claim that every triangle is an elementary
Pachner coherence cell.

There are two complementary results.

* Construction-level identity: ``d = delta(Phi_endpoint)``.  Hence
  ``d01 + d12 - d02 = 0`` on every bucket triangle.  The discrepancy is
  not merely closed; it is exact, and its cohomology class on this bucket
  complex is zero.  Each nonempty bucket simplex is contractible, so this
  particular relation complex cannot support a nontrivial H^1 obstruction.
* Computed screens: canonical transports compose on sampled triangles;
  the generator-identity-matched Koszul signs compose face by face; and
  the coboundary cancels face by face before the total is taken.  Thus the
  exactness identity really is the same reordering phenomenon decoded in
  Work 2-23, rather than an unrelated endpoint subtraction.

The full number of bucket vertices, edges and triangles is counted.  Large
triangle buckets are sampled by evenly spaced lexicographic combination
ranks under a declared cap; every measured row is fail-closed and a
recorded subset is replayed from the guarded move descriptors.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha256
from math import comb

from apoly import phi_m as pm
from apoly import phi_movegraph as mg
from apoly import phi_z as pz


class PhiCocycleError(ValueError):
    """Fail-closed guard for the bucket-triangle cocycle slice."""


def _jsonable(value):
    if isinstance(value, tuple):
        return [_jsonable(v) for v in value]
    if isinstance(value, list):
        return [_jsonable(v) for v in value]
    return value


def _digest(payload) -> str:
    return sha256(
        json.dumps(payload, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _zero_payload(ring) -> tuple:
    return tuple(ring.payload(ring.zero()))


def _payload_element(ring, payload):
    return ring.from_payload(tuple(payload))


def _payload_difference(ring, target, source) -> tuple:
    """The additive coboundary ``target - source`` in payload form."""
    return tuple(ring.payload(ring.add(
        _payload_element(ring, target),
        ring.negate(_payload_element(ring, source)),
    )))


def _payload_coboundary(ring, d01, d12, d02) -> tuple:
    """``d01 + d12 - d02`` in payload form."""
    value = ring.add(_payload_element(ring, d01), _payload_element(ring, d12))
    value = ring.add(value, ring.negate(_payload_element(ring, d02)))
    return tuple(ring.payload(value))


def _ordered_paths(record):
    return (len(record.steps), json.dumps(record.steps, default=list))


def _require_policy_steps(ring, policy: str, records) -> None:
    """Every stored 1-3 descriptor must carry the declared policy label."""
    expected = tuple(ring.payload(mg.policy_element(ring, policy)))
    for record in records:
        for step in record.steps:
            if step[0] == "1-3" and tuple(step[2]) != expected:
                raise PhiCocycleError(
                    "a 1-3 descriptor does not carry the declared policy label"
                )


def _carrier_from_record(ring, start: pm.CupCarrier, record: mg.PathRecord):
    vertices, faces, labels = record.mesh_key
    carrier = pm.CupCarrier(
        ring, start.name + " (path endpoint)", vertices, faces, labels, start.closed
    )
    if tuple(ring.payload(carrier.phi_m())) != tuple(record.phi_payload):
        raise PhiCocycleError("a path record's endpoint Phi does not replay")
    start_payload = ring.payload(start.phi_m())
    if _payload_difference(ring, record.phi_payload, start_payload) != \
            tuple(record.defect_sum):
        raise PhiCocycleError("a path record failed the telescoping screen")
    return carrier


def _record_from_steps(ring, start: pm.CupCarrier, steps) -> mg.PathRecord:
    """Replay one guarded path and reconstruct the Work-2-23 record."""
    carrier, certificates = mg._replay(ring, start, tuple(steps))
    defect = ring.zero()
    for certificate in certificates:
        defect = ring.add(defect, _payload_element(ring, certificate.defect))
    record = mg.PathRecord(
        steps=tuple(steps),
        mesh_key=(carrier.vertices, carrier.face_tuple, carrier.labels),
        phi_payload=tuple(ring.payload(carrier.phi_m())),
        defect_sum=tuple(ring.payload(defect)),
        cert_digests=tuple(c.digest for c in certificates),
    )
    _carrier_from_record(ring, start, record)
    return record


@dataclass(frozen=True)
class _EdgeData:
    """Internal oriented edge data, always source -> target."""

    tau: tuple
    discrepancy: tuple
    eps_by_face: tuple
    decoded_discrepancy: tuple
    signflip_faces: int


def _edge_data(ring, source_record, target_record, source, target) -> _EdgeData:
    """Re-derive a relation edge without invoking the expensive census row."""
    key_source = mg._canonical_key_memo(source.face_tuple, source.labels)
    key_target = mg._canonical_key_memo(target.face_tuple, target.labels)
    if key_source != key_target:
        raise PhiCocycleError("a cochain edge needs one canonical bucket")
    tau_tuple = mg.transporting_renumbering(
        source.face_tuple, source.labels, target.face_tuple, target.labels
    )
    tau = dict(zip(source.vertices, tau_tuple))
    target_faces = set(target.face_tuple)
    decoded = ring.zero()
    eps_entries = []
    flips = 0
    for source_face in source.face_tuple:
        target_face = pm.canonical_face(tuple(tau[v] for v in source_face))
        if target_face not in target_faces:
            raise PhiCocycleError("the canonical transport lost a face")
        eps, fold_source, _ = mg._decode_face(
            ring, source, target, source_face, target_face
        )
        decoded = ring.add(decoded, ring._scale(fold_source, eps - 1))
        eps_entries.append((tuple(source_face), tuple(target_face), eps))
        if eps == -1:
            flips += 1
    discrepancy = _payload_difference(
        ring, target_record.phi_payload, source_record.phi_payload
    )
    decoded_payload = tuple(ring.payload(decoded))
    if decoded_payload != discrepancy:
        raise PhiCocycleError("the face decode did not recover the edge discrepancy")
    if any(coefficient % 2 for coefficient in discrepancy):
        raise PhiCocycleError("a discrepancy edge escaped the even subgroup")
    if not ring.mod2_reduce(_payload_element(ring, discrepancy)).is_zero:
        raise PhiCocycleError("a discrepancy edge is not F2-invisible")
    return _EdgeData(
        tau=tuple(tau_tuple),
        discrepancy=discrepancy,
        eps_by_face=tuple(eps_entries),
        decoded_discrepancy=decoded_payload,
        signflip_faces=flips,
    )


@dataclass(frozen=True)
class TriangleRow:
    """One oriented 2-simplex in a canonical path bucket."""

    carrier_name: str
    policy: str
    steps0: tuple
    steps1: tuple
    steps2: tuple
    phi0: tuple
    phi1: tuple
    phi2: tuple
    tau01: tuple
    tau12: tuple
    tau02: tuple
    transport_composes: bool
    d01: tuple
    d12: tuple
    d02: tuple
    coboundary: tuple
    coboundary_zero: bool
    exact_from_potential: bool
    face_composition_checks: int
    face_signs_compose: bool
    face_coboundaries_zero: bool
    signflip_edge_faces: int
    nonzero_edges: int
    all_edges_even: bool
    all_edges_f2_zero: bool
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.carrier_name, self.policy,
            _jsonable(self.steps0), _jsonable(self.steps1), _jsonable(self.steps2),
            _jsonable(self.phi0), _jsonable(self.phi1), _jsonable(self.phi2),
            self.tau01, self.tau12, self.tau02, self.transport_composes,
            _jsonable(self.d01), _jsonable(self.d12), _jsonable(self.d02),
            _jsonable(self.coboundary), self.coboundary_zero,
            self.exact_from_potential, self.face_composition_checks,
            self.face_signs_compose, self.face_coboundaries_zero,
            self.signflip_edge_faces, self.nonzero_edges,
            self.all_edges_even, self.all_edges_f2_zero,
        )

    def verifies(self, ring, start: pm.CupCarrier) -> bool:
        """Check the field seal, then replay all three guarded paths."""
        if self.digest != _digest(self._digest_input()):
            return False
        try:
            row = measure_triangle(
                ring, start, self.policy, self.steps0, self.steps1, self.steps2
            )
        except (PhiCocycleError, mg.PhiMovegraphError, pz.PhiZError, pm.PhiMError):
            return False
        return row.digest == self.digest


def _measure_triangle_records(ring, start, policy, records, carriers=None,
                              edge_cache=None) -> TriangleRow:
    mg._require_ring(ring)
    mg._require_atom_labels(ring, start)
    mg.policy_element(ring, policy)
    if len(records) != 3:
        raise PhiCocycleError("a relation triangle needs exactly three paths")
    if len({tuple(record.steps) for record in records}) != 3:
        raise PhiCocycleError("a relation triangle needs three distinct paths")
    _require_policy_steps(ring, policy, records)
    if carriers is None:
        carriers = tuple(_carrier_from_record(ring, start, r) for r in records)
    if len(carriers) != 3:
        raise PhiCocycleError("a relation triangle needs three endpoint carriers")
    keys = {
        mg.canonical_key(carrier.face_tuple, carrier.labels) for carrier in carriers
    }
    if len(keys) != 1:
        raise PhiCocycleError("the three paths do not share a canonical bucket")

    r0, r1, r2 = records
    c0, c1, c2 = carriers
    if edge_cache is None:
        edge_cache = {}

    def edge(source_record, target_record, source, target):
        cache_key = (source_record.steps, target_record.steps)
        if cache_key not in edge_cache:
            edge_cache[cache_key] = _edge_data(
                ring, source_record, target_record, source, target
            )
        return edge_cache[cache_key]

    e01 = edge(r0, r1, c0, c1)
    e12 = edge(r1, r2, c1, c2)
    e02 = edge(r0, r2, c0, c2)

    tau01 = dict(zip(c0.vertices, e01.tau))
    tau12 = dict(zip(c1.vertices, e12.tau))
    tau02 = dict(zip(c0.vertices, e02.tau))
    transport_composes = all(
        tau12[tau01[v]] == tau02[v] for v in c0.vertices
    )
    if not transport_composes:
        raise PhiCocycleError("canonical transports have nontrivial triangle holonomy")

    d01 = _payload_difference(ring, r1.phi_payload, r0.phi_payload)
    d12 = _payload_difference(ring, r2.phi_payload, r1.phi_payload)
    d02 = _payload_difference(ring, r2.phi_payload, r0.phi_payload)
    exact = (d01 == e01.discrepancy and d12 == e12.discrepancy
             and d02 == e02.discrepancy)
    if not exact:
        raise PhiCocycleError("an edge is not the coboundary of endpoint Phi")
    coboundary = _payload_coboundary(ring, d01, d12, d02)
    coboundary_zero = coboundary == _zero_payload(ring)
    if not coboundary_zero:
        raise PhiCocycleError("the discrepancy cochain is not closed on a triangle")

    eps01 = {source: (target, eps) for source, target, eps in e01.eps_by_face}
    eps12 = {source: (target, eps) for source, target, eps in e12.eps_by_face}
    eps02 = {source: (target, eps) for source, target, eps in e02.eps_by_face}
    signs_compose = True
    local_zero = True
    checks = 0
    for face0 in c0.face_tuple:
        face1, sign01 = eps01[tuple(face0)]
        face2_via1, sign12 = eps12[tuple(face1)]
        face2, sign02 = eps02[tuple(face0)]
        if face2_via1 != face2 or sign01 * sign12 != sign02:
            signs_compose = False
        # Local cancellation in the coordinates of face0:
        # (s01-1)f + (s12-1)s01*f - (s02-1)f = 0.
        fold0 = mg._fold(ring, c0, face0)
        local = ring.add(
            ring._scale(fold0, sign01 - 1),
            ring._scale(fold0, (sign12 - 1) * sign01),
        )
        local = ring.add(local, ring._scale(fold0, -(sign02 - 1)))
        if not local.is_zero:
            local_zero = False
        checks += 1
    if not signs_compose:
        raise PhiCocycleError("the facewise Koszul signs do not compose")
    if not local_zero:
        raise PhiCocycleError("the facewise coboundary did not cancel")

    edge_payloads = (d01, d12, d02)
    all_even = all(all(coefficient % 2 == 0 for coefficient in payload)
                   for payload in edge_payloads)
    all_f2 = all(ring.mod2_reduce(_payload_element(ring, payload)).is_zero
                 for payload in edge_payloads)
    if not all_even or not all_f2:
        raise PhiCocycleError("a triangle edge lost the Work-2-23 parity screen")
    row = TriangleRow(
        carrier_name=start.name,
        policy=policy,
        steps0=tuple(r0.steps), steps1=tuple(r1.steps), steps2=tuple(r2.steps),
        phi0=tuple(r0.phi_payload), phi1=tuple(r1.phi_payload),
        phi2=tuple(r2.phi_payload),
        tau01=e01.tau, tau12=e12.tau, tau02=e02.tau,
        transport_composes=transport_composes,
        d01=d01, d12=d12, d02=d02,
        coboundary=coboundary, coboundary_zero=coboundary_zero,
        exact_from_potential=exact,
        face_composition_checks=checks,
        face_signs_compose=signs_compose,
        face_coboundaries_zero=local_zero,
        signflip_edge_faces=(e01.signflip_faces + e12.signflip_faces
                             + e02.signflip_faces),
        nonzero_edges=sum(payload != _zero_payload(ring) for payload in edge_payloads),
        all_edges_even=all_even, all_edges_f2_zero=all_f2,
        digest="pending",
    )
    object.__setattr__(row, "digest", _digest(row._digest_input()))
    return row


def measure_triangle(ring, start: pm.CupCarrier, policy: str,
                     steps0, steps1, steps2) -> TriangleRow:
    """Replay and certify one oriented canonical-bucket triangle."""
    records = tuple(
        _record_from_steps(ring, start, steps)
        for steps in (tuple(steps0), tuple(steps1), tuple(steps2))
    )
    carriers = tuple(_carrier_from_record(ring, start, r) for r in records)
    return _measure_triangle_records(ring, start, policy, records, carriers)


def _unrank_triple(size: int, rank: int) -> tuple[int, int, int]:
    """The ``rank``-th lexicographic 3-combination of ``range(size)``."""
    total = comb(size, 3) if size >= 3 else 0
    if rank < 0 or rank >= total:
        raise PhiCocycleError("triangle combination rank out of range")
    remaining = rank
    for first in range(size - 2):
        block = comb(size - first - 1, 2)
        if remaining >= block:
            remaining -= block
            continue
        for second in range(first + 1, size - 1):
            block2 = size - second - 1
            if remaining >= block2:
                remaining -= block2
                continue
            return first, second, second + 1 + remaining
    raise PhiCocycleError("triangle combination unranking failed")


def selected_triples(size: int, triangle_cap: int) -> tuple[tuple[int, int, int], ...]:
    """All triples up to the cap; otherwise an even lex-rank spread."""
    if triangle_cap <= 0:
        raise PhiCocycleError("the triangle cap must be positive")
    total = comb(size, 3) if size >= 3 else 0
    if total <= triangle_cap:
        return tuple(_unrank_triple(size, rank) for rank in range(total))
    if triangle_cap == 1:
        ranks = (0,)
    else:
        ranks = tuple(
            index * (total - 1) // (triangle_cap - 1)
            for index in range(triangle_cap)
        )
    if len(set(ranks)) != len(ranks):
        raise PhiCocycleError("the triangle rank sampler produced duplicates")
    return tuple(_unrank_triple(size, rank) for rank in ranks)


@dataclass(frozen=True)
class CocycleCensusRow:
    """The exact-cochain triangle census for one carrier/policy/depth."""

    ring_name: str
    carrier_name: str
    policy: str
    depth: int
    paths: int
    canonical_buckets: int
    relation_edges_seen: int
    triangle_buckets: int
    triangle_faces_seen: int
    triangles_measured: int
    capped_buckets: int
    triangle_cap: int
    witness_limit: int
    sampling: str
    transport_composition_all: bool
    face_sign_composition_all: bool
    face_coboundary_all: bool
    coboundary_all: bool
    exact_all: bool
    all_edges_even: bool
    all_edges_f2_zero: bool
    counts_by_nonzero_edges: tuple
    sign_active_triangles: int
    signflip_edge_faces: int
    face_composition_checks: int
    orientation_replays: int
    relation_edge_crosschecks: int
    rows_digest_replayed: int
    full_replay_cap: int
    witness_digests: tuple
    h1_rank: int
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.ring_name, self.carrier_name, self.policy, self.depth,
            self.paths, self.canonical_buckets, self.relation_edges_seen,
            self.triangle_buckets, self.triangle_faces_seen,
            self.triangles_measured, self.capped_buckets, self.triangle_cap,
            self.witness_limit, self.sampling, self.transport_composition_all,
            self.face_sign_composition_all, self.face_coboundary_all,
            self.coboundary_all, self.exact_all, self.all_edges_even,
            self.all_edges_f2_zero, self.counts_by_nonzero_edges,
            self.sign_active_triangles, self.signflip_edge_faces,
            self.face_composition_checks, self.orientation_replays,
            self.relation_edge_crosschecks, self.rows_digest_replayed,
            self.full_replay_cap, self.witness_digests, self.h1_rank,
        )

    def verifies(self, ring, carrier: pm.CupCarrier) -> bool:
        if self.digest != _digest(self._digest_input()):
            return False
        try:
            row = classify_cocycle(
                ring, carrier, self.policy, self.depth,
                triangle_cap=self.triangle_cap,
                witness_limit=self.witness_limit,
            )
        except (PhiCocycleError, mg.PhiMovegraphError, pz.PhiZError, pm.PhiMError):
            return False
        return row.digest == self.digest


def classify_cocycle(ring, carrier: pm.CupCarrier, policy: str, depth: int,
                     triangle_cap: int = 24, witness_limit: int = 8
                     ) -> CocycleCensusRow:
    """Count the full bucket complex and screen a declared triangle sample."""
    mg._require_ring(ring)
    mg._require_atom_labels(ring, carrier)
    mg.policy_element(ring, policy)
    if witness_limit < 0:
        raise PhiCocycleError("the witness limit must be nonnegative")
    paths = mg.explore_paths(ring, carrier, policy, depth)
    buckets = {}
    for record in paths:
        key = mg._canonical_key_memo(record.mesh_key[1], record.mesh_key[2])
        buckets.setdefault(key, []).append(record)

    edges_seen = 0
    triangles_seen = 0
    triangle_buckets = 0
    capped = 0
    measured = 0
    transport_all = True
    signs_all = True
    local_all = True
    coboundary_all = True
    exact_all = True
    even_all = True
    f2_all = True
    by_nonzero = {i: 0 for i in range(4)}
    sign_active = 0
    signflip_faces = 0
    face_checks = 0
    orientation_replays = 0
    edge_crosschecks = 0
    rows_replayed = 0
    full_replay_cap = 64
    witnesses = []
    carrier_cache = {}
    edge_cache = {}

    def endpoint(record):
        if record.steps not in carrier_cache:
            carrier_cache[record.steps] = _carrier_from_record(ring, carrier, record)
        return carrier_cache[record.steps]

    for key in sorted(buckets, key=lambda value: json.dumps(value, default=list)):
        members = sorted(buckets[key], key=_ordered_paths)
        size = len(members)
        edges_seen += comb(size, 2) if size >= 2 else 0
        total_here = comb(size, 3) if size >= 3 else 0
        triangles_seen += total_here
        if not total_here:
            continue
        triangle_buckets += 1
        if total_here > triangle_cap:
            capped += 1
        for indices in selected_triples(size, triangle_cap):
            records = tuple(members[index] for index in indices)
            endpoints = tuple(endpoint(record) for record in records)
            row = _measure_triangle_records(
                ring, carrier, policy, records, endpoints, edge_cache=edge_cache
            )
            measured += 1
            transport_all = transport_all and row.transport_composes
            signs_all = signs_all and row.face_signs_compose
            local_all = local_all and row.face_coboundaries_zero
            coboundary_all = coboundary_all and row.coboundary_zero
            exact_all = exact_all and row.exact_from_potential
            even_all = even_all and row.all_edges_even
            f2_all = f2_all and row.all_edges_f2_zero
            by_nonzero[row.nonzero_edges] += 1
            if row.signflip_edge_faces:
                sign_active += 1
            signflip_faces += row.signflip_edge_faces
            face_checks += row.face_composition_checks

            # Full replay while small, then deterministic stride.  Reversing
            # 1 <-> 2 also checks orientation covariance on the same simplex.
            if measured <= full_replay_cap or measured % 512 == 0:
                if not row.verifies(ring, carrier):
                    raise PhiCocycleError("a triangle row failed guarded replay")
                rows_replayed += 1
                reversed_row = measure_triangle(
                    ring, carrier, policy,
                    row.steps0, row.steps2, row.steps1,
                )
                neg_d12 = tuple(ring.payload(ring.negate(
                    _payload_element(ring, row.d12)
                )))
                if not (reversed_row.d01 == row.d02
                        and reversed_row.d12 == neg_d12
                        and reversed_row.d02 == row.d01
                        and reversed_row.coboundary == _zero_payload(ring)):
                    raise PhiCocycleError("triangle orientation reversal failed")
                orientation_replays += 1

            # Cross-check the lighter edge construction against the full
            # Work-2-23 relation row on a small, recorded sample.
            if edge_crosschecks < 4:
                relation = mg.measure_relation(
                    ring, carrier, policy, row.steps0, row.steps1
                )
                if relation.discrepancy != row.d01 or relation.tau != row.tau01:
                    raise PhiCocycleError("the Work-2-23 edge cross-check failed")
                edge_crosschecks += 1
            if (row.nonzero_edges or row.signflip_edge_faces) and \
                    len(witnesses) < witness_limit:
                witnesses.append(row.digest)

    if measured == 0:
        raise PhiCocycleError("the declared row contains no bucket triangles")
    if not all((transport_all, signs_all, local_all, coboundary_all,
                exact_all, even_all, f2_all)):
        raise PhiCocycleError("a triangle census screen failed")
    # A disjoint union of nonempty simplex 2-skeleta has H1 = 0.  This is
    # a construction-level consequence of the bucket flag-complex choice,
    # not an empirical rank inference from the capped triangle sample.
    h1_rank = 0
    result = CocycleCensusRow(
        ring_name=ring.name, carrier_name=carrier.name, policy=policy,
        depth=depth, paths=len(paths), canonical_buckets=len(buckets),
        relation_edges_seen=edges_seen, triangle_buckets=triangle_buckets,
        triangle_faces_seen=triangles_seen, triangles_measured=measured,
        capped_buckets=capped, triangle_cap=triangle_cap,
        witness_limit=witness_limit,
        sampling="all-or-even-lex-rank-spread",
        transport_composition_all=transport_all,
        face_sign_composition_all=signs_all,
        face_coboundary_all=local_all, coboundary_all=coboundary_all,
        exact_all=exact_all, all_edges_even=even_all,
        all_edges_f2_zero=f2_all,
        counts_by_nonzero_edges=tuple(sorted(by_nonzero.items())),
        sign_active_triangles=sign_active,
        signflip_edge_faces=signflip_faces,
        face_composition_checks=face_checks,
        orientation_replays=orientation_replays,
        relation_edge_crosschecks=edge_crosschecks,
        rows_digest_replayed=rows_replayed,
        full_replay_cap=full_replay_cap,
        witness_digests=tuple(witnesses), h1_rank=h1_rank,
        digest="pending",
    )
    object.__setattr__(result, "digest", _digest(result._digest_input()))
    return result


def cocycle_table(triangle_cap: int = 24, witness_limit: int = 8) -> dict:
    """All ten frozen carrier/policy rows."""
    ring = pz.torus_ring_z()
    rows = []
    for carrier in mg.movegraph_fixtures(ring):
        if carrier.name not in mg.DEPTHS:
            raise PhiCocycleError(f"no declared depth for {carrier.name!r}")
        for policy in ("inert", "letter"):
            rows.append(classify_cocycle(
                ring, carrier, policy, mg.DEPTHS[carrier.name],
                triangle_cap=triangle_cap, witness_limit=witness_limit,
            ))
    summary = {
        "ring": ring.name,
        "complex": "canonical-bucket flag 2-complex",
        "sampling": "all-or-even-lex-rank-spread",
        "rows": [
            {
                "carrier": row.carrier_name, "policy": row.policy,
                "depth": row.depth, "paths": row.paths,
                "canonical_buckets": row.canonical_buckets,
                "relation_edges_seen": row.relation_edges_seen,
                "triangle_buckets": row.triangle_buckets,
                "triangle_faces_seen": row.triangle_faces_seen,
                "triangles_measured": row.triangles_measured,
                "capped_buckets": row.capped_buckets,
                "witness_limit": row.witness_limit,
                "counts_by_nonzero_edges": row.counts_by_nonzero_edges,
                "sign_active_triangles": row.sign_active_triangles,
                "signflip_edge_faces": row.signflip_edge_faces,
                "face_composition_checks": row.face_composition_checks,
                "orientation_replays": row.orientation_replays,
                "relation_edge_crosschecks": row.relation_edge_crosschecks,
                "rows_digest_replayed": row.rows_digest_replayed,
                "exact_all": row.exact_all,
                "coboundary_all": row.coboundary_all,
                "transport_composition_all": row.transport_composition_all,
                "face_sign_composition_all": row.face_sign_composition_all,
                "face_coboundary_all": row.face_coboundary_all,
                "h1_rank": row.h1_rank, "digest": row.digest,
            }
            for row in rows
        ],
    }
    summary["digest"] = _digest(summary)
    return summary
