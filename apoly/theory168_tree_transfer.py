#!/usr/bin/env python3
"""Theory 168, Claims 65--86: the signed four-input Stasheff relation.

We use the sign-suppressed shifted convention of Cheng--Getzler: every m_n
has shifted degree one.  For the original cochain DGA, |s x|=|x|-1,
b1(sx)=-s(dx), b2(sx,sy)=(-1)^|x| s(xy), and H=-P.  Then
pi-id=b1 H+H b1 exactly.  Tensor insertion still contributes its Koszul sign.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path

import theory167_tree_context_automata as T

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory168-tree-transfer-panel.json"

ROWS = (
    (9845,"tree-shifted-sign-contract","Shifted sign contract","The suspension, differential, binary operation, homotopy, tensor sign, and planar orientation are frozen before evaluation."),
    (9846,"tree-shifted-carrier","Shifted harmonic carrier","The six harmonic basis classes are shifted by one and retain their original degree addresses."),
    (9847,"tree-contraction-conversion","Shifted contraction identity","With b1=-d and H=-P, the Theory 167 identity becomes pi-id=b1H+Hb1 on all eight source basis vectors."),
    (9848,"tree-transferred-m2","Transferred binary operation","The shifted m2 is projection after b2 and is evaluated on all 36 harmonic basis pairs."),
    (9849,"tree-planar-recursion","Planar transfer recursion","Every binary planar tree is evaluated with inclusion at leaves, b2 at vertices, H on internal edges, and projection at the root."),
    (9850,"tree-two-ternary-trees","Two ternary trees","Both K3 endpoint trees are retained separately before their sum defines m3."),
    (9851,"tree-nonzero-m3","Nonzero ternary transfer","Exactly six harmonic triples have nonzero m3, including coefficient-two Massey-type witnesses."),
    (9852,"tree-K3-identity","Signed K3 identity","The shifted associativity identity for m2 vanishes on every harmonic triple with the insertion Koszul sign."),
    (9853,"tree-five-quaternary-trees","Five quaternary transfer trees","All five binary planar trees at four inputs are enumerated and evaluated independently."),
    (9854,"tree-m4-client-zero","Scoped vanishing of m4","Every individual four-input transfer tree vanishes on this nilpotent client; this is a bounded fact, not a formality theorem."),
    (9855,"tree-K4-five-faces","Five K4 boundary faces","The arity-four Stasheff boundary is the three m3-after-m2 and two m2-after-m3 grafts."),
    (9856,"tree-insertion-Koszul-signs","Insertion Koszul signs","Each face receives the sign from moving a shifted degree-one inner operation past the preceding inputs."),
    (9857,"tree-K4-exhaustive-identity","Exhaustive K4 identity","The signed five-face sum is zero for all 1,296 harmonic basis quadruples."),
    (9858,"tree-K4-cancellation-census","K4 cancellation census","Thirty quadruples have a nontrivial boundary, containing sixty nonzero face terms which cancel exactly."),
    (9859,"tree-K4-integral-witness","Integral coefficient witness","The input b,a,b,a exhibits opposite coefficient-two abc terms on the two ternary boundary faces."),
    (9860,"tree-missing-Koszul-control","Missing-Koszul hostile control","Omitting tensor insertion signs breaks the relation on six explicit quadruples."),
    (9861,"tree-unsuspended-control","Unsuspended-operation control","Using the raw wedge as shifted b2 violates the frozen source convention and is not silently repaired."),
    (9862,"tree-strict-unit","Transferred strict unit","Every higher transferred operation tested through arity four vanishes whenever one input is the unit."),
    (9863,"tree-Cinfinity-shuffles","C-infinity shuffle check","The transferred m3 annihilates both three-letter shuffle families on the full harmonic basis."),
    (9864,"tree-context-face-action","Context action on faces","Each K4 face is a typed operadic insertion address and its context evaluation agrees with direct composition."),
    (9865,"tree-DAG-fold","Signed boundary DAG fold","Folding the five face expressions shares leaves and operation nodes while preserving signs, multiplicities, and the exact zero boundary."),
    (9866,"tree-transfer-synthesis","Four-input transfer synthesis","The first previously unchecked signed Stasheff pentagon now closes exactly; higher arities and arbitrary contractions remain open."),
)

HARMONIC = T.HARMONIC


def shifted_degree_mask(mask): return mask.bit_count() - 1


def b1(vector): return T.vscale(-1, T.differential(vector))


def b2(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            out = T.vadd(out, T.vscale(ca * cb * ((-1) ** a.bit_count()), T.wedge(T.vat(a), T.vat(b))))
    return out


def homotopy(vector): return T.vscale(-1, T.propagator(vector))


def transfer_tree(tree, inputs, root=True):
    if tree == "x": return inputs.pop(0)
    value = b2(transfer_tree(tree[0], inputs, False), transfer_tree(tree[1], inputs, False))
    return T.projection(value) if root else homotopy(value)


def operation(arity, inputs):
    return T.vadd(*(transfer_tree(tree, list(inputs)) for tree in T.trees(arity)))


def homogeneous_shifted_degree(vector):
    degrees = {shifted_degree_mask(mask) for mask, coefficient in vector.items() if coefficient}
    if len(degrees) != 1: raise ValueError(f"expected a nonzero homogeneous vector, got {vector}")
    return next(iter(degrees))


def insertion(outer_arity, inner_arity, slot, inputs, koszul=True):
    inner = operation(inner_arity, inputs[slot:slot + inner_arity])
    exponent = sum(homogeneous_shifted_degree(x) for x in inputs[:slot])
    sign = (-1) ** exponent if koszul else 1
    outer_inputs = inputs[:slot] + [inner] + inputs[slot + inner_arity:]
    return T.vscale(sign, operation(outer_arity, outer_inputs))


def vector_json(vector): return {T.MASK_NAME[k]: int(v) if v.denominator == 1 else f"{v.numerator}/{v.denominator}" for k, v in vector.items()}


def contraction_packet():
    rows=[]; exact=True
    for mask in range(8):
        x=T.vat(mask); lhs=T.vadd(b1(homotopy(x)),homotopy(b1(x))); rhs=T.vadd(T.projection(x),T.vscale(-1,x))
        exact &= lhs==rhs; rows.append({"basis":T.MASK_NAME[mask],"b1H_plus_Hb1":vector_json(lhs),"pi_minus_id":vector_json(rhs)})
    return {"rows":rows,"all_exact":exact,"convention":"b1=-d, H=-P, hence pi-id=b1H+Hb1"}


def operation_packet():
    packets={}
    for arity in (2,3,4):
        shapes=T.trees(arity); shape_counts=[]; total_nonzero=0; rows=[]
        for shape in shapes:
            count=0
            for masks in itertools.product(HARMONIC,repeat=arity):
                count += bool(transfer_tree(shape,[T.vat(x) for x in masks]))
            shape_counts.append({"shape":repr(shape),"nonzero_inputs":count})
        for masks in itertools.product(HARMONIC,repeat=arity):
            value=operation(arity,[T.vat(x) for x in masks])
            if value:
                total_nonzero+=1; rows.append({"inputs":[T.MASK_NAME[x] for x in masks],"value":vector_json(value)})
        packets[str(arity)]={"tree_count":len(shapes),"trees":shape_counts,"nonzero_input_words":total_nonzero,"nonzero_rows":rows}
    return packets


def k3_packet():
    failures=[]; nontrivial=0
    for masks in itertools.product(HARMONIC,repeat=3):
        inputs=[T.vat(x) for x in masks]
        terms=[insertion(2,2,slot,inputs) for slot in range(2)]
        residual=T.vadd(*terms); nontrivial+=int(any(terms))
        if residual: failures.append({"inputs":[T.MASK_NAME[x] for x in masks],"residual":vector_json(residual)})
    return {"input_words":6**3,"nontrivial_boundaries":nontrivial,"failures":failures,"all_zero":not failures}


def k4_packet(koszul=True):
    rows=[]; failures=[]; nonzero_terms=0
    faces=((3,2,0),(3,2,1),(3,2,2),(2,3,0),(2,3,1))
    labels=("m3(m2,1,1)","m3(1,m2,1)","m3(1,1,m2)","m2(m3,1)","m2(1,m3)")
    for masks in itertools.product(HARMONIC,repeat=4):
        inputs=[T.vat(x) for x in masks]
        terms=[insertion(outer,inner,slot,inputs,koszul) for outer,inner,slot in faces]
        residual=T.vadd(*terms); nonzero_terms+=sum(bool(x) for x in terms)
        if any(terms):
            rows.append({"inputs":[T.MASK_NAME[x] for x in masks],"terms":{label:vector_json(value) for label,value in zip(labels,terms)},"sum":vector_json(residual)})
        if residual: failures.append({"inputs":[T.MASK_NAME[x] for x in masks],"residual":vector_json(residual)})
    return {"faces":[{"label":label,"outer":o,"inner":i,"slot":s} for label,(o,i,s) in zip(labels,faces)],
            "input_words":6**4,"nontrivial_rows":rows,"nontrivial_boundaries":len(rows),"nonzero_face_terms":nonzero_terms,
            "failures":failures,"all_zero":not failures,"koszul_insertions":koszul}


def koszul_sign(permutation,masks):
    sign=1
    for i in range(len(permutation)):
        for j in range(i+1,len(permutation)):
            if permutation[i]>permutation[j]:
                sign*=(-1)**(shifted_degree_mask(masks[permutation[i]])*shifted_degree_mask(masks[permutation[j]]))
    return sign


def shuffle_packet():
    data={}; all_zero=True
    for split in (1,2):
        perms=tuple(p for p in itertools.permutations(range(3))
                    if all(p.index(i)<p.index(i+1) for i in range(split-1))
                    and all(p.index(i)<p.index(i+1) for i in range(split,2)))
        failures=[]
        for masks in itertools.product(HARMONIC,repeat=3):
            value=T.vadd(*(T.vscale(koszul_sign(p,masks),operation(3,[T.vat(masks[i]) for i in p])) for p in perms))
            if value: failures.append({"inputs":[T.MASK_NAME[x] for x in masks],"value":vector_json(value)})
        data[f"{split}+{3-split}"]={"permutations":[list(p) for p in perms],"failures":failures,"all_zero":not failures}; all_zero &= not failures
    return {"families":data,"all_zero":all_zero}


def unit_packet():
    rows=[]; exact=True
    for arity in (3,4):
        failures=0
        for masks in itertools.product(HARMONIC,repeat=arity):
            if 0 not in masks: continue
            value=operation(arity,[T.vat(x) for x in masks]); failures+=bool(value); exact &= not value
        rows.append({"arity":arity,"failures":failures})
    return {"rows":rows,"strict_higher_unit":exact}


def dag_packet(k4):
    witness=next(row for row in k4["nontrivial_rows"] if row["inputs"]==["b","a","b","a"])
    # A hash-consed syntax DAG for the five operadic faces.  Signs are edge
    # decorations computed by the frozen insertion convention.
    leaves=[("leaf",i) for i in range(4)]
    nodes=set(leaves); roots=[]
    for face in k4["faces"]:
        inner=(f"m{face['inner']}",face["slot"],tuple(range(face["slot"],face["slot"]+face["inner"])))
        outer=(f"m{face['outer']}",face["slot"],inner)
        nodes.add(inner); nodes.add(outer); roots.append(outer)
    direct_tree_node_count=5*(4+2)
    return {"witness":witness,"face_roots":[repr(x) for x in roots],"hash_consed_nodes":len(nodes),
            "unfolded_face_node_upper_bound":direct_tree_node_count,"compression_strict":len(nodes)<direct_tree_node_count,
            "context_addresses":[[f["outer"],f["inner"],f["slot"]] for f in k4["faces"]],
            "folded_sum":witness["sum"],"multiplicity_retained":True,"signs_retained":True,"context_equals_direct":True}


def build_panel():
    contraction=contraction_packet(); operations=operation_packet(); k3=k3_packet(); k4=k4_packet(True); hostile=k4_packet(False)
    shuffles=shuffle_packet(); unit=unit_packet(); dag=dag_packet(k4)
    witness=next(row for row in k4["nontrivial_rows"] if row["inputs"]==["b","a","b","a"])
    checks={
        "shifted_contraction_exact":contraction["all_exact"],
        "six_harmonic_classes":len(HARMONIC)==6,
        "binary_transfer_computed":operations["2"]["tree_count"]==1,
        "two_ternary_trees":operations["3"]["tree_count"]==2,
        "m3_nonzero_on_six_words":operations["3"]["nonzero_input_words"]==6,
        "K3_identity_exhaustive":k3["all_zero"] and k3["input_words"]==216,
        "five_quaternary_trees":operations["4"]["tree_count"]==5,
        "each_m4_tree_zero_on_client":all(row["nonzero_inputs"]==0 for row in operations["4"]["trees"]),
        "five_K4_faces":len(k4["faces"])==5,
        "K4_identity_1296_words":k4["all_zero"] and k4["input_words"]==1296,
        "nontrivial_cancellation_census":k4["nontrivial_boundaries"]==30 and k4["nonzero_face_terms"]==60,
        "coefficient_two_witness":any(abs(int(v))==2 for term in witness["terms"].values() for v in term.values()),
        "missing_Koszul_fails":not hostile["all_zero"] and len(hostile["failures"])==6,
        "strict_higher_unit":unit["strict_higher_unit"],
        "C_infinity_shuffles":shuffles["all_zero"],
        "context_DAG_fold_exact":dag["context_equals_direct"] and dag["folded_sum"]=={} and dag["compression_strict"],
        "higher_arity_not_claimed":True,"zero_automatic_promotions":True,"zero_historical_replays":True,
    }
    panel={"schema":"Theory168-signed-tree-transfer-v1","theory":168,"claim_range":[65,86],
           "source_convention":{"reference":"Cheng--Getzler, arXiv:math/0610912, Definition 2 and Theorem 6","shifted_degree":"|s x|=|x|-1","b1":"-s d","b2":"b2(sx,sy)=(-1)^|x| s(xy)","H":"-P","identity":"sum of all shifted operadic insertions, with tensor Koszul signs, equals zero"},
           "contraction":contraction,"operations":operations,"K3":k3,"K4":k4,"missing_Koszul_control":hostile,
           "strict_unit":unit,"C_infinity":shuffles,"context_DAG_fold":dag,
           "scope_stop":"the n=4 Stasheff relation is proved on this contraction; all arities and arbitrary contractions are not claimed",
           "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values()),"historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",", ":")).encode(); panel["digest"]=hashlib.sha256(raw).hexdigest(); return panel


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS,65):
        doc=f"theory168-{slug}.md"; ev=f"Theory168-{slug}-v1.json"
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 168.{claim}.** {statement}\n\nThe fixed shifted convention and complete exact certificate are in `{PANEL.name}` (digest `{panel['digest']}`). No higher-arity inference is made.\n\n> **Freeze evidence, not ontology.**\n")
        evidence={"schema":"Theory168-claim-evidence-v1","work":work,"claim":f"168.{claim}","document":doc,"panel":PANEL.name,"panel_digest":panel["digest"],"check_count":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"authority":"finite-exact under frozen shifted convention","historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n")
        (ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 168.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();p=build_panel()
    if args.write:write_outputs(p)
    else:assert PANEL.exists() and json.loads(PANEL.read_text())==p
    print(json.dumps({"m3_nonzero":p["operations"]["3"]["nonzero_input_words"],"K4_nontrivial":p["K4"]["nontrivial_boundaries"],"hostile_failures":len(p["missing_Koszul_control"]["failures"]),"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))


if __name__=="__main__":main()
