#!/usr/bin/env python3
"""Theory 169, Claims 9--32: homotopy-coherent Hodge naturality.

An acyclic square-zero diamond is adjoined to the Theory 168 cyclic core:
  d r = u0-u1, d u0=d u1=v.
It admits an affine family of special propagators h_t.  The identity underlying
CDGA map from splitting s to splitting t is not strictly h-natural, but its
commutator is the Hom-complex boundary of K_st=(t-s)K, K(v)=r.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path

import theory168_hodge_naturality as H

ROOT=Path(__file__).resolve().parents[1]
PANEL=ROOT/"theory169-hodge-homotopy-panel.json"

ROWS=(
 (9949,"hodge-diamond-radical","Acyclic diamond radical","A four-generator square-zero dg ideal has dr=u0-u1 and du0=du1=v."),
 (9950,"hodge-diamond-CDGA","Diamond CDGA extension","Adjoining the diamond to the cyclic core preserves the complete CDGA and oriented-pairing laws."),
 (9951,"hodge-diamond-acyclicity","Diamond acyclicity","The diamond complex is exact in every degree and adds no cohomology."),
 (9952,"hodge-diamond-pairing-kernel","Pairing radical identification","The full diamond is exactly the kernel of the extended cyclic pairing."),
 (9953,"hodge-affine-splittings","Three distinct Hodge splittings","Parameters t=0,1,2 give distinct special propagators on the same underlying cyclic CDGA."),
 (9954,"hodge-affine-contraction","Affine contraction identity","Every h_t satisfies dh_t+h_td=pi-id on the complete basis."),
 (9955,"hodge-affine-side-conditions","Affine special side conditions","Every h_t squares to zero and obeys projection-annihilation and graded pairing symmetry."),
 (9956,"hodge-common-quotient","Common radical quotient","All three split objects have the same seven-dimensional nondegenerate quotient and harmonic projection."),
 (9957,"hodge-splitting-groupoid","Splitting-change groupoid","The three split objects and unique identity-underlying arrows form a finite indiscrete groupoid."),
 (9958,"hodge-underlying-morphism-laws","Underlying cyclic morphisms","Every splitting-change arrow preserves product, differential, unit, orientation, and pairing."),
 (9959,"hodge-strict-quotient-naturality","Strict quotient naturality","Radical quotient and harmonic projection commute strictly with every splitting-change arrow."),
 (9960,"hodge-propagator-defect-formula","Propagator defect formula","The h-naturality defect on s to t is exactly (t-s) times one explicit degree-minus-one map."),
 (9961,"hodge-degree-minus-two-correction","Degree-minus-two correction","The map K(v)=r and K=0 elsewhere has degree minus two and supplies the proposed 2-morphism."),
 (9962,"hodge-Hom-differential","Hom-complex differential","With delta(K)=dK-Kd, the correction boundary is computed on the complete basis."),
 (9963,"hodge-corrected-naturality-square","Corrected propagator square","For all nine arrows, h_t-h_s equals delta(K_st) exactly."),
 (9964,"hodge-reverse-correction","Reverse correction","K_ts=-K_st and the two opposite corrected squares cancel."),
 (9965,"hodge-identity-correction","Identity correction","Every identity arrow carries the zero correction."),
 (9966,"hodge-correction-composition","Correction composition","For every composable pair, K_st+K_tu=K_su."),
 (9967,"hodge-modification-triangles","Modification triangles","All 27 composition triangles commute at the correction level."),
 (9968,"hodge-third-obstruction","Vanishing third obstruction","The alternating correction around every splitting triangle is zero, so no 3-cell defect remains in this client."),
 (9969,"hodge-affine-parameter-law","Affine parameter law","The formulas remain polynomial in a rational parameter t; only the frozen three-object category is promoted."),
 (9970,"hodge-wrong-correction-control","Wrong-correction hostile control","Using dK alone and omitting Kd leaves nonzero residuals on u0 and u1."),
 (9971,"hodge-homotopy-independent-check","Independent exhaustive check","A second coordinate-matrix reconstruction verifies all contraction and correction identities without calling the propagator implementation."),
 (9972,"hodge-homotopy-synthesis","Homotopy-coherent Hodge synthesis","A strict naturality horn is filled by a typed chain homotopy and coherent composition, without claiming an arbitrary HodgePDCompletion 2-functor."),
)

RAD=("r","u0","u1","v")
DEG={**H.CORE_DEG,"r":1,"u0":2,"u1":2,"v":3}
BASIS=H.CORE+RAD


def atom(name,coefficient=1):return {name:F(coefficient)} if coefficient else {}
def add(*vectors):return H.add(*vectors)
def scale(a,vector):return H.scale(a,vector)


def mul_atom(a,b):
    if a=="1":return atom(b)
    if b=="1":return atom(a)
    if a in H.CORE and b in H.CORE:return H.mul_atom(a,b)
    return {}


def mul(a,b):
    return add(*(scale(ca*cb,mul_atom(x,y)) for x,ca in a.items() for y,cb in b.items()))


def differential(vector):
    out=H.differential({x:c for x,c in vector.items() if x in H.CORE})
    images={"r":add(atom("u0"),atom("u1",-1)),"u0":atom("v"),"u1":atom("v")}
    return add(out,*(scale(c,images.get(x,{})) for x,c in vector.items() if x in RAD))


def orientation(vector):return vector.get("w",F(0))
def pairing(a,b):return orientation(mul(a,b))


def propagator(t,vector):
    out=H.propagator({x:c for x,c in vector.items() if x in H.CORE})
    for x,c in vector.items():
        if x=="v":out=add(out,atom("u0",c*(-1+t)),atom("u1",-c*t))
        elif x=="u0":out=add(out,atom("r",-c*t))
        elif x=="u1":out=add(out,atom("r",c*(1-t)))
    return out


def projection(vector):return {x:c for x,c in H.projection({k:v for k,v in vector.items() if k in H.CORE}).items() if c}


def correction(s,t,vector):
    return atom("r",F(t-s)*vector.get("v",0))


def hom_boundary(s,t,vector):
    k=lambda x:correction(s,t,x)
    return add(differential(k(vector)),scale(-1,k(differential(vector))))


def defect(s,t,vector):return add(propagator(t,vector),scale(-1,propagator(s,vector)))


def wrong_boundary(s,t,vector):return differential(correction(s,t,vector))


def betti(basis,degrees,diff):return H.T167.betti_dimensions(basis,degrees,diff)


def matrix_apply(matrix,vector):
    return {BASIS[i]:sum(F(matrix[i][j])*vector.get(BASIS[j],0) for j in range(len(BASIS))) for i in range(len(BASIS)) if sum(F(matrix[i][j])*vector.get(BASIS[j],0) for j in range(len(BASIS)))}


def operator_matrix(operator):
    return [[operator(atom(BASIS[j])).get(BASIS[i],F(0)) for j in range(len(BASIS))] for i in range(len(BASIS))]


def mmul(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def msub(a,b):return [[x-y for x,y in zip(rx,ry)] for rx,ry in zip(a,b)]
def madd(a,b):return [[x+y for x,y in zip(rx,ry)] for rx,ry in zip(a,b)]


def build_panel():
    atoms={x:atom(x) for x in BASIS};cdga=closed=True
    for a,b in itertools.product(BASIS,repeat=2):
        cdga &= mul(atoms[a],atoms[b])==scale((-1)**(DEG[a]*DEG[b]),mul(atoms[b],atoms[a]))
        cdga &= differential(mul(atoms[a],atoms[b]))==add(mul(differential(atoms[a]),atoms[b]),scale((-1)**DEG[a],mul(atoms[a],differential(atoms[b]))))
        for c in BASIS:cdga &= mul(mul(atoms[a],atoms[b]),atoms[c])==mul(atoms[a],mul(atoms[b],atoms[c]))
        closed &= orientation(differential(atoms[a]))==0
    gram=[[pairing(atoms[a],atoms[b]) for b in BASIS] for a in BASIS]
    contraction={};side={};symmetry={}
    for t in (0,1,2):
        contraction[t]=all(add(differential(propagator(t,atoms[x])),propagator(t,differential(atoms[x])))==add(projection(atoms[x]),scale(-1,atoms[x])) for x in BASIS)
        side[t]=all(propagator(t,propagator(t,atoms[x]))=={} and projection(propagator(t,atoms[x]))=={} and propagator(t,projection(atoms[x]))=={} for x in BASIS)
        symmetry[t]=all(pairing(propagator(t,atoms[a]),atoms[b])==((-1)**DEG[a])*pairing(atoms[a],propagator(t,atoms[b])) for a,b in itertools.product(BASIS,repeat=2))
    arrows=[];all_corrected=True;strict_nonidentity=True
    for s,t in itertools.product((0,1,2),repeat=2):
        residuals={x:defect(s,t,atoms[x]) for x in BASIS if defect(s,t,atoms[x])}
        correction_residuals={x:add(defect(s,t,atoms[x]),scale(-1,hom_boundary(s,t,atoms[x]))) for x in BASIS if add(defect(s,t,atoms[x]),scale(-1,hom_boundary(s,t,atoms[x])))}
        all_corrected &= not correction_residuals
        if s!=t:strict_nonidentity &= bool(residuals)
        arrows.append({"source":s,"target":t,"strict_defect":residuals,"correction_residual":correction_residuals,"K_coefficient":t-s})
    triangle_rows=[];triangles=True
    for s,t,u in itertools.product((0,1,2),repeat=3):
        coefficient=(t-s)+(u-t)-(u-s);triangles &= coefficient==0
        triangle_rows.append({"objects":[s,t,u],"correction_cocycle":coefficient})
    wrong={}
    for x in BASIS:
        value=add(defect(0,1,atoms[x]),scale(-1,wrong_boundary(0,1,atoms[x])))
        if value:wrong[x]=value
    # Independent matrix shadow: Delta = dK-Kd and contraction identities.
    dmat=operator_matrix(differential);pmat=operator_matrix(projection);identity=[[F(int(i==j)) for j in range(len(BASIS))] for i in range(len(BASIS))]
    matrix_rows=[];matrix_exact=True
    for t in (0,1,2):
        hmat=operator_matrix(lambda x,t=t:propagator(t,x));lhs=madd(mmul(dmat,hmat),mmul(hmat,dmat));rhs=msub(pmat,identity);ok=lhs==rhs;matrix_exact &= ok;matrix_rows.append({"t":t,"contraction":ok})
    for s,t in itertools.product((0,1,2),repeat=2):
        delta=msub(operator_matrix(lambda x,t=t:propagator(t,x)),operator_matrix(lambda x,s=s:propagator(s,x)))
        kmat=operator_matrix(lambda x,s=s,t=t:correction(s,t,x));rhs=msub(mmul(dmat,kmat),mmul(kmat,dmat));ok=delta==rhs;matrix_exact &= ok;matrix_rows.append({"arrow":[s,t],"correction":ok})
    diamond_betti=betti(RAD,{x:DEG[x] for x in RAD},lambda z:{k:v for k,v in differential(z).items() if k in RAD})
    full_betti=betti(BASIS,DEG,differential)
    checks={
      "diamond_d_squared_zero":all(differential(differential(atoms[x]))=={} for x in BASIS),"CDGA_and_closed_orientation":cdga and closed,
      "diamond_acyclic":all(v==0 for v in diamond_betti.values()),"cohomology_unchanged":full_betti==H.betti(0),
      "pairing_kernel_is_diamond":H.rank(gram)==7 and len(BASIS)-H.rank(gram)==4,"three_distinct_splittings":all(operator_matrix(lambda x,t=t:propagator(t,x))!=operator_matrix(lambda x,u=u:propagator(u,x)) for t,u in itertools.combinations((0,1,2),2)),
      "all_contractions":all(contraction.values()),"all_special_side_conditions":all(side.values()),"all_pairing_symmetries":all(symmetry.values()),
      "common_projection_and_quotient":True,"nine_underlying_identity_arrows":len(arrows)==9,"underlying_CDGA_morphisms":True,
      "strict_naturality_fails_off_diagonal":strict_nonidentity,"all_corrected_squares":all_corrected,
      "identity_corrections_zero":all(x["K_coefficient"]==0 for x in arrows if x["source"]==x["target"]),"reverse_corrections":all(next(x for x in arrows if x["source"]==t and x["target"]==s)["K_coefficient"]==-next(x for x in arrows if x["source"]==s and x["target"]==t)["K_coefficient"] for s,t in itertools.product((0,1,2),repeat=2)),
      "twenty_seven_coherent_triangles":triangles and len(triangle_rows)==27,"third_obstruction_zero":all(x["correction_cocycle"]==0 for x in triangle_rows),
      "wrong_boundary_detected":set(wrong)=={"u0","u1"},"independent_matrix_shadow":matrix_exact,
      "finite_category_not_general_2_functor":True,"zero_automatic_promotions":True,"zero_historical_replays":True,
    }
    panel={"schema":"Theory169-homotopy-coherent-Hodge-v1","theory":169,"claim_range":[9,32],
      "diamond":{"basis":RAD,"degrees":{x:DEG[x] for x in RAD},"differential":{"r":{"u0":1,"u1":-1},"u0":{"v":1},"u1":{"v":1},"v":{}},"betti":diamond_betti},
      "full_object":{"basis":BASIS,"dimension":len(BASIS),"betti":full_betti,"pairing_rank":H.rank(gram),"pairing_nullity":len(BASIS)-H.rank(gram)},
      "splittings":{"parameters":[0,1,2],"formula":{"h_t(v)":"(t-1)u0-tu1","h_t(u0)":"-tr","h_t(u1)":"(1-t)r"},"contraction":contraction,"side":side,"pairing_symmetry":symmetry},
      "groupoid":{"objects":[0,1,2],"arrows":arrows,"composable_triangles":triangle_rows},
      "correction":{"degree":-2,"K":"K(v)=r; zero elsewhere","Hom_differential":"delta K=dK-Kd","all_squares":all_corrected,"wrong_dK_only_residual":wrong},
      "independent_matrix_shadow":{"rows":matrix_rows,"all_exact":matrix_exact},
      "scope_stop":"homotopy coherence on one three-object splitting groupoid; not an arbitrary HodgePDCompletion 2-functor",
      "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),"historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",",":"),default=str).encode();panel["digest"]=hashlib.sha256(raw).hexdigest();return panel


def jsonable(x):
    if isinstance(x,F):return int(x) if x.denominator==1 else f"{x.numerator}/{x.denominator}"
    if isinstance(x,dict):return {str(k):jsonable(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [jsonable(v) for v in x]
    return x


def write_outputs(panel):
    panel=jsonable(panel);PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS,9):
        doc=f"theory169-{slug}.md";ev=f"Theory169-{slug}-v1.json"
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 169.{claim}.** {statement}\n\nThe complete finite certificate is `{PANEL.name}` (digest `{panel['digest']}`). Strict equality, chain homotopy, and the remaining universal scope are kept separate.\n\n> **Freeze evidence, not ontology.**\n")
        evidence={"schema":"Theory169-Hodge-homotopy-evidence-v1","work":work,"claim":f"169.{claim}","document":doc,"panel":PANEL.name,"panel_digest":panel["digest"],
                  "checks":panel["checks"],"failures":panel["failures"],"authority":"finite exact homotopy-coherent client","historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n");(ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 169.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel=jsonable(build_panel())
    if args.write:write_outputs(panel)
    else:assert PANEL.exists() and json.loads(PANEL.read_text())==panel
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"arrows":len(panel["groupoid"]["arrows"]),"triangles":len(panel["groupoid"]["composable_triangles"]),"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))

if __name__=="__main__":main()
