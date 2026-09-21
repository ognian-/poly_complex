#!/usr/bin/env python3
"""Finite dagger/history spectrum and guarded analytic tube prerequisites."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory221_fuss_partition import even_noncrossing_partitions
from theory221_gram import gram_exponents
from theory221_planar import cup, rotate
from theory223_annular import carrier
from theory223_common import ROOT, finalize_panel, load, seal, write_json


def dagger_payload(max_n=4):
    out = []
    for n in range(max_n + 1):
        family = even_noncrossing_partitions(n)
        row = {"n": n, "basis": family, "gram": gram_exponents(n), "rotations": []}
        index = {partition: i for i, partition in enumerate(family)}
        if n:
            row["rotations"] = [index[rotate(partition, 1)] for partition in family]
        if n < max_n:
            target = even_noncrossing_partitions(n + 1)
            target_index = {partition: i for i, partition in enumerate(target)}
            row["cups"] = [[target_index[cup(partition, slot)] for partition in family]
                           for slot in range(2 * n + 1)]
        out.append(row)
    return out


def history_incidence():
    states, edges, _outgoing = carrier()
    index = {item: i for i, item in enumerate(states)}
    columns = []
    for edge in edges.values():
        source, target = index[edge["source"]], index[edge["target"]]
        if source != target: columns.append((source, target, edge["kind"]))
    return len(states), columns


def sage_analysis():
    payload = dagger_payload(); state_count, incidence = history_incidence()
    source = f'''import json
from sage.all import QQ, matrix, PolynomialRing
payload={payload!r}; state_count={state_count}; incidence={incidence!r}
grams=[]; positive=[]; rows=[]
for packet in payload:
 g=matrix(QQ,[[QQ(4)**e for e in row] for row in packet["gram"]]); grams.append(g)
 positive.append(bool(g.is_positive_definite()))
 n=packet["n"]
 if n:
  R=matrix(QQ,g.nrows(),g.ncols(),sparse=True)
  for col,target in enumerate(packet["rotations"]): R[target,col]=1
  rows.append({{"kind":"rotation","n":n,"unitary":R.transpose()*g*R==g,
               "order":next(k for k in range(1,2*n+1) if R**k==1)}})
 if n<len(payload)-1:
  target=payload[n+1]; gt=matrix(QQ,[[QQ(4)**e for e in row] for row in target["gram"]])
  for slot,targets in enumerate(packet["cups"]):
   U=matrix(QQ,len(target["basis"]),len(packet["basis"]),sparse=True)
   for col,t in enumerate(targets): U[t,col]=1
   A=g.inverse()*U.transpose()*gt
   rows.append({{"kind":"cup-adjoint","n":n,"slot":slot,
                "identity":U.transpose()*gt==g*A,
                "rank":int(A.rank()),
                "negative_entries":sum(v<0 for row in A.rows() for v in row),
                "nonintegral_entries":sum(v.denominator()!=1 for row in A.rows() for v in row)}})
B=matrix(QQ,state_count,len(incidence),sparse=True)
for col,(a,b,kind) in enumerate(incidence): B[a,col]=-1; B[b,col]=1
L=B*B.transpose(); R=PolynomialRing(QQ,'t'); t=R.gen(); cp=L.change_ring(R).charpoly(t)
out={{"positive_grams":positive,"dagger_rows":rows,
     "history_incidence_columns":len(incidence),"history_boundary_rank":int(B.rank()),
     "laplacian_rank":int(L.rank()),"laplacian_nullity":int(L.nullity()),
     "laplacian_trace":int(L.trace()),"laplacian_charpoly_factor":str(cp.factor())}}
print(json.dumps(out,sort_keys=True))
'''
    answer = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"), input=source,
                            text=True, capture_output=True, check=True, timeout=600)
    return json.loads(answer.stdout.strip().splitlines()[-1])


def build(write=False):
    annular = load("theory223-annular.json")
    markov = load("theory223-markov-memory.json")
    data = sage_analysis()
    dagger_rows = data["dagger_rows"]
    adjoints = [row for row in dagger_rows if row["kind"] == "cup-adjoint"]
    rotations = [row for row in dagger_rows if row["kind"] == "rotation"]
    result = seal({
        "schema": "Theory223-finite-dagger-history-spectrum-v1",
        "parents": {"annular": annular["digest"], "markov_memory": markov["digest"]},
        "finite_dagger_fragment": {
            "loop_parameter": 4,
            "degrees": [0, 1, 2, 3, 4],
            "positive_Gram_forms": data["positive_grams"],
            "generator_rows": dagger_rows,
            "statement": (
                "The positive join-Gram spaces through degree four, every addressed cup and "
                "its exact Gram adjoint, and cyclic rotations form a finite graded dagger "
                "generator fragment.  The adjoints are analytic linear maps, not native caps."),
        },
        "incidence_spectral_distribution": {
            "states": annular["cells"]["zero_states"],
            "incidence_columns": data["history_incidence_columns"],
            "boundary_rank": data["history_boundary_rank"],
            "laplacian_rank": data["laplacian_rank"],
            "zero_multiplicity": data["laplacian_nullity"],
            "trace": data["laplacian_trace"],
            "characteristic_polynomial_factorization": data["laplacian_charpoly_factor"],
            "meaning": (
                "This exact finite counting-measure spectrum refines connectedness of the "
                "shaded history carrier; it is not a von Neumann trace spectral measure."),
        },
        "tube_completion_ladder": [
            {"stage": "addressed shaded history 2-complex", "status": "constructed-exact"},
            {"stage": "positive finite dagger generator fragment", "status": "constructed-exact"},
            {"stage": "all planar isotopy and multi-boundary composition", "status": "open"},
            {"stage": "compatible Markov trace and inductive limit", "status": "open"},
            {"stage": "tube or symmetric-enveloping algebra", "status": "open"},
            {"stage": "semifinite trace, closed Laplacian, determinant class", "status": "open"},
            {"stage": "L2 Betti, Novikov-Shubin, determinant and torsion", "status": "open"},
        ],
        "analytic_guard": (
            "Finite positive matrices make all displayed operators bounded.  No infinite "
            "completion, tube algebra, von Neumann trace, determinant, or L2 invariant follows "
            "until the remaining ladder stages are constructed."),
        "authority": "exact rational dagger identities and exact finite Laplacian factorization",
        "automatic_promotions": 0,
    })
    checks = {
        "five_positive_Gram_degrees": data["positive_grams"] == [True] * 5,
        "sixteen_addressed_adjoint_generators": len(adjoints) == 16,
        "all_dagger_identities_exact": all(row["identity"] for row in adjoints),
        "four_unitary_rotations": len(rotations) == 4 and all(row["unitary"] for row in rotations),
        "rotation_orders_correct": [row["order"] for row in rotations] == [1, 2, 6, 8],
        "history_kernel_matches_components": data["laplacian_nullity"]
            == annular["strong_components"]["underlying_weak_count"],
        "incidence_and_laplacian_ranks_match": data["history_boundary_rank"] == data["laplacian_rank"],
        "non_native_adjoint_visible": any(row["negative_entries"] or row["nonintegral_entries"]
                                           for row in adjoints),
        "analytic_debt_not_erased": sum(stage["status"] == "open"
                                          for stage in result["tube_completion_ladder"]) == 5,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-tube-analytic-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-tube-analytic.json", result)
        write_json(ROOT / "theory223-tube-analytic-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "dagger_generators": len(result["finite_dagger_fragment"]["generator_rows"]),
                      "spectrum": result["incidence_spectral_distribution"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
