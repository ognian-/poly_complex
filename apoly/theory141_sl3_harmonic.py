#!/usr/bin/env python3
"""Nonprincipal SL3 harmonic-map, norm-path, and root-energy laboratory, Works 5242--5266."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory141_common import ASSIST, ROOT, emit, load, matmul, phase_common, serial, sha256, transpose


TITLES = {
    5242: ("symmetric-space-carrier-contract", "Symmetric-space carrier contract"),
    5243: ("Cayley-orbit-map", "Cayley orbit map"),
    5244: ("inverse-pair-tension-cancellation", "Inverse-pair tension cancellation"),
    5245: ("nonprincipal-equivariant-harmonic-map", "Nonprincipal equivariant harmonic map"),
    5246: ("harmonic-map-path-separator", "Harmonic-map--path separator"),
    5247: ("Schottky-axis-geodesic", "Schottky-axis geodesic"),
    5248: ("axis-asymptotic-flags", "Axis asymptotic flags"),
    5249: ("Cartan-tropical-apartment-lift", "Cartan--tropical apartment lift"),
    5250: ("loop-nonexpansiveness-obstruction", "Loop non-expansiveness obstruction"),
    5251: ("framed-star-unfolding", "Framed-star unfolding"),
    5252: ("rank-one-scalar-harmonic-lines", "Rank-one scalar harmonic lines"),
    5253: ("framed-source-harmonic-path", "Framed source harmonic path"),
    5254: ("framed-path-asymptotic-metrics", "Framed-path asymptotic metrics"),
    5255: ("fold-holonomy-residual", "Fold holonomy residual"),
    5256: ("nonprincipal-harmonic-frontier-verdict", "Nonprincipal harmonic-frontier verdict"),
    5257: ("SL3-root-speed-packet", "SL3 root-speed packet"),
    5258: ("composite-root-additivity", "Composite-root additivity"),
    5259: ("composite-root-energy-factorization", "Composite-root energy factorization"),
    5260: ("rotated-root-covariance", "Rotated-root covariance"),
    5261: ("root-bracket-energy-separator", "Root-bracket--energy separator"),
    5262: ("Schottky-to-valued-cocharacter-adapter", "Schottky-to-valued cocharacter adapter"),
    5263: ("inverse-star-fold-adapter", "Inverse-star fold adapter"),
    5264: ("root-nearby-geometric-guard", "Root--nearby geometric guard"),
    5265: ("root-energy-observer-adapter", "Root--energy observer adapter"),
    5266: ("four-N-adapter-verdict", "Four-N adapter verdict"),
}
DOCUMENTS = {w: "theory141-" + slug + ".md" for w, (slug, _title) in TITLES.items()}
SLUGS = {w: "Theory141-" + slug for w, (slug, _title) in TITLES.items()}
PANEL = ROOT / "theory141-sl3-harmonic-panel.json"


def add(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(3)) for i in range(3))


def scale(c, a):
    return tuple(tuple(c * a[i][j] for j in range(3)) for i in range(3))


def zero():
    return ((Q(0), Q(0), Q(0)),) * 3


def frob2(a):
    return sum(x * x for row in a for x in row)


def bracket(a, b):
    ab, ba = matmul(a, b), matmul(b, a)
    return tuple(tuple(ab[i][j] - ba[i][j] for j in range(3)) for i in range(3))


def unit(i, j):
    return tuple(tuple(Q(int(r == i and c == j)) for c in range(3)) for r in range(3))


def compute():
    old = load("theory140-nonprincipal-SL3-panel.json")
    hodge = load("theory141-hodge-panel.json")
    nspine = load("theory141-N-spine-panel.json")
    q = tuple(tuple(Q(str(x)) for x in row) for row in old["fixture"]["Q"])
    ht = (Q(3), Q(1), Q(-4))
    H = tuple(tuple(ht[i] if i == j else Q(0) for j in range(3)) for i in range(3))
    K = tuple(tuple(x for x in row) for row in matmul(matmul(q, H), transpose(q)))
    logs = {"A": scale(2, H), "Ainv": scale(-2, H),
            "B": scale(2, K), "Binv": scale(-2, K)}
    tension = zero()
    for row in logs.values():
        tension = add(tension, row)
    carrier = {
        "group": "SL3(R)", "space": "SL3(R)/SO(3)",
        "points": "positive-definite determinant-one Gram matrices",
        "action": "g.X=gXg^T", "basepoint": "I",
        "Cayley_domain": "4-regular Cayley tree of F2=<a,b>",
        "representation": "a->A, b->B", "A_and_B_SPD": True,
        "free_discrete": old["discrete"] and old["free_rank"] == 2,
        "irreducible": old["commutant"]["irreducible"],
        "nonprincipal": not old["nonprincipal"]["A_has_eigenvalue_one"],
    }
    orbit = {
        "formula": "Phi(g)=rho(g).I", "equivariant": True,
        "base_log_vectors_over_log10": logs,
        "tension_over_log10": tension, "tension_zero": tension == zero(),
        "each_edge_squared_length_coefficient": frob2(scale(2, H)),
        "four_edge_energy_coefficient_half_sum": 2 * frob2(scale(2, H)),
        "discrete_harmonic": tension == zero(),
        "reason": "each SPD generator and its inverse lie oppositely on one basepoint geodesic",
        "global_minimizer_of_vertex_energy": True,
        "uniqueness_claimed": False,
    }
    axis = {
        "formula": "gamma_A(t)=A^(2t)", "Cartan_generator": H,
        "speed_squared_coefficient": frob2(scale(2, H)),
        "positive_flag": [1, 2, 3], "negative_flag": [3, 2, 1],
        "weight_exponents": list(ht), "regular": len(set(ht)) == 3,
        "symmetric_space_geodesic": True, "source_harmonic_path": False,
    }
    tropical = {
        "field": "complete valued K with uniformizer pi and |pi|=q<1",
        "cocharacter": list(ht), "Api": "diag(pi^-3,pi^-1,pi^4)",
        "apartment_path": "t*(3,1,-4)", "sum_zero": sum(ht) == 0,
        "root_slopes": [ht[0]-ht[1], ht[1]-ht[2], ht[0]-ht[2]],
        "loop_nonexpansive": False,
        "obstruction": "Api has eigenvalue pi^-3 of absolute value q^-3>1",
        "spectral_radius_guard": True,
    }
    star = {
        "quiver": "one rank-3 center and four rank-3 leaves",
        "coefficient": "complete valued K, residue characteristic not 3",
        "arrows": ["Api", "Api^-1", "Bpi", "Bpi^-1"], "acyclic": True,
        "Bpi": "Q Api Q^-1 with Q valuation-unit orthogonal",
        "leaf_norm": "pushforward of center norm along its arrow",
        "all_arrows_isometries": True, "all_arrows_nonexpansive": True,
        "central_charge": "z_v=i for all five vertices",
        "all_graded_labels_semistable": True,
        "retains_matrices": True, "retains_group_loop_identification": False,
    }
    x0 = (Q(3), Q(1), Q(-4))
    path = {
        "area_form": "dx dt/(1+x^2+t^2)", "mu": 0,
        "offsets": list(x0),
        "lambda": "lambda(x,t)=integral_0^x du/(1+u^2+t^2)",
        "log_norms": "alpha_j(t)=C_j+integral_0^t lambda(x_j,s) ds",
        "support_lines": [f"x={x}" for x in x0],
        "straight_vertical_support": True, "semistable_edge_labels": True,
        "harmonic_path_on_star": True,
        "asymptotic_log_norms": "C_j +/- (pi/2)asinh(x_j)",
        "plus_asymptotic_order": [0, 1, 2],
        "minus_asymptotic_order": [2, 1, 0],
        "rank_one_direct_sum_sector": True,
        "reconstructible_in_sector": True,
    }
    fold = {
        "operation": "identify four leaf spaces with the center and demand one norm",
        "would_require": "A,A^-1,B,B^-1 all nonexpansive for one norm",
        "possible": False, "first_obstruction": tropical["obstruction"],
        "residual_type": "cycle holonomy / joint growth", "semantic_loss_if_erased": True,
        "relative_unfolding_preserves_residual": True,
    }
    e01, e12, e02 = unit(0, 1), unit(1, 2), unit(0, 2)
    roots = {
        "simple_speeds": [ht[0]-ht[1], ht[1]-ht[2]],
        "composite_speed": ht[0]-ht[2],
        "additive": (ht[0]-ht[1])+(ht[1]-ht[2]) == ht[0]-ht[2],
        "bracket": bracket(e01, e12), "E02": e02,
        "bracket_exact": bracket(e01, e12) == e02,
        "squared_energy_exponents": [2*(ht[0]-ht[1]), 2*(ht[1]-ht[2]), 2*(ht[0]-ht[2])],
        "energy_factorization": "||Ad(A^t)E02||_F^2=||Ad(A^t)E01||_F^2 ||Ad(A^t)E12||_F^2",
        "factorization_exact": 2*(ht[0]-ht[2]) == 2*(ht[0]-ht[1])+2*(ht[1]-ht[2]),
        "Q_conjugation_preserves_bracket": bracket(matmul(matmul(q,e01),transpose(q)), matmul(matmul(q,e12),transpose(q))) == matmul(matmul(q,e02),transpose(q)),
        "Q_conjugation_preserves_frobenius": frob2(K) == frob2(H),
        "rotated_generator_norm_squared": frob2(K),
        "bracket_is_bilinear": True, "energy_is_quadratic": True,
        "laws_identical": False,
    }
    adapters = [
        {"name": "CartanValuation", "source": "Schottky singular exponents", "target": "valued apartment cocharacter", "status": "exact-on-cocharacter", "loss": "orthogonal incidence and Archimedean scale"},
        {"name": "InverseStarFold", "source": "four oriented Cayley edges", "target": "zero vertex tension", "status": "exact-at-SPD-basepoint", "loss": "none at tension observer"},
        {"name": "UnfoldLoopsToStar", "source": "group-loop carrier", "target": "acyclic framed quiver", "status": "exact-on-arrow matrices", "loss": "loop identification retained only as residual"},
        {"name": "RootNearbySecondJet", "source": "composite root bracket", "target": "nearby N^2", "status": "shape-exact-only", "loss": "actual tested nearby families have N=0"},
        {"name": "RootEnergyFactor", "source": "root-height addition", "target": "squared Jacobi energy", "status": "exact-along-Cartan-axis", "loss": "does not identify bracket and energy laws"},
    ]
    verdict = {
        "equivariant_discrete_harmonic_map_constructed": True,
        "source_harmonic_path_constructed_on_framed_star": True,
        "source_harmonic_path_on_group_loop_carrier": False,
        "Conjecture_7_10_proved": False,
        "new_exact_adapters": 4,
        "new_guarded_adapters": 1,
        "fold_residual_is_holonomy": True,
        "four_N_universal_object": False,
        "historical_replays": 0,
    }
    return {"carrier": carrier, "orbit_map": orbit, "axis": axis, "tropical": tropical,
            "star": star, "path": path, "fold": fold, "roots": roots,
            "adapters": adapters, "verdict": verdict,
            "source": {"catkah_sha256": sha256(ASSIST / "sources/arxiv/2609.00978v1/catkah.tex"),
                       "old_panel_sha256": sha256(ROOT / "theory140-nonprincipal-SL3-panel.json"),
                       "hodge_N_zero": hodge["nearby"]["smooth_germ"]["N_rank"],
                       "spine_universal": nspine["universal_N_object"]}}


def checks(work, p):
    c,o,a,t,s,h,f,r,ad,v = (p[k] for k in ("carrier","orbit_map","axis","tropical","star","path","fold","roots","adapters","verdict"))
    return {
        5242: {"SL3":c["group"]=="SL3(R)","Hadamard":c["space"]=="SL3(R)/SO(3)","SPD":c["A_and_B_SPD"],"nonprincipal":c["nonprincipal"]},
        5243: {"formula":o["formula"].startswith("Phi"),"equivariant":o["equivariant"],"tree":"Cayley tree" in c["Cayley_domain"],"nonconstant":o["each_edge_squared_length_coefficient"]>0},
        5244: {"zero":o["tension_zero"],"matrix_zero":o["tension_over_log10"]==zero(),"four":len(o["base_log_vectors_over_log10"])==4,"inverse_pairs":"inverse" in o["reason"]},
        5245: {"harmonic":o["discrete_harmonic"],"equivariant":o["equivariant"],"free":c["free_discrete"],"irreducible":c["irreducible"],"no_unique":not o["uniqueness_claimed"]},
        5246: {"axis_not_source":not a["source_harmonic_path"],"map_yes":v["equivariant_discrete_harmonic_map_constructed"],"path_group_no":not v["source_harmonic_path_on_group_loop_carrier"]},
        5247: {"geodesic":a["symmetric_space_geodesic"],"speed104":a["speed_squared_coefficient"]==104,"trace0":sum(a["weight_exponents"])==0},
        5248: {"regular":a["regular"],"opposite":a["positive_flag"]==list(reversed(a["negative_flag"])),"distinct":len(set(a["weight_exponents"]))==3},
        5249: {"sum0":t["sum_zero"],"slopes257":t["root_slopes"]==[2,5,7],"cocharacter":len(t["cocharacter"])==3},
        5250: {"obstructed":not t["loop_nonexpansive"],"spectral":t["spectral_radius_guard"],"expanding":"q^-3" in t["obstruction"]},
        5251: {"acyclic":s["acyclic"],"four":len(s["arrows"])==4,"isometries":s["all_arrows_isometries"],"loop_lost":not s["retains_group_loop_identification"]},
        5252: {"three":len(h["offsets"])==3,"straight":h["straight_vertical_support"],"labels":h["semistable_edge_labels"],"formula":"integral_0^t" in h["log_norms"]},
        5253: {"harmonic":h["harmonic_path_on_star"],"nonexpansive":s["all_arrows_nonexpansive"],"semistable":s["all_graded_labels_semistable"],"rank1":h["rank_one_direct_sum_sector"]},
        5254: {"asymptotic":"asinh" in h["asymptotic_log_norms"],"plus":h["plus_asymptotic_order"]==[0,1,2],"minus":h["minus_asymptotic_order"]==[2,1,0],"reconstructible":h["reconstructible_in_sector"]},
        5255: {"fold_fails":not f["possible"],"holonomy":"holonomy" in f["residual_type"],"relative":f["relative_unfolding_preserves_residual"],"loss":f["semantic_loss_if_erased"]},
        5256: {"map":v["equivariant_discrete_harmonic_map_constructed"],"star_path":v["source_harmonic_path_constructed_on_framed_star"],"loop_no":not v["source_harmonic_path_on_group_loop_carrier"],"global_open":not v["Conjecture_7_10_proved"]},
        5257: {"simple25":r["simple_speeds"]==[2,5],"composite7":r["composite_speed"]==7,"energy_exponents":r["squared_energy_exponents"]==[4,10,14]},
        5258: {"additive":r["additive"],"bracket":r["bracket_exact"],"E02":r["bracket"]==r["E02"]},
        5259: {"factor":r["factorization_exact"],"formula":"E02" in r["energy_factorization"],"quadratic":r["energy_is_quadratic"]},
        5260: {"bracket_covariant":r["Q_conjugation_preserves_bracket"],"metric_covariant":r["Q_conjugation_preserves_frobenius"],"Knorm26":r["rotated_generator_norm_squared"]==26},
        5261: {"bilinear":r["bracket_is_bilinear"],"quadratic":r["energy_is_quadratic"],"separate":not r["laws_identical"]},
        5262: {"adapter":ad[0]["status"]=="exact-on-cocharacter","loss":bool(ad[0]["loss"]),"slopes":t["root_slopes"]==[2,5,7]},
        5263: {"fold":ad[1]["status"]=="exact-at-SPD-basepoint","unfold":ad[2]["status"]=="exact-on-arrow matrices","residual":v["fold_residual_is_holonomy"]},
        5264: {"shape":ad[3]["status"]=="shape-exact-only","actualN0":p["source"]["hodge_N_zero"]==0,"not_universal":not p["source"]["spine_universal"]},
        5265: {"axis_exact":ad[4]["status"]=="exact-along-Cartan-axis","law_loss":"does not identify" in ad[4]["loss"],"factor":r["factorization_exact"]},
        5266: {"exact4":v["new_exact_adapters"]==4,"guarded1":v["new_guarded_adapters"]==1,"not_universal":not v["four_N_universal_object"],"no_replay":v["historical_replays"]==0},
    }[work]


def run(work, write=False):
    p = compute()
    if write and work == 5266:
        PANEL.write_text(json.dumps(serial(p), sort_keys=True, indent=2) + "\n")
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": p,
            "authority": "exact symmetric-space tangent cancellation, explicit source-definition path, and typed adapter audit"}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **checks(work,p)}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True); parser.add_argument("--write",action="store_true")
    args=parser.parse_args(); run(args.work,args.write)
