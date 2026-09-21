#!/usr/bin/env python3
"""Exact minimal-boundary-memory theorem for the Fuss Markov defect.

The Theory222 obstruction showed that scalar/local gauges cannot repair the
native cap.  Here the actual Gram adjoint is compared to that cap.  At degree
three every addressed correction factors through one scalar channel, while at
degree four every addressed correction already has rank eight.  This is both a
positive minimal completion and an exact obstruction to freezing it as a
degree-independent one-channel ontology.
"""
from __future__ import annotations

import argparse
import json
import subprocess

from theory221_fuss_partition import even_noncrossing_partitions
from theory221_gram import gram_exponents
from theory221_planar import cap, cup
from theory223_common import ROOT, finalize_panel, load, seal, write_json


def operator_payload(n):
    source = even_noncrossing_partitions(n)
    target = even_noncrossing_partitions(n + 1)
    target_index = {partition: index for index, partition in enumerate(target)}
    source_index = {partition: index for index, partition in enumerate(source)}
    slots = []
    for slot in range(2 * n + 1):
        cup_entries = []
        cap_entries = []
        for column, partition in enumerate(source):
            cup_entries.append((target_index[cup(partition, slot)], column))
        for column, partition in enumerate(target):
            lowered, loops = cap(partition, slot)
            cap_entries.append((source_index[lowered], column, loops))
        slots.append({"slot": slot, "cup": cup_entries, "cap": cap_entries})
    return {
        "n": n,
        "source": source,
        "target": target,
        "source_exponents": gram_exponents(n),
        "target_exponents": gram_exponents(n + 1),
        "slots": slots,
    }


def sage_analysis():
    lows = [operator_payload(n) for n in range(3)]
    p3 = operator_payload(3)
    p4 = operator_payload(4)
    source = f'''import json
from sage.all import QQ, PolynomialRing, matrix
p_low={lows!r}
p3={p3!r}
p4={p4!r}

def matrices(payload, ring, parameter):
    ns=len(payload["source"]); nt=len(payload["target"])
    gs=matrix(ring,[[parameter**e for e in row] for row in payload["source_exponents"]])
    gt=matrix(ring,[[parameter**e for e in row] for row in payload["target_exponents"]])
    out=[]
    for packet in payload["slots"]:
        u=matrix(ring,nt,ns,sparse=True)
        native=matrix(ring,ns,nt,sparse=True)
        for row,column in packet["cup"]: u[row,column]=1
        for row,column,loops in packet["cap"]: native[row,column]=parameter**loops
        out.append((packet["slot"],u,native))
    return gs,gt,out

R=PolynomialRing(QQ,'x'); x=R.gen(); F=R.fraction_field(); xf=F(x)
low_profiles=[]
for low in p_low:
 gs,gt,ops=matrices(low,QQ,QQ(4)); inv=gs.inverse(); slots=[]; differences=[]
 for slot,u,native in ops:
  d=inv*u.transpose()*gt-native; differences.append(d)
  columns=[c for c in range(d.ncols()) if any(d[r,c] for r in range(d.nrows()))]
  slots.append({{"slot":int(slot),"rank":int(d.rank()),"nonzero_columns":columns,
                "nonzero_entries":sum(bool(v) for row in d.rows() for v in row)}})
 aggregate=None
 for d in differences: aggregate=d if aggregate is None else aggregate.augment(d)
 low_profiles.append({{"n":low["n"],"slots":slots,
                       "combined_image_rank":int(aggregate.rank()) if aggregate is not None else 0}})
g3,g4,ops3=matrices(p3,F,xf)
symbolic=[]; differences=[]
for slot,u,native in ops3:
    adjoint=g3.inverse()*u.transpose()*g4
    d=adjoint-native; differences.append(d)
    columns=[c for c in range(d.ncols()) if any(d[r,c] for r in range(d.nrows()))]
    vector=d.column(columns[0])
    coefficients=[]
    pivot=next(r for r in range(d.nrows()) if vector[r])
    for c in columns:
        ratio=d[pivot,c]/vector[pivot]
        assert d.column(c)==ratio*vector
        coefficients.append(str(ratio))
    denominators=sorted({{str(v.denominator()) for v in vector if v and v.denominator()!=1}})
    symbolic.append({{"slot":int(slot),"rank":int(d.rank()),
      "nonzero_columns":columns,"column_coefficients":coefficients,
      "correction_vector":[str(v) for v in vector],
      "denominators":denominators,
      "factorization_verified":d==matrix(F,d.nrows(),1,list(vector))*matrix(F,1,d.ncols(),
          [F(0) if c not in columns else F(coefficients[columns.index(c)]) for c in range(d.ncols())]),
      "adjoint_identity":u.transpose()*g4==g3*adjoint}})
combined=matrix(F,g3.nrows(),sum(d.ncols() for d in differences),
                lambda r,c:differences[c//differences[0].ncols()][r,c%differences[0].ncols()])

g4q,g5q,ops4=matrices(p4,QQ,QQ(4))
degree4=[]; differences4=[]
g4inv=g4q.inverse()
for slot,u,native in ops4:
    adjoint=g4inv*u.transpose()*g5q
    d=adjoint-native; differences4.append(d)
    columns=[c for c in range(d.ncols()) if any(d[r,c] for r in range(d.nrows()))]
    degree4.append({{"slot":int(slot),"rank":int(d.rank()),
      "nonzero_column_indices":columns,"nonzero_columns":len(columns),
      "nonzero_entries":sum(bool(v) for row in d.rows() for v in row),
      "adjoint_identity":u.transpose()*g5q==g4q*adjoint}})
pairwise=[]
for i,a in enumerate(differences4):
    row=[]
    for j,b in enumerate(differences4):
        row.append(int(a.rank()+b.rank()-a.augment(b).rank()))
    pairwise.append(row)
cumulative=[]; aggregate=None
for d in differences4:
    aggregate=d if aggregate is None else aggregate.augment(d)
    cumulative.append(int(aggregate.rank()))
out={{
 "low_degree_x4":low_profiles,
 "degree_three":symbolic,
 "degree_three_combined_image_rank":int(combined.rank()),
 "degree_three_endpoint_vectors_equal":symbolic[0]["correction_vector"]==symbolic[-1]["correction_vector"],
 "degree_four_x4":degree4,
 "degree_four_combined_image_rank":int(aggregate.rank()),
 "degree_four_pairwise_image_intersections":pairwise,
 "degree_four_cumulative_image_ranks":cumulative,
 "degree_four_endpoint_images_equal":differences4[0].column_space()==differences4[-1].column_space()
}}
print(json.dumps(out,sort_keys=True))
'''
    answer = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"), input=source,
                            text=True, capture_output=True, check=True, timeout=600)
    return json.loads(answer.stdout.strip().splitlines()[-1]), p3, p4


def build(write=False):
    parent = load("theory222-markov.json")
    analysis, p3, p4 = sage_analysis()
    rows3 = analysis["degree_three"]
    rows4 = analysis["degree_four_x4"]
    # Attach the two target basis occurrences through which each rank-one
    # functional factors; the address is as important as the rank.
    for row in rows3:
        row["target_occurrences"] = [p3["target"][index]
                                     for index in row["nonzero_columns"]]
    for row in rows4:
        row["target_occurrences"] = [p4["target"][index]
                                     for index in row["nonzero_column_indices"]]
    result = seal({
        "schema": "Theory223-minimal-Markov-boundary-memory-v1",
        "parent": parent["digest"],
        "generic_degree_three": {
            "coefficient_field": "Q(x)",
            "guard": "G_3(x) is invertible; displayed vectors have their only nonconstant denominator x-2",
            "formula": "A_s=G_3(x)^(-1) U_s^T G_4(x), D_s=A_s-N_s=v_s alpha_s",
            "slot_rows": rows3,
            "combined_image_rank": analysis["degree_three_combined_image_rank"],
            "endpoint_vectors_equal": analysis["degree_three_endpoint_vectors_equal"],
            "theorem": (
                "For every one of the seven degree-three cup slots the unique Gram-adjoint "
                "correction to the native cap has rank one and factors through the sum of two "
                "addressed target coordinates.  One scalar channel per slot is necessary and "
                "sufficient; the common correction-state space has dimension six."),
        },
        "low_degree_specializations": analysis["low_degree_x4"],
        "degree_four_specialization": {
            "loop_parameter": 4,
            "slot_rows": rows4,
            "combined_image_rank": analysis["degree_four_combined_image_rank"],
            "pairwise_image_intersections": analysis["degree_four_pairwise_image_intersections"],
            "cumulative_image_ranks": analysis["degree_four_cumulative_image_ranks"],
            "endpoint_images_equal": analysis["degree_four_endpoint_images_equal"],
            "theorem": (
                "At degree four and x=4 every one of the nine slot corrections has rank eight; "
                "their joint image has dimension forty-five.  The degree-three one-channel "
                "completion therefore cannot be frozen as a degree-independent Markov receiver."),
        },
        "minimal_completion": {
            "positive": "degree three admits an exact rank-one boundary-memory completion",
            "negative": "a fixed one-channel-per-slot ontology fails already at degree four",
            "next_object": "a degree-indexed boundary-state functor with incidence-compatible transition maps",
        },
        "authority": "exact symbolic linear algebra over Q(x) and exact rational linear algebra at x=4",
        "automatic_promotions": 0,
    })
    checks = {
        "parent_is_theory222_obstruction": parent["schema"].startswith("Theory222-native-Markov"),
        "seven_symbolic_slots": len(rows3) == 7,
        "rank_one_every_slot": all(row["rank"] == 1 for row in rows3),
        "two_equal_coordinate_channels": all(len(row["nonzero_columns"]) == 2
                                                and row["column_coefficients"] == ["1", "1"]
                                                for row in rows3),
        "all_symbolic_factorizations_exact": all(row["factorization_verified"]
                                                   and row["adjoint_identity"] for row in rows3),
        "six_dimensional_common_memory": result["generic_degree_three"]["combined_image_rank"] == 6,
        "nine_degree_four_slots": len(rows4) == 9,
        "rank_eight_every_degree_four_slot": all(row["rank"] == 8 for row in rows4),
        "degree_four_support_profile": all(row["nonzero_columns"] == 17
                                             and row["nonzero_entries"] == 121 for row in rows4),
        "forty_five_dimensional_degree_four_memory":
            result["degree_four_specialization"]["combined_image_rank"] == 45,
        "root_cut_endpoint_duplication": result["generic_degree_three"]["endpoint_vectors_equal"]
            and result["degree_four_specialization"]["endpoint_images_equal"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-Markov-memory-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-markov-memory.json", result)
        write_json(ROOT / "theory223-markov-memory-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "degree_three_slot_ranks": [row["rank"] for row in result["generic_degree_three"]["slot_rows"]],
        "degree_three_joint_rank": result["generic_degree_three"]["combined_image_rank"],
        "degree_four_slot_ranks": [row["rank"] for row in result["degree_four_specialization"]["slot_rows"]],
        "degree_four_joint_rank": result["degree_four_specialization"]["combined_image_rank"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
