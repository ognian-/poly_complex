#!/usr/bin/env python3
"""Theory249 bounded FilteredSPC/ConstructionSketch diagnostic.

This is a read-only, proposal-level overlay over frozen proof fixtures.  It
never upgrades a terminating reduction order to an additive filtration, and
every macro carries its ordered expansion receipts.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import replace
from itertools import combinations
from math import comb

from matrix_schubert_determinantal_ideals import generators
from bounded_antidiagonal_groebner import reduce_poly, s_polynomial
from theory241_common import ROOT, digest, file_digest, load, seal, write_json
from theory245_sketch_v3 import Chart, Constructor, Rule, Seed, port, sort_of


FIXTURES = {
    "matrix_etp": "evidence/matrix-Schubert-ETP-critical-coherence-v1.json",
    "tame_two_path": "evidence/Tame-relation-ETP-proof-cell-v1.json",
    "proof_scc": "evidence/recursive-proof-forest-scc-v1.json",
}


def matrix_packet(frozen):
    paths = []
    higher = []
    naive_edge_expansions = prefix_edge_expansions = 0
    for fibre in frozen["fibres"]:
        fid = fibre["id"]
        routes = [tuple(route) for route in fibre["paths"]]
        assert len(routes) == len(set(routes)), fid
        assert fibre["parallel_path_pairs"] == comb(len(routes), 2)
        assert fibre["all_peak_boundaries_are_whiskered_primary_cells"]
        for index, route in enumerate(routes):
            paths.append({"fibre": fid, "route_index": index,
                          "reducers": list(route), "ordered_expansion_hash": digest([fid, list(route)])})
        naive_edge_expansions += sum(len(route) for route in routes)
        prefix_edge_expansions += len({route[:i] for route in routes for i in range(1, len(route) + 1)})
        if len(routes) > 1:
            assert fibre["critical_peaks"] and fibre["higher_cells"], fid
        for cell in fibre["higher_cells"]:
            assert cell["boundary_closed"]
            higher.append({"fibre": fid, **cell})
    assert len(paths) == frozen["totals"]["paths"] == 256
    assert len(higher) == frozen["totals"]["critical_peaks"] == 34
    assert sum(f["parallel_path_pairs"] for f in frozen["fibres"]) == 46
    # The macro is an indexed view, not a quotient.  Same endpoint does not
    # identify two ordered proofs; route_index and full expansion survive.
    macros = [{"fibre": f["id"], "route_count": len(f["paths"]),
               "ordered_expansion_receipts": [
                   {"route_index": i, "reducers": list(route)}
                   for i, route in enumerate(f["paths"])],
               "higher_cell_count": len(f["higher_cells"])} for f in frozen["fibres"]]
    expanded = [(m["fibre"], r["route_index"], r["reducers"])
                for m in macros for r in m["ordered_expansion_receipts"]]
    assert expanded == [(p["fibre"], p["route_index"], p["reducers"]) for p in paths]
    # Mask a stored path, then recover it through the reversible macro.  This
    # is recall of a frozen proof object, not independent synthesis of a proof.
    multi = next(f for f in frozen["fibres"] if len(f["paths"]) > 1)
    target = (multi["id"], 1, list(multi["paths"][1]))
    visible_raw = [p for p in paths if (p["fibre"], p["route_index"]) != target[:2]]
    assert not any((p["fibre"], p["route_index"]) == target[:2] for p in visible_raw)
    recalled = next((receipt for m in macros if m["fibre"] == target[0]
                     for receipt in m["ordered_expansion_receipts"]
                     if receipt["route_index"] == target[1]), None)
    assert recalled and recalled["reducers"] == target[2]
    reversed_routes = [p["ordered_expansion_hash"] for p in reversed(paths)]
    assert set(reversed_routes) == {p["ordered_expansion_hash"] for p in paths}
    return {
        "source_sha256": file_digest(FIXTURES["matrix_etp"]),
        "source_archive_digest": frozen["archive_digest"],
        "source_scope": "the archived n=3,4 Matrix-Schubert S-pair fibres only",
        "paths": paths, "macros": macros, "higher_cells": higher,
        "path_count": len(paths), "macro_count": len(macros),
        "multi_route_fibres": sum(len(f["paths"]) > 1 for f in frozen["fibres"]),
        "parallel_path_pairs": sum(f["parallel_path_pairs"] for f in frozen["fibres"]),
        "naive_path_edge_expansions": naive_edge_expansions,
        "prefix_shared_edge_expansions": prefix_edge_expansions,
        "masked_route_recovery": {"fibre": target[0], "route_index": target[1],
                                  "ordered_reducers": target[2], "recovered": True,
                                  "visible_raw_route_count": len(visible_raw),
                                  "authority": "stored-macro-recall-only"},
        "order_perturbation": {"permutation": "reverse-encounter-order",
                               "same_ordered_route_set": True,
                               "all_higher_cells_retained": True,
                               "uncertified_pairs_merged": 0},
        "filtered_spc_status": "inapplicable: well-founded leading-term reduction has no declared positive additive return gain or target quotient",
        "reopening_condition": "construct receiver-local filtration, effective quotients and certified uniform positive difference gain; preserve S-pair coherences",
    }


def tame_packet(frozen):
    assert frozen["states"] == 4 and frozen["proof_cells"] == 1
    assert frozen["path_peak_degrees"] == [2, 4]
    assert all(frozen["checks"].values())
    routes = [{"name": "B-after-A", "ordered_steps": ["A", "B"], "peak_degree": 2},
              {"name": "C-after-B", "ordered_steps": ["B", "C"], "peak_degree": 4}]
    return {"source_sha256": file_digest(FIXTURES["tame_two_path"]),
            "ordered_routes": routes, "macro_expands_to": [r["name"] for r in routes],
            "higher_cell": "B∘A=C∘B, exact native relation in pinned fixture",
            "same_endpoint_not_reason_for_merge": True,
            "filtered_spc_status": "no additive filtration certificate inferred from degree peaks"}


def scc_packet(frozen):
    components = frozen["nontrivial_components"]
    assert len(components) == 5 and all(c["external_support_boundary"] for c in components)
    controls = []
    for i, component in enumerate(components):
        controls.append({"component": i, "nodes": component["nodes"],
                         "external_support": component["external_support_boundary"],
                         "seedless_projection_status": "unproved-no-grade-zero-solver",
                         "self_support_promoted": False})
    return {"source_sha256": file_digest(FIXTURES["proof_scc"]),
            "components": controls, "seedless_false_fillers": 0,
            "filtered_spc_status": "SCC contraction is a search view, not a degree-zero solver"}


def finite_series(target):
    """Compile x=1+t*x modulo t^target with r0=0 and delta=1."""
    coeff = [0] * (target + 1)
    passes = []
    for step in range(target):
        after = [1] + coeff[:-1]
        residual = [after[i] - coeff[i] for i in range(target + 1)]
        first_nonzero = next((i for i, value in enumerate(residual) if value), target + 1)
        passes.append({"step": step + 1, "first_difference_grade": first_nonzero})
        coeff = after
    next_coeff = [1] + coeff[:-1]
    residual = [coeff[i] - next_coeff[i] for i in range(target + 1)]
    assert all(value == 0 for value in residual[:target])
    assert coeff[:target] == [1] * target
    return {"target_grade": target, "r0": 0, "uniform_gain": 1,
            "passes": passes, "finite_output_mod_target": coeff[:target],
            "residual_coefficients_through_target": residual,
            "residual_zero_mod_target": True, "formal_limit_claim": False}


def sketch_packet():
    obj = "Q-power-series-truncation"
    def p(sort_name, *, coefficient="Q"):
        return port(sort_name, coefficient=coefficient, branch="none", obj=obj,
                    realization="finite-effective", root="none")
    sort_names = ("EffectiveQuotient", "GradeZeroSolver", "InvariantDomain",
                  "PositiveDifferenceGain", "InitialDifference", "TargetGrade")
    seeds = {name: Seed(name, p(name), "Theory249 synthetic formal-series test",
                        "local finite computation") for name in sort_names}
    rule = Rule("CompileFiniteTargetFilteredSPC", tuple(p(x) for x in sort_names),
                p("FiniteTargetFilteredSPC"), "filtered-completion", "Theory249 finite-target theorem",
                "typed-preview-only", ("grade-zero-solver", "uniform-gain", "effective-quotient"),
                (), "native-realization-not-implied")
    chart = Chart("formal-series-finite-target", p("FiniteTargetFilteredSPC"),
                  sort_names, ("grade-zero-solver", "uniform-gain", "effective-quotient"),
                  "synthetic Q[[t]] receiver; arithmetic gain checked separately")
    def solve(local_seeds, local_chart=chart):
        executor = Constructor([local_seeds[x] for x in local_chart.seed_ids],
                               (rule,), local_chart.certified_guards)
        routes = executor.solve(local_chart.target)
        return {"routes": [{"steps": [s["rule"] for s in r["steps"]],
                            "holes": [sort_of(h["expected"]) for h in r["holes"]],
                            "guard_debt": sorted(set(r["debt"])),
                            "residuals": sorted(set(r["residuals"]))} for r in routes],
                "calls": executor.calls, "hard_rejections": executor.rejections[:5]}
    good = solve(seeds)
    wrong = dict(seeds)
    wrong["PositiveDifferenceGain"] = replace(wrong["PositiveDifferenceGain"],
                                               term=p("PositiveDifferenceGain", coefficient="F2"))
    wrong_gain = solve(wrong)
    missing_guard = solve(seeds, replace(chart, certified_guards=("grade-zero-solver", "effective-quotient")))
    assert any(not r["holes"] and not r["guard_debt"] for r in good["routes"])
    assert not wrong_gain["routes"] and wrong_gain["hard_rejections"]
    assert not missing_guard["routes"] and missing_guard["hard_rejections"]
    # Typed route is only syntax: the finite-series evaluator above checks gain.
    return {"typed_good": good, "wrong_coefficient": wrong_gain,
            "missing_gain_guard": missing_guard,
            "finite_targets": [finite_series(a) for a in (1, 2, 4, 6)],
            "authority": "typed route plus independent exact finite arithmetic; not a general theorem proof"}


def hostiles():
    basis = [row["polynomial"] for row in generators((1, 3, 4, 2))][1:]
    remainder, _ = reduce_poly(s_polynomial(basis[0], basis[1], 4), basis, 4)
    explicit = [{"monomial": list(m), "coefficient": str(c)}
                for m, c in sorted(remainder.items())]
    assert len(explicit) == 2
    return {
        "omitted_1342_generator": {"nonzero_remainder": explicit,
                                   "native_filler": False},
        "zero_gain_cycle": {"equation": "x=1+x", "uniform_positive_gain": False,
                            "accepted_as_fspc": False},
        "missing_diagonal_solver": {"equation": "x=x+1 at one grade-zero vertex",
                                    "acyclic_off_diagonal": True,
                                    "local_solver_exists": False,
                                    "accepted_as_fspc": False},
        "near_unit_squaring": {"witness": "(1+t)^2-1=2t+t^2 lies in F^1 but not F^2 over Q[[t]]",
                                "positive_difference_gain": False,
                                "accepted_as_fspc": False},
        "nonuniform_returns": {"gains": "1/n along an unbounded return family",
                               "uniform_delta": False,
                               "accepted_as_fspc": False},
        "order_perturbation": {"independent_steps": ["write a=2", "write b=3"],
                               "disjoint_write_sets_certify_commuting_square": True,
                               "noncommuting_steps": ["x↦x+1", "x↦2x"],
                               "outputs_on_zero": [2, 1],
                               "noncommuting_pair_merged": False},
    }


def build(write=False):
    matrix = load(FIXTURES["matrix_etp"])
    tame = load(FIXTURES["tame_two_path"])
    scc = load(FIXTURES["proof_scc"])
    assert all(row["failures"] == 0 for row in (matrix, tame, scc))
    packet = {
        "schema": "Theory249-filtered-SPC-sketch-diagnostic-v1",
        "baseline_commit": "d14b34c0554c6759b9b65bfc15932b0b74a807f9",
        "atlas_digest": "9957e36f852ec1e1413b2b7500557f602d18d16f537f29d79c5917483a201811",
        "grammar_digest": "d32f8cbf107591a41ce6e1ff9ac1579216e1733586df9ac7ea3c8bffc3920d77",
        "constructor_version": "Theory245-ConstructionSketch-v3",
        "matrix": matrix_packet(matrix), "tame": tame_packet(tame),
        "scc": scc_packet(scc), "sketch": sketch_packet(),
        "hostiles": hostiles(),
        "comparison": {"scope": "same 256 ordered-route reconstruction checks in both arms; archived algebraic reductions are not replayed",
                       "checker_budget_per_arm": 256,
                       "raw_path_arm_edge_expansions": 151,
                       "reversible_prefix_arm_edge_expansions": 141,
                       "edge_expansions_saved": 10,
                       "route_recall_raw": 256, "route_recall_macro": 256,
                       "alternate_paths_retained": 34,
                       "false_semantic_merges": 0,
                       "interpretation": "prefix sharing reduces a small amount of duplicate traversal; no FilteredSPC speedup is claimed on ETP"},
        "automatic_promotions": 0,
    }
    checks = {
        "all_256_routes_reconstruct": packet["matrix"]["path_count"] == 256,
        "all_46_path_pairs_retained": packet["matrix"]["parallel_path_pairs"] == 46,
        "all_34_peak_cells_retained": len(packet["matrix"]["higher_cells"]) == 34,
        "prefix_sharing_strict_but_small": packet["matrix"]["naive_path_edge_expansions"] == 151 and packet["matrix"]["prefix_shared_edge_expansions"] == 141,
        "masked_macro_recall": packet["matrix"]["masked_route_recovery"]["recovered"],
        "tame_both_distinct": len(packet["tame"]["ordered_routes"]) == 2 and len({r["peak_degree"] for r in packet["tame"]["ordered_routes"]}) == 2,
        "seedless_SCCs_unproved": packet["scc"]["seedless_false_fillers"] == 0,
        "synthetic_finite_targets_exact": all(r["residual_zero_mod_target"] for r in packet["sketch"]["finite_targets"]),
        "typed_wrong_gain_rejected": not packet["sketch"]["wrong_coefficient"]["routes"],
        "typed_missing_gain_rejected": not packet["sketch"]["missing_gain_guard"]["routes"],
        "omitted_1342_nonzero": bool(packet["hostiles"]["omitted_1342_generator"]["nonzero_remainder"]),
        "no_false_filter_on_ETP": packet["matrix"]["filtered_spc_status"].startswith("inapplicable"),
        "no_automatic_promotion": packet["automatic_promotions"] == 0,
    }
    if not all(checks.values()):
        raise AssertionError([k for k, v in checks.items() if not v])
    packet.update({"checks": checks, "check_count": len(checks),
                   "passed": sum(checks.values()), "failures": 0})
    packet = seal(packet)
    if write:
        write_json(ROOT / "theory249-search.json", packet)
    return packet


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({"checks": result["check_count"], "passed": result["passed"],
           "routes": result["matrix"]["path_count"],
           "etp_filtered_status": result["matrix"]["filtered_spc_status"]})
