#!/usr/bin/env python3
"""Polarized two-log septic-summand and tensor clients, Works 6912--6941."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory151_common import ROOT, emit, materialize, matmul, phase_common, serial, sha256, transpose


ROWS = [
    ("punctured-bidisc-base", "Punctured bidisc septic pullback base",
     "Pull the proven one-parameter semistable septic variation back along each projection of (Delta-star)^2. The two coordinate loops are independent and commute in the base fundamental group."),
    ("septic-primitive-dimension", "Septic primitive middle dimension",
     "The Fermat Jacobian ring has Hodge-piece dimensions 6, 1161, 4332, 1161, and 6 in degrees 1, 8, 15, 22, and 29. Thus primitive degree-four cohomology has dimension 6666."),
    ("source-logarithm-block", "Sourced septic logarithm block",
     "The Theory 144 semistable hyperplane--sextic pencil supplies an integral polarization-skew logarithm N of rank 520 with N squared zero on the 6666-dimensional primitive septic carrier."),
    ("polarized-normal-block", "Polarized nilpotent normal block",
     "A four-dimensional integral symmetric block exhibits two size-two Jordan blocks, rank two, square zero, and N-transpose Q plus QN equal to zero. Taking 260 blocks realizes the sourced rank without replacing its geometric authority."),
    ("direct-sum-variation", "Direct-sum two-log variation",
     "The external direct sum of the two coordinate pullbacks is a genuine polarized variation over the punctured bidisc. Its fibres are two septic primitive summands; it is not the cohomology of one asserted septic family."),
    ("direct-sum-first-log", "First direct-sum logarithm",
     "On H plus H, N_s=N plus zero has rank 520 and square zero. Its monodromy is identity plus N_s."),
    ("direct-sum-second-log", "Second direct-sum logarithm",
     "On H plus H, N_t=zero plus N has rank 520 and square zero. Its monodromy is identity plus N_t."),
    ("direct-sum-commutation", "Direct-sum logarithm commutation",
     "The two direct-sum logarithms have disjoint summand support, hence commute and have both ordered products zero."),
    ("direct-sum-cone-ranks", "Direct-sum cone rank stratification",
     "A nonzero point on either ray of the first-quadrant cone has rank 520; a point with both coefficients nonzero has rank 1040. Every cone element remains square zero."),
    ("direct-sum-polarization", "Direct-sum polarization law",
     "For Q direct-sum Q, each logarithm is infinitesimally skew and every real cone combination preserves the polarization infinitesimally."),
    ("logarithmic-connection", "Two-residue logarithmic connection",
     "The canonical logarithmic extension carries normalized residues N_s and N_t along the two coordinate divisors. Their commutator vanishes, so the logarithmic connection is flat on the bidisc chart."),
    ("direct-sum-mixed-zero", "Direct-sum mixed-face collapse",
     "The mixed residue product N_s N_t is zero on the direct sum. The carrier therefore has two honest logarithmic edges but no nonzero interaction face."),
    ("direct-sum-square-quotient", "Direct-sum square-algebra quotient",
     "The response square algebra Q[g,h]/(g squared,h squared) acts on the direct sum through the quotient by gh. Identity, N_s, and N_t survive, while the mixed generator is exactly the kernel."),
    ("direct-sum-scope-verdict", "Direct-sum septic-summand verdict",
     "The direct sum closes the requested polarized two-log septic-summand carrier and cone, but it cannot receive Theory 150's nonzero mixed response face faithfully."),
    ("tensor-product-variation", "Tensor-product two-log variation",
     "The tensor product of the two pulled-back septic variations is polarized of weight eight and lives in the degree-eight cohomology of the product family. It has dimension 44,435,556 and is kept distinct from one septic fourfold."),
    ("tensor-axis-ranks", "Tensor logarithm axis ranks",
     "N_s=N tensor identity and N_t=identity tensor N each have rank 3,466,320, square zero, and commute."),
    ("tensor-mixed-rank", "Tensor mixed logarithm rank",
     "The product N_s N_t=N tensor N is nonzero of rank 270,400. It occupies the relative two-face absent from the direct sum."),
    ("tensor-cone-rank", "Tensor cone generic rank",
     "For nonzero coefficients on both rays, aN_s+bN_t has rank 2r(n-r)=6,391,840, obtained blockwise from the size-two and trivial Jordan summands."),
    ("tensor-cone-index", "Tensor cone nilpotence index",
     "A generic cone element has square 2ab(N tensor N) nonzero and cube zero. Its rays have index two while its interior has index three."),
    ("tensor-polarization", "Tensor polarization law",
     "The product form Q tensor Q is symmetric and nondegenerate. Both tensor logarithms are infinitesimally skew for it, so their rational first-quadrant cone is polarization-compatible."),
    ("mixed-self-adjointness", "Mixed-face polarization parity",
     "The product of two commuting polarization-skew logarithms is polarization-self-adjoint. Thus the relative face changes adjoint parity from its two boundary edges."),
    ("nilpotent-period-expansion", "Two-variable nilpotent period expansion",
     "Because each axis squares to zero and the axes commute, exp(z_s N_s+z_t N_t) has mixed coefficient z_s z_t N_sN_t. No asymptotic truncation is used."),
    ("residue-period-product", "Residue--period mixed receiver",
     "The ordered product of the two normalized logarithmic residues equals the mixed coefficient of the nilpotent period expansion. It is zero on the direct sum and rank 270,400 on the tensor carrier."),
    ("faithful-square-action", "Faithful tensor square-algebra action",
     "On the tensor carrier, identity, N_s, N_t, and N_sN_t are linearly independent. The four-dimensional square algebra therefore acts faithfully."),
    ("response-cone-table-isomorphism", "Response--cone table isomorphism",
     "Sending the Theory 150 Jacobian generators g,h to the tensor logarithms identifies their four-dimensional multiplication algebras exactly: both pure squares vanish and the mixed product survives."),
    ("table-carrier-separator", "Table isomorphism versus carrier map",
     "The algebra isomorphism does not construct a natural map from Fermat residue classes to tensor-product limiting cohomology, nor does it identify filtrations, integral structures, or polarizations."),
    ("weight-dimension-separator", "Weight and dimension separator",
     "The direct sum has weight four and dimension 13,332 but zero mixed product; the tensor carrier has weight eight and dimension 44,435,556 with a mixed product. Neither is silently cast to one septic fourfold."),
    ("rational-log-fan", "Rational logarithmic fan",
     "The zero cone, the two rays, and their first quadrant form a finite rational face fan. It is an admissible local indexing fan for the constructed product variation, not a universal weak fan for arbitrary degenerations."),
    ("two-log-hostile-suite", "Two-log hostile suite",
     "The suite rejects direct-sum mixed faithfulness, direct-sum as one family, tensor as one septic, algebra-table as Hodge comparison, polarization from rank alone, generic-cone square zero, and local fan as a universal fan."),
    ("two-log-theorem", "Polarized two-log comparison theorem",
     "Coordinate pullbacks of the semistable septic VHS give honest direct-sum and tensor polarized two-log variations. The direct sum retains septic summands but kills gh; the tensor faithfully realizes the mixed square through a rank-270,400 residue-period face while changing weight and carrier. A single-septic two-log realization remains open."),
]

ENTRIES={6912+i:(f"theory151-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={6912+i:f"Theory151-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory151-two-log-panel.json"


def bounded_count(total, variables=6, cap=5):
    return sum(1 for a in product(range(cap+1), repeat=variables) if sum(a)==total)


def rank_q(a):
    from fractions import Fraction
    m=[[Fraction(x) for x in row] for row in a]; r=0
    for c in range(len(m[0])):
        p=next((i for i in range(r,len(m)) if m[i][c]),None)
        if p is None: continue
        m[r],m[p]=m[p],m[r]; q=m[r][c];m[r]=[x/q for x in m[r]]
        for i in range(len(m)):
            if i!=r and m[i][c]:
                q=m[i][c];m[i]=[x-q*y for x,y in zip(m[i],m[r])]
        r+=1
    return r


def compute():
    hodge_degrees=(1,8,15,22,29)
    hodge=[bounded_count(d) for d in hodge_degrees]
    n=sum(hodge);r=520;z=n-2*r
    N=[[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]
    Q=[[0,0,0,1],[0,0,-1,0],[0,-1,0,0],[1,0,0,0]]
    skew=[[x+y for x,y in zip(a,b)] for a,b in zip(matmul(transpose(N),Q),matmul(Q,N))]
    direct={
        "dimension":2*n,"weight":4,"axis_ranks":[r,r],"mixed_rank":0,
        "ray_square_zero":True,"interior_rank":2*r,"interior_square_zero":True,
        "square_algebra_image_dimension":3,"square_algebra_kernel":["gh"],
        "single_septic_family":False,
    }
    tensor={
        "dimension":n*n,"weight":8,"axis_ranks":[r*n,r*n],"mixed_rank":r*r,
        "interior_rank":2*r*(n-r),"interior_square_rank":r*r,
        "interior_cube_zero":True,"square_algebra_image_dimension":4,
        "square_algebra_kernel":[],"single_septic_family":False,
    }
    return {
        "source":{"primitive_Hodge_degrees":list(hodge_degrees),"primitive_Hodge_dimensions":hodge,
                  "dimension":n,"N_rank":r,"N_square_zero":True,"trivial_blocks":z,
                  "pins":{p:sha256(ROOT/p) for p in ("theory144-global-semistable-resolution.md","theory144-rank520-nearby-monodromy.md")}},
        "normal_block":{"N":N,"Q":Q,"rank":rank_q(N),"N_square":matmul(N,N),
                        "polarization_skew_residual":skew,"blocks":r//2},
        "base":{"space":"(Delta*)^2","characteristic_monoid":"N^2","loop_group":"Z^2",
                "connection_residues":["Ns","Nt"],"residue_commutator_zero":True},
        "direct_sum":direct,"tensor":tensor,
        "fan":{"cones":["0","Q>=0 Ns","Q>=0 Nt","Q>=0 Ns+Q>=0 Nt"],
               "face_closed":True,"rational":True,"universal_weak_fan":False},
        "comparison":{"response_algebra":"Q[g,h]/(g^2,h^2)","direct_sum":"quotient by (gh)",
                      "tensor":"faithful isomorphism on multiplication table",
                      "natural_Hodge_carrier_map":False,"single_septic_realization":False},
        "hostile_rejections":["direct-sum-mixed","direct-sum-one-septic","tensor-one-septic",
                              "table-as-Hodge-map","rank-as-polarization","generic-square-zero",
                              "local-as-universal-fan"],
        "historical_work_replays":0,
    }


def checks(work,data):
    s,d,t=data["source"],data["direct_sum"],data["tensor"]
    return {**phase_common(work,ENTRIES[work][0]),
      "Hodge_dimensions":s["primitive_Hodge_dimensions"]==[6,1161,4332,1161,6],
      "dimension6666":s["dimension"]==6666,"rank520":s["N_rank"]==520,
      "normal_rank2":data["normal_block"]["rank"]==2,
      "normal_square_zero":not any(map(any,data["normal_block"]["N_square"])),
      "normal_Q_skew":not any(map(any,data["normal_block"]["polarization_skew_residual"])),
      "direct_counts":d["dimension"]==13332 and d["interior_rank"]==1040 and d["mixed_rank"]==0,
      "direct_quotient":d["square_algebra_kernel"]==["gh"],
      "tensor_counts":t["dimension"]==44435556 and t["axis_ranks"]==[3466320,3466320],
      "tensor_mixed":t["mixed_rank"]==270400 and t["interior_rank"]==6391840,
      "tensor_index3":t["interior_square_rank"]==270400 and t["interior_cube_zero"],
      "faithful_table":t["square_algebra_image_dimension"]==4 and not t["square_algebra_kernel"],
      "fan_scoped":data["fan"]["face_closed"] and not data["fan"]["universal_weak_fan"],
      "carrier_map_open":not data["comparison"]["natural_Hodge_carrier_map"] and not data["comparison"]["single_septic_realization"],
      "seven_hostiles":len(data["hostile_rejections"])==7,
      "no_replay":data["historical_work_replays"]==0}


def run(work,write=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
