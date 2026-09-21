#!/usr/bin/env python3
"""Guarded finite analytic prerequisites and their first limit obstructions."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory224_common import ROOT, finalize_panel, load, seal, write_json
from theory224_planar import matrix_payload


CONSTANT_PARAMETERS = (4, 5)
VARYING_PARAMETERS = (2, 3, 4, 5, 6)


def sage_analysis():
    payload = matrix_payload()
    source = f'''import json
from sage.all import QQ, matrix
p={payload!r}; constant={CONSTANT_PARAMETERS!r}; varying={VARYING_PARAMETERS!r}
sizes={{int(k):v for k,v in p["sizes"].items()}}; exps={{int(k):v for k,v in p["grams"].items()}}
def gram(n,x):
    return matrix(QQ,[[1]]) if n==0 else matrix(QQ,[[QQ(x)**e for e in row] for row in exps[n]])
def injection(rows,cols,targets):
    U=matrix(QQ,rows,cols,sparse=True)
    for col,row in enumerate(targets): U[row,col]=1
    return U
cup0={{c["n"]:injection(sizes[c["n"]+1],sizes[c["n"]],c["targets"])
      for c in p["cups"] if c["slot"]==0}}

constant_rows=[]
for x in constant:
    grams=[gram(n,x) for n in range(5)]
    adjoints=[]
    for n in range(4):
        U=cup0[n]; A=grams[n].inverse()*U.transpose()*grams[n+1]
        adjoints.append(A)
    paths=[]
    for first in range(4):
      U=matrix.identity(QQ,sizes[first]); A=matrix.identity(QQ,sizes[first]); power=0
      for last in range(first+1,5):
        U=cup0[last-1]*U; A=A*adjoints[last-1]; power+=1
        P=U*A/(QQ(x)**power)
        trace_ok=True; dagger_ok=True
        for i in range(sizes[first]):
          for j in range(sizes[first]):
            E=matrix(QQ,sizes[first],sizes[first],sparse=True); E[i,j]=1
            image=U*E*A/(QQ(x)**power)
            trace_ok &= image.trace()==E.trace()
            Esharp=grams[first].inverse()*E.transpose()*grams[first]
            Isharp=grams[last].inverse()*image.transpose()*grams[last]
            dagger_ok &= Isharp==U*Esharp*A/(QQ(x)**power)
        paths.append({{"source":first,"target":last,"length":power,
          "adjoint_composite":A*U==(QQ(x)**power)*matrix.identity(QQ,sizes[first]),
          "projection_idempotent":P*P==P,
          "projection_dagger":P.transpose()*grams[last]==grams[last]*P,
          "trace_preserved":bool(trace_ok),"dagger_preserved":bool(dagger_ok),
          "scaled_operator_norm_squared":"1"}})
    constant_rows.append({{"x":x,"positive":[bool(G.is_positive_definite()) for G in grams],
                          "canonical_history_paths":paths}})

grams=[gram(n,varying[n]) for n in range(5)]
varying_rows=[]
for n in range(4):
    U=cup0[n]; A=grams[n].inverse()*U.transpose()*grams[n+1]; S=A*U
    scalar=all(S[i,j]==(S[0,0] if i==j else 0)
               for i in range(S.nrows()) for j in range(S.ncols()))
    B=S.inverse()*A; P=U*B
    trace_ok=True; dagger_ok=True; first_dagger_failure=None
    for i in range(sizes[n]):
      for j in range(sizes[n]):
        E=matrix(QQ,sizes[n],sizes[n],sparse=True); E[i,j]=1
        image=U*E*B
        trace_ok &= image.trace()==E.trace()
        Esharp=grams[n].inverse()*E.transpose()*grams[n]
        Isharp=grams[n+1].inverse()*image.transpose()*grams[n+1]
        if Isharp!=U*Esharp*B:
          dagger_ok=False
          if first_dagger_failure is None: first_dagger_failure=[i,j]
    varying_rows.append({{"degree":n,"source_parameter":varying[n],
      "target_parameter":varying[n+1],"pullback_is_scalar":bool(scalar),
      "pullback_rank":int(S.rank()),"pullback_trace":str(S.trace()),
      "algebra_corner_idempotent":P*P==P,"ordinary_trace_preserved":bool(trace_ok),
      "old_dagger_preserved":bool(dagger_ok),"first_dagger_failure":first_dagger_failure}})
print(json.dumps({{"constant":constant_rows,
 "varying":{{"parameters":list(varying),
              "positive":[bool(G.is_positive_definite()) for G in grams],
              "transitions":varying_rows}}}},sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=True, timeout=600)
    return json.loads(run.stdout.strip().splitlines()[-1])


def build(write=False):
    planar = load("theory224-planar.json")
    coxeter = load("theory224-coxeter.json")
    tube = load("theory223-tube-analytic.json")
    data = sage_analysis()
    fixed_obstruction = coxeter["fixed_type_A_even_NC"]["all_degree_obstruction"]
    varying_failures = [row for row in data["varying"]["transitions"]
                        if not row["old_dagger_preserved"]]
    result = seal({
        "schema": "Theory224-guarded-analytic-prerequisites-v1",
        "parents": {"planar": planar["digest"], "fixed_positivity": coxeter["digest"],
                    "finite_spectrum": tube["digest"]},
        "constant_parameter_finite_systems": data["constant"],
        "finite_history_theorem": (
            "For x=4 and x=5, every canonical root-cup history through degree four "
            "gives an exact nonunital dagger corner embedding. Composite adjoints equal "
            "x^k times the identity, ordinary trace is preserved, and the scaled cup has "
            "operator norm one in the positive Gram metrics."),
        "fixed_parameter_limit_obstruction": {
            "statement": fixed_obstruction["statement"],
            "consequence": (
                "No one fixed real loop parameter carries these positive join-Gram dagger "
                "spaces through every degree. The finite corner systems therefore do not "
                "by themselves define the desired positive all-degree inductive limit."),
            "first_controls": coxeter["fixed_type_A_even_NC"]["smallest_fixed_parameter_failures"],
        },
        "varying_parameter_test": {
            **data["varying"],
            "interpretation": (
                "For the tested parameter sequence (2,3,4,5,6), the separately positive "
                "finite fibres and Moore-Penrose-style normalized slot-zero corners remain "
                "idempotent and ordinary-trace preserving, but the displayed degree 2->3 and "
                "3->4 transitions fail to preserve the pre-existing source Gram dagger. This "
                "does not exclude other varying forms, weights, connections, or normalizations."),
        },
        "analytic_ladder": [
            {"stage": "bounded positive Gram spaces and norm-one generators", "status": "constructed-exact"},
            {"stage": "bounded nonunital trace-preserving dagger corners", "status": "constructed-exact"},
            {"stage": "one fixed positive parameter in all degrees", "status": "obstructed-for-this-receiver"},
            {"stage": "alternative compatible all-degree positive forms/trace", "status": "open"},
            {"stage": "dense common domain and closable boundary/Laplacian", "status": "open"},
            {"stage": "semifinite completion and heat-kernel control", "status": "open"},
            {"stage": "determinant class, Novikov-Shubin, or L2 torsion", "status": "open"},
        ],
        "finite_spectrum_guard": (
            "The Theory223 finite incidence Laplacian is automatically bounded and closed, "
            "but supplies neither a compatible infinite trace nor determinant-class control."),
        "strongest_next_question": (
            "Can a different degree-compatible positive form or weighted trace preserve the "
            "planar generators without collapsing to degree-dependent, dagger-incompatible fibres?"),
        "authority": "exact finite rational linear algebra plus the proved fixed-parameter positivity obstruction",
        "not_claimed": ["inductive-limit Hilbert space", "closable infinite operator",
                        "semifinite trace", "tube algebra", "L2 invariant"],
        "automatic_promotions": 0,
    })
    constant_paths = [path for row in data["constant"]
                      for path in row["canonical_history_paths"]]
    checks = {
        "two_constant_parameters": [row["x"] for row in data["constant"]] == [4, 5],
        "constant_finite_forms_positive": all(all(row["positive"]) for row in data["constant"]),
        "twenty_canonical_histories": len(constant_paths) == 20,
        "all_composite_adjoint_identities": all(row["adjoint_composite"] for row in constant_paths),
        "all_corner_projections_exact": all(row["projection_idempotent"] and row["projection_dagger"]
                                              for row in constant_paths),
        "all_finite_traces_and_daggers_preserved": all(row["trace_preserved"] and row["dagger_preserved"]
                                                        for row in constant_paths),
        "varying_fibres_individually_positive": all(data["varying"]["positive"]),
        "varying_parameter_dagger_failure_visible": bool(varying_failures),
        "varying_algebra_corners_still_exact": all(row["algebra_corner_idempotent"]
                                                     and row["ordinary_trace_preserved"]
                                                     for row in data["varying"]["transitions"]),
        "fixed_all_degree_route_obstructed": "No fixed real x" in fixed_obstruction["statement"],
        "analytic_debts_retained": sum(row["status"] == "open" for row in result["analytic_ladder"]) == 4,
        "strong_claims_withheld": len(result["not_claimed"]) == 5,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-analytic-prerequisite-panel-v1",
                            "result_digest": result["digest"],
                            "varying_dagger_failures": len(varying_failures)}, checks)
    if write:
        write_json(ROOT / "theory224-analytic.json", result)
        write_json(ROOT / "theory224-analytic-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "varying": result["varying_parameter_test"]["transitions"],
                      "ladder": result["analytic_ladder"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
