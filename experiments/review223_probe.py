"""Review 223 — independent read-only attack on the exact-cocycle slice.

R1  recount bucket vertices/edges/triangles independently
R2  endpoint-coordinate derivation of d and delta d on sampled triangles
R3  probe-local transport/sign composition and facewise cancellation
R4  explicit F2 boundary-matrix ranks: bucket flag complexes have H1 = 0
R5  orientation and forgery attacks
R6  source boundaries and deterministic replay
"""

import ast
from itertools import combinations, permutations
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_m as pm
from apoly import phi_movegraph as mg
from apoly import phi_movegraph_cocycle as mc
from apoly import phi_z as pz


FINDINGS = []


def record(rid, text):
    FINDINGS.append((rid, text))
    print(f"[{rid}] {text}")


def probe_rank_f2(columns, row_count):
    """Column rank over F2 using integer bitsets (probe-local)."""
    pivots = {}
    for support in columns:
        vector = sum(1 << row for row in support)
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = vector
                break
            vector ^= pivots[pivot]
    if any(pivot >= row_count for pivot in pivots):
        raise AssertionError("probe pivot outside its row space")
    return len(pivots)


def probe_fold(ring, carrier, face):
    """Coefficient payload from an independent odd-letter bubble sort."""
    labels = dict(carrier.labels)
    letters = []
    for vertex in face:
        payload = tuple(labels[vertex])
        if payload == tuple(ring.payload(ring.unit())):
            continue
        basis_index = payload.index(1)
        monomial = ring.basis[basis_index]
        letters.append(monomial.index(1))
    sign = 1
    for end in range(len(letters), 0, -1):
        for index in range(end - 1):
            if letters[index] > letters[index + 1]:
                letters[index], letters[index + 1] = \
                    letters[index + 1], letters[index]
                sign = -sign
    if len(set(letters)) != len(letters):
        return (0,) * len(ring.basis)
    monomial = tuple(1 if index in letters else 0
                     for index in range(len(ring.gens)))
    payload = [0] * len(ring.basis)
    payload[ring.monomial_index[monomial]] = sign
    return tuple(payload)


def endpoint(ring, start, record_path):
    vertices, faces, labels = record_path.mesh_key
    return pm.CupCarrier(
        ring, start.name + " (probe endpoint)", vertices, faces, labels, start.closed
    )


def bucket_records(ring, carrier, policy, depth):
    paths = mg.explore_paths(ring, carrier, policy, depth)
    buckets = {}
    for record_path in paths:
        key = mg._canonical_key_memo(record_path.mesh_key[1], record_path.mesh_key[2])
        buckets.setdefault(key, []).append(record_path)
    for members in buckets.values():
        members.sort(key=lambda row: (len(row.steps), row.steps))
    return paths, buckets


def main():
    ring = pz.torus_ring_z()
    triangle, square, tetra, _, _ = mg.movegraph_fixtures(ring)

    # ------------------------------------------------------------------
    # R1: independent bucket recount
    # ------------------------------------------------------------------
    paths, buckets = bucket_records(ring, tetra, "letter", 3)
    edge_count = sum(len(members) * (len(members) - 1) // 2
                     for members in buckets.values())
    triangle_count = sum(len(members) * (len(members) - 1)
                         * (len(members) - 2) // 6
                         for members in buckets.values())
    triangle_buckets = sum(len(members) >= 3 for members in buckets.values())
    row = mc.classify_cocycle(ring, tetra, "letter", 3)
    assert (len(paths), len(buckets), edge_count, triangle_count, triangle_buckets) == (
        row.paths, row.canonical_buckets, row.relation_edges_seen,
        row.triangle_faces_seen, row.triangle_buckets,
    )
    record("R1", f"probe-side bucket recount matches tetra-letter row: "
           f"{len(paths)} vertices, {edge_count} edges, {triangle_count} "
           f"triangles in {triangle_buckets} triangle-bearing buckets")

    # ------------------------------------------------------------------
    # R2/R3: sampled endpoint arithmetic and face transport
    # ------------------------------------------------------------------
    checked = 0
    nonzero = 0
    face_checks = 0
    for key in sorted(buckets, key=str):
        members = buckets[key]
        for indices in mc.selected_triples(len(members), 5):
            records = tuple(members[index] for index in indices)
            carriers = tuple(endpoint(ring, tetra, record_path)
                             for record_path in records)
            measured = mc._measure_triangle_records(
                ring, tetra, "letter", records, carriers
            )
            phi = [record_path.phi_payload for record_path in records]
            probe_d01 = tuple(b - a for a, b in zip(phi[0], phi[1]))
            probe_d12 = tuple(b - a for a, b in zip(phi[1], phi[2]))
            probe_d02 = tuple(b - a for a, b in zip(phi[0], phi[2]))
            probe_cob = tuple(a + b - c
                              for a, b, c in zip(probe_d01, probe_d12, probe_d02))
            assert (probe_d01, probe_d12, probe_d02) == (
                measured.d01, measured.d12, measured.d02,
            )
            assert not any(probe_cob)
            nonzero += measured.nonzero_edges > 0

            tau01 = dict(zip(carriers[0].vertices, measured.tau01))
            tau12 = dict(zip(carriers[1].vertices, measured.tau12))
            tau02 = dict(zip(carriers[0].vertices, measured.tau02))
            for vertex in carriers[0].vertices:
                assert tau12[tau01[vertex]] == tau02[vertex]
            for face0 in carriers[0].face_tuple:
                face1 = tuple(sorted(tau01[v] for v in face0))
                face2 = tuple(sorted(tau02[v] for v in face0))
                face2_via1 = tuple(sorted(tau12[v] for v in face1))
                assert face2_via1 == face2
                folds = (
                    probe_fold(ring, carriers[0], face0),
                    probe_fold(ring, carriers[1], face1),
                    probe_fold(ring, carriers[2], face2),
                )
                if folds[0] == (0,) * len(ring.basis):
                    signs = (1, 1, 1)
                else:
                    sign01 = 1 if folds[1] == folds[0] else -1
                    sign12 = 1 if folds[2] == folds[1] else -1
                    sign02 = 1 if folds[2] == folds[0] else -1
                    signs = (sign01, sign12, sign02)
                assert signs[0] * signs[1] == signs[2]
                local_factor = ((signs[0] - 1)
                                + signs[0] * (signs[1] - 1)
                                - (signs[2] - 1))
                assert local_factor == 0
                face_checks += 1
            checked += 1
            if checked >= 80:
                break
        if checked >= 80:
            break
    record("R2", f"{checked} tetra-letter triangles re-derived by raw "
           f"coefficient subtraction: d01+d12-d02=0; {nonzero} carried a "
           f"nonzero edge")
    record("R3", f"canonical transports and probe-local odd-letter signs "
           f"compose on {face_checks} face traversals; local coboundary "
           f"factors vanish before summing")

    # ------------------------------------------------------------------
    # R4: explicit H1 ranks on the small bucket complexes
    # ------------------------------------------------------------------
    rank_rows = []
    for carrier in (triangle, square):
        small_paths, small_buckets = bucket_records(
            ring, carrier, "inert", mg.DEPTHS[carrier.name]
        )
        total_h1 = 0
        for members in small_buckets.values():
            size = len(members)
            edges = list(combinations(range(size), 2))
            triangles = list(combinations(range(size), 3))
            edge_index = {edge: index for index, edge in enumerate(edges)}
            d1_columns = [edge for edge in edges]
            d2_columns = [
                (edge_index[(a, b)], edge_index[(a, c)], edge_index[(b, c)])
                for a, b, c in triangles
            ]
            rank_d1 = probe_rank_f2(d1_columns, size)
            rank_d2 = probe_rank_f2(d2_columns, len(edges))
            h1 = len(edges) - rank_d1 - rank_d2
            assert h1 == 0
            total_h1 += h1
        rank_rows.append((carrier.name, len(small_paths), len(small_buckets), total_h1))
    record("R4", f"explicit probe-side F2 boundary ranks give H1=0 in every "
           f"triangle/square bucket: {rank_rows}")

    # ------------------------------------------------------------------
    # R5: orientation and forgery attacks
    # ------------------------------------------------------------------
    witness = None
    for members in buckets.values():
        for indices in mc.selected_triples(len(members), 24):
            records = tuple(members[index] for index in indices)
            carriers = tuple(endpoint(ring, tetra, item) for item in records)
            candidate = mc._measure_triangle_records(
                ring, tetra, "letter", records, carriers
            )
            if candidate.nonzero_edges:
                witness = candidate
                break
        if witness is not None:
            break
    steps = (witness.steps0, witness.steps1, witness.steps2)
    orientation_payloads = []
    for order in permutations(range(3)):
        oriented = mc.measure_triangle(
            ring, tetra, "letter", *(steps[index] for index in order)
        )
        assert oriented.coboundary_zero
        ordered_phi = tuple(
            (witness.phi0, witness.phi1, witness.phi2)[index]
            for index in order
        )
        expected = (
            mc._payload_difference(ring, ordered_phi[1], ordered_phi[0]),
            mc._payload_difference(ring, ordered_phi[2], ordered_phi[1]),
            mc._payload_difference(ring, ordered_phi[2], ordered_phi[0]),
        )
        assert (oriented.d01, oriented.d12, oriented.d02) == expected
        orientation_payloads.append((oriented.d01, oriented.d12, oriented.d02))
    assert len(orientation_payloads) == 6
    forged = mc.TriangleRow(
        **{field: getattr(witness, field) for field in (
            "carrier_name", "policy", "steps0", "steps1", "steps2",
            "phi0", "phi1", "phi2", "tau01", "tau12", "tau02",
            "transport_composes", "d01", "d12", "d02", "coboundary",
            "coboundary_zero", "exact_from_potential", "face_composition_checks",
            "face_signs_compose", "face_coboundaries_zero",
            "signflip_edge_faces", "nonzero_edges", "all_edges_even",
            "all_edges_f2_zero")},
        digest=witness.digest,
    )
    object.__setattr__(forged, "d01", tuple(value + 2 for value in forged.d01))
    assert not forged.verifies(ring, tetra)
    record("R5", "all six orientations carry the covariant edge values and "
           "zero coboundary; a field-tampered row with the old seal is rejected")

    # ------------------------------------------------------------------
    # R6: source boundary and determinism
    # ------------------------------------------------------------------
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(here, "..", "apoly", "phi_movegraph_cocycle.py")
    with open(module_path) as handle:
        source = handle.read()
    tree = ast.parse(source)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(f"apoly.{alias.name}" for alias in node.names)
    assert roots == {"apoly.phi_m", "apoly.phi_movegraph", "apoly.phi_z"}
    assert "sympy" not in source
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout
    again = mc.classify_cocycle(ring, tetra, "letter", 3)
    assert again.digest == row.digest
    record("R6", f"frozen imports only; no sympy; pyflakes clean; tetra-letter "
           f"row replays digest-identically ({row.digest[:16]}...)")

    print()
    print(f"review complete: {len(FINDINGS)} findings, all recorded")


if __name__ == "__main__":
    main()
