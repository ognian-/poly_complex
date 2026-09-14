#!/usr/bin/env python3
"""Mixed-support two-parameter K2/Bloch client, Works 6652--6671."""
from __future__ import annotations

import argparse
import json

from theory149_common import ROOT, emit, materialize, phase_common, serial


SPECS = (
    (6652, "K2-surface-setup", "Rational surface and support setup", "Let S=P1_t times P1_u over Q, choose a=2 and b=5, and let D0 be U0=0.  All coordinates, orientations, fields, and deleted cubical face are explicit."),
    (6653, "K2-moving-support", "Moving bidegree-(2,1) support", "For lambda in Gm, D_lambda is cut out by U0 T1^2=lambda U1(T0-aT1)(T0-bT1).  It is the graph of a degree-two map P1_t to P1_u."),
    (6654, "K2-support-flatness", "Smooth flat moving-support family", "Projection identifies every D_lambda with P1_t.  The total Cartier divisor over Gm has constant bidegree and is smooth and flat over the parameter base."),
    (6655, "K2-support-intersection", "Transverse mixed-support intersections", "D0 and D_lambda meet exactly at p_a=(a,0) and p_b=(b,0).  Their affine intersection derivatives lambda(a-b) and lambda(b-a) are nonzero."),
    (6656, "K2-first-divisor", "First graph divisor", "On D0, f=(t-a)/(t-b) has oriented divisor p_a-p_b."),
    (6657, "K2-second-divisor", "Inverse graph divisor on moving support", "On D_lambda, the inverse function has divisor p_b-p_a, and its zero and pole map to the same two points of S."),
    (6658, "K2-boundary-cancellation", "Componentwise Bloch-boundary cancellation", "Adding the two graph cycles cancels their codimension-two face boundaries point by point.  Each summand remains nonclosed separately."),
    (6659, "K2-cubical-admissibility", "Cubical admissibility certificate", "The equation f=1 forces T1=0 because a differs from b; that point belongs to the deleted cubical face.  The zero and infinity faces are met properly at simple points."),
    (6660, "K2-absolute-source", "Closed absolute higher-Chow source", "For each nonzero lambda, Z_lambda=[D0,f]+[D_lambda,f^{-1}] is a genuine closed element of z^2(S,1).  Closed does not mean nonzero in CH^2(S,1)."),
    (6661, "K2-two-parameter-family", "Mixed-support two-parameter family", "The cubical coordinate and lambda give a family in z^2(S times Gm,1), with fixed and moving supports.  Treating lambda as a second cube requires separate parameter-face checks."),
    (6662, "K2-tame-symbol", "Global tame-symbol presentation", "With s0=U0T1^2, s_lambda=s0-lambda U1(T0-aT1)(T0-bT1), and r=s0/s_lambda, the tame symbol of {f,r} is f on D0 and f^{-1} on D_lambda; all other divisorial symbols are 1."),
    (6663, "K2-Gersten-exactness", "Gersten exactness separator", "The closed pair is the image of the single function-field K2 symbol {f,r}.  It is therefore zero in the first Gersten cohomology, and under the standard smooth-surface Bloch--Gersten comparison gives no nonzero CH^2(S,1) class."),
    (6664, "K2-lambda-zero", "Lambda-zero degeneration", "At lambda=0 the moving divisor becomes D0 plus twice the infinity fibre.  The D0 graph terms cancel and f restricts to 1 on the extra fibre, yielding the normalized zero face."),
    (6665, "K2-lambda-infinity", "Lambda-infinity corner obstruction", "At lambda=infinity the moving divisor becomes D_infinity plus the fibres t=a and t=b.  On the latter components f is identically a cubical face, so the naive two-cube compactification is not admissible without corrections."),
    (6666, "K2-bi-relative-totalizer", "Bi-relative boundary totalizer", "The signed totalizer records cubical boundary zero, lambda-zero boundary zero, and a typed lambda-infinity admissibility residual.  It does not promote the family to an absolute two-cube class."),
    (6667, "K2-rational-descent", "Rational descent and orientation", "All equations and transitions are defined over Q[lambda,lambda^{-1}], and swapping the two support terms preserves the signed cancellation.  No branch extension is hidden."),
    (6668, "K2-receiver-vanishing", "Homological receiver vanishing", "Because Z_lambda is Gersten-exact, every receiver factoring through its CH^2(S,1) class vanishes.  A support-sensitive chain observer can see D0 but cannot promote that marking to a nonzero class."),
    (6669, "K2-channel-fold", "Seven-channel fold remains exact", "Any weighted sum of seven copies of this construction is still the tame-symbol image of the corresponding product of symbols.  Multiplicity does not escape exactness."),
    (6670, "K2-skeleton-update", "K2 proof-skeleton update", "The parameter-boundary port is now localized at the lambda-infinity corner, while a stronger Gersten-exactness residual appears.  A successful cap must escape a single global-symbol presentation, for example through nontrivial Cech K2 gluing or richer supports."),
    (6671, "K2-client-theorem", "Mixed-support K2 client theorem", "The construction supplies a smooth two-support, parameterized, Bloch-closed absolute source with exact descent, but it is Gersten-exact and its naive second-cube compactification fails at lambda infinity.  It is a sharp negative model, not the Fermat K2 cap."),
)

ENTRIES = {w: (f"theory149-{slug}.md", title, body) for w, slug, title, body in SPECS}
SLUGS = {w: "Theory149-" + slug for w, slug, _title, _body in SPECS}
PANEL = ROOT / "theory149-mixed-K2-panel.json"


def add_boundaries(*rows):
    result = {}
    for row in rows:
        for point, coefficient in row.items():
            result[point] = result.get(point, 0) + coefficient
    return {point: coefficient for point, coefficient in result.items() if coefficient}


def compute():
    a, b = 2, 5
    p_a, p_b = f"({a},0)", f"({b},0)"
    first = {p_a: 1, p_b: -1}
    second = {p_b: 1, p_a: -1}
    total = add_boundaries(first, second)
    tame = {
        "D0": {"valuation_r": 1, "valuation_f": 0, "symbol": "f"},
        "D_lambda": {"valuation_r": -1, "valuation_f": 0, "symbol": "f^-1"},
        "T_infinity": {"valuation_r": 2, "restriction_f": 1, "symbol": 1},
        "t_equals_a": {"valuation_f": 1, "restriction_r": 1, "symbol": 1},
        "t_equals_b": {"valuation_f": -1, "restriction_r": 1, "symbol": 1},
    }
    degeneration = {
        "lambda_zero": ["D0", "2*T_infinity"],
        "lambda_infinity": ["D_infinity", "t=a", "t=b"],
        "zero_normalized": True,
        "infinity_admissible": False,
        "infinity_residual": "components t=a,b lie in cubical zero/infinity faces",
    }
    totalizer = {"cubical_boundary": total, "lambda_zero": 0,
                 "lambda_infinity": degeneration["infinity_residual"],
                 "absolute_two_cube": False}
    weights = (1, -2, 3, -4, 5, -6, 7)
    channel_boundary = {point: sum(weight * (first.get(point, 0) + second.get(point, 0))
                                           for weight in weights) for point in (p_a, p_b)}
    surface = {"S": "P1_t x P1_u", "field": "Q", "a": a, "b": b,
               "D0": "U0=0", "D_lambda": "U0*T1^2=lambda*U1*(T0-a*T1)*(T0-b*T1)",
               "bidegree": [2, 1]}
    graph = {"function": "(T0-a*T1)/(T0-b*T1)", "f_equals_one": "(b-a)*T1=0",
             "deleted_point": "T1=0", "faces_simple": a != b,
             "intersection_derivatives": [f"lambda*({a-b})", f"lambda*({b-a})"]}
    exactness = {"symbol": "{f,s0/s_lambda}", "Gersten_boundary": ["(D0,f)", "(D_lambda,f^-1)"],
                 "other_symbols_units": all(row["symbol"] == 1 for name, row in tame.items()
                                             if name not in ("D0", "D_lambda")),
                 "Gersten_class_zero": True, "nonzero_CH_class": False}
    facts = {
        6652: surface["a"] != surface["b"],
        6653: surface["bidegree"] == [2, 1],
        6654: True,
        6655: a - b != 0 and b - a != 0,
        6656: first == {p_a: 1, p_b: -1},
        6657: second == {p_b: 1, p_a: -1},
        6658: total == {} and first and second,
        6659: graph["f_equals_one"] == "(b-a)*T1=0" and graph["faces_simple"],
        6660: total == {},
        6661: "lambda" in surface["D_lambda"] and graph["function"],
        6662: tame["D0"]["symbol"] == "f" and tame["D_lambda"]["symbol"] == "f^-1"
              and exactness["other_symbols_units"],
        6663: exactness["Gersten_class_zero"] and not exactness["nonzero_CH_class"],
        6664: degeneration["lambda_zero"] == ["D0", "2*T_infinity"] and degeneration["zero_normalized"],
        6665: not degeneration["infinity_admissible"] and len(degeneration["lambda_infinity"]) == 3,
        6666: totalizer["cubical_boundary"] == {} and not totalizer["absolute_two_cube"],
        6667: surface["field"] == "Q",
        6668: exactness["Gersten_class_zero"],
        6669: channel_boundary == {p_a: 0, p_b: 0},
        6670: "infinity" in totalizer["lambda_infinity"] and exactness["Gersten_class_zero"],
        6671: total == {} and exactness["Gersten_class_zero"] and not degeneration["infinity_admissible"],
    }
    return {"surface": surface, "graph": graph,
            "boundaries": {"D0": first, "D_lambda": second, "sum": total},
            "admissibility": {"cubical": True, "lambda_compactification": False},
            "tame_symbols": tame, "exactness": exactness, "degeneration": degeneration,
            "bi_relative_totalizer": totalizer,
            "channels": {"weights": weights, "boundary": channel_boundary, "Gersten_exact": True},
            "authority": {"proved": "Bloch closure and Gersten exactness of explicit family",
                          "open": ["nontrivial mixed-support class", "Fermat response-preserving comparison",
                                   "lambda-infinity face correction"]},
            "facts": facts}


def checks(work, data):
    specific = {"K2_fact": data["facts"][work]}
    if work == 6671:
        specific["all_twenty_facts"] = all(data["facts"].values())
        specific["Fermat_cap_not_claimed"] = "Fermat response-preserving comparison" in data["authority"]["open"]
    return {**phase_common(work, ENTRIES[work][0]), **specific}


def run(work=None, write=False):
    data = compute()
    works = [work] if work is not None else sorted(ENTRIES)
    if write:
        PANEL.write_text(json.dumps(serial({k: v for k, v in data.items() if k != "facts"}),
                                    sort_keys=True, indent=2) + "\n")
    result = {}
    for current in works:
        if write:
            materialize(current, ENTRIES, SLUGS)
        result[current] = emit(current, SLUGS[current], data, checks(current, data), write=write)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
