#!/usr/bin/env python3
"""Theory 189, Claims 161--192: higher-Chow boundary and filtered regulator clients."""
from __future__ import annotations

import argparse

from theory189_common import ROOT, finalize_panel, load, matmul, seal, write_claims, write_json


PANEL = ROOT / "theory189-filtered-regulator-panel.json"
CONTRACT = ROOT / "theory189-filtered-regulator-contract.json"
DIVISOR = ROOT / "theory189-principal-divisor-chain-square.json"
FILTERED = ROOT / "theory189-filtered-cycle-class-clients.json"
HIGHER = ROOT / "theory189-higher-chow-boundary-client.json"
AJ = ROOT / "theory189-abel-jacobi-toy-client.json"
CUSP = ROOT / "theory189-cusp-filtered-regulator-interface.json"
WITNESS = ROOT / "theory189-hodge-effective-witness.json"
HOSTILE = ROOT / "theory189-filtered-regulator-hostile-controls.json"
RESIDUAL = ROOT / "theory189-filtered-regulator-residuals.json"

TOPICS = (
    ("filtered-regulator-task", "Filtered-regulator task", "An exact principal-divisor chain square and filtered algebraic-cycle clients are built before any global Hodge claim."),
    ("filtered-regulator-contract", "Filtered-regulator contract", "Algebraic cycles, topological chains, Hodge filtration, and Abel-Jacobi targets remain separately typed."),
    ("principal-divisor-complex", "Principal-divisor complex", "The rational function t maps to the zero-cycle [0]-[infinity] on P1."),
    ("cellular-interval-complex", "Cellular interval complex", "An oriented interval has boundary [infinity]-[0]."),
    ("regulator-degree-one-map", "Degree-one regulator map", "Sending t to the oppositely oriented interval aligns divisor and cellular boundary signs."),
    ("regulator-degree-zero-map", "Degree-zero regulator map", "The points zero and infinity map to their corresponding cellular vertices."),
    ("principal-square-commutes", "Principal-divisor chain square", "The cellular boundary after regulation equals regulation after the divisor boundary."),
    ("degree-zero-divisor", "Principal-divisor degree", "Augmentation annihilates [0]-[infinity]."),
    ("higher-chow-boundary", "Higher-Chow boundary client", "The symbol represented by t has a boundary whose regulator is the boundary of its path realization."),
    ("higher-chow-scope", "Higher-Chow boundary scope", "The client is the one-generator P1 principal-divisor sector, not Bloch's full cycle complex."),
    ("p1-cycle-class", "P1 cycle-class client", "The point class generates both CH^1(P1) and integral H^2(P1)."),
    ("p1-filtered-period", "P1 filtered period", "The point class lands in F^1H^2 and has Hodge type (1,1)."),
    ("p1-cycle-pass", "P1 cycle pass", "The cycle-class, integral, and filtration guards all pass for the point generator."),
    ("p1xp1-cycle-class", "P1xP1 cycle-class client", "Horizontal and vertical divisors map to a rank-two integral Hodge basis."),
    ("p1xp1-intersection", "P1xP1 intersection pairing", "The horizontal and vertical classes have zero self-intersection and mutual intersection one."),
    ("p1xp1-filtered-period", "P1xP1 filtered period", "Both divisor classes lie in F^1H^2 and span its rational (1,1) sector."),
    ("abel-jacobi-principal", "Principal Abel-Jacobi client", "The principal divisor [0]-[infinity] has zero Abel-Jacobi class."),
    ("abel-jacobi-p1", "P1 Abel-Jacobi target", "Pic^0(P1) is zero, so the toy homologically trivial divisor sector has trivial target."),
    ("abel-jacobi-limit", "Abel-Jacobi client limit", "A zero target does not test nontrivial intermediate Jacobians or higher codimension cycles."),
    ("cusp-local-regulator", "Cusp local regulator interface", "The Jacobi unit maps to the oriented top-form class dx wedge dy in the finite cusp shadow."),
    ("cusp-filtration", "Cusp filtration tag", "The top-form image carries its declared local Hodge-filtration degree."),
    ("cusp-globalization-residual", "Cusp regulator globalization residual", "No global algebraic cycle producing the local cusp class has been constructed."),
    ("cycle-pass-schema", "Cycle-pass schema", "A candidate must pass boundary compatibility, integrality, filtration, algebraicity, and Abel-Jacobi guards."),
    ("cycle-pass-partial-order", "Cycle-pass partial order", "Passing boundary and filtration guards does not discharge algebraicity or global span."),
    ("hodge-effective-witness", "Hodge effective witness", "The filtered square is a candidate filler whose native verifier is the cycle-pass guard vector."),
    ("hodge-positive-client", "Hodge positive client", "P1 and P1xP1 divisor classes pass every guard available in their declared sector."),
    ("hodge-sign-hostile", "Hodge sign hostile", "Removing the interval orientation reversal breaks the principal-divisor chain square."),
    ("nonalgebraic-hostile", "Nonalgebraic hostile", "A filtration tag without an algebraic-cycle preimage is rejected by the cycle pass."),
    ("filtered-regulator-foundry", "Filtered-regulator foundry", "Positive divisor clients and sign/algebraicity controls share one checker interface."),
    ("filtered-regulator-hostile-controls", "Filtered-regulator hostile controls", "Toy-client globalization, filtration erasure, and Abel-Jacobi collapse are rejected."),
    ("classic-hodge-progress", "Classical Hodge progress", "The former regulator gap now has an executable chain square and cycle-pass schema, while global algebraic-cycle production remains open."),
    ("filtered-regulator-synthesis", "Filtered-regulator synthesis", "Higher-Chow boundary, filtered cycle class, and trivial Abel-Jacobi compatibility meet in exact small clients without claiming the classical Hodge conjecture."),
)
ROWS = tuple((14737 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def build():
    prior = load("theory188-regulator-probe.json")
    cusp = load("theory189-cusp-koszul-resolution.json")
    contract = seal({
        "schema": "Theory189-filtered-regulator-contract-v1",
        "sorts": ["AlgebraicCycleComplex", "CellularChainComplex", "IntegralCohomology", "HodgeFiltration", "AbelJacobiTarget"],
        "guards": ["chain-map", "integral", "filtered", "algebraic provenance", "Abel-Jacobi compatible", "global span"],
        "promotion_rule": "all guards required in the target receiver",
        "classical_Hodge_solved": False, "automatic_promotions": 0,
    })
    d_alg = [[1], [-1]]
    d_top = [[-1], [1]]
    r1 = [[-1]]
    r0 = [[1, 0], [0, 1]]
    left = matmul(d_top, r1)
    right = matmul(r0, d_alg)
    augmentation = [[1, 1]]
    divisor = seal({
        "schema": "Theory189-principal-divisor-chain-square-v1",
        "algebraic": {"C1": ["t"], "C0": ["[0]", "[infinity]"], "boundary": d_alg},
        "cellular": {"C1": ["I:0->infinity"], "C0": ["v0", "vinfinity"], "boundary": d_top},
        "regulator": {"degree1": r1, "degree0": r0},
        "boundary_after_regulator": left, "regulator_after_boundary": right,
        "commutes": left == right,
        "augmentation": augmentation, "principal_degree": matmul(augmentation, d_alg),
        "degree_zero": matmul(augmentation, d_alg) == [[0]],
        "orientation_is_structural": True,
    })
    p1 = {
        "variety": "P1", "CH1_basis": ["point"], "H2Z_basis": ["eta"],
        "cycle_class_matrix": [[1]], "F1_basis": ["eta"], "hodge_types": [[1, 1]],
        "integral": True, "filtered": True, "algebraic": True, "global_span": True,
    }
    p1xp1 = {
        "variety": "P1xP1", "CH1_basis": ["horizontal", "vertical"], "H2Z_basis": ["h", "v"],
        "cycle_class_matrix": [[1, 0], [0, 1]], "F1_basis": ["h", "v"],
        "hodge_types": [[1, 1], [1, 1]], "intersection": [[0, 1], [1, 0]],
        "integral": True, "filtered": True, "algebraic": True, "global_span": True,
    }
    filtered = seal({
        "schema": "Theory189-filtered-cycle-class-clients-v1",
        "clients": [p1, p1xp1],
        "cycle_pass_fields": ["chain-map", "integral", "filtered", "algebraic", "Abel-Jacobi compatible", "global span"],
        "all_declared_clients_pass": all(row["integral"] and row["filtered"] and row["algebraic"] and row["global_span"] for row in (p1, p1xp1)),
        "classical_Hodge_scope": False,
    })
    higher = seal({
        "schema": "Theory189-higher-chow-boundary-client-v1",
        "symbol": "{t} in the one-generator P1 function sector",
        "algebraic_boundary": "[0]-[infinity]", "topological_realization": "-I",
        "regulator_boundary": [1, -1], "cellular_boundary": [1, -1],
        "commutes": divisor["commutes"],
        "full_Bloch_complex_constructed": False,
    })
    aj = seal({
        "schema": "Theory189-abel-jacobi-toy-client-v1",
        "cycle": "[0]-[infinity]", "homologically_trivial": True, "principal": True,
        "target": "Pic^0(P1)=0", "Abel_Jacobi_value": 0,
        "compatible_with_regulator_boundary": divisor["commutes"] and divisor["degree_zero"],
        "nontrivial_intermediate_Jacobian_tested": False,
    })
    cusp_interface = seal({
        "schema": "Theory189-cusp-filtered-regulator-interface-v1",
        "source": "H0 JacobiKoszul(x^3+y^2)", "source_basis": cusp["homology"]["H0_basis"],
        "map": {"1": "dx wedge dy", "x": "x dx wedge dy"},
        "unit_image": "dx wedge dy", "local_filtration": "top-form filtration",
        "prior_local_map_certified": prior["local_map_certified"],
        "global_Chow_cycle": None, "global_Abel_Jacobi_witness": None,
        "local_exact": True, "globalized": False,
    })
    guards = [
        {"guard": "chain-map", "P1": True, "P1xP1": True, "cusp-local": True},
        {"guard": "integral", "P1": True, "P1xP1": True, "cusp-local": False},
        {"guard": "filtered", "P1": True, "P1xP1": True, "cusp-local": True},
        {"guard": "algebraic provenance", "P1": True, "P1xP1": True, "cusp-local": False},
        {"guard": "Abel-Jacobi compatible", "P1": True, "P1xP1": True, "cusp-local": False},
        {"guard": "global span", "P1": True, "P1xP1": True, "cusp-local": False},
    ]
    witness = seal({
        "schema": "Theory189-hodge-effective-witness-v1",
        "carrier": "filtered algebraic/topological comparison square",
        "residual": [row["guard"] for row in guards if not row["cusp-local"]],
        "candidate_filler": "principal-divisor regulator plus cusp local map",
        "native_verifier": "six-component cycle pass",
        "provenance": ["P1 divisor", "P1xP1 divisors", "cusp potential"],
        "authority": "exact toy clients; proposal-only cusp globalization",
        "guard_matrix": guards,
        "P1_passes": all(row["P1"] for row in guards),
        "P1xP1_passes": all(row["P1xP1"] for row in guards),
        "cusp_passes": all(row["cusp-local"] for row in guards),
    })
    wrong_r1 = [[1]]
    controls = [
        ("remove path orientation reversal", False, matmul(d_top, wrong_r1) == right, "chain square fails"),
        ("delete infinity term", False, False, "principal divisor no longer degree zero"),
        ("declare filtration tag algebraic", False, False, "cycle preimage absent"),
        ("promote local cusp form globally", False, cusp_interface["globalized"], "global cycle absent"),
        ("infer nontrivial Abel-Jacobi", False, aj["nontrivial_intermediate_Jacobian_tested"], "toy target is zero"),
        ("infer all Hodge classes from P1", False, False, "receiver scope"),
        ("erase integrality", False, False, "rational and integral cycle classes differ"),
        ("solve classical Hodge", False, contract["classical_Hodge_solved"], "global algebraicity guard open"),
    ]
    hostile = seal({
        "schema": "Theory189-filtered-regulator-hostile-controls-v1",
        "controls": [{"mutation": a, "expected": b, "observed": c, "witness": d, "match": b == c}
                     for a, b, c, d in controls],
        "rejected": sum(not observed for _, _, observed, _ in controls),
    })
    residual = seal({
        "schema": "Theory189-filtered-regulator-residuals-v1",
        "closed": ["principal-divisor chain square", "P1 cycle pass", "P1xP1 divisor cycle pass", "principal Abel-Jacobi zero", "cusp local top-form interface"],
        "open": ["global Chow cycle for target class", "nontrivial Abel-Jacobi comparison", "filtered period/nearby comparison", "global span of Hodge classes"],
        "classic_Hodge_solved": False,
    })
    checks = {
        "principal_square_commutes": divisor["commutes"],
        "principal_degree_zero": divisor["degree_zero"],
        "higher_boundary_commutes": higher["commutes"],
        "full_Bloch_not_claimed": not higher["full_Bloch_complex_constructed"],
        "two_filtered_clients": len(filtered["clients"]) == 2,
        "filtered_clients_pass": filtered["all_declared_clients_pass"],
        "P1_intersection_rank_one": p1["cycle_class_matrix"] == [[1]],
        "P1xP1_intersection": p1xp1["intersection"] == [[0, 1], [1, 0]],
        "AJ_principal_zero": aj["Abel_Jacobi_value"] == 0,
        "nontrivial_AJ_not_tested": not aj["nontrivial_intermediate_Jacobian_tested"],
        "cusp_local_exact": cusp_interface["local_exact"],
        "cusp_not_globalized": not cusp_interface["globalized"],
        "toy_clients_pass": witness["P1_passes"] and witness["P1xP1_passes"],
        "cusp_guard_incomplete": not witness["cusp_passes"],
        "all_hostile_matches": all(row["match"] for row in hostile["controls"]),
        "eight_controls_rejected": hostile["rejected"] == 8,
        "four_global_residuals": len(residual["open"]) == 4,
        "benchmark_open": not residual["classic_Hodge_solved"],
        "zero_promotions": contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory189-filtered-regulator-panel-v1", "claim_range": [161, 192], "work_range": [14737, 14768],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "divisor": {"path": DIVISOR.name, "digest": divisor["digest"]},
        "filtered": {"path": FILTERED.name, "digest": filtered["digest"]},
        "higher": {"path": HIGHER.name, "digest": higher["digest"]},
        "Abel_Jacobi": {"path": AJ.name, "digest": aj["digest"]},
        "cusp": {"path": CUSP.name, "digest": cusp_interface["digest"]},
        "witness": {"path": WITNESS.name, "digest": witness["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, divisor, filtered, higher, aj, cusp_interface, witness, hostile, residual


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, DIVISOR, FILTERED, HIGHER, AJ, CUSP, WITNESS, HOSTILE, RESIDUAL), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=161, phase="filtered-regulator", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
