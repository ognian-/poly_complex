"""Review 224 — independent attack on elementary quotient coherence.

R1  probe-local guarded edge and disjoint-support square recount
R2  independent canonical/lift transition anomalies
R3  raw commutation on every square and every numbered source lift
R4  quotient-boundary curvature and endpoint holonomy
R5  gauge algebra and forgery attacks
R6  source boundaries and deterministic replay
"""

import ast
from dataclasses import replace
from itertools import combinations
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_m as pm
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_z as pz


FINDINGS = []


def record(rid, text):
    FINDINGS.append((rid, text))
    print(f"[{rid}] {text}")


def probe_canonical(ring, carrier):
    key, _ = mg.canonical_form(carrier.face_tuple, carrier.labels)
    faces, labels = key
    return pm.CupCarrier(
        ring, carrier.name + " (probe canonical)", tuple(range(len(labels))),
        faces, labels, carrier.closed,
    )


def probe_support(carrier, step):
    if step[0] == "1-3":
        return set(step[1])
    if step[0] == "2-2":
        edge = set(step[1])
        return {vertex for face in carrier.face_tuple
                if edge <= set(face) for vertex in face}
    vertex = step[1]
    return {item for face in carrier.face_tuple
            if vertex in face for item in face}


def probe_orders(vertices):
    values = list(vertices)
    candidates = (
        tuple(values), tuple(reversed(values)),
        tuple(values[1:] + values[:1]), tuple(values[2:] + values[:2]),
        tuple(values[::2] + values[1::2]),
        tuple(values[1::2] + values[::2]),
    )
    return tuple(dict.fromkeys(candidates))


def probe_renumber(ring, carrier, ordering):
    rank = {vertex: position for position, vertex in enumerate(ordering)}
    faces = tuple(sorted(
        pm.canonical_face(tuple(rank[vertex] for vertex in face))
        for face in carrier.face_tuple
    ))
    labels = tuple(sorted(
        (rank[vertex], payload) for vertex, payload in carrier.labels
    ))
    lift = pm.CupCarrier(
        ring, carrier.name + " (probe lift)", tuple(range(len(ordering))),
        faces, labels, carrier.closed,
    )
    return lift, rank


def probe_transport(step, mapping):
    if step[0] == "1-3":
        return ("1-3", pm.canonical_face(tuple(mapping[v] for v in step[1])),
                step[2])
    if step[0] == "2-2":
        return ("2-2", tuple(sorted(mapping[v] for v in step[1])))
    return ("3-1", mapping[step[1]])


def probe_difference(ring, target, source):
    return ring.payload(ring.add(target, ring.negate(source)))


def probe_edge(ring, canonical_source, step):
    raw, certificate = mg._apply_step(ring, canonical_source, step)
    target = probe_canonical(ring, raw)
    anomaly = probe_difference(ring, target.phi_m(), raw.phi_m())
    change = probe_difference(ring, target.phi_m(), canonical_source.phi_m())
    corrected = ring.payload(ring.add(
        ring.from_payload(tuple(certificate.defect)),
        ring.from_payload(tuple(anomaly)),
    ))
    assert corrected == change
    return raw, target, tuple(anomaly), tuple(certificate.defect), tuple(change)


def probe_raw_square(ring, source, step_a, step_b):
    after_a, _ = mg._apply_step(ring, source, step_a)
    final_ab, _ = mg._apply_step(ring, after_a, step_b)
    after_b, _ = mg._apply_step(ring, source, step_b)
    final_ba, _ = mg._apply_step(ring, after_b, step_a)
    assert mg.canonical_key(final_ab.face_tuple, final_ab.labels) == \
        mg.canonical_key(final_ba.face_tuple, final_ba.labels)
    return final_ab, final_ba, tuple(probe_difference(
        ring, final_ba.phi_m(), final_ab.phi_m()
    ))


def main():
    ring = pz.torus_ring_z()
    fixtures = mg.movegraph_fixtures(ring)
    zero = tuple(ring.payload(ring.zero()))
    rows = []
    total_edges = 0
    total_squares = 0
    square_kinds = {}

    # ------------------------------------------------------------------
    # R1: independent edge/square recount
    # ------------------------------------------------------------------
    for carrier in fixtures:
        source = probe_canonical(ring, carrier)
        for policy in ("inert", "letter"):
            steps = tuple(step for step, _ in mg.enumerate_steps(ring, source, policy))
            pairs = [
                (step_a, step_b) for step_a, step_b in combinations(steps, 2)
                if probe_support(source, step_a).isdisjoint(
                    probe_support(source, step_b)
                )
            ]
            total_edges += len(steps)
            total_squares += len(pairs)
            for step_a, step_b in pairs:
                kind = f"{step_a[0]}/{step_b[0]}"
                square_kinds[kind] = square_kinds.get(kind, 0) + 1
            rows.append((carrier, source, policy, steps, pairs))
    assert total_edges == 142 and total_squares == 206
    assert square_kinds == {"1-3/1-3": 98, "1-3/2-2": 108}
    record("R1", f"probe-local recount: {total_edges} guarded quotient edges; "
           f"{total_squares} disjoint-support squares {square_kinds}")

    # ------------------------------------------------------------------
    # R2: edge anomaly and numbered-lift recount
    # ------------------------------------------------------------------
    anomaly_values = {}
    canonical_nonzero = 0
    lift_varying = 0
    lift_any_nonzero = 0
    lift_profile = {}
    for _, source, _, steps, _ in rows:
        source_phi = source.phi_m()
        for step in steps:
            _, canonical_target, anomaly, _, _ = probe_edge(ring, source, step)
            anomaly_values[anomaly] = anomaly_values.get(anomaly, 0) + 1
            canonical_nonzero += anomaly != zero
            values = []
            for ordering in probe_orders(source.vertices):
                lift, rho = probe_renumber(ring, source, ordering)
                raw, _ = mg._apply_step(ring, lift, probe_transport(step, rho))
                target = probe_canonical(ring, raw)
                assert (target.face_tuple, target.labels) == \
                    (canonical_target.face_tuple, canonical_target.labels)
                source_correction = probe_difference(
                    ring, source_phi, lift.phi_m()
                )
                target_correction = probe_difference(
                    ring, target.phi_m(), raw.phi_m()
                )
                transition = tuple(a - b for a, b
                                   in zip(target_correction, source_correction))
                values.append(transition)
            distinct = len(set(values))
            lift_profile[distinct] = lift_profile.get(distinct, 0) + 1
            lift_varying += distinct > 1
            lift_any_nonzero += any(value != zero for value in values)
    two_ab = tuple(ring.payload(ring._scale(ring.monomial_element((1, 1)), 2)))
    four_ab = tuple(ring.payload(ring._scale(ring.monomial_element((1, 1)), 4)))
    assert anomaly_values == {zero: 128, two_ab: 6, four_ab: 8}
    assert canonical_nonzero == 14 and lift_varying == 37
    assert lift_any_nonzero == 45 and lift_profile == {1: 105, 2: 15, 3: 22}
    record("R2", f"independent endpoint subtraction: 14 canonical anomalies; "
           f"37/142 edges vary across numbered lifts, 45 are nonzero on at "
           f"least one lift; distinct-value profile {lift_profile}")

    # ------------------------------------------------------------------
    # R3: every raw square and source lift
    # ------------------------------------------------------------------
    raw_checked = 0
    lift_checked = 0
    for _, source, _, _, pairs in rows:
        for step_a, step_b in pairs:
            _, _, discrepancy = probe_raw_square(ring, source, step_a, step_b)
            assert discrepancy == zero
            raw_checked += 1
            for ordering in probe_orders(source.vertices):
                lift, rho = probe_renumber(ring, source, ordering)
                lifted_a = probe_transport(step_a, rho)
                lifted_b = probe_transport(step_b, rho)
                _, _, lifted_discrepancy = probe_raw_square(
                    ring, lift, lifted_a, lifted_b
                )
                assert lifted_discrepancy == zero
                lift_checked += 1
    assert raw_checked == 206 and lift_checked == 1236
    record("R3", f"all {raw_checked} raw elementary squares have zero branch "
           f"discrepancy; all {lift_checked} numbered-source-lift squares do too")

    # ------------------------------------------------------------------
    # R4: quotient curvature + endpoint holonomy on the active rows
    # ------------------------------------------------------------------
    active = 0
    checked = 0
    witness = None
    for carrier, source, policy, _, pairs in rows:
        if not pairs:
            continue
        for step_a, step_b in pairs:
            square = coh.measure_commuting_square(
                ring, carrier, policy, step_a, step_b
            )
            checked += 1
            if any(value != zero for value in square.boundary_transition_anomalies):
                active += 1
                if witness is None:
                    witness = square
            assert square.transition_curvature == zero
            assert square.raw_discrepancy == zero
            assert square.raw_signflip_faces == 0
            assert square.endpoint_holonomy_identity
            assert square.endpoint_holonomy_signflip_faces == 0
            assert square.source_lift_invariant
            assert not any(square.source_lift_signflip_faces)
    assert checked == 206 and active == 48
    record("R4", f"module-side certificate attacked on all {checked} squares: "
           f"{active} have nonzero boundary edge anomalies, but every transition "
           f"curvature and canonical endpoint holonomy is zero")

    # ------------------------------------------------------------------
    # R5: gauge algebra and forgeries
    # ------------------------------------------------------------------
    boundary = witness.boundary_transition_anomalies
    shifts = (
        witness.boundary_move_defects[0], witness.boundary_move_defects[1],
        witness.boundary_move_defects[2], witness.boundary_move_defects[3],
    )
    assert coh._gauge_curvature(ring, boundary, shifts) == \
        witness.transition_curvature
    forged = replace(witness, transition_curvature=two_ab)
    assert not forged.verifies(ring, next(
        carrier for carrier in fixtures if carrier.name == witness.carrier_name
    ))
    resealed = replace(forged, digest=coh._digest(forged._digest_input()))
    assert not resealed.verifies(ring, next(
        carrier for carrier in fixtures if carrier.name == witness.carrier_name
    ))
    record("R5", "probe gauge shift leaves square curvature fixed; field-tampered "
           "and re-sealed semantic square forgeries both fail verification")

    # ------------------------------------------------------------------
    # R6: source + deterministic row replay
    # ------------------------------------------------------------------
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(here, "..", "apoly", "phi_move_coherence.py")
    with open(module_path) as handle:
        source_text = handle.read()
    tree = ast.parse(source_text)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(f"apoly.{alias.name}" for alias in node.names)
    assert roots == {"apoly.phi_m", "apoly.phi_movegraph", "apoly.phi_z"}
    assert "sympy" not in source_text
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout
    octa = fixtures[3]
    first = coh.classify_coherence(ring, octa, "letter")
    second = coh.classify_coherence(ring, octa, "letter")
    assert first.digest == second.digest
    record("R6", f"frozen imports only; no sympy; pyflakes clean; "
           f"octahedron-letter row digest-identical ({first.digest[:16]}...)")

    print()
    print(f"review complete: {len(FINDINGS)} findings, all recorded")


if __name__ == "__main__":
    main()
