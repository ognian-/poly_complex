#!/usr/bin/env python3
"""Exact Markov correction-or-impossibility theorem for the native Fuss receiver."""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from collections import Counter, defaultdict

from theory221_fuss_partition import even_noncrossing_partitions
from theory221_gram import gram_exponents, nc_join
from theory221_planar import cap, cup
from theory221_receiver import adjoint_defects
from theory222_common import ROOT, canonical, finalize_panel, load, seal, write_json


def defect(n, left, right, slot):
    lowered, loops = cap(right, slot)
    return (len(nc_join(cup(left, slot), right))
            - len(nc_join(left, lowered)) - loops)


def first_edge_collision(n=3):
    """Same cap occurrence, distinct test vectors, incompatible scalar corrections."""
    family = even_noncrossing_partitions(n)
    targets = even_noncrossing_partitions(n + 1)
    for right in targets:
        for slot in range(2 * n + 1):
            by = defaultdict(list)
            for left in family:
                by[defect(n, left, right, slot)].append(left)
            if len(by) > 1:
                values = sorted(by)
                return {"n": n, "right": right, "slot": slot,
                        "left_a": by[values[0]][0], "defect_a": values[0],
                        "left_b": by[values[-1]][0], "defect_b": values[-1]}
    return None


def first_cup_collision(n=3):
    family = even_noncrossing_partitions(n)
    targets = even_noncrossing_partitions(n + 1)
    for left in family:
        for slot in range(2 * n + 1):
            by = defaultdict(list)
            for right in targets:
                by[defect(n, left, right, slot)].append(right)
            if len(by) > 1:
                values = sorted(by)
                return {"n": n, "left": left, "slot": slot,
                        "right_a": by[values[0]][0], "defect_a": values[0],
                        "right_b": by[values[-1]][0], "defect_b": values[-1]}
    return None


def first_rectangle(n=3):
    """Violation of d(P,Q)=c(Q)-a(P), the local two-sided weight equation."""
    family = even_noncrossing_partitions(n)
    targets = even_noncrossing_partitions(n + 1)
    for slot in range(2 * n + 1):
        values = {(left, right): defect(n, left, right, slot)
                  for left in family for right in targets}
        for i, left_a in enumerate(family):
            for left_b in family[i + 1:]:
                for j, right_a in enumerate(targets):
                    for right_b in targets[j + 1:]:
                        corners = (values[left_a, right_a], values[left_b, right_b],
                                   values[left_a, right_b], values[left_b, right_a])
                        alternating = corners[0] + corners[1] - corners[2] - corners[3]
                        if alternating:
                            return {"n": n, "slot": slot, "left_a": left_a,
                                    "left_b": left_b, "right_a": right_a,
                                    "right_b": right_b, "corner_defects": corners,
                                    "alternating_sum": alternating}
    return None


def gauge_equations(max_n=3):
    families = {n: even_noncrossing_partitions(n) for n in range(max_n + 2)}
    objects = [(n, partition) for n in range(max_n + 2) for partition in families[n]]
    indices = {value: index for index, value in enumerate(objects)}
    unique = {}
    for n in range(max_n + 1):
        for left in families[n]:
            for right in families[n + 1]:
                for slot in range(2 * n + 1):
                    lowered, loops = cap(right, slot); lifted = cup(left, slot)
                    d = defect(n, left, right, slot); coefficients = {}
                    for key, coefficient in (((n + 1, lifted), 1), ((n + 1, right), 1),
                                             ((n, left), -1), ((n, lowered), -1)):
                        index = indices[key]
                        coefficients[index] = coefficients.get(index, 0) + coefficient
                    sparse = tuple(sorted((index, value) for index, value in coefficients.items() if value))
                    key = (sparse, -d)
                    unique.setdefault(key, {"n": n, "left": left, "right": right,
                                            "slot": slot, "lifted": lifted,
                                            "lowered": lowered, "loops": loops,
                                            "native_defect": d, "multiplicity": 0})
                    unique[key]["multiplicity"] += 1
    return objects, [(coefficients, rhs, witness) for (coefficients, rhs), witness in unique.items()]


def sage_certificate():
    objects, equations = gauge_equations(3)
    g3 = [[4 ** exponent for exponent in row] for row in gram_exponents(3)]
    g4 = [[4 ** exponent for exponent in row] for row in gram_exponents(4)]
    b3 = even_noncrossing_partitions(3); b4 = even_noncrossing_partitions(4)
    i3 = {value: index for index, value in enumerate(b3)}
    payload = []
    for slot in range(7):
        u = [[0 for _ in b3] for _ in b4]
        native = [[0 for _ in b4] for _ in b3]
        for column, left in enumerate(b3):
            u[b4.index(cup(left, slot))][column] = 1
        for column, right in enumerate(b4):
            lowered, loops = cap(right, slot)
            native[i3[lowered]][column] = 4 ** loops
        payload.append((slot, u, native))
    source = f'''import json, math
from sage.all import QQ, matrix, vector, lcm
objects={objects!r}
equations={equations!r}
M=matrix(QQ,len(equations),len(objects),sparse=True); b=vector(QQ,len(equations))
for r,(coeff,rhs,witness) in enumerate(equations):
    for j,c in coeff: M[r,j]=c
    b[r]=rhs
C=M.transpose().stack(matrix(QQ,1,len(equations),list(b)))
y=C.solve_right(vector(QQ,[0]*len(objects)+[1]))
support=[i for i,v in enumerate(y) if v]
den=lcm([y[i].denominator() for i in support]); integers=[int(y[i]*den) for i in support]
g=0
for value in integers:g=math.gcd(g,abs(value))
integers=[value//g for value in integers]
rhs_total=sum(integers[k]*int(b[i]) for k,i in enumerate(support))
if rhs_total<0: integers=[-value for value in integers]; rhs_total=-rhs_total
circuit=[]
for coefficient,i in zip(integers,support):
    sparse,rhs,witness=equations[i]
    circuit.append({{"coefficient":coefficient,"rhs":rhs,"witness":witness}})
A=M.matrix_from_rows(support); bb=vector(QQ,[b[i] for i in support])
minimal=True
for removed in range(len(support)):
    keep=[i for i in range(len(support)) if i!=removed]
    X=A.matrix_from_rows(keep); xb=vector(QQ,[bb[i] for i in keep])
    minimal = minimal and X.rank()==X.augment(xb).rank()
G3=matrix(QQ,{g3!r}); G4=matrix(QQ,{g4!r})
adjoints=[]
for slot,U0,N0 in {payload!r}:
    U=matrix(QQ,U0); N=matrix(QQ,N0); Aop=G3.inverse()*U.transpose()*G4; D=Aop-N
    entries=[value for row in D.rows() for value in row if value]
    adjoints.append({{"slot":slot,"identity":U.transpose()*G4==G3*Aop,
      "native_equal":Aop==N,"difference_nonzero_entries":len(entries),
      "difference_nonzero_columns":sum(any(D[r,c] for r in range(D.nrows())) for c in range(D.ncols())),
      "adjoint_nonzero_entries":sum(bool(value) for row in Aop.rows() for value in row),
      "negative_adjoint_entries":sum(value<0 for row in Aop.rows() for value in row),
      "nonintegral_adjoint_entries":sum(value.denominator()!=1 for row in Aop.rows() for value in row),
      "maximum_column_support":max(sum(bool(Aop[r,c]) for r in range(Aop.nrows())) for c in range(Aop.ncols()))}})
out={{"variable_count":len(objects),"unique_equation_count":len(equations),
 "raw_equation_count":sum(w[2]["multiplicity"] for w in equations),
 "rank":M.rank(),"augmented_rank":M.augment(b).rank(),"consistent":M.rank()==M.augment(b).rank(),
 "circuit_support":len(support),"circuit_rhs":rhs_total,"circuit_minimal":minimal,
 "circuit":circuit,"gram_adjoint_x4":adjoints}}
print(json.dumps(out,sort_keys=True))
'''
    answer = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"), input=source,
                            text=True, capture_output=True, check=True, timeout=300)
    return json.loads(answer.stdout.strip().splitlines()[-1])


def build(write=False):
    parent = load("theory221-receiver.json")
    defects = adjoint_defects(4)
    cap_collision = first_edge_collision(); cup_collision = first_cup_collision()
    rectangle = first_rectangle(); sage = sage_certificate()
    result = seal({
        "schema": "Theory222-native-Markov-correction-impossibility-v1",
        "parent": parent["digest"],
        "native_defect_rows": defects,
        "correction_grammar": [
            {"class": "degree-only monomial normalization", "status": "impossible",
             "certificate": "mixed zero and minus-one defects in one degree"},
            {"class": "cap-occurrence scalar weight", "status": "impossible",
             "certificate": cap_collision},
            {"class": "cup-occurrence scalar weight", "status": "impossible",
             "certificate": cup_collision},
            {"class": "separable cup/cap monomial weights", "status": "impossible",
             "certificate": rectangle},
            {"class": "diagonal monomial basis gauge", "status": "impossible-through-degree-three",
             "certificate": {key: sage[key] for key in
                 ("variable_count", "unique_equation_count", "raw_equation_count", "rank",
                  "augmented_rank", "circuit_support", "circuit_rhs", "circuit_minimal", "circuit")}},
            {"class": "Gram-adjoint linear cap at x=4", "status": "exists-finite-but-nonlocal",
             "certificate": sage["gram_adjoint_x4"]},
        ],
        "theorem": (
            "At degree three the native cap-adjoint exponent defect is not a sum of a cup-local "
            "and cap-local potential, and it is not removable by any diagonal monomial basis gauge. "
            "The unique Gram adjoints at x=4 exist but are nonlocal linear operators. Hence no scalar "
            "reweighting inside the native one-boundary carrier supplies the missing Markov structure."),
        "consequence": (
            "The next receiver rung requires an enlarged shaded/multi-input carrier or a genuinely "
            "nonlocal formal envelope; fitting one loop scalar cannot promote the receiver."),
        "authority": "exact finite impossibility certificates and exact rational Gram adjoints",
        "automatic_promotions": 0,
    })
    adjoints = sage["gram_adjoint_x4"]
    checks = {
        "parent_defects_reproduced": canonical(defects) == canonical(parent["native_cap_adjoint_test"]["degree_rows"]),
        "cap_only_correction_refuted": cap_collision and cap_collision["defect_a"] != cap_collision["defect_b"],
        "cup_only_correction_refuted": cup_collision and cup_collision["defect_a"] != cup_collision["defect_b"],
        "separable_rectangle_refuted": rectangle["alternating_sum"] != 0,
        "diagonal_gauge_inconsistent": not sage["consistent"] and sage["augmented_rank"] == sage["rank"] + 1,
        "minimal_twelve_equation_circuit": sage["circuit_support"] == 12 and sage["circuit_minimal"]
            and sage["circuit_rhs"] == 1,
        "gram_adjoint_exact_all_slots": len(adjoints) == 7 and all(row["identity"] for row in adjoints),
        "gram_adjoint_genuinely_nonlocal": all(not row["native_equal"] and row["maximum_column_support"] > 1
                                                for row in adjoints),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-native-Markov-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-markov.json", result)
        write_json(ROOT / "theory222-markov-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "theorem": result["theorem"],
                      "correction_classes": [(x["class"], x["status"])
                                             for x in result["correction_grammar"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
