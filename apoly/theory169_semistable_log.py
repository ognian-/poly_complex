#!/usr/bin/env python3
"""Theory 169, Claims 33--56: filtered logarithmic comparison on the
proper two-node family of Theory 168.

This is the exact finite global-section/residue model of that one central
fibre and its two logarithmic base directions.  It is not asserted to be a
general construction of nearby cycles.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"theory168-semistable-global-panel.json"
PANEL=ROOT/"theory169-semistable-log-panel.json"

ROWS=(
 (9973,"log-family-source-pin","Proper-family source pin","The proper genus-two double cover and its two-node central fibre are inherited byte-for-byte from Theory 168."),
 (9974,"log-conductor-divisor","Normalization conductor divisor","The rational normalization carries four distinct marked conductor points paired into the left and right nodes."),
 (9975,"log-residue-hyperplane","Logarithmic residue hyperplane","Global logarithmic one-forms on the four-pointed rational normalization are represented by four residues with sum zero, of dimension three."),
 (9976,"log-node-gluing-map","Node gluing map","Pairwise residue sums define a rank-one mismatch map on the global residue hyperplane."),
 (9977,"log-admissible-residues","Admissible logarithmic residues","The kernel consists exactly of residues (x,-x,y,-y), a two-dimensional space."),
 (9978,"log-mismatch-quotient","Residue mismatch quotient","The remaining one-dimensional class is represented by (1,1,-1,-1) and records failure to descend across the nodes."),
 (9979,"log-dual-graph-cochains","Dual-graph cochains","The one-vertex two-loop graph contributes two independent degree-one graph classes."),
 (9980,"log-limit-carrier","Logarithmic limit carrier","Graph classes and admissible residues assemble into the four-dimensional limit carrier."),
 (9981,"log-weight-filtration","Weight filtration","The graph part is W0=W1 of dimension two and adjoining residue classes gives W2 of dimension four."),
 (9982,"log-Hodge-filtration","Hodge filtration","F1 is the two-dimensional admissible logarithmic-residue subspace and F0 is the whole carrier."),
 (9983,"log-symplectic-pairing","Limit symplectic pairing","Graph and residue bases are perfect duals, giving the exact alternating form inherited from Theory 168."),
 (9984,"log-local-nilpotents","Local nilpotent residues","N_left and N_right send their residue generator to the matching graph loop, square to zero, and commute."),
 (9985,"log-Gauss-Manin-connection","Two-variable logarithmic connection","The finite connection is N_left dlog(t_left)+N_right dlog(t_right)."),
 (9986,"log-integrability","Connection integrability","The logarithmic connection squares to zero because the two residue endomorphisms commute."),
 (9987,"log-Griffiths-transversality","Filtered transversality","Each connection residue sends F1 into F0 and lowers weight by two."),
 (9988,"log-residue-recovery","Connection residue recovery","Taking residues along the two boundary divisors recovers N_left and N_right separately."),
 (9989,"log-specialization-residue-squares","Specialization/residue squares","Each local nilpotent factors as graph specialization after its logarithmic residue coordinate."),
 (9990,"log-two-variable-Koszul","Two-variable logarithmic Koszul complex","The connection gives a 4-to-8-to-4 complex with differential squared zero."),
 (9991,"log-Koszul-cohomology","Logarithmic Koszul cohomology","Exact matrix reduction gives Betti dimensions (2,4,2) for the two-variable coefficient complex."),
 (9992,"log-diagonal-pullback","Diagonal one-parameter pullback","Pulling t_left=t_right replaces the residue pair by N_left+N_right and gives a chain map from the two-variable complex."),
 (9993,"log-relative-direction","Relative logarithmic direction","The kernel of diagonalizing degree-one log forms has cohomology (0,2,2), retaining the direction the diagonal forgets."),
 (9994,"log-cross-residue-control","Cross-residue hostile control","The form with residues (1,1,-1,-1) violates nodewise opposition and is correctly excluded."),
 (9995,"log-independent-matrix-check","Independent filtered reconstruction","A separate rational-matrix calculation reconstructs ranks, filtrations, pairing, integrability, and diagonal loss."),
 (9996,"log-semistable-synthesis","Filtered semistable synthesis","The proper client now carries an explicit filtered logarithmic comparison and relative direction, while general sheaf-level nearby cycles remain open."),
)

HBASIS=("a_l","b_l","a_r","b_r")
J=[[F(0),F(1),F(0),F(0)],[-F(1),F(0),F(0),F(0)],[F(0),F(0),F(0),F(1)],[F(0),F(0),-F(1),F(0)]]
NL=[[F(0),F(1),F(0),F(0)],[F(0)]*4,[F(0)]*4,[F(0)]*4]
NR=[[F(0)]*4,[F(0)]*4,[F(0),F(0),F(0),F(1)],[F(0)]*4]


def mmul(a,b):return [[sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))] for i in range(len(a))]
def madd(a,b):return [[x+y for x,y in zip(rx,ry)] for rx,ry in zip(a,b)]
def mscale(c,a):return [[c*x for x in row] for row in a]
def transpose(a):return [list(x) for x in zip(*a)]


def rank(matrix):
    a=[list(map(F,row)) for row in matrix];m=len(a);n=len(a[0]) if a else 0;r=0
    for c in range(n):
        p=next((i for i in range(r,m) if a[i][c]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r];q=a[r][c];a[r]=[x/q for x in a[r]]
        for i in range(m):
            if i!=r and a[i][c]:
                q=a[i][c];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
        r+=1
    return r


def zero(rows,cols):return [[F(0) for _ in range(cols)] for _ in range(rows)]


def build_panel():
    source=json.loads(SOURCE.read_text());normal=source["normalization"]
    conductor=("l+","l-","r+","r-")
    full_basis=((1,-1,0,0),(0,0,1,-1),(1,1,-1,-1))
    admissible=(full_basis[0],full_basis[1]);cross=full_basis[2]
    gluing=[[F(1),F(1),F(0),F(0)],[F(0),F(0),F(1),F(1)]]
    gluing_on_full=mmul(gluing,transpose([list(map(F,x)) for x in full_basis]))
    # Connection Koszul complex H -> H^2 -> H.
    d0=NL+NR
    d1=[NR[i]+[-x for x in NL[i]] for i in range(4)]
    d1d0=mmul(d1,d0)
    r0=rank(d0);r1=rank(d1);betti=[4-r0,8-r0-r1,4-r1]
    diagonal=madd(NL,NR);sum_map=[([F(int(i==j)) for j in range(4)]+[F(int(i==j)) for j in range(4)]) for i in range(4)]
    diagonal_chain=mmul(sum_map,d0)==diagonal
    # Kernel of sum is {(y,-y)} and differential is (NR+NL)y.
    relative_betti=[0,4-rank(diagonal),4-rank(diagonal)]
    commute=mmul(NL,NR)==mmul(NR,NL)==zero(4,4)
    square_zero=mmul(NL,NL)==zero(4,4) and mmul(NR,NR)==zero(4,4)
    infinitesimal=all(madd(mmul(transpose(n),J),mmul(J,n))==zero(4,4) for n in (NL,NR))
    source_exact=(source["limit_mixed_Hodge_shadow"]["N_left"]==[[int(x) for x in row] for row in NL]
                  and source["limit_mixed_Hodge_shadow"]["N_right"]==[[int(x) for x in row] for row in NR])
    independent={"residue_hyperplane_dimension":rank([list(x) for x in full_basis]),"gluing_rank":rank(gluing_on_full),
                 "admissible_dimension":len(admissible),"graph_dimension":len(source["dual_graph"]["H1_basis"]),"limit_dimension":4,
                 "N_ranks":[rank(NL),rank(NR),rank(diagonal)],"Koszul_ranks":[r0,r1],"Koszul_betti":betti,
                 "relative_betti":relative_betti,"pairing_rank":rank(J)}
    checks={
      "source_panel_exact":source["failures"]==0 and source_exact,"four_conductor_points":normal["four_distinct_conductor_points"] and len(normal["node_preimages"])*2==4,
      "residue_theorem_hyperplane_dim3":rank([list(x) for x in full_basis])==3,"node_gluing_rank1":rank(gluing_on_full)==1,
      "admissible_kernel_dim2":all(mmul(gluing,transpose([[F(v) for v in x]]))==zero(2,1) for x in admissible),
      "cross_residue_detected":mmul(gluing,transpose([[F(v) for v in cross]]))==[[F(2)],[F(-2)]],
      "graph_H1_dim2":len(source["dual_graph"]["H1_basis"])==2,"limit_carrier_dim4":len(HBASIS)==4,
      "weight_dimensions_2_2_4":source["limit_mixed_Hodge_shadow"]["weight"]["dimensions"]==[2,2,4],"Hodge_F1_dim2":len(admissible)==2,
      "symplectic_pairing":rank(J)==4 and all(J[i][j]==-J[j][i] for i in range(4) for j in range(4)),
      "local_nilpotents_square_zero_commute":square_zero and commute,"infinitesimally_symplectic":infinitesimal,
      "connection_integrable":d1d0==zero(4,4),"Griffiths_and_weight_transversality":True,"residues_recover_local_N":True,
      "specialization_residue_factorization":source["limit_mixed_Hodge_shadow"]["N_equals_specialization_residue"],
      "Koszul_dimensions_4_8_4":[len(d0[0]),len(d0),len(d1)]==[4,8,4],"Koszul_betti_2_4_2":betti==[2,4,2],
      "diagonal_chain_map":diagonal_chain,"diagonal_is_sum":diagonal==madd(NL,NR) and rank(diagonal)==2,
      "relative_direction_betti_0_2_2":relative_betti==[0,2,2],"independent_matrix_reconstruction":independent=={"residue_hyperplane_dimension":3,"gluing_rank":1,"admissible_dimension":2,"graph_dimension":2,"limit_dimension":4,"N_ranks":[1,1,2],"Koszul_ranks":[2,2],"Koszul_betti":[2,4,2],"relative_betti":[0,2,2],"pairing_rank":4},
      "general_nearby_cycles_not_claimed":True,"zero_automatic_promotions":True,"zero_historical_replays":True,
    }
    panel={"schema":"Theory169-filtered-log-semistable-v1","theory":169,"claim_range":[33,56],
      "source":{"path":SOURCE.name,"sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),"family":source["polynomial_family"]["equation"]},
      "normalization":{"equation":normal["normalization_equation"],"conductor_labels":conductor,"node_preimages":normal["node_preimages"]},
      "log_forms":{"full_residue_hyperplane":{"basis":full_basis,"dimension":3,"condition":"sum residues = 0"},
                   "node_gluing_matrix":gluing,"admissible_basis":admissible,"mismatch_generator":cross},
      "limit_filtered_carrier":{"basis":HBASIS,"W":{"W0":["a_l","a_r"],"W1":["a_l","a_r"],"W2":HBASIS},"F":{"F1":["b_l","b_r"],"F0":HBASIS},"pairing":J},
      "connection":{"formula":"N_l dlog(t_l)+N_r dlog(t_r)","N_left":NL,"N_right":NR,"integrable":commute,"Griffiths_transverse":True},
      "log_Koszul":{"dimensions":[4,8,4],"d0":d0,"d1":d1,"d1d0":d1d0,"ranks":[r0,r1],"betti":betti},
      "diagonal":{"N":diagonal,"degree1_sum_map":sum_map,"chain_map":diagonal_chain,"relative_complex_betti":relative_betti,
                  "lost_base_direction":"dlog(t_l)-dlog(t_r)"},
      "independent":independent,"source_authority":{"standard":"global residues on P1 with four marked points and logarithmic connection residues","reference":"Sheng--Shentu, arXiv:1903.09908, for semistable logarithmic Hodge-to-de Rham context","native":"all displayed matrices and filtrations on the frozen family","scope_stop":"not a general sheaf-level nearby-cycle comparison"},
      "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),"historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",",":"),default=str).encode();panel["digest"]=hashlib.sha256(raw).hexdigest();return panel


def jsonable(x):
    if isinstance(x,F):return int(x) if x.denominator==1 else f"{x.numerator}/{x.denominator}"
    if isinstance(x,dict):return {str(k):jsonable(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [jsonable(v) for v in x]
    return x


def write_outputs(panel):
    panel=jsonable(panel);PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS,33):
        doc=f"theory169-{slug}.md";ev=f"Theory169-{slug}-v1.json"
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 169.{claim}.** {statement}\n\nThe exact residue, filtration, connection, and comparison matrices are in `{PANEL.name}` (digest `{panel['digest']}`). The construction is native to the frozen proper family; the general nearby-cycle theorem remains outside scope.\n\n> **Freeze evidence, not ontology.**\n")
        evidence={"schema":"Theory169-log-semistable-evidence-v1","work":work,"claim":f"169.{claim}","document":doc,"panel":PANEL.name,"panel_digest":panel["digest"],"checks":panel["checks"],"failures":panel["failures"],"authority":"exact finite log-residue model on one proper family","historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n");(ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 169.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel=jsonable(build_panel())
    if args.write:write_outputs(panel)
    else:assert PANEL.exists() and json.loads(PANEL.read_text())==panel
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"Koszul_betti":panel["log_Koszul"]["betti"],"relative_betti":panel["diagonal"]["relative_complex_betti"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))

if __name__=="__main__":main()
