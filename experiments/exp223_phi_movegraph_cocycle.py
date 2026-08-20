"""Experiment 223 — exactness on bucket triangles (Work 2-24).

Sections:
  A  setup and the endpoint-potential coboundary
  B  deterministic triangle selection and combination unranking
  C  the ten-row bucket-triangle census
  D  a nonzero triangle witness, all orientations, relation-edge agreement
  E  the flag-complex consequence: d is exact and H1 is zero
  F  forgeries and fail-closed guards
  G  direct algebraic delta-squared screens
  H  source-level boundaries and deterministic replay
"""

import ast
from itertools import combinations, permutations, product
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_movegraph as mg
from apoly import phi_movegraph_cocycle as mc
from apoly import phi_z as pz


GATES = []


def gate(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"GATE FAILED: {label} {detail}")
    GATES.append(label)
    print(f"gate ok ({len(GATES):02d}) - {label}"
          f"{(' - ' + detail) if detail else ''}")


def first_nonzero_triangle(ring, carrier, policy, depth):
    paths = mg.explore_paths(ring, carrier, policy, depth)
    buckets = {}
    for record in paths:
        key = mg._canonical_key_memo(record.mesh_key[1], record.mesh_key[2])
        buckets.setdefault(key, []).append(record)
    for key in sorted(buckets, key=str):
        members = sorted(buckets[key], key=lambda r: (len(r.steps), r.steps))
        for indices in mc.selected_triples(len(members), 24):
            records = tuple(members[i] for i in indices)
            carriers = tuple(mc._carrier_from_record(ring, carrier, r)
                             for r in records)
            row = mc._measure_triangle_records(
                ring, carrier, policy, records, carriers
            )
            if row.nonzero_edges:
                return row
    raise AssertionError("no nonzero triangle found")


def main():
    # ------------------------------------------------------------------
    print("== A: setup and endpoint potential ==")
    ring = pz.torus_ring_z()
    fixtures = mg.movegraph_fixtures(ring)
    triangle, square, tetra, octa, grid = fixtures
    gate("A1 frozen Z ring and F2 link",
         ring.f2_ring is not None and len(ring.gens) == 2)
    gate("A2 frozen movegraph fixture menu", [c.name for c in fixtures] == [
        "triangle (Z)", "founding square (Z)", "dT3-on-T2 (Z)",
        "octahedron-on-T2 (Z)", "grid-on-T2 (Z)",
    ])
    alpha = ring.monomial_element((1, 0))
    beta = ring.monomial_element((0, 1))
    p0 = ring.payload(ring.zero())
    p1 = ring.payload(ring.add(alpha, beta))
    p2 = ring.payload(ring.add(ring._scale(alpha, -3), ring._scale(beta, 2)))
    d01 = mc._payload_difference(ring, p1, p0)
    d12 = mc._payload_difference(ring, p2, p1)
    d02 = mc._payload_difference(ring, p2, p0)
    gate("A3 d = delta(endpoint Phi)",
         mc._payload_coboundary(ring, d01, d12, d02)
         == ring.payload(ring.zero()))

    # ------------------------------------------------------------------
    print("== B: deterministic triangle selection ==")
    for size in range(3, 13):
        expected = list(combinations(range(size), 3))
        got = [mc._unrank_triple(size, rank) for rank in range(len(expected))]
        if got != expected:
            raise AssertionError(f"combination unranking mismatch at {size}")
    gate("B1 lexicographic combination unranking (sizes 3..12)", True)
    sampled = mc.selected_triples(50, 24)
    gate("B2 capped sampler is unique and spread",
         len(sampled) == len(set(sampled)) == 24
         and sampled[0] == (0, 1, 2) and sampled[-1] == (47, 48, 49),
         f"first/last {sampled[0]}/{sampled[-1]}")
    gate("B3 uncapped sampler is exhaustive",
         mc.selected_triples(6, 24) == tuple(combinations(range(6), 3)))
    for bad_cap in (0, -1):
        try:
            mc.selected_triples(8, bad_cap)
            raise AssertionError("a nonpositive triangle cap was accepted")
        except mc.PhiCocycleError:
            pass
    gate("B4 nonpositive caps refused", True)

    # ------------------------------------------------------------------
    print("== C: ten-row triangle census ==")
    table = mc.cocycle_table()
    totals = {
        "paths": 0, "edges": 0, "triangles": 0, "measured": 0,
        "triangle_buckets": 0, "capped": 0, "sign_active": 0,
        "signflip_faces": 0, "face_checks": 0, "replayed": 0,
    }
    nonzero_profile = [0, 0, 0, 0]
    for entry in table["rows"]:
        print(
            f"  {entry['carrier']:>22} {entry['policy']:>6} d{entry['depth']}: "
            f"V/E/T {entry['paths']}/{entry['relation_edges_seen']}/"
            f"{entry['triangle_faces_seen']} measured {entry['triangles_measured']} "
            f"nz {entry['counts_by_nonzero_edges']} sf {entry['sign_active_triangles']}"
        )
        totals["paths"] += entry["paths"]
        totals["edges"] += entry["relation_edges_seen"]
        totals["triangles"] += entry["triangle_faces_seen"]
        totals["measured"] += entry["triangles_measured"]
        totals["triangle_buckets"] += entry["triangle_buckets"]
        totals["capped"] += entry["capped_buckets"]
        totals["sign_active"] += entry["sign_active_triangles"]
        totals["signflip_faces"] += entry["signflip_edge_faces"]
        totals["face_checks"] += entry["face_composition_checks"]
        totals["replayed"] += entry["rows_digest_replayed"]
        for count, number in entry["counts_by_nonzero_edges"]:
            nonzero_profile[count] += number
        if not all((entry["exact_all"], entry["coboundary_all"],
                    entry["transport_composition_all"],
                    entry["face_sign_composition_all"],
                    entry["face_coboundary_all"], entry["h1_rank"] == 0)):
            raise AssertionError("a census row lost a screen")
    gate("C1 ten census rows, all screens green", len(table["rows"]) == 10)
    gate("C2 full flag-complex counts",
         totals["paths"] == 20620 and totals["edges"] == 259114
         and totals["triangles"] == 6120583
         and totals["triangle_buckets"] == 1711,
         str({k: totals[k] for k in ("paths", "edges", "triangles",
                                     "triangle_buckets")}))
    gate("C3 declared sampled counts",
         totals["measured"] == 34618 and totals["capped"] == 896,
         f"{totals['measured']} measured, {totals['capped']} capped buckets")
    gate("C4 exactness nonzero-edge profile",
         nonzero_profile == [24300, 0, 10167, 151], str(nonzero_profile))
    gate("C5 facewise sign activity",
         totals["sign_active"] == 22258
         and totals["signflip_faces"] == 91462
         and totals["face_checks"] == 464210,
         f"{totals['sign_active']} triangles / {totals['signflip_faces']} flips / "
         f"{totals['face_checks']} face checks")
    gate("C6 replay sampling recorded",
         totals["replayed"] == 539,
         f"{totals['replayed']} guarded triangle replays")

    # ------------------------------------------------------------------
    print("== D: nonzero triangle and orientations ==")
    witness = first_nonzero_triangle(ring, tetra, "letter", 3)
    gate("D1 nonzero discrepancy triangle",
         witness.nonzero_edges == 2 and witness.coboundary_zero
         and witness.coboundary == ring.payload(ring.zero()),
         f"nonzero edges {witness.nonzero_edges}, digest {witness.digest[:16]}")
    gate("D2 canonical transports compose",
         witness.transport_composes and witness.tau12 != ())
    gate("D3 Koszul signs and local coboundaries compose",
         witness.face_signs_compose and witness.face_coboundaries_zero
         and witness.signflip_edge_faces > 0,
         f"{witness.signflip_edge_faces} flipped edge-faces")
    steps = (witness.steps0, witness.steps1, witness.steps2)
    oriented = []
    for order in permutations(range(3)):
        row = mc.measure_triangle(
            ring, tetra, "letter", *(steps[index] for index in order)
        )
        if not (row.coboundary_zero and row.transport_composes
                and row.face_signs_compose and row.face_coboundaries_zero):
            raise AssertionError(f"orientation {order} failed")
        oriented.append(row.digest)
    gate("D4 all six triangle orientations replay", len(set(oriented)) == 6)
    relations = (
        mg.measure_relation(ring, tetra, "letter", witness.steps0, witness.steps1),
        mg.measure_relation(ring, tetra, "letter", witness.steps1, witness.steps2),
        mg.measure_relation(ring, tetra, "letter", witness.steps0, witness.steps2),
    )
    gate("D5 Work-2-23 relation-edge agreement",
         tuple(r.discrepancy for r in relations)
         == (witness.d01, witness.d12, witness.d02)
         and tuple(r.tau for r in relations)
         == (witness.tau01, witness.tau12, witness.tau02))

    # ------------------------------------------------------------------
    print("== E: flag-complex consequence ==")
    gate("E1 every row has H1 rank zero by bucket-simplex construction",
         all(entry["h1_rank"] == 0 for entry in table["rows"]))
    gate("E2 exactness forbids exactly one nonzero edge",
         nonzero_profile[1] == 0)
    gate("E3 nontrivial three-edge cancellation occurs",
         nonzero_profile[3] == 151)
    gate("E4 discrepancy remains even and F2-invisible",
         witness.all_edges_even and witness.all_edges_f2_zero)

    # ------------------------------------------------------------------
    print("== F: forgeries and guards ==")
    forged = mc.TriangleRow(
        **{name: getattr(witness, name) for name in (
            "carrier_name", "policy", "steps0", "steps1", "steps2",
            "phi0", "phi1", "phi2", "tau01", "tau12", "tau02",
            "transport_composes", "d01", "d12", "d02", "coboundary",
            "coboundary_zero", "exact_from_potential", "face_composition_checks",
            "face_signs_compose", "face_coboundaries_zero",
            "signflip_edge_faces", "nonzero_edges", "all_edges_even",
            "all_edges_f2_zero")},
        digest=witness.digest,
    )
    object.__setattr__(forged, "nonzero_edges", witness.nonzero_edges + 1)
    gate("F1 field tamper rejected by the seal",
         forged.nonzero_edges != witness.nonzero_edges
         and not forged.verifies(ring, tetra))
    resealed = mc.TriangleRow(
        **{name: getattr(forged, name) for name in (
            "carrier_name", "policy", "steps0", "steps1", "steps2",
            "phi0", "phi1", "phi2", "tau01", "tau12", "tau02",
            "transport_composes", "d01", "d12", "d02", "coboundary",
            "coboundary_zero", "exact_from_potential", "face_composition_checks",
            "face_signs_compose", "face_coboundaries_zero",
            "signflip_edge_faces", "nonzero_edges", "all_edges_even",
            "all_edges_f2_zero")},
        digest=mc._digest(forged._digest_input()),
    )
    gate("F2 re-sealed semantic forgery rejected by replay",
         resealed.digest != witness.digest and not resealed.verifies(ring, tetra))
    try:
        mc.measure_triangle(ring, tetra, "letter",
                            witness.steps0, witness.steps0, witness.steps2)
        raise AssertionError("duplicate triangle vertices were accepted")
    except mc.PhiCocycleError as exc:
        gate("F3 duplicate paths refused", "distinct" in str(exc))
    paths = mg.explore_paths(ring, tetra, "letter", 1)
    alien = next(record for record in paths
                 if mg._canonical_key_memo(record.mesh_key[1], record.mesh_key[2])
                 != mg._canonical_key_memo(paths[0].mesh_key[1], paths[0].mesh_key[2]))
    try:
        mc.measure_triangle(ring, tetra, "letter",
                            witness.steps0, witness.steps1, alien.steps)
        raise AssertionError("an alien endpoint was accepted")
    except mc.PhiCocycleError as exc:
        gate("F4 paths from different buckets refused", "canonical bucket" in str(exc))
    try:
        mc.measure_triangle(ring, tetra, "inert",
                            witness.steps0, witness.steps1, witness.steps2)
        raise AssertionError("a false policy was accepted")
    except mc.PhiCocycleError as exc:
        gate("F5 false label policy refused", "policy label" in str(exc))
    try:
        mc.classify_cocycle(ring, triangle, "unknown", 2)
        raise AssertionError("an unknown policy was accepted")
    except mg.PhiMovegraphError:
        gate("F6 unknown policy refused", True)

    # ------------------------------------------------------------------
    print("== G: direct delta-squared screens ==")
    elements = []
    for ca, cb in product(range(-2, 3), repeat=2):
        elements.append(ring.payload(ring.add(
            ring._scale(alpha, ca), ring._scale(beta, cb)
        )))
    checked = 0
    for index in range(0, len(elements) - 2):
        q0, q1, q2 = elements[index:index + 3]
        cob = mc._payload_coboundary(
            ring,
            mc._payload_difference(ring, q1, q0),
            mc._payload_difference(ring, q2, q1),
            mc._payload_difference(ring, q2, q0),
        )
        if cob != ring.payload(ring.zero()):
            raise AssertionError("delta squared failed on a direct ring triple")
        checked += 1
    gate("G1 delta squared zero on direct ring triples", checked == 23,
         f"{checked} triples")
    gate("G2 witness exactness is endpoint subtraction",
         witness.d01 == mc._payload_difference(ring, witness.phi1, witness.phi0)
         and witness.d12 == mc._payload_difference(ring, witness.phi2, witness.phi1)
         and witness.d02 == mc._payload_difference(ring, witness.phi2, witness.phi0))

    # ------------------------------------------------------------------
    print("== H: source and determinism ==")
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(here, "..", "apoly", "phi_movegraph_cocycle.py")
    with open(module_path) as handle:
        source = handle.read()
    tree = ast.parse(source)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(f"apoly.{alias.name}" for alias in node.names)
    gate("H1 frozen import boundary",
         roots == {"apoly.phi_m", "apoly.phi_movegraph", "apoly.phi_z"},
         str(sorted(roots)))
    gate("H2 no sympy and fail-closed surface",
         "sympy" not in source and source.count("raise PhiCocycleError(") >= 20,
         f"{source.count('raise PhiCocycleError(')} raise sites")
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        if result.returncode:
            raise AssertionError(result.stdout)
    gate("H3 pyflakes clean", True)
    again = mc.classify_cocycle(ring, triangle, "inert", 3)
    first = next(entry for entry in table["rows"]
                 if entry["carrier"] == triangle.name and entry["policy"] == "inert")
    gate("H4 deterministic row replay", again.digest == first["digest"])
    gate("H5 serialized table digest",
         table["digest"]
         == "859f91131202c382b99cdaa6b9abdb50bb965fa27c9505bb2d09d8d4e859dbab",
         table["digest"])

    print()
    print(f"all {len(GATES)} gates passed")


if __name__ == "__main__":
    main()
