"""Independent read-only attack on Experiment 226 / Work 2-27."""

import ast
from collections import Counter
from dataclasses import replace
from itertools import permutations
from math import factorial
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_critical_coherence as crit
from apoly import phi_move_coherence as coh
from apoly import phi_movegraph as mg
from apoly import phi_representative_orbits as rep
from apoly import phi_z as pz


RECORD = []


def record(label, finding):
    RECORD.append((label, finding))
    print(f"{label}: {finding}")


def probe_values(ring, inventory, spec):
    """Probe-local reconstruction of all correction/target-auto choices."""
    step_a, step_b, residual_a, residual_b = spec
    lookup = dict(inventory.step_index)
    index_a = lookup[step_a]
    index_b = lookup[step_b]
    prep_a = inventory.preps[index_a]
    prep_b = inventory.preps[index_b]
    correction_pairs = {
        (state[index_a][0], state[index_b][0])
        for state in inventory.representative_states
    }
    tau_a = dict(zip(prep_a.after.vertices, prep_a.base_tau))
    tau_b = dict(zip(prep_b.after.vertices, prep_b.base_tau))
    base_a = coh.transport_step(residual_a, tau_a)
    base_b = coh.transport_step(residual_b, tau_b)
    values = set()
    decomposed = []
    for correction_a, correction_b in correction_pairs:
        correction = coh._add_payloads(
            ring, correction_a, coh._neg_payload(ring, correction_b)
        )
        for auto_a in prep_a.target_automorphisms:
            parallel_a = coh.transport_step(
                base_a, dict(zip(prep_a.target.vertices, auto_a))
            )
            edge_a = crit._edge_data(ring, prep_a.target, parallel_a)
            for auto_b in prep_b.target_automorphisms:
                parallel_b = coh.transport_step(
                    base_b, dict(zip(prep_b.target.vertices, auto_b))
                )
                edge_b = crit._edge_data(ring, prep_b.target, parallel_b)
                assert (edge_a.target.face_tuple, edge_a.target.labels) == \
                    (edge_b.target.face_tuple, edge_b.target.labels)
                residual = coh._add_payloads(
                    ring, edge_a.transition_anomaly,
                    coh._neg_payload(ring, edge_b.transition_anomaly),
                )
                curvature = coh._add_payloads(ring, correction, residual)
                values.add(curvature)
                decomposed.append((
                    correction, (parallel_a, parallel_b), curvature
                ))
    return values, tuple(decomposed)


def main():
    ring = pz.torus_ring_z()
    fixtures = mg.movegraph_fixtures(ring)
    table = rep.representative_orbit_table(replay_rows=False)

    # R1: recount the actual group quotient, including an explicit grid action.
    grid = fixtures[-1]
    inventory = rep._representative_inventory(ring, grid, "letter")
    automorphisms = tuple(
        dict(zip(inventory.source.vertices, auto))
        for auto in inventory.source_automorphisms
    )
    orbit_reps = sum(
        ordering == min(
            tuple(auto[vertex] for vertex in ordering)
            for auto in automorphisms
        )
        for ordering in permutations(inventory.source.vertices)
    )
    assert orbit_reps == 60480
    assert orbit_reps * len(automorphisms) == factorial(9)
    assert len(inventory.representative_states) == 384
    record("R1", "grid total orders split into 60480 free source-auto "
           "orbits and deduplicate to 384 canonicalization states")

    # R2: use the predecessor's raw numbered-lift constructor on every
    # tetrahedron numbering, without the new fast state evaluator.
    tetra = fixtures[2]
    tetra_inventory = rep._representative_inventory(ring, tetra, "letter")
    direct_checks = 0
    for spec in tetra_inventory.certified_specs:
        row = rep.measure_representative_orbit(ring, tetra, "letter", *spec)
        step_a, step_b, residual_a, residual_b = spec
        after_a, _ = mg._apply_step(ring, tetra_inventory.source, step_a)
        after_b, _ = mg._apply_step(ring, tetra_inventory.source, step_b)
        values = {
            crit._measure_lift(
                ring, tetra_inventory.source, "letter",
                step_a, step_b, residual_a, residual_b,
                after_a, after_b, ordering,
            ).transition_curvature
            for ordering in permutations(tetra_inventory.source.vertices)
        }
        assert values == set(row.curvature_orbit)
        direct_checks += 24
    assert direct_checks == 288
    record("R2", "all 288 tetra diamond/numbering observations from the "
           "predecessor constructor equal the compressed complete orbits")

    # Build row objects once, then recount controls and candidates probe-side.
    row_objects = []
    inventories = {}
    for carrier in fixtures:
        for policy in ("inert", "letter"):
            current = rep._representative_inventory(ring, carrier, policy)
            inventories[(carrier.name, policy)] = current
            for spec in current.certified_specs:
                row_objects.append((
                    carrier, policy, spec,
                    rep.measure_representative_orbit(
                        ring, carrier, policy, *spec
                    ),
                ))

    # R3: independently close all eight candidates under the two target groups.
    candidates = [item for item in row_objects
                  if item[3].six_lift_stable_nonzero]
    candidate_values = Counter()
    for carrier, policy, spec, row in candidates:
        values, _ = probe_values(
            ring, inventories[(carrier.name, policy)], spec
        )
        assert values == set(row.curvature_orbit)
        assert len(values) == 1 and coh._zero_payload(ring) not in values
        candidate_values.update(values)
    minus_four = tuple(ring.payload(
        ring._scale(ring.monomial_element((1, 1)), -4)
    ))
    plus_four = coh._neg_payload(ring, minus_four)
    assert candidate_values == {minus_four: 7, plus_four: 1}
    record("R3", "probe-local independent intermediate-auto closure leaves "
           "all eight candidates singleton nonzero (7 at -4ab, 1 at +4ab)")

    # R4: recount all controls and attack the claimed action decomposition.
    controls = [item for item in row_objects if item[3].six_lift_varying]
    assert len(controls) == 825
    assert all(item[3].complete_curvature_varying for item in controls)
    assert sum(item[3].complete_ever_nonzero for item in row_objects) == 833
    for carrier, policy, spec, row in controls[::137]:
        values, decomposed = probe_values(
            ring, inventories[(carrier.name, policy)], spec
        )
        assert values == set(row.curvature_orbit)
        by_correction = {}
        by_parallel = {}
        for correction, parallel, curvature in decomposed:
            by_correction.setdefault(correction, set()).add(curvature)
            by_parallel.setdefault(parallel, set()).add(curvature)
        assert all(len(values) == 1 for values in by_correction.values())
        assert any(len(values) > 1 for values in by_parallel.values())
    record("R4", "all 825 controls remain varying; sampled probe-local "
           "decompositions are constant at fixed correction and vary at fixed "
           "parallel residual pair")

    # R5: attack the field seal and the exact-cell guard.
    witness = candidates[0]
    carrier, policy, spec, row = witness
    forged = replace(row, curvature_contains_zero=True)
    assert not forged.verifies(ring, carrier)
    forged = replace(forged, digest=rep._digest(forged._digest_input()))
    assert not forged.verifies(ring, carrier)
    try:
        rep.measure_representative_orbit(
            ring, carrier, policy, spec[0], spec[1], spec[0], spec[3]
        )
        raise AssertionError("false residual accepted")
    except rep.PhiRepresentativeOrbitError:
        pass
    record("R5", "field-tampered and re-sealed semantic forgeries fail; "
           "the predecessor exact-cell boundary is enforced")

    # R6: frozen source boundary, static checks, and deterministic serialization.
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(
        here, "..", "apoly", "phi_representative_orbits.py"
    )
    with open(module_path) as handle:
        text = handle.read()
    tree = ast.parse(text)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(alias.name for alias in node.names)
    assert roots == {
        "phi_critical_coherence", "phi_m", "phi_move_coherence",
        "phi_movegraph", "phi_z",
    }
    assert "sympy" not in text and "crit._measure_lift" not in text
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout
    again = rep.representative_orbit_table(replay_rows=False)
    assert again["digest"] == table["digest"]
    record("R6", "frozen imports only; no sympy or n!-lift loop; pyflakes "
           "clean; complete table serializes deterministically")

    print(f"review complete: {len(RECORD)} findings")


if __name__ == "__main__":
    main()
