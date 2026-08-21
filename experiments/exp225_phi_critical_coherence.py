"""Experiment 225 — overlapping residual critical pairs (Work 2-26).

Sections:
  A  exact birth-aware residual constructor
  B  complete ten-row overlap/diamond census
  C  canonical curvature and six-lift stability verdict
  D  provenance endpoint holonomy and inverse residual interactions
  E  gauge action, anti-forgery, and scope guards
  F  source boundaries and deterministic serialization
"""

import ast
from collections import Counter
from dataclasses import replace
from itertools import combinations
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_critical_coherence as crit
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


def _merge_pairs(counter, pairs):
    counter.update({tuple(key) if isinstance(key, list) else key: value
                    for key, value in pairs})


def main():
    ring = pz.torus_ring_z()
    fixtures = mg.movegraph_fixtures(ring)
    triangle, square, tetra, octa, grid = fixtures
    zero = coh._zero_payload(ring)

    # ------------------------------------------------------------------
    print("== A: residual constructor ==")
    gate("A1 frozen ring and fixture menu",
         [carrier.name for carrier in fixtures] == [
             "triangle (Z)", "founding square (Z)", "dT3-on-T2 (Z)",
             "octahedron-on-T2 (Z)", "grid-on-T2 (Z)",
         ])
    tetra_inventory = crit.critical_specs(ring, tetra, "letter")
    gate("A2 tetra overlap inventory",
         len(tetra_inventory["steps"]) == 4
         and len(tetra_inventory["overlapping_pairs"]) == 6
         and len(tetra_inventory["resolved_pairs"]) == 6
         and len(tetra_inventory["specs"]) == 12)
    step_a, step_b, residual_a, residual_b = tetra_inventory["specs"][0]
    source = tetra_inventory["source"]
    after_a, _ = mg._apply_step(ring, source, step_a)
    after_b, _ = mg._apply_step(ring, source, step_b)
    support_a = coh.step_support(source, step_a)
    support_b = coh.step_support(source, step_b)
    footprint_a = crit._strict_residual_footprint(
        source, after_a, support_a, support_b, residual_a
    )
    footprint_b = crit._strict_residual_footprint(
        source, after_b, support_b, support_a, residual_b
    )
    gate("A3 exact surviving-old footprints",
         footprint_a.certified and footprint_b.certified
         and footprint_a.actual_old_support == footprint_a.expected_old_support
         and footprint_b.actual_old_support == footprint_b.expected_old_support)
    gate("A4 residual extras are first-branch births",
         set(footprint_a.born_support) <= set(footprint_a.first_move_births)
         and set(footprint_b.born_support) <= set(footprint_b.first_move_births))
    first = crit.measure_critical_diamond(
        ring, tetra, "letter", step_a, step_b, residual_a, residual_b
    )
    gate("A5 explicit provenance endpoint isomorphism",
         len(first.endpoint_isomorphism) > 0
         and first.endpoint_isomorphism_choices >= 1
         and first.endpoint_provenance_score[0]
         == sum(first.endpoint_provenance_score[1:]))
    gate("A6 residual diamond is sealed", first.verifies(ring, tetra))

    # ------------------------------------------------------------------
    print("== B: complete rooted critical census ==")
    table = crit.critical_coherence_table()
    fields = (
        "root_edges", "overlapping_pairs", "resolvable_pairs",
        "unresolved_pairs", "multi_resolution_pairs", "resolution_cells",
        "canonical_transition_nonzero", "canonical_move_nonzero",
        "raw_discrepancy_nonzero", "raw_sign_active",
        "endpoint_holonomy_nonidentity", "endpoint_holonomy_value_nonzero",
        "endpoint_holonomy_sign_active", "source_lift_observations",
        "source_lift_curvature_varying",
        "source_lift_curvature_ever_nonzero",
        "source_lift_curvature_stable_nonzero",
        "source_lift_raw_nonzero", "source_lift_raw_sign_active",
        "source_lift_holonomy_cycle_varying",
        "source_lift_holonomy_value_nonzero",
        "source_lift_holonomy_sign_active", "gauge_shift_checks",
        "diamonds_replayed",
    )
    totals = Counter()
    pair_kinds = Counter()
    resolved_kinds = Counter()
    resolution_kinds = Counter()
    transition_values = Counter()
    stable_values = Counter()
    holonomy_cycles = Counter()
    for row in table["rows"]:
        print(
            f"  {row['carrier_name']:>22} {row['policy']:>6}: "
            f"overlap/resolve/cells {row['overlapping_pairs']:>3}/"
            f"{row['resolvable_pairs']:>3}/{row['resolution_cells']:<3} "
            f"curv {row['canonical_transition_nonzero']:<2} "
            f"vary/ever/stable {row['source_lift_curvature_varying']}/"
            f"{row['source_lift_curvature_ever_nonzero']}/"
            f"{row['source_lift_curvature_stable_nonzero']} "
            f"hol {row['endpoint_holonomy_nonidentity']}"
        )
        for field in fields:
            totals[field] += row[field]
        pair_kinds.update(dict(row["overlap_pair_kinds"]))
        resolved_kinds.update(dict(row["resolved_pair_kinds"]))
        resolution_kinds.update(dict(row["resolution_kinds"]))
        _merge_pairs(transition_values, row["canonical_transition_values"])
        _merge_pairs(stable_values, row["source_lift_stable_values"])
        _merge_pairs(holonomy_cycles, row["endpoint_holonomy_cycles"])
        if not all((row["all_corrected_zero"], row["all_gauge_invariant"],
                    row["all_even"], row["all_f2_zero"])):
            raise AssertionError("a critical table row lost a global screen")
    gate("B1 ten carrier/policy rows", len(table["rows"]) == 10)
    gate("B2 frozen root-edge agreement", totals["root_edges"] == 142)
    gate("B3 complete overlap profile",
         totals["overlapping_pairs"] == 2166
         and pair_kinds == {
             "1-3/1-3": 276, "1-3/2-2": 1056, "2-2/2-2": 834,
         }, str(dict(pair_kinds)))
    gate("B4 exact residual resolution profile",
         totals["resolvable_pairs"] == 1788
         and totals["unresolved_pairs"] == 378
         and resolved_kinds == {
             "1-3/1-3": 276, "1-3/2-2": 900, "2-2/2-2": 612,
         }, str(dict(resolved_kinds)))
    gate("B5 complete diamond count",
         totals["resolution_cells"] == 1878
         and totals["multi_resolution_pairs"] == 90)
    gate("B6 five observed residual types",
         resolution_kinds == {
             "1-3/1-3->1-3/1-3": 276,
             "1-3/1-3->2-2/2-2": 90,
             "1-3/2-2->2-2/1-3": 900,
             "2-2/2-2->2-2/2-2": 588,
             "2-2/2-2->3-1/3-1": 24,
         }, str(dict(resolution_kinds)))
    gate("B7 every diamond receives public replay",
         totals["diamonds_replayed"] == 1878)

    # ------------------------------------------------------------------
    print("== C: curvature and lift verdict ==")
    two_ab = tuple(ring.payload(
        ring._scale(ring.monomial_element((1, 1)), 2)
    ))
    four_ab = tuple(ring.payload(
        ring._scale(ring.monomial_element((1, 1)), 4)
    ))
    minus_two_ab = coh._neg_payload(ring, two_ab)
    minus_four_ab = coh._neg_payload(ring, four_ab)
    gate("C1 canonical transition-curvature profile",
         totals["canonical_transition_nonzero"] == 18
         and transition_values == {
             zero: 1860, minus_four_ab: 7, minus_two_ab: 6,
             two_ab: 4, four_ab: 1,
         }, str(dict(transition_values)))
    gate("C2 move curvature cancels transition curvature",
         totals["canonical_move_nonzero"] == 18)
    gate("C3 all raw residual endpoints are Phi-flat",
         totals["raw_discrepancy_nonzero"] == 0
         and totals["raw_sign_active"] == 0)
    gate("C4 complete six-lift observation count",
         totals["source_lift_observations"] == 11268)
    gate("C5 lift dependence is widespread",
         totals["source_lift_curvature_varying"] == 825
         and totals["source_lift_curvature_ever_nonzero"] == 833)
    gate("C6 eight six-lift-stable nonzero candidates",
         totals["source_lift_curvature_stable_nonzero"] == 8
         and stable_values == {minus_four_ab: 7, four_ab: 1},
         str(dict(stable_values)))
    gate("C7 all lifted raw endpoints remain Phi-flat",
         totals["source_lift_raw_nonzero"] == 0
         and totals["source_lift_raw_sign_active"] == 0)
    gate("C8 every value remains even and F2-invisible",
         all(row["all_even"] and row["all_f2_zero"]
             for row in table["rows"]))

    tetra_specs = tetra_inventory["specs"]
    tetra_rows = [crit.measure_critical_diamond(
        ring, tetra, "letter", *spec
    ) for spec in tetra_specs]
    stable = next(row for row in tetra_rows
                  if row.source_lift_curvature_stable_nonzero)
    varying_zero = next(
        row for row in tetra_rows
        if row.transition_curvature == zero
        and not row.source_lift_curvature_invariant
    )
    varying_nonzero = next(
        row for row in tetra_rows
        if row.transition_curvature != zero
        and not row.source_lift_curvature_invariant
    )
    gate("C9 stable candidate witness",
         stable.transition_curvature == minus_four_ab
         and set(stable.source_lift_transition_curvatures)
         == {minus_four_ab})
    gate("C10 canonical-zero curvature can become nonzero",
         varying_zero.transition_curvature == zero
         and any(value != zero
                 for value in varying_zero.source_lift_transition_curvatures))
    gate("C11 canonical-nonzero curvature can vary",
         varying_nonzero.transition_curvature != zero
         and len(set(varying_nonzero.source_lift_transition_curvatures)) > 1)
    gate("C12 positive claim remains bounded",
         stable.source_lift_curvature_invariant
         and len(stable.source_lift_orderings) == 6)

    # ------------------------------------------------------------------
    print("== D: endpoint holonomy and inverse residuals ==")
    nonidentity_cycles = {
        cycle: count for cycle, count in holonomy_cycles.items()
        if any(length > 1 for length in cycle)
    }
    gate("D1 provenance holonomy profile",
         totals["endpoint_holonomy_nonidentity"] == 22
         and nonidentity_cycles == {
             (2, 2, 1, 1): 2,
             (2, 2, 2, 1, 1): 2,
             (2, 2, 2, 2, 1, 1, 1): 18,
         }, str(nonidentity_cycles))
    gate("D2 endpoint permutation holonomy is Phi-invisible",
         totals["endpoint_holonomy_value_nonzero"] == 0
         and totals["endpoint_holonomy_sign_active"] == 0)
    gate("D3 endpoint cycle type survives every source lift",
         totals["source_lift_holonomy_cycle_varying"] == 0)
    gate("D4 lifted endpoint holonomy remains Phi-invisible",
         totals["source_lift_holonomy_value_nonzero"] == 0
         and totals["source_lift_holonomy_sign_active"] == 0)
    permutation_witness = next(
        row for row in tetra_rows if not row.endpoint_holonomy_identity
    )
    gate("D5 nonidentity provenance witness",
         permutation_witness.endpoint_holonomy_cycle_type == (2, 2, 1, 1)
         and permutation_witness.endpoint_holonomy_value == zero)
    oct_inventory = crit.critical_specs(ring, octa, "inert")
    inverse_spec = next(
        spec for spec in oct_inventory["specs"]
        if spec[2][0] == spec[3][0] == "3-1"
    )
    inverse_row = crit.measure_critical_diamond(
        ring, octa, "inert", *inverse_spec
    )
    gate("D6 inverse residual interaction constructed",
         inverse_row.kind == "2-2/2-2->3-1/3-1")

    # ------------------------------------------------------------------
    print("== E: gauge action, forgeries, and guards ==")
    gate("E1 every fixed-boundary gauge shift preserves curvature",
         totals["gauge_shift_checks"] == 7512
         and all(row["all_gauge_invariant"] for row in table["rows"]))
    gate("E2 stable witness distinguishes node gauge from source lifts",
         stable.gauge_shift_invariant
         and stable.source_lift_curvature_invariant)
    forged = replace(stable, transition_curvature=zero)
    gate("E3 field tamper rejected by seal",
         forged.digest == stable.digest and not forged.verifies(ring, tetra))
    resealed = replace(forged, digest=crit._digest(forged._digest_input()))
    gate("E4 re-sealed semantic forgery rejected",
         resealed.digest != stable.digest and not resealed.verifies(ring, tetra))
    canonical_grid, _ = coh.canonicalize_carrier(ring, grid)
    grid_steps = tuple(step for step, _
                       in mg.enumerate_steps(ring, canonical_grid, "letter"))
    disjoint = next(
        (a, b) for a, b in combinations(grid_steps, 2)
        if coh.independent_steps(canonical_grid, a, b)
    )
    try:
        crit.measure_critical_diamond(
            ring, grid, "letter", disjoint[0], disjoint[1],
            disjoint[1], disjoint[0],
        )
        raise AssertionError("a disjoint pair was accepted as critical")
    except crit.PhiCriticalCoherenceError as exc:
        gate("E5 disjoint pair refused", "overlapping" in str(exc))
    bad_residual = next(
        step for step, _ in mg.enumerate_steps(ring, after_a, "letter")
        if not crit._strict_residual_footprint(
            source, after_a, support_a, support_b, step
        ).certified
    )
    try:
        crit.measure_critical_diamond(
            ring, tetra, "letter", step_a, step_b,
            bad_residual, residual_b,
        )
        raise AssertionError("a false residual footprint was accepted")
    except crit.PhiCriticalCoherenceError as exc:
        gate("E6 false residual footprint refused", "footprint" in str(exc))
    try:
        crit.measure_critical_diamond(
            ring, tetra, "inert", step_a, step_b, residual_a, residual_b
        )
        raise AssertionError("a false label policy was accepted")
    except crit.PhiCriticalCoherenceError as exc:
        gate("E7 false policy refused", "policy" in str(exc))

    # ------------------------------------------------------------------
    print("== F: source boundaries and digest ==")
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(
        here, "..", "apoly", "phi_critical_coherence.py"
    )
    with open(module_path) as handle:
        source_text = handle.read()
    tree = ast.parse(source_text)
    roots = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            roots.update(f"apoly.{alias.name}" for alias in node.names)
    gate("F1 frozen import boundary",
         roots == {
             "apoly.phi_m", "apoly.phi_move_coherence",
             "apoly.phi_movegraph", "apoly.phi_z",
         }, str(sorted(roots)))
    gate("F2 no sympy and fail-closed surface",
         "sympy" not in source_text
         and source_text.count("raise PhiCriticalCoherenceError(") >= 30,
         f"{source_text.count('raise PhiCriticalCoherenceError(')} raise sites")
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run(
            [sys.executable, "-m", "pyflakes", target],
            capture_output=True, text=True,
        )
        if result.returncode:
            raise AssertionError(result.stdout)
    gate("F3 pyflakes clean", True)
    gate("F4 no higher polygon assumed",
         "pentagon" in source_text and "hexagon" in source_text
         and "resolution_cells" in source_text)
    gate("F5 serialized table digest",
         table["digest"]
         == "4a2a41e28e7a24d45016d487a8f8368f5e48824578df45bb9da4ae635285de98",
         table["digest"])

    print()
    print(f"all {len(GATES)} gates passed")


if __name__ == "__main__":
    main()
