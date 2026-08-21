"""Experiment 226 — complete representative-groupoid attack (Work 2-27).

Sections:
  A  source-order automorphism quotient and state compression
  B  exact reproduction of the Work-2-26 six-lift controls
  C  complete curvature-orbit verdict for all 1,878 cells
  D  correction/parallel-edge action decomposition
  E  direct numbered-lift and canonicalization cross-checks
  F  replay, anti-forgery, source boundaries, and serialization
"""

import ast
from collections import Counter
from dataclasses import replace
from itertools import permutations
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_critical_coherence as crit
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_representative_orbits as rep
from apoly import phi_z as pz


GATES = []


def gate(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"GATE FAILED: {label} {detail}")
    GATES.append(label)
    print(f"gate ok ({len(GATES):02d}) - {label}"
          f"{(' - ' + detail) if detail else ''}")


def _freeze(value):
    if isinstance(value, list):
        return tuple(_freeze(item) for item in value)
    return value


def main():
    ring = pz.torus_ring_z()
    fixtures = mg.movegraph_fixtures(ring)
    triangle, square, tetra, octa, grid = fixtures
    del triangle, square, octa

    print("== A: finite representative-state image ==")
    table = rep.representative_orbit_table(replay_rows=True)
    rows = table["rows"]
    gate("A1 ten frozen carrier/policy rows", len(rows) == 10)
    gate("A2 source-numbering counts",
         [row["source_numberings"] for row in rows] == [
             6, 6, 24, 24, 24, 24, 720, 720, 362880, 362880,
         ])
    gate("A3 complete source automorphism groups",
         [row["source_automorphisms"] for row in rows] == [
             1, 1, 1, 1, 2, 2, 2, 2, 6, 6,
         ])
    gate("A4 exact free-order orbit counts",
         [row["source_ordering_orbits"] for row in rows] == [
             6, 6, 24, 24, 12, 12, 360, 360, 60480, 60480,
         ])
    gate("A5 canonicalization-state compression",
         [row["representative_states"] for row in rows] == [
             2, 1, 2, 1, 4, 4, 6, 6, 384, 384,
         ])
    gate("A6 largest row is measured on states, not numbered diamonds",
         rows[-1]["representative_states"] == 384
         and rows[-1]["source_numberings"] == 362880)

    fields = (
        "diamonds", "six_lift_observations", "six_lift_varying",
        "six_lift_ever_nonzero", "six_lift_stable_nonzero",
        "complete_curvature_varying", "complete_ever_nonzero",
        "complete_contains_zero", "complete_singleton_nonzero",
        "stable_candidates_falsified_by_zero",
        "stable_candidates_surviving", "varying_controls_reproduced",
        "parallel_action_changes_curvature",
        "correction_action_changes_curvature", "rows_replayed",
    )
    totals = Counter()
    orbit_sizes = Counter()
    candidate_orbits = Counter()
    for row in rows:
        for field in fields:
            totals[field] += row[field]
        orbit_sizes.update(dict(row["curvature_orbit_sizes"]))
        for orbit, count in row["candidate_curvature_orbits"]:
            candidate_orbits[_freeze(orbit)] += count

    print("== B: predecessor controls ==")
    gate("B1 complete Work-2-26 diamond count",
         totals["diamonds"] == 1878)
    gate("B2 exact six-lift observation count",
         totals["six_lift_observations"] == 11268)
    gate("B3 all 825 varying controls reproduced",
         totals["six_lift_varying"] == 825
         and totals["varying_controls_reproduced"] == 825)
    gate("B4 predecessor ever-nonzero count reproduced",
         totals["six_lift_ever_nonzero"] == 833)
    gate("B5 predecessor candidate count reproduced",
         totals["six_lift_stable_nonzero"] == 8)
    gate("B6 every sampled lift belongs to the complete orbit",
         all(row["all_six_lifts_contained"] for row in rows))

    print("== C: complete curvature-orbit verdict ==")
    four_ab = tuple(ring.payload(
        ring._scale(ring.monomial_element((1, 1)), 4)
    ))
    minus_four_ab = coh._neg_payload(ring, four_ab)
    gate("C1 complete orbit varying profile",
         totals["complete_curvature_varying"] == 825
         and totals["complete_ever_nonzero"] == 833)
    gate("C2 complete orbit-size distribution",
         orbit_sizes == {1: 1053, 2: 176, 3: 555, 4: 4, 5: 90},
         str(dict(orbit_sizes)))
    gate("C3 zero belongs to 1,866 complete orbits",
         totals["complete_contains_zero"] == 1866)
    gate("C4 no candidate is falsified by zero",
         totals["stable_candidates_falsified_by_zero"] == 0)
    gate("C5 all eight candidates survive as singleton nonzero orbits",
         totals["stable_candidates_surviving"] == 8
         and totals["complete_singleton_nonzero"] == 8)
    gate("C6 exact surviving-value profile",
         candidate_orbits == {
             (minus_four_ab,): 7, (four_ab,): 1,
         }, str(dict(candidate_orbits)))
    gate("C7 no value escapes the even F2 kernel",
         all(row["all_even"] and row["all_f2_zero"] for row in rows))
    gate("C8 complete semantic replay of all rows",
         totals["rows_replayed"] == 1878)

    print("== D: action decomposition ==")
    gate("D1 intermediate parallel-edge action is curvature-neutral",
         totals["parallel_action_changes_curvature"] == 0)
    gate("D2 correction-difference action explains every varying cell",
         totals["correction_action_changes_curvature"] == 825)
    gate("D3 independent intermediate automorphisms were nontrivial",
         max(row["max_automorphism_states"] for row in rows) >= 16
         and max(row["max_residual_edge_pairs"] for row in rows) >= 4)
    tetra_inventory = rep._representative_inventory(ring, tetra, "letter")
    tetra_rows = tuple(
        rep.measure_representative_orbit(ring, tetra, "letter", *spec)
        for spec in tetra_inventory.certified_specs
    )
    stable = next(row for row in tetra_rows
                  if row.six_lift_stable_nonzero)
    varying = next(row for row in tetra_rows if row.six_lift_varying)
    gate("D4 stable witness has the singleton -4ab orbit",
         stable.curvature_orbit == (minus_four_ab,)
         and stable.complete_singleton_nonzero)
    gate("D5 varying witness decomposes into correction orbits",
         varying.correction_action_changes_curvature
         and not varying.parallel_action_changes_curvature
         and varying.residual_edge_pairs > 1)
    gate("D6 source correction cancels at the formula boundary",
         "(c_A-c_B)" in rep.__doc__
         and "source-node\ncorrection cancels" in rep.__doc__)

    print("== E: direct reconstruction attacks ==")
    # On the tetrahedron all 24 numberings are cheap enough to reconstruct
    # through the predecessor's raw numbered-lift constructor.  Their exact
    # curvature image must agree with the new complete orbit (independent
    # intermediate automorphisms add no new curvature values).
    direct_checks = 0
    for spec, orbit_row in zip(
            tetra_inventory.certified_specs, tetra_rows):
        step_a, step_b, residual_a, residual_b = spec
        after_a, _ = mg._apply_step(
            ring, tetra_inventory.source, step_a
        )
        after_b, _ = mg._apply_step(
            ring, tetra_inventory.source, step_b
        )
        direct = {
            crit._measure_lift(
                ring, tetra_inventory.source, "letter",
                step_a, step_b, residual_a, residual_b,
                after_a, after_b, ordering,
            ).transition_curvature
            for ordering in permutations(tetra_inventory.source.vertices)
        }
        if direct != set(orbit_row.curvature_orbit):
            raise AssertionError("tetra complete-order orbit mismatch")
        direct_checks += 24
    gate("E1 all tetra source numberings reconstructed", direct_checks == 288)

    # Attack the fast canonical-ordering derivation against the frozen direct
    # canonicalizer on every grid-letter root branch and all six old lifts.
    grid_inventory = rep._representative_inventory(ring, grid, "letter")
    canonicalization_checks = 0
    for ordering in grid_inventory.six_orderings:
        lift, rho_tuple = coh.renumber_lift(
            ring, grid_inventory.source, ordering
        )
        rho = dict(zip(grid_inventory.source.vertices, rho_tuple))
        for step, prep in zip(grid_inventory.steps, grid_inventory.preps):
            lifted_step = coh.transport_step(step, rho)
            lifted_after, _ = mg._apply_step(ring, lift, lifted_step)
            target, tau_tuple = crit._canonicalize_fast(ring, lifted_after)
            correction = coh._difference(
                ring, ring.payload(target.phi_m()),
                ring.payload(lifted_after.phi_m()),
            )
            extension = crit._extend_birth_transport(
                ring, grid_inventory.source, prep.after,
                lift, lifted_after, rho,
            )
            tau = dict(zip(lifted_after.vertices, tau_tuple))
            induced = {
                vertex: tau[extension[vertex]]
                for vertex in prep.after.vertices
            }
            inverse_tau = dict(zip(
                prep.target.vertices, prep.inverse_tau
            ))
            automorphism = tuple(
                induced[inverse_tau[vertex]]
                for vertex in prep.target.vertices
            )
            direct_index = dict(prep.target_automorphism_index)[automorphism]
            fast = rep._branch_state(
                prep, grid_inventory.source.vertices, ordering
            )
            if (fast.correction, fast.automorphism_index) != \
                    (correction, direct_index):
                raise AssertionError("fast canonicalization state mismatch")
            canonicalization_checks += 1
    gate("E2 fast target orbit equals direct canonicalization",
         canonicalization_checks == 270)
    gate("E3 all complete orbits contain canonical curvature",
         all(row.canonical_curvature in row.curvature_orbit
             for row in tetra_rows))
    gate("E4 six-lift subset holds witness-side",
         set(varying.six_lift_curvatures) <= set(varying.curvature_orbit))

    print("== F: replay, anti-forgery, and sources ==")
    gate("F1 stable row seal and semantic replay",
         stable.verifies(ring, tetra))
    forged = replace(stable, curvature_contains_zero=True)
    gate("F2 field tamper rejected by seal",
         forged.digest == stable.digest and not forged.verifies(ring, tetra))
    resealed = replace(forged, digest=rep._digest(forged._digest_input()))
    gate("F3 re-sealed semantic forgery rejected",
         resealed.digest != stable.digest
         and not resealed.verifies(ring, tetra))
    bad_residual = stable.step_a
    try:
        rep.measure_representative_orbit(
            ring, tetra, "letter", stable.step_a, stable.step_b,
            bad_residual, stable.residual_b,
        )
        raise AssertionError("an uncertified residual was accepted")
    except rep.PhiRepresentativeOrbitError as exc:
        gate("F4 uncertified residual refused", "exact cell" in str(exc))
    tetra_census = rep.classify_representative_orbits(
        ring, tetra, "letter", replay_rows=True
    )
    gate("F5 census seal and semantic replay",
         tetra_census.verifies(ring, tetra))

    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(
        here, "..", "apoly", "phi_representative_orbits.py"
    )
    with open(module_path) as handle:
        source_text = handle.read()
    tree = ast.parse(source_text)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(f"apoly.{alias.name}" for alias in node.names)
    gate("F6 frozen import boundary",
         roots == {
             "apoly.phi_critical_coherence", "apoly.phi_m",
             "apoly.phi_move_coherence", "apoly.phi_movegraph",
             "apoly.phi_z",
         }, str(sorted(roots)))
    gate("F7 no sympy and no n-factorial lifted-diamond loop",
         "sympy" not in source_text
         and "crit._measure_lift" not in source_text
         and "source_ordering_orbits" in source_text)
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        if result.returncode:
            raise AssertionError(result.stdout)
    gate("F8 pyflakes clean", True)
    second = rep.representative_orbit_table(replay_rows=True)
    gate("F9 deterministic cached serialization",
         second["digest"] == table["digest"])
    gate("F10 serialized table digest",
         table["digest"]
         == "5f23a8410b695fae46888ea1159d30f469ff525f6f3f6b768734f2657a8837f3",
         table["digest"])

    print()
    print(f"all {len(GATES)} gates passed")


if __name__ == "__main__":
    main()
