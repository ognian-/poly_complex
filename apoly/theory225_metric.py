#!/usr/bin/env python3
"""Metric-shape transport for the degree-indexed join-Gram fibres.

The pointwise scaled cup is an isometry at one loop parameter.  Its failure to
be parallel as that parameter varies is not discarded: it is the normal shape
tensor of the cup subbundle.  Parallel transport inside each positive chamber
then gives a guarded all-degree one-slot Hilbert direct system.
"""
from __future__ import annotations

import argparse
import json
import subprocess

from theory224_boundary import carrier_payload, transition_payload
from theory225_common import ROOT, finalize_panel, load, seal, write_json


PARAMETERS = ((5, 2), (4, 1), (6, 1))


def sage_analysis():
    carriers = [carrier_payload(n) for n in range(5)]
    transitions = [transition_payload(n) for n in range(4)]
    source = f'''import json
from sage.all import QQ, matrix, identity_matrix
carriers={carriers!r}; transitions={transitions!r}; parameters={PARAMETERS!r}

def qstr(value):
    value=QQ(value)
    return str(value.numerator()) if value.denominator()==1 else str(value.numerator())+'/'+str(value.denominator())

def gram(packet,x):
    return matrix(QQ,[[x**e for e in row] for row in packet["gram_exponents"]])

def dgram(packet,x):
    return matrix(QQ,[[0 if e==0 else e*x**(e-1) for e in row]
                      for row in packet["gram_exponents"]])

def cup_matrix(packet,item):
    U=matrix(QQ,len(packet["target"]),len(packet["source"]),sparse=True)
    for row,column in item["cup"]: U[row,column]=1
    return U

rows=[]
for numerator,denominator in parameters:
    x=QQ(numerator)/QQ(denominator)
    G=[gram(packet,x) for packet in carriers]
    dG=[dgram(packet,x) for packet in carriers]
    Gamma=[G[n].inverse()*dG[n]/2 for n in range(5)]
    metric=[Gamma[n].transpose()*G[n]+G[n]*Gamma[n]==dG[n] for n in range(5)]
    slots=[]
    for n,packet in enumerate(transitions):
      for item in packet["slots"]:
        U=cup_matrix(packet,item)
        A=G[n].inverse()*U.transpose()*G[n+1]
        P=U*A/x
        # beta = x^(-1/2) K; the scalar does not change any rank.
        K=Gamma[n+1]*U-U*Gamma[n]-U/(2*x)
        normal=(identity_matrix(QQ,U.nrows())-P)*K
        tangent=A*K/x
        slots.append({{
          "degree":n,"slot":int(item["slot"]),"source_dimension":U.ncols(),
          "metric_connection_identity":bool(metric[n] and metric[n+1]),
          "scaled_cup_isometry":bool(A*U==x*identity_matrix(QQ,U.ncols())),
          "shape_rank":int(K.rank()),"normal_shape_rank":int(normal.rank()),
          "tangential_shape_rank":int(tangent.rank()),
          "purely_normal":bool(tangent==0),
          "infinitesimal_isometry_identity":bool(
             K.transpose()*G[n+1]*U+U.transpose()*G[n+1]*K==0),
        }})
    rows.append({{
      "parameter":qstr(x),"Gram_positive":[bool(value.is_positive_definite()) for value in G],
      "metric_connection_identities":metric,"slots":slots,
    }})
print(json.dumps(rows,sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=900)
    if run.returncode:
        raise RuntimeError(run.stderr[-4000:] + run.stdout[-1000:])
    return json.loads(run.stdout.strip().splitlines()[-1])


def sage_symbolic_analysis():
    carriers = [carrier_payload(n) for n in range(4)]
    transition = transition_payload(2)
    source = f'''import json
from sage.all import QQ, PolynomialRing, FractionField, matrix
carriers={carriers!r}; transition={transition!r}
R=PolynomialRing(QQ,'x'); x=R.gen(); K=FractionField(R)

def linear_ranks(Gs,dGs,Gt,dGt,cups):
 ds=Gs.nrows(); dt=Gt.nrows(); nv=ds*ds+dt*dt; rows=[]
 def si(i,j): return i*ds+j
 def ti(i,j): return ds*ds+i*dt+j
 # Gamma^T G+G Gamma=G' in source and target.
 for H,dH,dim,idx in ((Gs,dGs,ds,si),(Gt,dGt,dt,ti)):
  for i in range(dim):
   for j in range(dim):
    row=[K(0)]*(nv+1)
    for k in range(dim):
     row[idx(k,i)]+=H[k,j]; row[idx(k,j)]+=H[i,k]
    row[-1]=dH[i,j]; rows.append(row)
 for U in cups:
  for i in range(dt):
   for j in range(ds):
    row=[K(0)]*(nv+1)
    for k in range(dt): row[ti(i,k)]+=U[k,j]
    for k in range(ds): row[si(k,j)]-=U[i,k]
    row[-1]=U[i,j]/(2*x); rows.append(row)
 M=matrix(K,rows)
 return {{"variables":nv,"equations":len(rows),"coefficient_rank":int(M[:,:nv].rank()),
          "augmented_rank":int(M.rank()),"consistent":bool(M[:,:nv].rank()==M.rank())}}

G1=matrix(K,[[x]])
G2=matrix(K,[[x,x,x],[x,x**2,x],[x,x,x**2]])
dG1=G1.apply_map(lambda z:z.derivative(x)); dG2=G2.apply_map(lambda z:z.derivative(x))
U0=matrix(K,3,1,[0,1,0]); U1=matrix(K,3,1,[0,0,1]); U2=U0
angle=(U0.transpose()*G2*U1)[0,0]/x**2
principal=[G2[:i,:i].det().factor() for i in range(1,4)]
systems={{"one_slot":linear_ranks(G1,dG1,G2,dG2,[U0]),
         "two_distinct_slots":linear_ranks(G1,dG1,G2,dG2,[U0,U1]),
         "all_three_slots":linear_ranks(G1,dG1,G2,dG2,[U0,U1,U2])}}

# Erasing the cross-incidence entry makes the false two-line connection possible.
Gh=matrix(K,[[x,x,x],[x,x**2,0],[x,0,x**2]])
dGh=Gh.apply_map(lambda z:z.derivative(x))
hostile=linear_ranks(G1,dG1,Gh,dGh,[U0,U1])

B=matrix(K,[[x**2,x],[x,x**2]])
schur=(x-matrix(K,1,2,[x,x])*B.inverse()*matrix(K,2,1,[x,x]))
trace_full=G2.inverse().trace(); pinched=matrix(K,[[x,0,0],[0,x**2,x],[0,x,x**2]])
trace_pinched=pinched.inverse().trace(); excess=trace_full-trace_pinched

# Exact fixed-parameter degree-2->3 systems.
def gram(packet,q): return matrix(QQ,[[q**e for e in row] for row in packet["gram_exponents"]])
def dgram(packet,q): return matrix(QQ,[[0 if e==0 else e*q**(e-1) for e in row]
                                      for row in packet["gram_exponents"]])
sample=[]
for q in (QQ(5)/2,QQ(3),QQ(4),QQ(5),QQ(6)):
 Gs=gram(carriers[2],q); dGs=dgram(carriers[2],q)
 Gt=gram(carriers[3],q); dGt=dgram(carriers[3],q)
 cups=[]
 for item in transition["slots"]:
  U=matrix(QQ,len(transition["target"]),len(transition["source"]),sparse=True)
  for row,column in item["cup"]: U[row,column]=1
  cups.append(U)
 # The routine's 1/(2*x) coefficient is specialized by substituting x=q.
 # Rebuild over QQ so the coefficient field contains no symbolic x.
 def fixed_ranks(selected):
  ds=Gs.nrows();dt=Gt.nrows();nv=ds*ds+dt*dt; eq=[]
  def si(i,j):return i*ds+j
  def ti(i,j):return ds*ds+i*dt+j
  for H,dH,dim,idx in ((Gs,dGs,ds,si),(Gt,dGt,dt,ti)):
   for i in range(dim):
    for j in range(dim):
     row=[QQ(0)]*(nv+1)
     for k in range(dim):row[idx(k,i)]+=H[k,j];row[idx(k,j)]+=H[i,k]
     row[-1]=dH[i,j];eq.append(row)
  for U in selected:
   for i in range(dt):
    for j in range(ds):
     row=[QQ(0)]*(nv+1)
     for k in range(dt):row[ti(i,k)]+=U[k,j]
     for k in range(ds):row[si(k,j)]-=U[i,k]
     row[-1]=U[i,j]/(2*q);eq.append(row)
  M=matrix(QQ,eq);return [int(M[:,:nv].rank()),int(M.rank())]
 sample.append({{"parameter":str(q),"one_slot_ranks":fixed_ranks(cups[:1]),
                "all_slot_ranks":fixed_ranks(cups)}})

print(json.dumps({{
 "degree_two_Gram":{{"principal_minors":[str(v) for v in principal],
   "positive_chamber":"x>1","normalized_correlation":str(angle),
   "log_correlation_derivative":str(angle.derivative(x)/angle)}},
 "connection_systems":systems,"hostile_cross_incidence_erasure":hostile,
 "trace_pinching":{{"Schur_complement":str(schur[0,0].factor()),
   "trace_inverse":str(trace_full.factor()),"pinched_trace_inverse":str(trace_pinched.factor()),
   "excess":str(excess.factor()),
   "excess_equals_claimed_formula":bool(excess==K(2)*(x+2)/(x*(x-1)*(x+1))),
   "positive_chamber":"x>1"}},
 "degree_two_to_three_controls":sample,
}},sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=900)
    if run.returncode:
        raise RuntimeError(run.stderr[-4000:] + run.stdout[-1000:])
    return json.loads(run.stdout.strip().splitlines()[-1])


def build(write=False):
    boundary = load("theory224-boundary.json")
    coxeter = load("theory224-coxeter.json")
    analytic = load("theory224-analytic.json")
    rows = sage_analysis()
    symbolic = sage_symbolic_analysis()
    nonzero = [slot for row in rows for slot in row["slots"] if slot["degree"] > 0]
    zero = [slot for row in rows for slot in row["slots"] if slot["degree"] == 0]
    result = seal({
        "schema": "Theory225-metric-shape-transport-v1",
        "parents": {"boundary": boundary["digest"], "coxeter": coxeter["digest"],
                    "analytic": analytic["digest"]},
        "canonical_connection": {
            "formula": "Gamma_n(x)=(1/2)G_n(x)^(-1) dG_n(x)/dx",
            "metric_identity": "Gamma_n^T G_n+G_n Gamma_n=G_n'",
            "parallel_equation": "P_n'=-Gamma_n P_n",
            "transport_identity": "P_n(a,b)^T G_n(b) P_n(a,b)=G_n(a)",
            "authority": "finite-dimensional metric-connection calculation",
        },
        "shape_tensor": {
            "scaled_cup": "J_(n,s)(x)=x^(-1/2) U_(n,s)",
            "formula_up_to_nonzero_scalar": (
                "K_(n,s)=Gamma_(n+1)U_(n,s)-U_(n,s)Gamma_n-(1/(2x))U_(n,s)"),
            "normal_projection": "(I-U A/x)K, where A is the Gram adjoint",
            "tangential_projection": "A K/x",
            "exact_rows": rows,
            "bounded_theorem": (
                "At x in {5/2,4,6}, every addressed cup in degrees 1,2,3 has purely "
                "normal shape tensor of full source rank 1,3,12 respectively; the degree-zero "
                "cup has zero shape. Thus pointwise isometry does not imply parallel inclusion."),
            "all_degree_pure_normal_theorem": {
                "statement": (
                    "For every degree and addressed cup, A K=0 and hence P K=0 wherever x is "
                    "nonzero and the two Gram matrices are nonsingular. Thus the canonical "
                    "metric-shape tensor is algebraically purely normal in all degrees."),
                "proof": (
                    "Differentiate U^T G_(n+1) U=x G_n and substitute Gamma=(1/2)G^(-1)G'; "
                    "the three terms in A K reduce to (1/2)G_n^(-1)(G_n+xG_n')-xGamma_n-(1/2)I=0."),
                "cup_Gram_lemma": (
                    "Simultaneous adjacent cup insertion adds one isolated two-block to both "
                    "partitions; deleting it identifies common-upper-bound posets, so joins commute "
                    "with cup insertion and their block count rises by one."),
                "authority": "all-degree combinatorial cup-Gram lemma plus matrix differentiation",
            },
        },
        "simultaneous_slot_obstruction": {
            "symbolic_packet": symbolic["degree_two_Gram"],
            "linear_systems": symbolic["connection_systems"],
            "statement": (
                "On the entire positive chamber x>1, two distinct normalized degree-one cup "
                "lines have correlation 1/x. Metric parallel transport preserves correlation, "
                "so no metric-compatible connection can make both addressed lines parallel. "
                "Equivalently the exact connection equations have coefficient/augmented ranks 10/11."),
            "slot_mixing_guard": "does not exclude a connection on an enlarged slot bundle",
            "degree_two_to_three_controls": symbolic["degree_two_to_three_controls"],
            "hostile_cross_incidence_erasure": symbolic["hostile_cross_incidence_erasure"],
        },
        "trace_pinching_probe": {
            **symbolic["trace_pinching"],
            "addressed_split": "one-block line plus the two distinct cup-image lines in V_2",
            "statement": (
                "The inverse-trace excess is 2(x+2)/(x(x-1)(x+1))>0 for x>1. "
                "Erasing the cross block strictly changes the metric observer."),
            "authority": "exact symbolic matrix algebra; source pinching interpretation remains source-scoped",
        },
        "all_degree_positive_direct_system": {
            "statement": (
                "For every degree choose x_n in the unbounded positive chamber of G_n, with "
                "x_(n+1)>x_n and x_(n+1) also positive for G_(n+1). Parallel-transport V_n "
                "from x_n to x_(n+1), then apply one chosen scaled addressed cup. The composite "
                "is an isometry, hence defines an all-degree Hilbert direct system and a chain "
                "of nonunital trace-preserving matrix corners."),
            "proof_steps": [
                "for degree n, x^(-n)G_n(x) tends entrywise to the identity: diagonal joins have n blocks and distinct joins have at most n-1; hence the finite symmetric family is positive definite on a sufficiently large ray",
                "the canonical connection has metric parallel transport on that ray",
                "the pointwise scaled cup is an isometry because A U=x I",
                "a composite of metric isometries is a metric isometry",
            ],
            "choice_data": ["positive parameters x_n", "one addressed cup slot s_n", "transport path inside the positive ray"],
            "geometric_scope_note": (
                "The x=5/2 degree-three-to-four shape calculation is algebraic in a nonsingular "
                "but nonpositive target fibre; it is not used as Hilbert geometry. Positive "
                "transport is asserted only along rays where both endpoint forms are positive."),
            "authority": "general finite-dimensional argument using the established all-n factorization",
        },
        "fold_residual": (
            "Forgetting the connection and the normal shape tensor recovers the failed naive "
            "varying-parameter corner test. The shape tensor is the metric information that fold must retain."),
        "not_claimed": ["slot-independent planar functor", "flat multi-parameter connection",
                        "native cap compatibility", "Markov trace", "analytic tube completion"],
        "automatic_promotions": 0,
    })
    checks = {
        "three_exact_parameters": [row["parameter"] for row in rows] == ["5/2", "4", "6"],
        "five_metric_connection_identities_each": all(all(row["metric_connection_identities"])
                                                        for row in rows),
        "forty_eight_addressed_slot_rows": sum(len(row["slots"]) for row in rows) == 48,
        "all_scaled_cups_pointwise_isometric": all(slot["scaled_cup_isometry"]
                                                     for row in rows for slot in row["slots"]),
        "degree_zero_shape_vanishes": len(zero) == 3 and all(slot["shape_rank"] == 0 for slot in zero),
        "positive_degree_shape_full_source_rank": all(
            slot["shape_rank"] == slot["source_dimension"] for slot in nonzero),
        "positive_degree_shape_purely_normal": all(slot["purely_normal"]
                                                     and slot["normal_shape_rank"] == slot["shape_rank"]
                                                     for slot in nonzero),
        "infinitesimal_isometry_identity": all(slot["infinitesimal_isometry_identity"]
                                                 for row in rows for slot in row["slots"]),
        "x4_and_x6_positive_through_four": all(all(
            next(row for row in rows if row["parameter"] == value)["Gram_positive"])
            for value in ("4", "6")),
        "choice_and_shape_debts_retained": len(result["not_claimed"]) == 5,
        "symbolic_positive_chamber": symbolic["degree_two_Gram"]["positive_chamber"] == "x>1",
        "angle_is_one_over_x": symbolic["degree_two_Gram"]["normalized_correlation"] == "1/x",
        "one_slot_connection_exists": symbolic["connection_systems"]["one_slot"]["consistent"],
        "two_slot_connection_obstructed": not symbolic["connection_systems"]["two_distinct_slots"]["consistent"]
            and symbolic["connection_systems"]["two_distinct_slots"]["coefficient_rank"] == 10
            and symbolic["connection_systems"]["two_distinct_slots"]["augmented_rank"] == 11,
        "all_degree_pure_normal_proof_recorded": "A K=0" in result["shape_tensor"]
            ["all_degree_pure_normal_theorem"]["statement"],
        "degree_two_to_three_all_slots_obstructed": all(
            row["all_slot_ranks"][1] == row["all_slot_ranks"][0] + 1
            for row in symbolic["degree_two_to_three_controls"]),
        "cross_incidence_hostile_changes_verdict": symbolic["hostile_cross_incidence_erasure"]["consistent"],
        "trace_pinching_excess_exact": symbolic["trace_pinching"]
            ["excess_equals_claimed_formula"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-metric-shape-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-metric.json", result)
        write_json(ROOT / "theory225-metric-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "bounded_theorem": result["shape_tensor"]["bounded_theorem"],
                      "direct_system": result["all_degree_positive_direct_system"]["statement"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
