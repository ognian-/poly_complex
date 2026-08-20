"""The move-graph prerequisite slice over Z (Work 2-23).

work2-22.md section 8 named the natural next P6 slice: organizing the
Work-2-21 R3b Koszul-reordering signs as a cocycle needs a MOVE-GRAPH
STRUCTURE (canonical mesh identification, guarded move enumeration,
squares/pentagon/hexagon-type relations) that no prior work built.  This
module builds it and runs the first measurements on it.

THE CONSTRUCTION (all frozen inputs, read and never modified):

* moves: the guarded Work-2-20 constructors ``phi_z.z_stellar_subdivide``
  (1-3, the new vertex receives a POLICY label), ``phi_z.z_vertex_remove``
  (3-1) and ``phi_z.z_edge_flip`` (2-2) — legality is probed by attempting
  the frozen constructor (the guards stay frozen);
* carriers: ``phi_z.frozen_carriers`` (triangle, founding square,
  tetrahedron, octahedron) plus the 3x3 grid torus (built from the frozen
  ``homology_labels.torus_grid(3)`` triangles with the octahedron label
  pattern), all over ``phi_z.torus_ring_z()``;
* canonical form: a mesh is identified up to LABEL-PRESERVING vertex
  renumbering (signature classes refine to a Weisfeiler-Lehman colouring;
  the canonical form is the lexicographic minimum over class-respecting
  renumberings, brute-force verified on the small nodes);
* relations: two move paths from one start carrier whose endpoints are
  canonically equal (same renumbering class of labeled mesh) — the faces
  of the would-be move 2-complex, found exhaustively to the declared
  depth (no a-priori square/pentagon/hexagon shapes are assumed).

THE MEASUREMENT (per relation, fail-closed screens throughout):

* the transporting renumbering ``tau`` is recovered and screened to be a
  labeled-mesh isomorphism;
* ``discrepancy = Phi(end2) - Phi(end1)`` is recomputed from fresh
  carriers, cross-checked against the defect-sum gap (telescoping), and
  DECODED FACE BY FACE: pairing each face with its image,
  ``fold(tau F) = eps_F * fold(F)`` with ``eps_F`` the Koszul sign of the
  induced permutation of the odd-degree letters (labels are screened to
  be atoms), so ``discrepancy = sum_F (eps_F - 1) fold(F)`` — every term
  is ``0`` or ``-2 fold(F)``: THE DISCREPANCY IS COEFFICIENT-WISE EVEN
  and F2-INVISIBLE (the structural lift of R3b's "invisible over F2");
* the discrepancy is re-pairing INVARIANT: composing ``tau`` with any
  label-preserving automorphism of the first endpoint reproduces it
  (measured wherever such automorphisms exist — the sum does not depend
  on the isomorphism choice);
* ``tau = id`` relations (identical endpoints) must have zero
  discrepancy — the telescoping identity, asserted.

Everything replays: every row re-derives its numbers from raw payloads.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha256
from itertools import permutations

from apoly import phi_m as pm
from apoly import phi_z as pz


class PhiMovegraphError(ValueError):
    """Fail-closed guard for the move-graph slice."""


def _jsonable(value):
    if isinstance(value, tuple):
        return [_jsonable(v) for v in value]
    if isinstance(value, list):
        return [_jsonable(v) for v in value]
    return value


# ---------------------------------------------------------------------------
# digests and small helpers
# ---------------------------------------------------------------------------


def _digest(payload) -> str:
    return sha256(
        json.dumps(payload, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _require_ring(algebra) -> pz.GradedZRing:
    if not isinstance(algebra, pz.GradedZRing):
        raise PhiMovegraphError("the move-graph slice needs a frozen Z ring")
    if algebra.f2_ring is None:
        raise PhiMovegraphError("the move-graph slice needs the frozen F2 link")
    return algebra


def _payload_add(ring, payload_a, payload_b):
    return ring.payload(
        ring.add(ring.from_payload(tuple(payload_a)), ring.from_payload(tuple(payload_b)))
    )


def _payload_neg(ring, payload_a):
    return ring.payload(ring.negate(ring.from_payload(tuple(payload_a))))


def _payload_scale(ring, payload_a, factor: int):
    return ring.payload(ring._scale(ring.from_payload(tuple(payload_a)), factor))


def _payload_equal(a, b) -> bool:
    return tuple(a) == tuple(b)


# ---------------------------------------------------------------------------
# label policies
# ---------------------------------------------------------------------------


def policy_element(ring: pz.GradedZRing, policy: str):
    """The label a freshly created vertex receives (a frozen choice).

    ``inert``: the unit (the Work-2-21 mesh-move world).  ``letter``: the
    ring's FIRST generator (an odd letter on the torus ring) — the policy
    that lets fresh vertices participate in Koszul reordering.
    """
    _require_ring(ring)
    if policy == "inert":
        return ring.unit()
    if policy == "letter":
        if not ring.gens:
            raise PhiMovegraphError("the letter policy needs a generator")
        return ring.monomial_element(tuple(1 if i == 0 else 0 for i in range(len(ring.gens))))
    raise PhiMovegraphError(f"unknown label policy {policy!r}")


def _require_atom_labels(ring: pz.GradedZRing, carrier: pm.CupCarrier) -> None:
    """Every label must be the unit or a single generator (coefficient 1).

    The per-face Koszul decode pairs letter multisets; non-atom labels
    would need a term-wise decode this slice does not declare.
    """
    unit_payload = ring.payload(ring.unit())
    gen_payloads = {
        ring.payload(ring.monomial_element(tuple(1 if i == j else 0
                                                 for i in range(len(ring.gens)))))
        for j in range(len(ring.gens))
    }
    for vid, payload in carrier.labels:
        if tuple(payload) != unit_payload and tuple(payload) not in gen_payloads:
            raise PhiMovegraphError(
                f"the decode needs atom labels; vertex {vid} carries {tuple(payload)!r}"
            )


# ---------------------------------------------------------------------------
# canonical form of a labeled mesh
# ---------------------------------------------------------------------------


def _signature_classes(faces, labels) -> tuple[tuple[int, ...], ...]:
    """Stable vertex colouring: (label, degree), refined by sorted
    neighbour signatures until the PARTITION is stable (1-WL).
    Deterministic."""
    label_of = dict(labels)
    adjacency = {v: set() for v in label_of}
    for face in faces:
        for v in face:
            for w in face:
                if w != v:
                    adjacency[v].add(w)
    signature = {
        v: (tuple(label_of[v]), len(adjacency[v])) for v in label_of
    }

    def partition_ids(sig):
        ids = {}
        out = {}
        for v in sorted(sig):
            ids.setdefault(sig[v], len(ids))
            out[v] = ids[sig[v]]
        return out

    while True:
        refined = {
            v: (signature[v], tuple(sorted(signature[w] for w in adjacency[v])))
            for v in label_of
        }
        if partition_ids(refined) == partition_ids(signature):
            break
        signature = refined
    # classes are signature-equivalence classes: order them by their
    # (abstract, renaming-independent) signature value, NOT by min id —
    # a min-id order would make the canonical form renaming-dependent
    ordered = sorted(
        {tuple(v) for v in signature.values()}, key=lambda value: _sort_key(value)
    )
    classes = {}
    for v in label_of:
        classes.setdefault(signature[v], []).append(v)
    return tuple(tuple(sorted(classes[value])) for value in ordered)


def _sort_key(value):
    """A deterministic flat sort key for nested signature tuples."""
    if isinstance(value, tuple):
        return tuple(_sort_key(v) for v in value)
    return value


def _renumber(faces, labels, ordering):
    """Relabel by ``ordering`` (``ordering[position] = old vertex``
    receiving new id ``position``); returns the renamed
    ``(faces, labels)`` pair — every class-respecting renaming is a
    valid relabeling of the same mesh (no automorphism restriction)."""
    rank = {v: position for position, v in enumerate(ordering)}
    new_faces = tuple(sorted(pm.canonical_face(tuple(rank[v] for v in face)) for face in faces))
    new_labels = tuple(sorted((rank[v], tuple(payload)) for v, payload in labels))
    return new_faces, new_labels


def canonical_form(faces, labels, brute_force: bool = False):
    """``(key, ordering)`` — the lexicographic minimum over label-preserving
    renumberings.  ``ordering[position] = old vertex`` receiving new id
    ``position``.  Class-respecting unless ``brute_force`` (every
    renumbering — used by the review as an independent cross-check)."""
    vertices = tuple(sorted(v for v, _ in labels))
    if len(vertices) != len(set(vertices)):
        raise PhiMovegraphError("malformed labels for the canonical form")
    classes = _signature_classes(faces, labels)
    if sum(len(c) for c in classes) != len(vertices):
        raise PhiMovegraphError("the signature classes must partition the vertices")
    space = 1
    for c in classes:
        for factor in range(2, len(c) + 1):
            space *= factor
            if space > 200000:
                raise PhiMovegraphError(
                    "the canonical renumbering search exceeded its scale guard"
                )
    best_key = None
    best_ordering = None
    if brute_force:
        candidate_orderings = permutations(vertices)
    else:
        def _class_orders():
            # materialized: a shared permutations iterator would be consumed
            # by the first recursion branch and silently truncate the search
            per_class = [list(permutations(c)) for c in classes]
            # deterministic: concatenate class orders in class order
            def build(index, prefix):
                if index == len(per_class):
                    yield tuple(prefix)
                    return
                for order in per_class[index]:
                    yield from build(index + 1, prefix + list(order))
            yield from build(0, [])
        candidate_orderings = _class_orders()
    for ordering in candidate_orderings:
        key = _renumber(faces, labels, ordering)
        if best_key is None or key < best_key:
            best_key = key
            best_ordering = tuple(ordering)
    if best_key is None or best_ordering is None:
        raise PhiMovegraphError("no valid renumbering found (the identity must work)")
    return best_key, best_ordering


def canonical_key(faces, labels):
    return canonical_form(faces, labels)[0]


_FORM_CACHE = {}


def _canonical_form_memo(faces, labels):
    cache_key = (tuple(faces), tuple(labels))
    if cache_key not in _FORM_CACHE:
        _FORM_CACHE[cache_key] = canonical_form(faces, labels)
    return _FORM_CACHE[cache_key]


def _canonical_key_memo(faces, labels):
    return _canonical_form_memo(faces, labels)[0]


def transporting_renumbering(faces1, labels1, faces2, labels2):
    """``tau`` with ``tau[v1] = v2`` mapping mesh 1 onto mesh 2."""
    key1, ordering1 = _canonical_form_memo(faces1, labels1)
    key2, ordering2 = _canonical_form_memo(faces2, labels2)
    if key1 != key2:
        raise PhiMovegraphError("transport needs canonically equal meshes")
    tau = {}
    for position, v1 in enumerate(ordering1):
        tau[v1] = ordering2[position]
    # screen: tau is a labeled-mesh isomorphism 1 -> 2
    target_faces = {pm.canonical_face(tuple(face)) for face in faces2}
    mapped = {pm.canonical_face(tuple(tau[v] for v in face)) for face in faces1}
    if mapped != target_faces:
        raise PhiMovegraphError("tau does not carry faces onto faces")
    labels2_table = dict(labels2)
    for v, payload in labels1:
        if tuple(labels2_table[tau[v]]) != tuple(payload):
            raise PhiMovegraphError("tau does not transport the labels")
    if len(set(tau.values())) != len(tau):
        raise PhiMovegraphError("tau must be a bijection")
    return tuple(tau[v] for v in sorted(tau))


def automorphism_maps(faces, labels, limit: int = 8):
    """Non-identity label-preserving vertex automorphisms (as maps over
    the sorted vertex tuple, capped, deterministic)."""
    vertices = tuple(sorted(v for v, _ in labels))
    classes = _signature_classes(faces, labels)
    reference = {pm.canonical_face(tuple(face)) for face in faces}
    label_of = dict(labels)
    found = []
    per_class = [list(permutations(c)) for c in classes]

    def build(index, mapping):
        if len(found) > limit:
            return
        if index == len(per_class):
            perm = dict(mapping)
            if all(perm[v] == v for v in vertices):
                return
            if any(tuple(label_of[perm[v]]) != tuple(label_of[v]) for v in vertices):
                return
            image = {pm.canonical_face(tuple(perm[v] for v in face)) for face in faces}
            if image == reference:
                found.append(tuple(perm[v] for v in vertices))
            return
        for order in per_class[index]:
            for v, w in zip(classes[index], order):
                mapping[v] = w
            build(index + 1, mapping)

    build(0, {})
    return tuple(found[:limit])


# ---------------------------------------------------------------------------
# path enumeration
# ---------------------------------------------------------------------------


def _mesh_key(carrier: pm.CupCarrier):
    return (carrier.vertices, carrier.face_tuple, carrier.labels)


def _apply_step(ring, carrier: pm.CupCarrier, step):
    kind = step[0]
    if kind == "1-3":
        certificate = pz.z_stellar_subdivide(
            carrier, step[1], ring.from_payload(tuple(step[2]))
        )
    elif kind == "3-1":
        certificate = pz.z_vertex_remove(carrier, step[1])
    elif kind == "2-2":
        certificate = pz.z_edge_flip(carrier, step[1])
    else:
        raise PhiMovegraphError(f"unknown step kind {kind!r}")
    after = pm.CupCarrier(
        ring, carrier.name + "'",
        certificate.vertices_after, certificate.faces_after,
        certificate.labels_after, certificate.closed,
    )
    return after, certificate


def enumerate_steps(ring, carrier: pm.CupCarrier, policy: str):
    """Every legal move from ``carrier`` (legality = the frozen guards
    accept; probing constructs the certificate, which self-verifies)."""
    _require_ring(ring)
    label_payload = ring.payload(policy_element(ring, policy))
    steps = []
    for face in carrier.face_tuple:
        steps.append(("1-3", tuple(face), tuple(label_payload)))
    for vid in carrier.vertices:
        steps.append(("3-1", vid))
    for edge in carrier.edge_set():
        steps.append(("2-2", tuple(edge)))
    legal = []
    for step in steps:
        try:
            _, certificate = _apply_step(ring, carrier, step)
        except (pz.PhiZError, pm.PhiMError):
            continue
        legal.append((step, certificate))
    # deterministic order: kind order 1-3 < 2-2 < 3-1 by descriptor
    return tuple(sorted(legal, key=lambda item: json.dumps(item[0], default=list)))


@dataclass(frozen=True)
class PathRecord:
    """One enumerated path: descriptors, endpoint mesh key, Phi payload,
    cumulative defect sum, per-step certificate digests."""

    steps: tuple
    mesh_key: tuple
    phi_payload: tuple
    defect_sum: tuple
    cert_digests: tuple[str, ...]


def explore_paths(ring, carrier: pm.CupCarrier, policy: str, depth: int,
                  path_limit: int = 20000) -> tuple[PathRecord, ...]:
    """Every move path of length <= depth from ``carrier`` (deterministic
    DFS), each screened for telescoping (fail-closed)."""
    _require_ring(ring)
    if depth < 0:
        raise PhiMovegraphError("depth must be nonnegative")
    phi_start = carrier.phi_m()
    paths = []
    children_cache = {}

    def children_of(current: pm.CupCarrier):
        key = _mesh_key(current)
        if key not in children_cache:
            children_cache[key] = enumerate_steps(ring, current, policy)
        return children_cache[key]

    def walk(current: pm.CupCarrier, steps, certs, defect_sum):
        if len(paths) > path_limit:
            raise PhiMovegraphError("the path enumeration exceeded its scale guard")
        phi_payload = ring.payload(current.phi_m())
        # telescoping screen: Phi(end) - Phi(start) == sum of defects
        gap = _payload_add(ring, phi_payload, _payload_neg(ring, ring.payload(phi_start)))
        if not _payload_equal(gap, defect_sum):
            raise PhiMovegraphError("a path failed its telescoping screen")
        paths.append(PathRecord(
            steps=tuple(steps),
            mesh_key=_mesh_key(current),
            phi_payload=tuple(phi_payload),
            defect_sum=tuple(defect_sum),
            cert_digests=tuple(c.digest for c in certs),
        ))
        if len(steps) >= depth:
            return
        for step, certificate in children_of(current):
            after, _ = _apply_step(ring, current, step)
            walk(
                after,
                steps + [step],
                certs + [certificate],
                _payload_add(ring, defect_sum, certificate.defect),
            )

    walk(carrier, [], [], ring.payload(ring.zero()))
    return tuple(paths)


# ---------------------------------------------------------------------------
# relations
# ---------------------------------------------------------------------------


def classify_kind(steps1, steps2) -> str:
    if not steps1 and not steps2:
        raise PhiMovegraphError("a relation needs at least one nonempty path")
    if not steps1 or not steps2:
        return "roundtrip"
    if sorted(steps1) == sorted(steps2):
        if len(steps1) == 2:
            kinds = {s[0] for s in steps1}
            if kinds == {"1-3"}:
                return "square-1-3"
            if kinds == {"2-2"}:
                return "square-2-2"
            return "square-mixed"
        if len(steps1) == 3:
            return "reorder-3"
        return "reorder-n"
    return "relation"


def _fold(ring, carrier: pm.CupCarrier, face):
    value = ring.unit()
    table = carrier.label_table
    for vid in face:
        value = ring.multiply(value, table[vid])
    return value


def _odd_letter_profile(ring, carrier: pm.CupCarrier, face):
    """``[(position, generator index)]`` of the odd-degree letters in
    ascending face order (labels are atoms — screened)."""
    table = carrier.label_table
    profile = []
    for position, vid in enumerate(face):
        element = table[vid]
        if ring.degree_of(element) % 2 == 0:
            continue
        coefficients = element.coefficients
        nonzero = [i for i, c in enumerate(coefficients) if c]
        if len(nonzero) != 1 or coefficients[nonzero[0]] != 1:
            raise PhiMovegraphError("the decode needs atom labels (odd letter)")
        mono = ring.basis[nonzero[0]]
        ones = [i for i, e in enumerate(mono) if e]
        if len(ones) != 1:
            raise PhiMovegraphError("an odd atom must be a single generator")
        profile.append((position, ones[0]))
    return profile


def _decode_face(ring, carrier1, carrier2, face1, face2):
    """``(eps, fold1, fold2)`` with ``fold2 == eps * fold1`` screened.

    Odd letters are matched by GENERATOR IDENTITY (degrees alone are
    ambiguous — two distinct degree-1 letters swap invisibly by degree;
    that swap is exactly the Koszul sign carrier).  Repeated equal odd
    letters pair arbitrarily — their fold is zero in a graded-commutative
    ring (``x x = -x x``), so the sign there is vacuous."""
    fold1 = _fold(ring, carrier1, face1)
    fold2 = _fold(ring, carrier2, face2)
    profile1 = _odd_letter_profile(ring, carrier1, face1)
    profile2 = _odd_letter_profile(ring, carrier2, face2)
    if sorted(g for _, g in profile1) != sorted(g for _, g in profile2):
        raise PhiMovegraphError("paired faces carry different odd letters")
    used = [False] * len(profile2)
    order = []
    for _, gen in profile1:
        for j, (_, gen2) in enumerate(profile2):
            if not used[j] and gen2 == gen:
                order.append(j)
                used[j] = True
                break
        else:
            raise PhiMovegraphError("odd-letter matching failed")
    degrees = tuple(1 for _ in profile1)  # all odd; sign depends on positions
    eps = pz.koszul_permutation_sign(order, degrees)
    if fold1.is_zero:
        # a zero fold (repeated odd letters are killed by the ring) makes
        # the sign VACUOUS — the greedy matching of equal generators is
        # arbitrary and may report -1 although the folds agree.  Normalize
        # to +1: only value-carrying flips are counted, never artifacts.
        eps = 1
    if fold2 != ring._scale(fold1, eps):
        raise PhiMovegraphError(
            "the per-face Koszul decode failed: "
            f"{ring.describe(fold1)} vs {ring.describe(fold2)}"
        )
    return eps, fold1, fold2


@dataclass(frozen=True)
class RelationRow:
    """One measured relation (two paths, canonically equal endpoints)."""

    carrier_name: str
    policy: str
    steps1: tuple
    steps2: tuple
    kind: str
    multiset_equal: bool
    tau: tuple
    tau_identity: bool
    phi1: tuple
    phi2: tuple
    discrepancy: tuple
    defect_sum1: tuple
    defect_sum2: tuple
    per_face_eps: tuple
    decoded_discrepancy: tuple
    even: bool
    f2_zero: bool
    repairing_checks: int
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.carrier_name, self.policy, _jsonable(self.steps1), _jsonable(self.steps2),
            self.kind, self.multiset_equal, self.tau, self.tau_identity,
            _jsonable(self.phi1), _jsonable(self.phi2), _jsonable(self.discrepancy),
            _jsonable(self.defect_sum1), _jsonable(self.defect_sum2),
            self.per_face_eps, _jsonable(self.decoded_discrepancy),
            self.even, self.f2_zero, self.repairing_checks,
        )

    def verifies(self, ring, start: pm.CupCarrier) -> bool:
        try:
            row = _measure_relation_impl(ring, start, self.policy, self.steps1, self.steps2)
        except (PhiMovegraphError, pz.PhiZError, pm.PhiMError):
            return False
        return row.digest == self.digest


def measure_relation(ring, start: pm.CupCarrier, policy: str,
                     steps1, steps2, replay_cache=None) -> RelationRow:
    """Measure one relation with every screen fail-closed."""
    return _measure_relation_impl(ring, start, policy, steps1, steps2, replay_cache)


def _measure_relation_impl(ring, start: pm.CupCarrier, policy: str,
                           steps1, steps2, replay_cache=None) -> RelationRow:
    _require_ring(ring)
    _require_atom_labels(ring, start)
    kind = classify_kind(steps1, steps2)
    if replay_cache is None:
        replay_cache = {}
    if steps1 in replay_cache:
        carrier1, certs1 = replay_cache[steps1]
    else:
        carrier1, certs1 = _replay(ring, start, steps1)
        replay_cache[steps1] = (carrier1, certs1)
    if steps2 in replay_cache:
        carrier2, certs2 = replay_cache[steps2]
    else:
        carrier2, certs2 = _replay(ring, start, steps2)
        replay_cache[steps2] = (carrier2, certs2)
    _require_atom_labels(ring, carrier1)
    _require_atom_labels(ring, carrier2)
    defect_sum1 = ring.payload(ring.zero())
    for c in certs1:
        defect_sum1 = _payload_add(ring, defect_sum1, c.defect)
    defect_sum2 = ring.payload(ring.zero())
    for c in certs2:
        defect_sum2 = _payload_add(ring, defect_sum2, c.defect)
    key1 = canonical_key(carrier1.face_tuple, carrier1.labels)
    key2 = canonical_key(carrier2.face_tuple, carrier2.labels)
    if key1 != key2:
        raise PhiMovegraphError("the two paths do not end at canonically equal meshes")
    tau_map = transporting_renumbering(
        carrier1.face_tuple, carrier1.labels, carrier2.face_tuple, carrier2.labels
    )
    vertices1 = carrier1.vertices
    tau = dict(zip(vertices1, tau_map))
    tau_identity = all(tau[v] == v for v in vertices1)
    phi1 = carrier1.phi_m()
    phi2 = carrier2.phi_m()
    discrepancy = ring.add(phi2, ring.negate(phi1))
    # telescoping corollary: defect-sum gap == discrepancy
    gap = _payload_add(ring, defect_sum2, _payload_neg(ring, defect_sum1))
    if not _payload_equal(gap, ring.payload(discrepancy)):
        raise PhiMovegraphError("the defect-sum gap must equal the discrepancy")
    if tau_identity and not discrepancy.is_zero:
        raise PhiMovegraphError("tau = id relations must have zero discrepancy")
    # per-face decode
    faces1 = carrier1.face_tuple
    faces2_set = set(carrier2.face_tuple)
    eps_entries = []
    decoded = ring.zero()
    for face1 in faces1:
        face2 = pm.canonical_face(tuple(tau[v] for v in face1))
        if face2 not in faces2_set:
            raise PhiMovegraphError("tau(F) is not a face of the second endpoint")
        eps, fold1, _ = _decode_face(ring, carrier1, carrier2, face1, face2)
        decoded = ring.add(decoded, ring._scale(fold1, eps - 1))
        eps_entries.append((tuple(face1), eps))
    if decoded != discrepancy:
        raise PhiMovegraphError("the per-face decode must reproduce the discrepancy")
    # even / F2-invisible screens
    even = all(coeff % 2 == 0 for coeff in discrepancy.coefficients)
    if not even:
        raise PhiMovegraphError("the discrepancy must be coefficient-wise even")
    if not ring.mod2_reduce(discrepancy).is_zero:
        raise PhiMovegraphError("the discrepancy must be F2-invisible")
    # re-pairing invariance wherever automorphisms exist
    repairing = 0
    for sigma_map in automorphism_maps(carrier1.face_tuple, carrier1.labels):
        sigma = dict(zip(vertices1, sigma_map))
        total = ring.zero()
        for face1 in faces1:
            face2 = pm.canonical_face(tuple(tau[sigma[v]] for v in face1))
            if face2 not in faces2_set:
                raise PhiMovegraphError("tau-sigma does not carry faces onto faces")
            _, fold1, fold2 = _decode_face(ring, carrier1, carrier2, face1, face2)
            total = ring.add(total, ring.add(fold2, ring.negate(fold1)))
        if total != discrepancy:
            raise PhiMovegraphError("the discrepancy must be re-pairing invariant")
        repairing += 1
    row = RelationRow(
        carrier_name=start.name,
        policy=policy,
        steps1=tuple(steps1),
        steps2=tuple(steps2),
        kind=kind,
        multiset_equal=sorted(steps1) == sorted(steps2),
        tau=tuple(tau_map),
        tau_identity=tau_identity,
        phi1=ring.payload(phi1),
        phi2=ring.payload(phi2),
        discrepancy=ring.payload(discrepancy),
        defect_sum1=tuple(defect_sum1),
        defect_sum2=tuple(defect_sum2),
        per_face_eps=tuple(eps_entries),
        decoded_discrepancy=ring.payload(decoded),
        even=even,
        f2_zero=True,
        repairing_checks=repairing,
        digest="pending",
    )
    object.__setattr__(row, "digest", _digest(row._digest_input()))
    return row


def _replay(ring, start: pm.CupCarrier, steps):
    current = start
    certs = []
    for step in steps:
        current, certificate = _apply_step(ring, current, step)
        certs.append(certificate)
    return current, certs


# ---------------------------------------------------------------------------
# the census
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class MovegraphRow:
    """The move-graph census for one (carrier, policy, depth)."""

    ring_name: str
    carrier_name: str
    policy: str
    depth: int
    paths: int
    nodes_id: int
    nodes_canonical: int
    orbit_sizes: tuple
    relation_pairs_seen: int
    relations_measured: int
    capped_buckets: int
    counts_by_kind: tuple
    tau_identity_relations: int
    tau_identity_nonzero: int
    tau_other_zero: int
    tau_other_nonzero: int
    all_even: bool
    all_f2_zero: bool
    decode_all: bool
    repairing_checks: int
    signflip_relations: int
    max_signflip_faces: int
    rows_digest_replayed: int
    full_replay_cap: int
    nonzero_kinds: tuple
    witness_digests: tuple
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.ring_name, self.carrier_name, self.policy, self.depth,
            self.paths, self.nodes_id, self.nodes_canonical, self.orbit_sizes,
            self.relation_pairs_seen, self.relations_measured, self.capped_buckets,
            self.counts_by_kind, self.tau_identity_relations, self.tau_identity_nonzero,
            self.tau_other_zero, self.tau_other_nonzero,
            self.all_even, self.all_f2_zero, self.decode_all, self.repairing_checks,
            self.signflip_relations, self.max_signflip_faces,
            self.rows_digest_replayed, self.full_replay_cap,
            self.nonzero_kinds, self.witness_digests,
        )

    def verifies(self, ring, carrier: pm.CupCarrier) -> bool:
        try:
            row = classify_movegraph(
                ring, carrier, self.policy, self.depth,
                pair_cap=24, witness_limit=8,
            )
        except (PhiMovegraphError, pz.PhiZError, pm.PhiMError):
            return False
        return row.digest == self.digest

def classify_movegraph(ring, carrier: pm.CupCarrier, policy: str, depth: int,
                       pair_cap: int = 24, witness_limit: int = 8) -> MovegraphRow:
    """Explore, bucket by canonical endpoint, measure every relation."""
    _require_ring(ring)
    _require_atom_labels(ring, carrier)
    policy_element(ring, policy)  # fail-closed on unknown policies
    paths = explore_paths(ring, carrier, policy, depth)
    buckets = {}
    canonical_keys = set()
    for record in paths:
        key = _canonical_key_memo(record.mesh_key[1], record.mesh_key[2])
        canonical_keys.add(key)
        buckets.setdefault(key, []).append(record)

    def ordered_paths(record):
        return (len(record.steps), json.dumps(record.steps, default=list))
    seen_pairs = 0
    capped = 0
    measured = 0
    kind_counts = {}
    tau_id = 0
    tau_id_nonzero = 0
    tau_other_zero = 0
    tau_other_nonzero = 0
    all_even = True
    all_f2 = True
    decode_all = True
    repairing = 0
    signflip_relations = 0
    max_signflip_faces = 0
    nonzero_kinds = set()
    witness_digests = []
    nonzero_witnesses = []
    replay_cache = {}
    rows_digest_replayed = 0
    full_replay_cap = 1200
    for key in sorted(buckets, key=lambda k: json.dumps(k, default=list)):
        members = sorted(buckets[key], key=ordered_paths)
        pairs = [(i, j) for i in range(len(members)) for j in range(i + 1, len(members))]
        seen_pairs += len(pairs)
        if len(pairs) > pair_cap:
            capped += 1
            pairs = pairs[:pair_cap]
        for i, j in pairs:
            record1, record2 = members[i], members[j]
            row = measure_relation(
                ring, carrier, policy, record1.steps, record2.steps,
                replay_cache=replay_cache,
            )
            measured += 1
            # digest replay: every row while small, then every 8th (recorded)
            if measured <= full_replay_cap or measured % 8 == 0:
                if not row.verifies(ring, carrier):
                    raise PhiMovegraphError("a relation row failed digest replay")
                rows_digest_replayed += 1
            kind_counts[row.kind] = kind_counts.get(row.kind, 0) + 1
            if row.tau_identity:
                tau_id += 1
                if not _payload_equal(row.discrepancy, ring.payload(ring.zero())):
                    tau_id_nonzero += 1
            else:
                if _payload_equal(row.discrepancy, ring.payload(ring.zero())):
                    tau_other_zero += 1
                else:
                    tau_other_nonzero += 1
                    nonzero_kinds.add(row.kind)
                    nonzero_witnesses.append(row)
            if not row.even:
                all_even = False
            if not row.f2_zero:
                all_f2 = False
            flips = sum(1 for _, eps in row.per_face_eps if eps == -1)
            if flips:
                signflip_relations += 1
                max_signflip_faces = max(max_signflip_faces, flips)
            repairing += row.repairing_checks
    nonzero_witnesses.sort(key=lambda r: (len(r.steps1) + len(r.steps2),
                                          json.dumps(r.steps1, default=list),
                                          json.dumps(r.steps2, default=list)))
    for witness in nonzero_witnesses[:witness_limit]:
        witness_digests.append(witness.digest)
    orbit_sizes = {}
    for record in paths:
        key = _canonical_key_memo(record.mesh_key[1], record.mesh_key[2])
        orbit_sizes.setdefault(key, set()).add(record.mesh_key)
    orbit_profile = tuple(sorted(len(v) for v in orbit_sizes.values()))
    result = MovegraphRow(
        ring_name=ring.name,
        carrier_name=carrier.name,
        policy=policy,
        depth=depth,
        paths=len(paths),
        nodes_id=len({record.mesh_key for record in paths}),
        nodes_canonical=len(canonical_keys),
        orbit_sizes=orbit_profile,
        relation_pairs_seen=seen_pairs,
        relations_measured=measured,
        capped_buckets=capped,
        counts_by_kind=tuple(sorted(kind_counts.items())),
        tau_identity_relations=tau_id,
        tau_identity_nonzero=tau_id_nonzero,
        tau_other_zero=tau_other_zero,
        tau_other_nonzero=tau_other_nonzero,
        all_even=all_even,
        all_f2_zero=all_f2,
        decode_all=decode_all,
        repairing_checks=repairing,
        signflip_relations=signflip_relations,
        max_signflip_faces=max_signflip_faces,
        rows_digest_replayed=rows_digest_replayed,
        full_replay_cap=full_replay_cap,
        nonzero_kinds=tuple(sorted(nonzero_kinds)),
        witness_digests=tuple(witness_digests),
        digest="pending",
    )
    object.__setattr__(result, "digest", _digest(result._digest_input()))
    return result


# ---------------------------------------------------------------------------
# the fixture menu and the table
# ---------------------------------------------------------------------------


def grid_carrier_z(ring: pz.GradedZRing) -> pm.CupCarrier:
    """The 3x3 grid torus over ``ring`` with the octahedron label pattern
    (vid mod 3 cycles unit, first generator, second generator)."""
    from apoly import homology_labels as hl

    if len(ring.gens) < 2:
        raise PhiMovegraphError("the grid carrier needs a two-generator ring")
    fixture = hl.torus_grid(3)
    one = ring.unit()
    g1 = ring.monomial_element(tuple(1 if i == 0 else 0 for i in range(len(ring.gens))))
    g2 = ring.monomial_element(tuple(1 if i == 1 else 0 for i in range(len(ring.gens))))
    pattern = (one, g1, g2)
    labels = tuple(
        (vid, ring.payload(pattern[vid % 3])) for vid in fixture.vertices
    )
    return pm.CupCarrier(
        ring, "grid-on-T2 (Z)", tuple(fixture.vertices),
        tuple(tuple(t) for t in fixture.triangles), labels, closed=True,
    )


def renumbering_sign_activity(ring, carrier: pm.CupCarrier, ordering):
    """The convention probe: per-face Koszul signs under an EXPLICIT
    label-preserving renumbering (``ordering[position] = old vertex``).

    Returns ``(flips, total_faces, pattern)`` where ``flips`` counts faces
    with ``eps = -1``.  Exhibits that reordering signs live in the
    RENAMING itself — the zero-discrepancy census result is then a
    property of the move graph's canonical transport, not an
    impossibility.  Fail-closed: the renumbering must be label-preserving
    and mesh-preserving (an automorphism of the labeled mesh)."""
    _require_ring(ring)
    _require_atom_labels(ring, carrier)
    vertices = carrier.vertices
    if sorted(ordering) != list(vertices):
        raise PhiMovegraphError("the probe needs a permutation of the vertices")
    rank = {v: position for position, v in enumerate(ordering)}
    label_table = dict(carrier.labels)
    for v in vertices:
        if tuple(label_table[rank[v]]) != tuple(label_table[v]):
            raise PhiMovegraphError("the probe renumbering must preserve labels")
    new_labels = tuple(sorted((rank[v], payload) for v, payload in carrier.labels))
    new_faces = tuple(sorted(pm.canonical_face(tuple(rank[v] for v in face))
                             for face in carrier.face_tuple))
    carrier2 = pm.CupCarrier(
        ring, carrier.name + " (renumbered)", tuple(sorted(rank[v] for v in vertices)),
        new_faces, new_labels, carrier.closed,
    )
    flips = 0
    pattern = []
    tau = {v: rank[v] for v in vertices}
    for face in carrier.face_tuple:
        face2 = pm.canonical_face(tuple(tau[v] for v in face))
        eps, _, _ = _decode_face(ring, carrier, carrier2, face, face2)
        pattern.append(eps)
        if eps == -1:
            flips += 1
    return flips, len(carrier.face_tuple), tuple(pattern)


def movegraph_fixtures(ring: pz.GradedZRing):
    """The frozen carrier menu plus the grid torus (deterministic order)."""
    _require_ring(ring)
    carriers = pz.frozen_carriers(ring)
    menu = (
        carriers["triangle"], carriers["square"],
        carriers["tetrahedron"], carriers["octahedron"],
        grid_carrier_z(ring),
    )
    return menu


DEPTHS = {"triangle (Z)": 3, "founding square (Z)": 3, "dT3-on-T2 (Z)": 3,
          "octahedron-on-T2 (Z)": 3, "grid-on-T2 (Z)": 2}


def movegraph_table(pair_cap: int = 24, witness_limit: int = 8) -> dict:
    """The full table: both policies over the fixture menu (full replay)."""
    ring = pz.torus_ring_z()
    rows = []
    for carrier in movegraph_fixtures(ring):
        if carrier.name not in DEPTHS:
            raise PhiMovegraphError(f"no declared depth for {carrier.name!r}")
        depth = DEPTHS[carrier.name]
        for policy in ("inert", "letter"):
            rows.append(classify_movegraph(
                ring, carrier, policy, depth,
                pair_cap=pair_cap, witness_limit=witness_limit,
            ))
    summary = {
        "ring": ring.name,
        "rows": [
            {
                "carrier": row.carrier_name, "policy": row.policy, "depth": row.depth,
                "paths": row.paths, "nodes_id": row.nodes_id,
                "nodes_canonical": row.nodes_canonical,
                "relation_pairs_seen": row.relation_pairs_seen,
                "relations_measured": row.relations_measured,
                "capped_buckets": row.capped_buckets,
                "counts_by_kind": row.counts_by_kind,
                "tau_identity_relations": row.tau_identity_relations,
                "tau_other_zero": row.tau_other_zero,
                "tau_other_nonzero": row.tau_other_nonzero,
                "signflip_relations": row.signflip_relations,
                "max_signflip_faces": row.max_signflip_faces,
                "rows_digest_replayed": row.rows_digest_replayed,
                "full_replay_cap": row.full_replay_cap,
                "repairing_checks": row.repairing_checks,
                "all_even": row.all_even, "decode_all": row.decode_all,
                "nonzero_kinds": row.nonzero_kinds,
                "digest": row.digest,
            }
            for row in rows
        ],
    }
    summary["digest"] = _digest(summary)
    return summary
