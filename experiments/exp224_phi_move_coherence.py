"""Experiment 224 — elementary quotient commuting squares (Work 2-25).

Sections:
  A  canonical quotient nodes, move supports, and numbered lifts
  B  ten-row rooted edge/square census
  C  edge anomalies: nonzero and lift-dependent, corrected quotient values
  D  elementary squares: raw interchange, anomaly curvature, holonomy
  E  gauge action and the flat commuting-square verdict
  F  anti-forgery and scope guards
  G  source boundaries and independent frozen-edge agreement
  H  deterministic replay and serialized digest
"""

import ast
from dataclasses import replace
from itertools import combinations
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_z as pz


GATES = []


def gate(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"GATE FAILED: {label} {detail}")
    GATES.append(label)
    print(f"gate ok ({len(GATES):02d}) - {label}"
          f"{(' - ' + detail) if detail else ''}")


def main():
    # ------------------------------------------------------------------
    print("== A: canonical quotient setup ==")
    ring = pz.torus_ring_z()
    fixtures = mg.movegraph_fixtures(ring)
    triangle, square, tetra, octa, grid = fixtures
    gate("A1 frozen ring and fixture menu",
         ring.f2_ring is not None and [carrier.name for carrier in fixtures] == [
             "triangle (Z)", "founding square (Z)", "dT3-on-T2 (Z)",
             "octahedron-on-T2 (Z)", "grid-on-T2 (Z)",
         ])
    canonical_grid, tau = coh.canonicalize_carrier(ring, grid)
    gate("A2 canonical node representative",
         coh._is_canonical(canonical_grid)
         and len(tau) == len(grid.vertices)
         and mg.canonical_key(grid.face_tuple, grid.labels)
         == (canonical_grid.face_tuple, canonical_grid.labels))
    orders = coh.lift_orderings(canonical_grid.vertices)
    lifted, rho = coh.renumber_lift(ring, canonical_grid, orders[1])
    gate("A3 six numbered lifts preserve the node",
         len(orders) == 6
         and mg.canonical_key(lifted.face_tuple, lifted.labels)
         == mg.canonical_key(canonical_grid.face_tuple, canonical_grid.labels)
         and len(set(rho)) == len(rho))
    grid_steps = tuple(step for step, _
                       in mg.enumerate_steps(ring, canonical_grid, "letter"))
    transported = coh.transport_step(
        grid_steps[0], dict(zip(canonical_grid.vertices, rho))
    )
    coh.step_support(lifted, transported)
    gate("A4 move descriptors transport to legal lift moves", True)

    # ------------------------------------------------------------------
    print("== B: rooted quotient census ==")
    table = coh.coherence_table()
    totals = {
        "nodes": 0, "edges": 0, "parallel": 0, "canonical_nonzero": 0,
        "canonical_sign": 0, "lift_obs": 0, "lift_vary": 0,
        "lift_any": 0, "squares": 0, "boundary_active": 0,
        "transition_curvature": 0, "raw_curvature": 0,
        "raw_sign": 0,
        "corrected_curvature": 0, "holonomy": 0,
        "holonomy_sign": 0,
        "lift_curvature": 0, "lift_sign": 0, "gauge_checks": 0,
        "edge_replays": 0, "square_replays": 0,
    }
    edge_kinds = {}
    square_kinds = {}
    anomaly_values = {}
    lift_profile = {}
    for entry in table["rows"]:
        print(
            f"  {entry['carrier']:>22} {entry['policy']:>6}: "
            f"N/E {entry['quotient_nodes']:>2}/{entry['root_edges']:<2} "
            f"a!=0 {entry['canonical_anomaly_nonzero']:<2} "
            f"lift vary/any {entry['lift_varying_edges']}/"
            f"{entry['lift_any_nonzero_edges']} squares {entry['independent_pairs']:<3} "
            f"active {entry['boundary_anomaly_active_squares']:<2} "
            f"curv {entry['transition_curvature_nonzero']} "
            f"hol {entry['endpoint_holonomy_nonidentity']}"
        )
        totals["nodes"] += entry["quotient_nodes"]
        totals["edges"] += entry["root_edges"]
        totals["parallel"] += entry["parallel_target_groups"]
        totals["canonical_nonzero"] += entry["canonical_anomaly_nonzero"]
        totals["canonical_sign"] += entry["canonical_sign_active_edges"]
        totals["lift_obs"] += entry["lift_observations"]
        totals["lift_vary"] += entry["lift_varying_edges"]
        totals["lift_any"] += entry["lift_any_nonzero_edges"]
        totals["squares"] += entry["independent_pairs"]
        totals["boundary_active"] += entry["boundary_anomaly_active_squares"]
        totals["transition_curvature"] += entry["transition_curvature_nonzero"]
        totals["raw_curvature"] += entry["raw_curvature_nonzero"]
        totals["raw_sign"] += entry["raw_sign_active_squares"]
        totals["corrected_curvature"] += entry["corrected_curvature_nonzero"]
        totals["holonomy"] += entry["endpoint_holonomy_nonidentity"]
        totals["holonomy_sign"] += entry["endpoint_holonomy_sign_active"]
        totals["lift_curvature"] += entry["source_lift_curvature_nonzero"]
        totals["lift_sign"] += entry["source_lift_sign_active"]
        totals["gauge_checks"] += entry["gauge_shift_checks"]
        totals["edge_replays"] += entry["edges_replayed"]
        totals["square_replays"] += entry["squares_replayed"]
        for kind, count in entry["edge_counts_by_kind"]:
            edge_kinds[kind] = edge_kinds.get(kind, 0) + count
        for kind, count in entry["square_counts_by_kind"]:
            square_kinds[kind] = square_kinds.get(kind, 0) + count
        for value, count in entry["canonical_anomaly_values"]:
            anomaly_values[tuple(value)] = anomaly_values.get(tuple(value), 0) + count
        for distinct, count in entry["lift_distinct_profile"]:
            lift_profile[distinct] = lift_profile.get(distinct, 0) + count
        if not all((entry["all_edges_corrected"], entry["all_gauge_invariant"],
                    entry["all_even"], entry["all_f2_zero"])):
            raise AssertionError("a coherence table row lost a screen")
    gate("B1 ten quotient rows", len(table["rows"]) == 10)
    gate("B2 node/edge profile",
         totals["nodes"] == 70 and totals["edges"] == 142
         and edge_kinds == {"1-3": 64, "2-2": 78}
         and totals["parallel"] == 40,
         f"{totals['nodes']} nodes / {totals['edges']} edges / "
         f"kinds {edge_kinds} / {totals['parallel']} parallel groups")
    zero = ring.payload(ring.zero())
    two_ab = ring.payload(ring._scale(ring.monomial_element((1, 1)), 2))
    four_ab = ring.payload(ring._scale(ring.monomial_element((1, 1)), 4))
    gate("B3 canonical edge-anomaly profile",
         totals["canonical_nonzero"] == totals["canonical_sign"] == 14
         and anomaly_values == {zero: 128, two_ab: 6, four_ab: 8},
         f"{totals['canonical_nonzero']} nonzero; {anomaly_values}")
    gate("B4 numbered-lift profile",
         totals["lift_obs"] == 852 and totals["lift_vary"] == 37
         and totals["lift_any"] == 45
         and lift_profile == {1: 105, 2: 15, 3: 22},
         f"{totals['lift_obs']} observations; vary {totals['lift_vary']}; "
         f"any nonzero {totals['lift_any']}; {lift_profile}")
    gate("B5 elementary-square profile",
         totals["squares"] == 206
         and square_kinds == {"1-3/1-3": 98, "1-3/2-2": 108},
         f"{totals['squares']} squares; {square_kinds}")
    gate("B6 anomaly-active but flat squares",
         totals["boundary_active"] == 48
         and totals["transition_curvature"] == 0
         and totals["raw_curvature"] == 0
         and totals["raw_sign"] == 0
         and totals["corrected_curvature"] == 0,
         f"active {totals['boundary_active']}; all curvature counts zero")
    gate("B7 trivial endpoint/source-lift holonomy",
         totals["holonomy"] == 0 and totals["holonomy_sign"] == 0
         and totals["lift_curvature"] == 0
         and totals["lift_sign"] == 0
         and totals["gauge_checks"] == 824,
         f"{totals['gauge_checks']} gauge-shift checks")
    gate("B8 complete replay",
         totals["edge_replays"] == 142 and totals["square_replays"] == 206)

    # ------------------------------------------------------------------
    print("== C: edge witnesses ==")
    canonical_triangle, _ = coh.canonicalize_carrier(ring, triangle)
    triangle_step = mg.enumerate_steps(ring, canonical_triangle, "letter")[0][0]
    edge = coh.measure_quotient_edge(ring, triangle, "letter", triangle_step)
    descriptions = [ring.describe(ring.from_payload(value))
                    for value in edge.lift_transition_values]
    gate("C1 canonical nonzero transition anomaly",
         ring.describe(ring.from_payload(edge.transition_anomaly))
         == "2*alpha*beta" and edge.signflip_faces > 0,
         ring.describe(ring.from_payload(edge.transition_anomaly)))
    gate("C2 edge anomaly is lift-dependent",
         edge.lift_varying and edge.lift_distinct_values == 2
         and set(descriptions) == {"0", "2*alpha*beta"}, str(descriptions))
    gate("C3 every lift corrects to one quotient edge value",
         edge.all_lifts_corrected
         and coh._add_payloads(ring, edge.move_defect, edge.transition_anomaly)
         == edge.quotient_change)
    canonical_grid, _ = coh.canonicalize_carrier(ring, grid)
    inert_varying = None
    for step, _ in mg.enumerate_steps(ring, canonical_grid, "inert"):
        candidate = coh.measure_quotient_edge(ring, grid, "inert", step)
        if candidate.lift_varying:
            inert_varying = candidate
            break
    gate("C4 lift dependence also occurs under inert policy",
         inert_varying is not None
         and inert_varying.transition_anomaly == zero
         and inert_varying.lift_any_nonzero)

    # ------------------------------------------------------------------
    print("== D: square witness ==")
    active_square = None
    for step_a, step_b in combinations(grid_steps, 2):
        if not coh.independent_steps(canonical_grid, step_a, step_b):
            continue
        candidate = coh.measure_commuting_square(
            ring, grid, "letter", step_a, step_b
        )
        if any(value != zero for value in candidate.boundary_transition_anomalies):
            active_square = candidate
            break
    gate("D1 anomaly-active elementary square exists", active_square is not None)
    gate("D2 disjoint support certificate",
         set(active_square.support_a).isdisjoint(active_square.support_b))
    gate("D3 transition anomalies cancel around the square",
         active_square.transition_curvature == zero
         and active_square.move_defect_curvature == zero
         and active_square.corrected_curvature == zero)
    gate("D4 natural raw interchange is flat",
         active_square.raw_discrepancy == zero
         and active_square.raw_signflip_faces == 0)
    gate("D5 canonical endpoint holonomy is identity",
         active_square.endpoint_holonomy_identity
         and active_square.endpoint_holonomy_value == zero
         and active_square.endpoint_holonomy_signflip_faces == 0)
    gate("D6 all six source lifts remain flat",
         len(active_square.source_lift_curvatures) == 6
         and active_square.source_lift_invariant
         and set(active_square.source_lift_curvatures) == {zero}
         and not any(active_square.source_lift_signflip_faces))
    relation = mg.measure_relation(
        ring, canonical_grid, "letter",
        (active_square.step_a, active_square.step_b),
        (active_square.step_b, active_square.step_a),
    )
    gate("D7 Work-2-23 raw relation agreement",
         relation.discrepancy == active_square.raw_discrepancy)

    # ------------------------------------------------------------------
    print("== E: gauge verdict ==")
    gate("E1 edge values are not gauge invariants",
         totals["lift_vary"] == 37 and edge.lift_varying)
    gate("E2 square curvature is gauge invariant",
         active_square.gauge_shift_invariant
         and active_square.gauge_shift_checks == 4)
    gate("E3 no nonzero commuting-square obstruction",
         all(totals[key] == 0 for key in (
             "transition_curvature", "raw_curvature",
             "corrected_curvature", "holonomy", "lift_curvature",
         )))

    # ------------------------------------------------------------------
    print("== F: forgeries and guards ==")
    forged = replace(edge, transition_anomaly=tuple(
        value + 2 for value in edge.transition_anomaly
    ))
    gate("F1 field tamper rejected by seal",
         forged.transition_anomaly != edge.transition_anomaly
         and not forged.verifies(ring, triangle))
    resealed = replace(forged, digest=coh._digest(forged._digest_input()))
    gate("F2 re-sealed semantic forgery rejected by replay",
         resealed.digest != edge.digest and not resealed.verifies(ring, triangle))
    overlapping = next(
        (a, b) for a, b in combinations(grid_steps, 2)
        if not coh.independent_steps(canonical_grid, a, b)
    )
    try:
        coh.measure_commuting_square(
            ring, grid, "letter", overlapping[0], overlapping[1]
        )
        raise AssertionError("overlapping moves were accepted as elementary")
    except coh.PhiCoherenceError as exc:
        gate("F3 overlapping pair refused", "disjoint" in str(exc))
    try:
        coh.measure_quotient_edge(ring, triangle, "inert", triangle_step)
        raise AssertionError("false policy accepted")
    except coh.PhiCoherenceError as exc:
        gate("F4 false policy refused", "policy" in str(exc))
    try:
        coh.transport_step(triangle_step, {})
        raise AssertionError("incomplete transport accepted")
    except coh.PhiCoherenceError as exc:
        gate("F5 incomplete vertex transport refused", "absent" in str(exc))
    custom = coh.classify_coherence(ring, triangle, "letter", witness_limit=1)
    gate("F6 nondefault witness limit sealed and replayed",
         custom.witness_limit == 1 and custom.verifies(ring, triangle))

    # ------------------------------------------------------------------
    print("== G: source boundaries ==")
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(here, "..", "apoly", "phi_move_coherence.py")
    with open(module_path) as handle:
        source = handle.read()
    tree = ast.parse(source)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(f"apoly.{alias.name}" for alias in node.names)
    gate("G1 frozen import boundary",
         roots == {"apoly.phi_m", "apoly.phi_movegraph", "apoly.phi_z"},
         str(sorted(roots)))
    gate("G2 no sympy and fail-closed surface",
         "sympy" not in source and source.count("raise PhiCoherenceError(") >= 35,
         f"{source.count('raise PhiCoherenceError(')} raise sites")
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        if result.returncode:
            raise AssertionError(result.stdout)
    gate("G3 pyflakes clean", True)
    frozen_edges = sum(
        len(mg.enumerate_steps(ring, carrier, policy))
        for carrier in fixtures for policy in ("inert", "letter")
    )
    gate("G4 quotient edges equal frozen guarded enumeration",
         frozen_edges == totals["edges"] == 142)

    # ------------------------------------------------------------------
    print("== H: replay and digest ==")
    again = coh.classify_coherence(ring, triangle, "letter")
    table_row = next(entry for entry in table["rows"]
                     if entry["carrier"] == triangle.name
                     and entry["policy"] == "letter")
    gate("H1 row replay digest-identical", again.digest == table_row["digest"])
    gate("H2 serialized table digest",
         table["digest"]
         == "2eadcf46cb3758fb2e19414e5c0b23b502b5800bc7fc6edf843283ac34308cfd",
         table["digest"])

    print()
    print(f"all {len(GATES)} gates passed")


if __name__ == "__main__":
    main()
