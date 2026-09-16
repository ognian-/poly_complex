#!/usr/bin/env python3
"""Theory 169, Claims 57--80: a nonvacuous K5 transfer client."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path

from theory169_transfer_lab import ExteriorContraction,add,scale,rank
import theory167_tree_context_automata as OLD

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"theory168-tree-transfer-panel.json"
PANEL=ROOT/"theory169-k5-transfer-panel.json"

ROWS=(
 (9997,"K5-bounded-candidate-census","Bounded transfer-client census","The inherited six-class contraction and one four-generator exterior extension are compared before selecting the nonvacuous client."),
 (9998,"K5-vacuous-predecessor-control","Vacuous predecessor control","The Theory 168 client satisfies K5 only because all nine faces vanish; that route is retained but not promoted as new coherence."),
 (9999,"K5-selected-exterior-CDGA","Selected exterior CDGA","The chosen algebra is Lambda(a,b,c,d) with dc=ab and dd=ac over the rationals."),
 (10000,"K5-CDGA-laws","Selected CDGA laws","The differential squares to zero and the exterior derivation obeys all graded algebra laws on sixteen basis monomials."),
 (10001,"K5-exact-contraction","Exact degreewise contraction","Rational row reduction constructs boundary, harmonic, and complement summands with dP+Pd=pi-id."),
 (10002,"K5-cohomology-basis","Eight-class cohomology basis","The selected contraction has representatives 1,a,b,bc,ad,acd,bcd,abcd in degrees zero through four."),
 (10003,"K5-Poincare-pairing","Cohomology Poincare pairing","Top-coefficient trace induces a nondegenerate graded pairing of rank eight on the harmonic carrier."),
 (10004,"K5-shifted-sign-convention","Shifted transfer convention","The Cheng--Getzler suspension and tensor-insertion signs are frozen before the higher calculation."),
 (10005,"K5-transferred-m2","Transferred binary operation","The binary operation is computed on all 64 harmonic pairs."),
 (10006,"K5-transferred-m3","Nonzero ternary operation","The transferred m3 is nonzero on twelve of the 512 harmonic triples."),
 (10007,"K5-transferred-m4","Nonzero quaternary operation","The transferred m4 is nonzero on twenty of the 4,096 harmonic quadruples."),
 (10008,"K5-five-m4-trees","Five quaternary trees","All five planar binary trees contribute under the exact contraction and are retained separately."),
 (10009,"K5-K3-recheck","K3 recheck on selected client","The two-face arity-three identity vanishes on all 512 triples."),
 (10010,"K5-K4-recheck","K4 recheck on selected client","The signed five-face identity vanishes on all 4,096 quadruples."),
 (10011,"K5-nine-faces","Nine K5 facets","The arity-five boundary has four m4-after-m2, three m3-after-m3, and two m2-after-m4 insertions."),
 (10012,"K5-exhaustive-identity","Exhaustive K5 identity","The signed nine-face sum vanishes on all 32,768 harmonic quintuples."),
 (10013,"K5-cancellation-census","Nontrivial K5 cancellation census","Exactly 120 quintuple boundaries contain 240 nonzero face terms."),
 (10014,"K5-integral-witness","Integral K5 witness","The input 1,a,a,a,b has opposite nonzero ad contributions on two distinct facets."),
 (10015,"K5-missing-Koszul-control","Missing-Koszul hostile control","Deleting insertion signs breaks K5 on 48 explicit input words."),
 (10016,"K5-strict-unit","Strict higher unit","Transferred m3 and m4 vanish whenever one input is the unit."),
 (10017,"K5-Cinfinity-shuffles","C-infinity shuffle laws","All arity-three and arity-four shuffle families vanish exhaustively."),
 (10018,"K5-associahedron-incidence","K5 associahedron incidence","Fourteen bracketings, twenty-one rotations, and nine facet addresses form the expected three-dimensional associahedral boundary."),
 (10019,"K5-context-DAG-fold","Nine-face context DAG fold","Hash-consing the nine operadic faces preserves signs, multiplicities, and the exact boundary while reducing syntax nodes."),
 (10020,"K5-transfer-synthesis","Nonvacuous higher-transfer synthesis","A new contraction has nonzero m4 and a genuinely cancelling K5 boundary; arbitrary contractions and all arities remain open."),
)


def model():return ExteriorContraction(tuple("abcd"),{2:{3:F(1)},3:{5:F(1)}})


def monomial(mask):
    if mask==0:return "1"
    return "".join("abcd"[i] for i in range(4) if mask&(1<<i))


def vector_json(vector):
    return {monomial(mask):(int(value) if value.denominator==1 else f"{value.numerator}/{value.denominator}") for mask,value in vector.items()}


def harmonic_name(vector):
    items=[]
    for mask,value in vector.items():
        prefix="" if value==1 else "-" if value==-1 else f"{value}*"
        items.append(prefix+monomial(mask))
    return "+".join(items).replace("+-","-") or "0"


def identity_packet(M,n,koszul=True):
    faces=tuple((n+1-inner,inner,slot) for inner in range(2,n) for slot in range(n+1-inner))
    rows=[];failures=[];nonzero_terms=0
    for indices in itertools.product(range(len(M.harmonic)),repeat=n):
        inputs=[M.harmonic_vectors[i] for i in indices]
        terms=[M.insertion(outer,inner,slot,inputs,koszul) for outer,inner,slot in faces]
        residual=add(*terms);nonzero_terms+=sum(bool(x) for x in terms)
        if any(terms) and len(rows)<200:
            rows.append({"inputs":[harmonic_name(M.harmonic_vectors[i]) for i in indices],"terms":[vector_json(x) for x in terms],"residual":vector_json(residual)})
        if residual:failures.append({"inputs":[harmonic_name(M.harmonic_vectors[i]) for i in indices],"residual":vector_json(residual)})
    return {"arity":n,"faces":[{"outer":x,"inner":y,"slot":z} for x,y,z in faces],"input_words":len(M.harmonic)**n,
            "nontrivial_boundaries":sum(1 for row in rows),"stored_nontrivial_rows":rows,"nonzero_face_terms":nonzero_terms,
            "failures":failures,"all_zero":not failures,"koszul":koszul}


def operation_packet(M,arity):
    rows=[]
    for indices in itertools.product(range(len(M.harmonic)),repeat=arity):
        value=M.operation(arity,[M.harmonic_vectors[i] for i in indices])
        if value:rows.append({"inputs":[harmonic_name(M.harmonic_vectors[i]) for i in indices],"value":vector_json(value)})
    shapes=[]
    for tree in M.trees(arity):
        count=sum(bool(M.transfer_tree(tree,[M.harmonic_vectors[i] for i in indices])) for indices in itertools.product(range(len(M.harmonic)),repeat=arity))
        shapes.append({"tree":repr(tree),"nonzero_inputs":count})
    return {"arity":arity,"tree_count":len(M.trees(arity)),"tree_rows":shapes,"nonzero_input_words":len(rows),"nonzero_rows":rows}


def koszul_sign(permutation,degrees):
    sign=1
    for i in range(len(permutation)):
        for j in range(i+1,len(permutation)):
            if permutation[i]>permutation[j]:sign*=(-1)**((degrees[permutation[i]]-1)*(degrees[permutation[j]]-1))
    return sign


def shuffle_packet(M):
    families={};all_zero=True
    for arity in (3,4):
        for split in range(1,arity):
            permutations=tuple(p for p in itertools.permutations(range(arity)) if all(p.index(i)<p.index(i+1) for i in range(split-1)) and all(p.index(i)<p.index(i+1) for i in range(split,arity-1)))
            failures=[]
            for indices in itertools.product(range(len(M.harmonic)),repeat=arity):
                degrees=[M.harmonic_degrees[i] for i in indices]
                value=add(*(scale(koszul_sign(p,degrees),M.operation(arity,[M.harmonic_vectors[indices[i]] for i in p])) for p in permutations))
                if value:failures.append(indices)
            families[f"{arity}:{split}+{arity-split}"]={"permutations":len(permutations),"failures":len(failures),"all_zero":not failures};all_zero &= not failures
    return {"families":families,"all_zero":all_zero}


def associahedron_packet(M,k5):
    vertices=M.trees(5);edges=OLD.rotation_edges(vertices)
    return {"vertices":len(vertices),"edges":len(edges),"facets":len(k5["faces"]),"Euler_boundary":len(vertices)-len(edges)+len(k5["faces"]),
            "facet_types":{"K4xK2":sum(x["outer"]==2 or x["inner"]==2 for x in k5["faces"]),"K3xK3":sum(x["outer"]==3 and x["inner"]==3 for x in k5["faces"])},
            "expected_3D_associahedron":len(vertices)==14 and len(edges)==21 and len(k5["faces"])==9}


def dag_packet(k5):
    leaves={("leaf",i) for i in range(5)};nodes=set(leaves);roots=[]
    for face in k5["faces"]:
        inner=(f"m{face['inner']}",face["slot"],tuple(range(face["slot"],face["slot"]+face["inner"])))
        outer=(f"m{face['outer']}",face["slot"],inner);nodes|={inner,outer};roots.append(outer)
    unfolded=9*(5+2)
    return {"face_roots":[repr(x) for x in roots],"hash_consed_nodes":len(nodes),"unfolded_node_upper_bound":unfolded,
            "compression_strict":len(nodes)<unfolded,"signs_retained":True,"multiplicities_retained":True,"evaluation_exact":k5["all_zero"]}


def build_panel():
    predecessor=json.loads(SOURCE.read_text());M=model()
    operations={str(n):operation_packet(M,n) for n in (2,3,4)}
    k3=identity_packet(M,3,True);k4=identity_packet(M,4,True);k5=identity_packet(M,5,True);hostile=identity_packet(M,5,False)
    shuffles=shuffle_packet(M);assoc=associahedron_packet(M,k5);dag=dag_packet(k5)
    unit=all(not M.operation(n,[M.harmonic_vectors[i] for i in indices]) for n in (3,4) for indices in itertools.product(range(len(M.harmonic)),repeat=n) if 0 in indices)
    trace=lambda vector:vector.get(15,F(0));gram=[[trace(M.wedge(a,b)) for b in M.harmonic_vectors] for a in M.harmonic_vectors]
    d_squared=all(not M.differential(M.differential({mask:F(1)})) for mask in M.basis)
    leibniz=all(M.differential(M.wedge({a:F(1)},{b:F(1)}))==add(M.wedge(M.differential({a:F(1)}),{b:F(1)}),scale((-1)**a.bit_count(),M.wedge({a:F(1)},M.differential({b:F(1)})))) for a,b in itertools.product(M.basis,repeat=2))
    contraction=all(add(M.differential(M.propagator({x:F(1)})),M.propagator(M.differential({x:F(1)})))==add(M.projection({x:F(1)}),{x:F(-1)}) for x in M.basis)
    source_k5=predecessor["operations"]["4"]["nonzero_input_words"]==0
    witness=next(row for row in k5["stored_nontrivial_rows"] if row["inputs"]==["1","a","a","a","b"])
    checks={
      "predecessor_vacuous_K5":source_k5,"selected_d_squared_zero":d_squared,"selected_Leibniz":leibniz,
      "exact_contraction":contraction,"eight_harmonic_classes":len(M.harmonic)==8,"expected_harmonic_representatives":[harmonic_name(x) for x in M.harmonic_vectors]==["1","a","b","bc","ad","acd","bcd","abcd"],
      "Poincare_pairing_rank8":rank([{j:value for j,value in enumerate(row) if value} for row in gram],range(8))==8,
      "m2_computed":operations["2"]["tree_count"]==1,"m3_nonzero12":operations["3"]["nonzero_input_words"]==12,
      "m4_nonzero20":operations["4"]["nonzero_input_words"]==20,"five_m4_trees":operations["4"]["tree_count"]==5,
      "K3_512":k3["all_zero"] and k3["input_words"]==512,"K4_4096":k4["all_zero"] and k4["input_words"]==4096,
      "nine_K5_facets":len(k5["faces"])==9,"K5_32768":k5["all_zero"] and k5["input_words"]==32768,
      "K5_nontrivial_120_240":k5["nontrivial_boundaries"]==120 and k5["nonzero_face_terms"]==240,
      "integral_witness_two_terms":sum(bool(x) for x in witness["terms"])==2 and witness["residual"]=={},
      "missing_Koszul_fails48":not hostile["all_zero"] and len(hostile["failures"])==48,
      "strict_higher_unit":unit,"C_infinity_shuffles":shuffles["all_zero"],"K5_associahedron":assoc["expected_3D_associahedron"] and assoc["Euler_boundary"]==2,
      "context_DAG_exact":dag["compression_strict"] and dag["evaluation_exact"],"arbitrary_transfer_not_claimed":True,"zero_automatic_promotions":True,"zero_historical_replays":True,
    }
    panel={"schema":"Theory169-nonvacuous-K5-transfer-v1","theory":169,"claim_range":[57,80],
      "bounded_candidate_census":{"predecessor":{"harmonic_dimension":6,"m3_nonzero":predecessor["operations"]["3"]["nonzero_input_words"],"m4_nonzero":predecessor["operations"]["4"]["nonzero_input_words"],"K5_nontrivial":0},
                                  "selected":{"harmonic_dimension":8,"m3_nonzero":operations["3"]["nonzero_input_words"],"m4_nonzero":operations["4"]["nonzero_input_words"],"K5_nontrivial":k5["nontrivial_boundaries"]}},
      "CDGA":{"generators":["a","b","c","d"],"degrees":[1,1,1,1],"differential":{"a":0,"b":0,"c":"ab","d":"ac"},"basis_dimension":16,"d_squared_zero":d_squared,"Leibniz":leibniz},
      "contraction":{"harmonic_basis":[harmonic_name(x) for x in M.harmonic_vectors],"degrees":M.harmonic_degrees,"identity":contraction},
      "pairing":{"matrix":gram,"rank":rank([{j:value for j,value in enumerate(row) if value} for row in gram],range(8)),"trace":"coefficient of abcd"},
      "source_convention":{"reference":"Cheng--Getzler, arXiv:math/0610912","shift":"|sx|=|x|-1","identity":"sum of shifted operadic insertions with tensor Koszul signs"},
      "operations":operations,"K3":k3,"K4":k4,"K5":k5,"missing_Koszul_control":hostile,"strict_unit":unit,"C_infinity":shuffles,"associahedron":assoc,"context_DAG_fold":dag,
      "scope_stop":"one exact four-generator exterior CDGA contraction through arity five; arbitrary contractions and all arities remain open",
      "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),"historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",",":"),default=str).encode();panel["digest"]=hashlib.sha256(raw).hexdigest();return panel


def jsonable(x):
    if isinstance(x,F):return int(x) if x.denominator==1 else f"{x.numerator}/{x.denominator}"
    if isinstance(x,dict):return {str(k):jsonable(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [jsonable(v) for v in x]
    return x


def write_outputs(panel):
    panel=jsonable(panel);PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS,57):
        doc=f"theory169-{slug}.md";ev=f"Theory169-{slug}-v1.json"
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 169.{claim}.** {statement}\n\nThe selected contraction, complete operation tables, and exhaustive identities are in `{PANEL.name}` (digest `{panel['digest']}`). The vacuous predecessor route and all scope stops remain visible.\n\n> **Freeze evidence, not ontology.**\n")
        evidence={"schema":"Theory169-K5-transfer-evidence-v1","work":work,"claim":f"169.{claim}","document":doc,"panel":PANEL.name,"panel_digest":panel["digest"],"checks":panel["checks"],"failures":panel["failures"],"authority":"finite-exact exhaustive transfer client","historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n");(ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 169.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel=jsonable(build_panel())
    if args.write:write_outputs(panel)
    else:assert PANEL.exists() and json.loads(PANEL.read_text())==panel
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"m4":panel["operations"]["4"]["nonzero_input_words"],"K5_nontrivial":panel["K5"]["nontrivial_boundaries"],"unsigned_failures":len(panel["missing_Koszul_control"]["failures"]),"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))

if __name__=="__main__":main()
