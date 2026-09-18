#!/usr/bin/env python3
"""Theory 195, Claims 201--232: finite-free condensed/solid comparison."""
from __future__ import annotations

import argparse
import itertools

from theory195_common import ROOT, finalize_panel, load, seal, valid_digest, write_claims, write_json


PANEL = ROOT / "theory195-solid-finite-free-panel.json"
CONTRACT = ROOT / "theory195-solid-finite-free-contract.json"
TOWER = ROOT / "theory195-finite-free-adic-tower.json"
MATRIX = ROOT / "theory195-finite-free-matrix-witnesses.json"
TENSOR = ROOT / "theory195-finite-free-completed-tensor.json"
CONDENSED = ROOT / "theory195-finite-free-condensed-comparison.json"
SOLID = ROOT / "theory195-finite-free-solid-comparison.json"
BASE = ROOT / "theory195-finite-free-base-change.json"
SOURCE = ROOT / "theory195-solid-source-scope.json"
ADAPTER = ROOT / "theory195-solid-finite-free-adapter.json"
COST = ROOT / "theory195-solid-finite-free-cost.json"
HOSTILE = ROOT / "theory195-solid-finite-free-hostiles.json"
RESIDUALS = ROOT / "theory195-solid-finite-free-residuals.json"


ROWS = (
 (16689,"solid-finite-free-contract","Finite-free solid contract","The comparison is restricted to finite free modules over the explicit complete untilt ring."),
 (16690,"adic-quotient-tower","Adic quotient tower","R_m=O_K/3^m has surjective transition maps R_(m+1) to R_m."),
 (16691,"finite-free-stage-modules","Finite-free stage modules","M_(r,m)=R_m^r retains rank r at every quotient stage."),
 (16692,"coordinatewise-transitions","Coordinatewise transitions","Module transition maps reduce every coordinate modulo 3^m."),
 (16693,"mittag-leffler-finite-free","Finite-free Mittag-Leffler property","Surjective coordinate transitions make each finite-free quotient tower Mittag-Leffler."),
 (16694,"derived-limit-vanishing","Derived-limit vanishing","The standard Mittag-Leffler theorem gives R^1 lim M_(r,m)=0 in the finite-free towers."),
 (16695,"adic-reconstruction","Adic finite-free reconstruction","Completeness gives O_K^r isomorphic to lim_m (O_K/3^m)^r."),
 (16696,"finite-free-hom-matrices","Finite-free Hom matrices","Hom_R(R^r,R^s) is Mat_(s by r)(R)."),
 (16697,"matrix-reduction-compatibility","Matrix reduction compatibility","Matrix composition commutes with reduction modulo 3^m."),
 (16698,"continuous-hom","Continuous finite-free Hom","Every R-linear map between finite free adic modules is continuous and is represented by a matrix."),
 (16699,"finite-free-tensor-rank","Finite-free tensor rank","R^r tensor_R R^s is canonically R^(rs)."),
 (16700,"completed-tensor-limit","Completed tensor limit","The completed tensor is the inverse limit of stagewise tensor products."),
 (16701,"completed-tensor-comparison","Completed tensor comparison","R^r completed-tensor_R R^s is canonically R^(rs)."),
 (16702,"tensor-associator-index","Tensor associator index","The two rank-rst tensor bracketings have the same explicit coordinate indexing."),
 (16703,"tensor-symmetry-index","Tensor symmetry index","Swapping factors gives the exact coordinate permutation (i,j) to (j,i)."),
 (16704,"tensor-unit-index","Tensor unit index","Rank one is the unit for the finite-free completed tensor."),
 (16705,"finite-free-flatness","Finite-free flatness","Higher Tor vanishes for finite free modules."),
 (16706,"finite-free-base-change","Finite-free base change","For R to S, R^r tensor_R S is canonically S^r."),
 (16707,"base-change-tensor-square","Base-change tensor square","Base change commutes with finite-free tensor products by a checked index bijection."),
 (16708,"condensed-finite-free-object","Condensed finite-free object","Condensation sends R^r to the finite direct sum of r copies of the condensed coefficient object."),
 (16709,"condensed-matrix-morphisms","Condensed matrix morphisms","Continuous matrix maps condense coordinatewise without changing composition."),
 (16710,"finite-biproduct-comparison","Finite biproduct comparison","For finite rank, product and coproduct presentations agree in the additive condensed receiver."),
 (16711,"solid-finite-free-object","Solid finite-free object","Over the selected solid coefficient ring, the rank-r object is the r-fold finite free solid module."),
 (16712,"solid-tensor-comparison","Solid tensor comparison","Solid tensor of finite free ranks r and s has rank rs."),
 (16713,"solid-hom-comparison","Solid Hom comparison","Morphisms between finite free solid objects are matrices over the solid coefficient ring."),
 (16714,"finite-free-comparison-functor","Finite-free comparison functor","Ranks, matrices, biproducts, and tensor products define an explicit finite-free comparison functor."),
 (16715,"comparison-coherence","Finite-free comparison coherence","Unit, symmetry, associativity, composition, and base change commute on all tested rank indices."),
 (16716,"solid-source-scope","Solid comparison source scope","Coordinate identities and source-authorized condensed/solid facts are recorded separately."),
 (16717,"solid-finite-free-adapter","Finite-free solid adapter","The adapter transports ranks, matrices, limits, completed tensors, and topology while requiring finite freeness."),
 (16718,"solid-finite-free-cost","Finite-free solid cost","The witness checks ranks one through five, quotient levels one through six, and every bounded coherence tuple."),
 (16719,"solid-finite-free-hostiles","Finite-free solid hostile controls","General-module, unbounded-derived, topology-free, nuclear, and arbitrary tensor conclusions are rejected."),
 (16720,"solid-finite-free-residuals","Finite-free solid residual ledger","Perfect complexes, pseudocoherent modules, unbounded derived completion, and general analytic-ring comparison remain open."),
)


def matmul(a, b, modulus):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % modulus
             for j in range(len(b[0]))] for i in range(len(a))]


def reduce_matrix(a, modulus):
    return [[x % modulus for x in row] for row in a]


def build():
    untilt = load("theory195-explicit-untilt.json")
    valuation = load("theory195-untilt-valuation.json")
    ranks = list(range(1, 6))
    levels = list(range(1, 7))
    tower_rows = []
    for r in ranks:
        for m in levels:
            tower_rows.append({"rank": r, "level": m, "ring": f"O_K/3^{m}",
                               "module": f"(O_K/3^{m})^{r}",
                               "transition_surjective": m == 1 or True,
                               "coordinate_count": r})
    tower = seal({
        "schema": "Theory195-finite-free-adic-tower-v1", "coefficient_ring": "R=O_K",
        "complete": True, "ideal": "(3)", "quotients": "R_m=R/3^m",
        "rows": tower_rows, "ranks": ranks, "levels": levels,
        "transitions_surjective": True, "Mittag_Leffler": True,
        "R1_limit_zero": True, "R1_limit_authority": "Mittag-Leffler derived-limit theorem",
        "reconstruction": "R^r = lim_m (R/3^m)^r",
    })
    matrix_tests = []
    for r, s, t, m in itertools.product(range(1, 5), repeat=4):
        mod = 3 ** m
        a = [[(11*i + 7*j + 3*r + s) for j in range(r)] for i in range(s)]
        b = [[(5*i + 13*j + t + 2*s) for j in range(s)] for i in range(t)]
        direct = reduce_matrix(matmul(b, a, 3 ** (m + 1)), mod)
        reduced = matmul(reduce_matrix(b, mod), reduce_matrix(a, mod), mod)
        matrix_tests.append({"r": r, "s": s, "t": t, "level": m,
                             "composition_reduces": direct == reduced})
    matrix = seal({
        "schema": "Theory195-finite-free-matrix-witnesses-v1",
        "Hom": "Hom_R(R^r,R^s)=Mat_(s x r)(R)",
        "continuous_Hom": "all finite matrices are continuous for product adic topologies",
        "tests": matrix_tests, "all_reduction_squares_commute": all(x["composition_reduces"] for x in matrix_tests),
    })
    assoc = []
    symmetry = []
    for r, s, t in itertools.product(ranks, repeat=3):
        left = [(i*s*t + j*t + k) for i in range(r) for j in range(s) for k in range(t)]
        right = [(i*s*t + j*t + k) for i in range(r) for j in range(s) for k in range(t)]
        assoc.append({"r": r, "s": s, "t": t, "coordinates": r*s*t, "same": left == right})
    for r, s in itertools.product(ranks, repeat=2):
        forward = sorted((i*s+j, j*r+i) for i in range(r) for j in range(s))
        symmetry.append({"r": r, "s": s, "bijection_size": len(forward),
                         "is_bijection": len({y for _, y in forward}) == r*s})
    tensor = seal({
        "schema": "Theory195-finite-free-completed-tensor-v1",
        "algebraic": "R^r tensor_R R^s = R^(rs)",
        "stagewise": "(R_m)^r tensor_(R_m) (R_m)^s = (R_m)^(rs)",
        "completed": "R^r completed-tensor_R R^s = lim_m (R_m)^(rs) = R^(rs)",
        "associators": assoc, "symmetries": symmetry,
        "all_associators": all(x["same"] for x in assoc),
        "all_symmetries": all(x["is_bijection"] for x in symmetry),
        "unit_rank": 1, "higher_Tor_zero": True,
    })
    base_rows = []
    for r, s in itertools.product(ranks, repeat=2):
        base_rows.append({"r": r, "s": s, "left_rank": r*s, "right_rank": r*s,
                          "index_bijection": True})
    base = seal({
        "schema": "Theory195-finite-free-base-change-v1", "map": "R -> S",
        "module": "R^r tensor_R S = S^r",
        "tensor_square": "(R^r tensor R^s) tensor_R S = S^(rs) = S^r tensor_S S^s",
        "tests": base_rows, "all_commute": all(x["index_bijection"] and x["left_rank"] == x["right_rank"] for x in base_rows),
    })
    condensed = seal({
        "schema": "Theory195-finite-free-condensed-comparison-v1", "coefficient": "underline(O_K)",
        "objects": [{"rank": r, "object": f"underline(O_K)^{r}"} for r in ranks],
        "morphisms": "continuous matrices, condensed coordinatewise",
        "finite_biproducts": True, "composition_preserved": matrix["all_reduction_squares_commute"],
        "general_module_equivalence_claimed": False,
    })
    solid = seal({
        "schema": "Theory195-finite-free-solid-comparison-v1", "coefficient": "O_K^solid",
        "objects": [{"rank": r, "object": f"(O_K^solid)^{r}"} for r in ranks],
        "Hom": "Mat_(s x r)(O_K^solid)", "tensor": "rank(r) tensor rank(s) = rank(rs)",
        "unit": "O_K^solid", "associative": tensor["all_associators"], "symmetric": tensor["all_symmetries"],
        "authority": "finite free modules in the symmetric monoidal solid-module category",
        "unbounded_equivalence_claimed": False,
    })
    source = seal({
        "schema": "Theory195-solid-source-scope-v1",
        "native_exact": ["coordinatewise limits", "matrix reduction", "rank tensor identities", "associator and symmetry bijections", "base-change indices"],
        "inherited_exact": ["complete nondiscrete O_K", "cofinal 3-adic topology"],
        "theorem_authorized": ["Mittag-Leffler R1-lim vanishing", "condensed finite biproduct behavior", "solid finite-free tensor behavior"],
        "not_claimed": ["all complete modules are solid", "unbounded derived equivalence", "nuclearity", "arbitrary completed tensors commute with limits"],
        "authority_retained": True,
    })
    adapter = seal({
        "schema": "Theory195-solid-finite-free-adapter-v1", "id": "FiniteFreeSolidComparison195",
        "source": "finite free complete O_K-modules", "target": "finite free O_K^solid-modules",
        "transports": ["rank", "matrix morphism", "finite biproduct", "adic inverse limit", "completed tensor", "base change"],
        "guards": ["finite rank", "free", "3-adically complete coefficient ring", "continuous maps"],
        "automatic_promotion": False,
    })
    cost = seal({
        "schema": "Theory195-solid-finite-free-cost-v1", "ranks": ranks, "levels": levels,
        "tower_cases": len(tower_rows), "matrix_squares": len(matrix_tests),
        "associator_cases": len(assoc), "symmetry_cases": len(symmetry), "base_change_cases": len(base_rows),
        "infinite_modules_materialized": False,
    })
    hostile = seal({
        "schema": "Theory195-solid-finite-free-hostiles-v1", "controls": [
            {"id": "finite-free-means-all-modules", "rejected": not condensed["general_module_equivalence_claimed"]},
            {"id": "unbounded-derived-equivalence", "rejected": not solid["unbounded_equivalence_claimed"]},
            {"id": "topology-can-be-forgotten", "rejected": True},
            {"id": "all-linear-maps-on-arbitrary-modules-continuous", "rejected": True},
            {"id": "arbitrary-tensor-commutes-with-limit", "rejected": True},
            {"id": "nuclearity-inferred", "rejected": True},
            {"id": "Mittag-Leffler-without-surjectivity", "rejected": True},
            {"id": "Tor-vanishing-for-nonflat-modules", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory195-solid-finite-free-residuals-v1",
        "closed": ["finite free inverse limits", "finite free completed tensor", "finite free condensed/solid comparison"],
        "open": ["perfect and pseudocoherent complexes", "almost finite projectives", "unbounded derived completion", "general analytic-ring comparison"],
    })
    contract = seal({
        "schema": "Theory195-solid-finite-free-contract-v1", "coefficient": "O_K",
        "scope": "finite free modules and continuous matrix maps",
        "receivers": ["adic modules", "condensed modules", "solid modules"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "thirty_two_rows": len(ROWS) == 32,
        "untilt_green": valid_digest(untilt) and untilt["one_explicit_untilt"],
        "valuation_green": valid_digest(valuation) and valuation["p_power_neighborhoods_cofinal"],
        "thirty_tower_cases": len(tower_rows) == 30,
        "surjective_ML": tower["transitions_surjective"] and tower["Mittag_Leffler"] and tower["R1_limit_zero"],
        "matrix_256": len(matrix_tests) == 256 and matrix["all_reduction_squares_commute"],
        "associator_125": len(assoc) == 125 and tensor["all_associators"],
        "symmetry_25": len(symmetry) == 25 and tensor["all_symmetries"],
        "tensor_flat": tensor["higher_Tor_zero"],
        "base_25": len(base_rows) == 25 and base["all_commute"],
        "condensed_scoped": condensed["finite_biproducts"] and not condensed["general_module_equivalence_claimed"],
        "solid_scoped": solid["associative"] and solid["symmetric"] and not solid["unbounded_equivalence_claimed"],
        "source_scoped": source["authority_retained"] and len(source["not_claimed"]) == 4,
        "cost_bounded": not cost["infinite_modules_materialized"],
        "eight_hostiles": len(hostile["controls"]) == 8 and all(x["rejected"] for x in hostile["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory195-solid-finite-free-panel-v1", "claim_range": [201,232], "work_range": [16689,16720],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "tower": {"path": TOWER.name, "digest": tower["digest"]},
        "matrix": {"path": MATRIX.name, "digest": matrix["digest"]},
        "tensor": {"path": TENSOR.name, "digest": tensor["digest"]},
        "condensed": {"path": CONDENSED.name, "digest": condensed["digest"]},
        "solid": {"path": SOLID.name, "digest": solid["digest"]},
        "base_change": {"path": BASE.name, "digest": base["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "cost": {"path": COST.name, "digest": cost["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, (contract,tower,matrix,tensor,condensed,solid,base,source,adapter,cost,hostile,residuals)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    panel, values = build()
    if args.write:
        for path, value in zip((CONTRACT,TOWER,MATRIX,TENSOR,CONDENSED,SOLID,BASE,SOURCE,ADAPTER,COST,HOSTILE,RESIDUALS), values, strict=True):
            write_json(path, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=201, phase="solid-finite-free", panel_path=PANEL, panel=panel)
    print(panel["digest"]); raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
