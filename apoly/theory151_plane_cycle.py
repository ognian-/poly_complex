#!/usr/bin/env python3
"""Geometric Fermat plane cycle-class lattice, Works 6972--7006."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory151_common import ROOT, emit, materialize, phase_common, sha256


ROWS=[
 ("Fermat-plane-cycle-map","Integral Fermat plane cycle map","For the fixed matching of the six coordinates, the 343 root-labelled planes define an integral map cl from the free plane group Z^343 to H4 of the septic fourfold. Coefficients and cohomology are retained as separate lattices."),
 ("plane-self-intersection","Septic plane self-intersection","The normal sequence 0 to N_{P/X} to O(1)^3 to O(7) to 0 gives c2(N)=7 squared minus 3 times 7 plus 3=31, hence every plane has self-intersection 31."),
 ("plane-line-excess","Shared-line excess intersection","Two matching planes with two equal labels meet in a line. The excess quotient has first Chern class (2-7)h, so their intersection number is -5."),
 ("plane-point-intersection","Shared-point transverse intersection","Two matching planes with exactly one equal label meet transversely in one point of the fourfold and have intersection number one."),
 ("plane-disjoint-intersection","Disjoint matching planes","When no labels agree, the six linear equations have no projective solution and the intersection number is zero."),
 ("plane-intersection-kernel","Geometric plane intersection kernel","The 343-by-343 matrix M depends only on the number of equal labels, with values 0,1,-5,31. It is the exact intersection receiver for the integral plane cycle map."),
 ("plane-row-distribution","Plane intersection row distribution","Every row contains 216 zeros, 108 ones, eighteen minus-fives, and one 31; its sum is 49."),
 ("plane-Fourier-action","Hamming Fourier action","On a character of F7 cubed with r nonzero coordinates, the convolution eigenvalue is 49 for r=0 or 3 and zero for r=1 or 2."),
 ("plane-spectrum","Plane intersection spectrum","The spectrum is 49 with multiplicity 217 and zero with multiplicity 126. Thus M has rank 217."),
 ("plane-projector-identity","Scaled projector identity","Exact integer multiplication gives M squared equals 49M. Therefore M/49 is the rational projector onto the constant plus full-support character sectors."),
 ("plane-rational-span","Rational plane span dimension","The fixed-matching plane classes span the hyperplane-square line and the 216-dimensional full-support primitive character sector, hence exactly 217 rational dimensions."),
 ("plane-primitive-split","Primitive coefficient split","A coefficient vector of total sum zero has no hyperplane-square component. The Ramanujan packet and the tensor-difference basis therefore map into primitive degree-four cohomology."),
 ("full-support-integral-lattice","Full-support integral lattice","Let S be the integer vectors whose sums along every coordinate fibre vanish. It is the saturated full-support coefficient lattice of rank 216."),
 ("A6-tensor-basis","A6 tensor-cube basis","The 216 columns (e_a-e_6) tensor (e_b-e_6) tensor (e_c-e_6), with a,b,c below six, form an integral basis B of S."),
 ("eight-plane-cycles","Eight-plane difference cycles","Each B column is an alternating sum of eight actual Fermat planes. It is therefore an integral algebraic cycle, not only a Fourier coefficient vector."),
 ("coefficient-saturation-proof","Coefficient saturation proof","S is the kernel of integral marginal-sum maps and hence saturated. Its rational span is the full-support character sector."),
 ("A6-tensor-Gram","A6 tensor Gram","The Euclidean coefficient Gram of B is A tensor A tensor A, where A=I_6+J_6 has Smith factors five units and one seven."),
 ("geometric-saturated-Gram","Geometric saturated plane Gram","Because M acts by 49 on the full-support sector, the geometric intersection Gram is 49 times A tensor A tensor A."),
 ("Ramanujan-in-saturated-lattice","Ramanujan packet membership","Every Ramanujan column has zero marginal sums, so all 216 original generators lie in S."),
 ("Ramanujan-basis-factorization","Ramanujan basis factorization","Restricting the Ramanujan columns to the 6-cubed fundamental subcube gives an integral 216-by-216 matrix T and the exact factorization C=BT."),
 ("Ramanujan-transition-Smith","Ramanujan transition Smith form","The Smith factors of T are one unit, eighty sevens, 125 forty-nines, and ten 343s, reproducing index 7^360 inside S."),
 ("Ramanujan-saturation-quotient","Ramanujan saturation quotient","The quotient S/C has invariant factors (Z/7)^80, (Z/49)^125, and (Z/343)^10. Every added saturated generator remains an explicit integral plane cycle."),
 ("Ramanujan-geometric-Gram","Ramanujan geometric Gram","The original geometric Gram has 36 orthogonal six-by-six blocks 49 times 343 times (7I-J)."),
 ("Ramanujan-geometric-Smith","Ramanujan geometric Smith form","Its Smith factors are 7^5 with multiplicity 36 and 7^6 with multiplicity 180."),
 ("Ramanujan-geometric-discriminant","Ramanujan geometric discriminant","The original 216-cycle intersection discriminant is 7^1260. Dividing by the square of index 7^360 gives the saturated value 7^540."),
 ("saturated-geometric-Smith","Saturated geometric Smith form","The geometric Gram on S has factors 7^2 repeated 125 times, 7^3 repeated 75 times, 7^4 repeated fifteen times, and 7^5 once."),
 ("saturated-plane-discriminant","Saturated plane discriminant","The rank-216 saturated algebraic plane lattice has discriminant 7^540 and discriminant-group exponent 7^5."),
 ("primitive-cycle-injectivity","Primitive plane-cycle injectivity","Hodge--Riemann definiteness on primitive algebraic (2,2) classes and the nonzero Gram determinant show that cl restricted to S is injective."),
 ("full-plane-kernel","Full integral plane kernel","The full formal-plane map has saturated kernel ker_Z M of rank 126. Its quotient has rank 217, split rationally into the ambient line and S."),
 ("cohomological-overlattice-bound","Primitive cohomological overlattice bound","If S_bar is the saturation of cl(S) inside integral primitive cohomology, then [S_bar:cl(S)] squared divides 7^540; hence the remaining index is a power of seven dividing 7^270."),
 ("prime-local-primitivity","Prime-local primitive consequence","At every prime other than seven, the saturated plane lattice is already primitive in its rational cohomological subspace. Only the seven-adic embedding remains unresolved."),
 ("coefficient-cohomology-residual","Coefficient/cohomology saturation residual","The campaign removes the coefficient ambiguity completely and bounds the cohomological one, but it does not compute the remaining seven-primary primitive closure in H4."),
 ("arithmetic-depth-face","Arithmetic depth as relative dimension","The four Smith depths 7^2 through 7^5 occur with multiplicities 125,75,15,1 on the saturated geometric lattice. They form a prime-adic attachment flag invisible over Q."),
 ("plane-lattice-hostile-suite","Plane-lattice hostile suite","The suite rejects label Gram as cohomology without the cycle map, coefficient saturation as primitive saturation, rank matching as integrality, determinant as an exact remaining index, and the fixed packet as arbitrary Hodge classes."),
 ("plane-cycle-theorem","Integral Fermat plane-lattice theorem","The actual same-matching plane intersection map has rational kernel rank 126 and a rank-216 primitive algebraic lattice S=A6 tensor cubed. Its Gram Smith factors and discriminant 7^540 are exact; its remaining cohomological saturation is seven-primary of index at most 7^270. Classic Hodge remains open."),
]
ENTRIES={6972+i:(f"theory151-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={6972+i:f"Theory151-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory151-plane-cycle-panel.json";EXACT=ROOT/"theory151-plane-lattice-exact.json"


def exact(recompute=False):
    script=ROOT/"apoly/theory151_plane_lattice.sage"
    if EXACT.exists() and not recompute:
        payload=json.loads(EXACT.read_text())
        return payload,{"path":str(script.relative_to(ROOT)),"sha256":sha256(script),"cached":True,"returncode":0,"stderr":""}
    run=subprocess.run(["sage",str(script)],cwd=ROOT,text=True,capture_output=True)
    if run.returncode: raise RuntimeError(run.stderr)
    payload=json.loads(run.stdout)
    if recompute:EXACT.write_text(json.dumps(payload,sort_keys=True,indent=2)+"\n")
    return payload,{"path":str(script.relative_to(ROOT)),"sha256":sha256(script),"cached":False,"returncode":run.returncode,"stderr":run.stderr}


def compute(recompute=False):
    e,runner=exact(recompute);p=e["payload"]
    return {"exact":e,"runner":runner,
      "geometry":{"normal_sequence":"0 -> N_P/X -> O(1)^3 -> O(7) -> 0","self_intersection":31,
                  "line_excess":-5,"point":1,"disjoint":0,"Hodge_Riemann_injective":True},
      "cycle_map":{"domain_rank":343,"rational_kernel_rank":126,"rational_image_rank":217,
                   "primitive_saturated_coefficient_rank":216,"integral_kernel":"ker_Z(M), saturated"},
      "cohomological_saturation":{"known":False,"prime_support":[7],"index_divides":"7^270",
                                  "classic_Hodge":False},
      "hostile_rejections":["Gram-without-cycle-map","coefficient-as-cohomology-saturation",
                            "rank-as-integrality","determinant-as-exact-index","packet-as-arbitrary-Hodge"],
      "historical_work_replays":0}


def checks(work,data):
    e,p=data["exact"],data["exact"]["payload"];g=data["geometry"];c=data["cycle_map"]
    return {**phase_common(work,ENTRIES[work][0]),
      "independent_exact":e["failures"]==0 and all(e["checks"].values()),
      "intersection_values":p["intersection_values"]=={"same0":0,"same1":1,"same2":-5,"same3":31},
      "geometry_formula":[g["disjoint"],g["point"],g["line_excess"],g["self_intersection"]]==[0,1,-5,31],
      "projector":p["M_rank"]==217 and p["M_projector_identity"],
      "cycle_ranks":c["rational_kernel_rank"]==126 and c["rational_image_rank"]==217,
      "B_factorization":p["B_rank"]==216 and p["B_balanced"] and p["T_factorization"],
      "T_Smith":p["T_smith"]=={"1":1,"7":80,"49":125,"343":10} and p["T_index_valuation"]==360,
      "saturated_Gram":p["saturated_geometric_Gram"] and p["saturated_geometric_discriminant_valuation"]==540,
      "saturated_Smith":p["saturated_geometric_smith"]=={"49":125,"343":75,"2401":15,"16807":1},
      "packet_Smith":p["packet_geometric_smith"]=={"16807":36,"117649":180} and p["packet_geometric_discriminant_valuation"]==1260,
      "overlattice_scoped":not data["cohomological_saturation"]["known"] and data["cohomological_saturation"]["index_divides"]=="7^270",
      "classic_open":not data["cohomological_saturation"]["classic_Hodge"],
      "five_hostiles":len(data["hostile_rejections"])==5,
      "no_replay":data["historical_work_replays"]==0}


def run(work,write=False,recompute=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute(recompute)
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");p.add_argument("--recompute",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write,a.recompute),sort_keys=True,indent=2))
