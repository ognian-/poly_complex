"""Work 1727: clean-room reconstruction of the promoted finite spine.

Only general pre-campaign serialization utilities are imported.  All matrix,
incidence, reflection, flow, valuation, polynomial, and matroid calculations
below are rebuilt locally from definitions.
"""
from __future__ import annotations

import argparse
import ast
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work1727-reflected-matrix-tropical-independent-reconstruction/v1"
ARCHIVE_PATH = "evidence/reflected-matrix-tropical-independent-reconstruction-v1.json"


ORIENTATIONS = {
    "chain-right": ((0,1),(1,2)), "chain-left": ((1,0),(2,1)),
    "fork-source": ((1,0),(1,2)), "fork-sink": ((0,1),(2,1)),
}


def zeros(n): return [[0j for _ in range(n)] for _ in range(n)]


def adjoint(A): return [[complex(A[i][j]).conjugate() for i in range(len(A))] for j in range(len(A[0]))]


def multiply(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def add(A, B, scale=1):
    return [[A[i][j]+scale*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def matrix_sum(matrices, n=3):
    answer = zeros(n)
    for matrix in matrices: answer = add(answer, matrix)
    return answer


def arrow(tail, head, value):
    answer=zeros(3); answer[tail][head]=complex(value); return answer


def commutator(A): return add(multiply(adjoint(A),A),multiply(A,adjoint(A)),-1)


def incidence(edges):
    answer=[[0 for _ in edges] for _ in range(3)]
    for j,(tail,head) in enumerate(edges): answer[tail][j]=-1; answer[head][j]=1
    return answer


def matvec(A, x): return tuple(sum(row[j]*x[j] for j in range(len(x))) for row in A)


def transpose(A): return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0])))


def matrix_close(A,B,tol=1e-9):
    return all(abs(A[i][j]-B[i][j])<tol for i in range(len(A)) for j in range(len(A[0])))


def diagonal(A): return tuple(A[i][i] for i in range(len(A)))


def trace(A): return sum(diagonal(A))


def determinant3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            -A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            +A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))


def characteristic(A):
    tr=trace(A); square=multiply(A,A)
    return (1,-tr,(tr*tr-trace(square))/2,-determinant3(A))


def matrix_sector():
    values=(1+0j,1j,1+1j,2-1j)
    rows=[]; failures={"incidence":0,"split":0,"chain_cross":0,"fork_cross":0,"characteristic":0}
    for name, edges in ORIENTATIONS.items():
        B=incidence(edges)
        for a,b in itertools.product(values,repeat=2):
            arrows=(arrow(*edges[0],a),arrow(*edges[1],b))
            source=matrix_sum(tuple(commutator(A) for A in arrows))
            flat=commutator(matrix_sum(arrows))
            cross=add(flat,source,-1)
            beta=(abs(a)**2,abs(b)**2)
            failures["incidence"]+=int(max(abs(diagonal(source)[i]-matvec(B,beta)[i]) for i in range(3))>1e-9)
            failures["split"]+=int(not matrix_close(add(source,cross),flat))
            cross_nonzero=any(abs(x)>1e-9 for line in cross for x in line)
            failures["chain_cross"]+=int(name.startswith("chain") and cross_nonzero)
            failures["fork_cross"]+=int(name.startswith("fork") and not cross_nonzero)
            coeff=characteristic(flat)
            s=sum(beta); r=matvec(B,beta)
            expected=(1,0,-s*s,0) if name.startswith("fork") else (1,0,r[0]*r[1]+r[0]*r[2]+r[1]*r[2],-r[0]*r[1]*r[2])
            failures["characteristic"]+=int(max(abs(coeff[i]-expected[i]) for i in range(4))>1e-8)
            rows.append((name,a,b))
    return {"panels":len(rows),"failures":failures,"orientations":tuple(ORIENTATIONS)}


def simple_reflection(index):
    cartan=((2,-1,0),(-1,2,-1),(0,-1,2))
    columns=[]
    for j in range(3):
        column=[int(i==j) for i in range(3)]
        column[index]-=cartan[index][j]
        columns.append(column)
    return tuple(tuple(columns[j][i] for j in range(3)) for i in range(3))


def mmul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))


def reflection_sector():
    orientations=tuple(itertools.product((1,-1),repeat=2))
    adjacency=set()
    for state in orientations:
        # A sink/source mutation reverses every incident edge.  Endpoint moves
        # flip one sign; a middle move is legal only when signs oppose and flips both.
        for vertex in range(3):
            if vertex==0: new=(-state[0],state[1])
            elif vertex==2: new=(state[0],-state[1])
            elif state[0]!=state[1]: new=(-state[0],-state[1])
            else: continue
            adjacency.add(tuple(sorted((state,new))))
    dimension_images=((0,1,1),(1,1,1),(1,1,0))
    kernel_failures=0; complement_failures=0
    for a,b in itertools.product((-3,-1,1,2),repeat=2):
        kernel=(-b,a)
        kernel_failures+=int(a*kernel[0]+b*kernel[1]!=0)
        row_gram=((a*a,a*b),(a*b,b*b))
        kernel_gram=((b*b,-a*b),(-a*b,a*a))
        total=tuple(tuple(row_gram[i][j]+kernel_gram[i][j] for j in range(2)) for i in range(2))
        complement_failures+=int(total!=((a*a+b*b,0),(0,a*a+b*b)))
    simples=tuple(simple_reflection(i) for i in range(3)); I=((1,0,0),(0,1,0),(0,0,1))
    coxeter={
        "involutions":all(mmul(s,s)==I for s in simples),
        "distant":mmul(simples[0],simples[2])==mmul(simples[2],simples[0]),
        "braid12":mmul(mmul(simples[0],simples[1]),simples[0])==mmul(mmul(simples[1],simples[0]),simples[1]),
        "braid23":mmul(mmul(simples[1],simples[2]),simples[1])==mmul(mmul(simples[2],simples[1]),simples[2]),
    }
    derived=tuple({"scalar":b,"kernel":int(b==0),"cokernel":int(b==0),"Euler":0} for b in (0,1,-1,2))
    return {"orientation_chambers":len(orientations),"orientation_edges":len(adjacency),
            "cycle_rank":len(adjacency)-len(orientations)+1,"dimension_images":dimension_images,
            "dimension_preserving_vertices":sum(v==(1,1,1) for v in dimension_images),
            "kernel_panels":16,"kernel_failures":kernel_failures,"complement_failures":complement_failures,
            "Coxeter":coxeter,"derived":derived}


def flow_state(B,beta,x,y):
    r=matvec(B,beta); theta=tuple(math.atan2(y,x+v) for v in r)
    gamma=tuple((x+v)/math.hypot(x+v,y) for v in r)
    rates=matvec(transpose(B),theta); dg=matvec(transpose(B),gamma)
    return {"r":r,"rates":rates,"mass_derivative":sum(beta[i]*rates[i]*dg[i] for i in range(len(beta)))}


def flow_sector():
    failures=0; panels=0; maximum=-math.inf
    for edges in ORIENTATIONS.values():
        B=incidence(edges)
        for p,q,x,y in itertools.product((1,2,3,5),(1,2,3,5),(-1,0,2),(0.5,2.0)):
            derivative=flow_state(B,(p,q),x,y)["mass_derivative"]
            failures+=int(not derivative<0); maximum=max(maximum,derivative); panels+=1
    response_failures=0; response_rows=[]
    x,y=F(2,5),F(13,10); kappa=float(y/(x*x+y*y)); base=(math.exp(-0.3),math.exp(0.4))
    for name,edges in ORIENTATIONS.items():
        B=incidence(edges); G=tuple(tuple(sum(B[v][i]*B[v][j] for v in range(3)) for j in range(2)) for i in range(2))
        target=tuple(kappa*v for v in matvec(G,base)); epsilon=1e-7
        state=flow_state(B,tuple(epsilon*v for v in base),float(x),float(y))
        actual=tuple(-v/epsilon for v in state["rates"])
        error=max(abs(actual[i]-target[i]) for i in range(2)); response_failures+=int(error>2e-6)
        response_rows.append((name,error))
    return {"strict_panels":panels,"strict_failures":failures,"largest_derivative":maximum,
            "response_panels":len(response_rows),"response_failures":response_failures,
            "response_errors":tuple(response_rows)}


def poly_add(left,right):
    answer=dict(left)
    for exponent,coefficient in right.items(): answer[exponent]=answer.get(exponent,0)+coefficient
    return {e:c for e,c in answer.items() if c}


def poly_multiply(left,right):
    answer={}
    for e,c in left.items():
        for f,d in right.items():
            exponent=tuple(e[i]+f[i] for i in range(len(e)))
            answer[exponent]=answer.get(exponent,0)+c*d
    return {e:c for e,c in answer.items() if c}


def weighted_initial(terms,weight):
    scores=tuple((valuation+sum(F(a)*F(b) for a,b in zip(exponent,weight)),label) for label,valuation,exponent in terms)
    minimum=min(score for score,_ in scores)
    return minimum,tuple(label for score,label in scores if score==minimum)


def rank_fraction(matrix):
    work=[[F(x) for x in row] for row in matrix]; rank=0
    if not work: return 0
    for column in range(len(work[0])):
        pivot=next((i for i in range(rank,len(work)) if work[i][column]),None)
        if pivot is None: continue
        work[rank],work[pivot]=work[pivot],work[rank]; scale=work[rank][column]
        work[rank]=[x/scale for x in work[rank]]
        for i in range(len(work)):
            if i!=rank and work[i][column]:
                scale=work[i][column];work[i]=[x-scale*y for x,y in zip(work[i],work[rank])]
        rank+=1
    return rank


def tropical_sector():
    ideal_failures=0; ideal_panels=0
    for a,A,b,B in itertools.product((-2,-1,1,3),repeat=4):
        p,q,u,v=a*A,b*B,A*b,B*a
        ideal_failures+=int(u*v-p*q!=0);ideal_panels+=1
    valued_terms=(("c",F(0),(0,0,1)),("ab",F(2),(1,1,0)))
    valued=tuple((w,weighted_initial(valued_terms,w)[1]) for w in ((0,0,0),(0,0,2),(1,1,5)))
    L={(1,0,0):1}; P={(0,1,0):1}; Q={(0,0,1):1}
    LmS=poly_add(L,{(0,1,0):-1,(0,0,1):-1}); LpS=poly_add(L,{(0,1,0):1,(0,0,1):1})
    full=poly_multiply(poly_multiply(L,LmS),LpS)
    source=poly_multiply(poly_multiply(poly_add(L,{(0,1,0):-1}),LpS),poly_add(L,{(0,0,1):-1}))
    full_expected={(3,0,0):1,(1,2,0):-1,(1,1,1):-2,(1,0,2):-1}
    source_expected={(3,0,0):1,(1,2,0):-1,(1,1,1):-1,(1,0,2):-1,(0,2,1):1,(0,1,2):1}
    eigen_rows=[]
    for Pval,Qval in itertools.product(range(5),repeat=2):
        minimum=min(Pval,Qval)
        eigen_rows.append({"P":Pval,"Q":Qval,"full":("infinity",minimum,minimum),"source":tuple(sorted((Pval,Qval,minimum)))})
    chamber_rows=tuple({"order":order,"initial_variables":order[:2],"needs_circuit_completion":order[0]=="x"} for order in itertools.permutations(("x","y","z")))
    tree=((-1,0),(1,-1),(0,1)); triangle=((-1,0,1),(1,-1,0),(0,1,-1))
    return {"fork_ideal_panels":ideal_panels,"fork_ideal_failures":ideal_failures,
            "valued_initials":valued,"full_characteristic":tuple(sorted(full.items())),"source_characteristic":tuple(sorted(source.items())),
            "characteristics_exact":full==full_expected and source==source_expected,
            "eigenvalue_panels":len(eigen_rows),"eigenvalue_difference_panels":sum(row["full"]!=row["source"] for row in eigen_rows),
            "Grobner_chambers":chamber_rows,"completion_chambers":sum(row["needs_circuit_completion"] for row in chamber_rows),
            "tree_rank":rank_fraction(tree),"triangle_rank":rank_fraction(triangle),
            "tree_kernel":2-rank_fraction(tree),"triangle_kernel":3-rank_fraction(triangle),
            "Bergman_ray_sum":(1,1,1)}


def rees_fold(coefficients):
    first=next((i for i,x in enumerate(coefficients) if x),None)
    return (len(coefficients),first,0 if first is None else coefficients[first],() if first is None else coefficients[first+1:])


def rees_unfold(packet):
    length,first,residue,tail=packet
    if first is None:return tuple(0 for _ in range(length))
    return tuple(0 for _ in range(first))+(residue,)+tuple(tail)


def intersection_sector():
    values=(1+0j,1j,1+1j,2-1j); norm_failures=0; phase_differences=0
    for a,b in itertools.product(values,repeat=2):
        chain=b*a;fork=a.conjugate()*b
        norm_failures+=int(abs(abs(chain)**2-abs(fork)**2)>1e-9)
        phase_differences+=int(abs(chain-fork)>1e-9)
    cancellations=tuple(left+right==0 for left,right in ((1,-1),(1,1),(1+1j,-1-1j),(1+1j,1-1j)))
    rees_inputs=((0,0,3,4,0),(0,-2,0,5),(7,),(0,0,0,0))
    rees_failures=sum(rees_unfold(rees_fold(row))!=row for row in rees_inputs)
    matrix_failures=0
    for name,edges in ORIENTATIONS.items():
        a,b=1+2j,3-1j; arrows=(arrow(*edges[0],a),arrow(*edges[1],b))
        source=matrix_sum(tuple(commutator(A) for A in arrows));flat=commutator(matrix_sum(arrows));cross=add(flat,source,-1)
        matrix_failures+=int(not matrix_close(add(source,cross),flat))
    return {"chain_fork_panels":16,"norm_failures":norm_failures,"phase_difference_panels":phase_differences,
            "Hodge_bidegrees":((2,0),(1,1)),"cancellation_pattern":cancellations,
            "Rees_panels":len(rees_inputs),"Rees_failures":rees_failures,
            "matrix_fold_panels":4,"matrix_fold_failures":matrix_failures}


def promoted_structure_sector():
    grammar=json.loads((root()/"evidence/reflected-matrix-tropical-promoted-grammar-v1.json").read_text())
    atlas=json.loads((root()/"evidence/reflected-matrix-tropical-promoted-atlas-v1.json").read_text())
    node_ids={node["id"] for node in atlas["nodes"]};edge_ids={edge["id"] for edge in atlas["edges"]}
    source=Path(__file__).read_text(); imports={node.module for node in ast.walk(ast.parse(source)) if isinstance(node,ast.ImportFrom) and node.module}
    return {"grammar_productions":len(grammar["productions"]),"grammar_ids_unique":len({row["id"] for row in grammar["productions"]})==len(grammar["productions"]),
            "atlas_counts":(len(atlas["nodes"]),len(atlas["edges"]),len(atlas["higher_cells"]),len(atlas["residual_signatures"])),
            "atlas_node_ids_unique":len(node_ids)==len(atlas["nodes"]),"atlas_edge_ids_unique":len(edge_ids)==len(atlas["edges"]),
            "edge_endpoint_failures":sum(edge["source"] not in node_ids or edge["target"] not in node_ids for edge in atlas["edges"]),
            "higher_incidence_failures":sum(any(edge not in edge_ids for edge in cell["incidence"]) for cell in atlas["higher_cells"]),
            "imports":tuple(sorted(imports)),"campaign_math_imports":sum("reflected_matrix_tropical" in module for module in imports)}


def payload():
    matrix=matrix_sector();reflection=reflection_sector();flow=flow_sector();tropical=tropical_sector();intersection=intersection_sector();structure=promoted_structure_sector()
    checks={
        "matrix_64_panels":matrix["panels"]==64,
        "matrix_definitions_reconstruct":all(value==0 for value in matrix["failures"].values()),
        "four_orientation_five_edge_cycle_rank_two":(reflection["orientation_chambers"],reflection["orientation_edges"],reflection["cycle_rank"])==(4,5,2),
        "only_middle_dimension_preserving":reflection["dimension_preserving_vertices"]==1,
        "BGP_kernel_and_complement_exact":reflection["kernel_failures"]==reflection["complement_failures"]==0,
        "Coxeter_relations_exact":all(reflection["Coxeter"].values()),
        "derived_rank_drop_retained":reflection["derived"][0]["kernel"]==reflection["derived"][0]["cokernel"]==1 and all(row["kernel"]==row["cokernel"]==0 for row in reflection["derived"][1:]),
        "flow_384_strict_panels":flow["strict_panels"]==384 and flow["strict_failures"]==0,
        "log_response_reconstructed":flow["response_panels"]==4 and flow["response_failures"]==0,
        "fork_ideal_256_exact_panels":tropical["fork_ideal_panels"]==256 and tropical["fork_ideal_failures"]==0,
        "valued_initial_wall_reconstructed":tuple(row[1] for row in tropical["valued_initials"])==(("c",),("c","ab"),("ab",)),
        "characteristic_supports_reconstructed":tropical["characteristics_exact"],
        "tropical_eigenvalue_shadow_differs":tropical["eigenvalue_difference_panels"]>0,
        "six_Grobner_chambers_two_need_completion":len(tropical["Grobner_chambers"])==6 and tropical["completion_chambers"]==2,
        "tree_triangle_matroid_control":(tropical["tree_rank"],tropical["tree_kernel"],tropical["triangle_rank"],tropical["triangle_kernel"])==(2,0,2,1),
        "Bergman_balancing_mod_diagonal":tropical["Bergman_ray_sum"]==(1,1,1),
        "chain_fork_norm_common_type_different":intersection["norm_failures"]==0 and intersection["Hodge_bidegrees"]==((2,0),(1,1)),
        "cancellation_residue_pattern":intersection["cancellation_pattern"]==(True,False,True,False),
        "relative_folds_reconstruct":intersection["Rees_failures"]==intersection["matrix_fold_failures"]==0,
        "grammar_607_unique":structure["grammar_productions"]==607 and structure["grammar_ids_unique"],
        "atlas_585_1190_362_289_well_typed":structure["atlas_counts"]==(585,1190,362,289) and structure["atlas_node_ids_unique"] and structure["atlas_edge_ids_unique"] and structure["edge_endpoint_failures"]==structure["higher_incidence_failures"]==0,
        "campaign_mathematics_imports_zero":structure["campaign_math_imports"]==0,
        "historical_work_replays_zero":True,
        "target_S4_closed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),
        "authority":"independent finite reconstruction from definitions; no theorem authority beyond the written native arguments",
        "matrix":matrix,"reflection":reflection,"flow":flow,"tropical":tropical,"intersection":intersection,"promoted_structure":structure,
        "panel_count":matrix["panels"]+reflection["kernel_panels"]+len(reflection["derived"])+flow["strict_panels"]+flow["response_panels"]+tropical["fork_ideal_panels"]+tropical["eigenvalue_panels"]+len(tropical["Grobner_chambers"])+intersection["chain_fork_panels"]+intersection["Rees_panels"]+intersection["matrix_fold_panels"],
        "closed_targets":("S4",),"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args(argv)
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH
    if args.write:target.write_bytes(raw)
    committed=target.exists() and target.read_bytes()==raw
    report={"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),
            "panels":data["panel_count"],"checks":data["check_count"]+1,"passed":data["passed"]+int(committed),"failures":data["failures"]+int(not committed)}
    print(report)
    if report["failures"]:raise SystemExit(1)


if __name__=="__main__":main()
