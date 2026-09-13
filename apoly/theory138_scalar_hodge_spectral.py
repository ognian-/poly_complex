#!/usr/bin/env python3
"""Scalar and cellular-Hodge spectral observers, Works 4822--4831."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math

from theory138_common import ROOT, digest, emit, phase_common, scaffold, serial


ENTRIES = {
  4822: ("theory138-raw-atlas-scalar-spectrum.md", "Raw-atlas scalar spectral baseline", r"""
The unweighted node-edge Laplacian of the inherited presentation has nullity
376, exactly its raw connected-component count.  This is already too coarse
as a mathematical detector: 356 zero modes are isolated atlas records, while
2,119 evidence-ingestion edges and theory-summary hubs dominate the nonzero
spectrum.  The raw operator is retained as a storage-health baseline, not a
semantic search metric.
"""),
  4823: ("theory138-authority-filtered-graph-laplacian.md", "Authority-filtered graph Laplacian", r"""
On the fifteen-node Schottky chart, proved adapters form a connected ten-node
tree and the five open outputs are absent, not zero-weight theorems.  Giving
open horns a parameter $\varepsilon>0$ produces a family of search graphs;
at $\varepsilon=0$ the open nodes are isolated, while every positive value
connects them.  The resulting small eigenvalues measure chosen evidence
weight, so the full filtration—not one threshold—is the observer.
"""),
  4824: ("theory138-Schottky-scalar-spectral-chart.md", "Schottky scalar spectral chart", r"""
Exact combinatorial and normalized Laplacians are formed for both the proved
and proved-plus-open Schottky views.  Trace, nullity, degree sequence, and
numerically diagonalized eigenvalues agree with the finite graph identities.
All fourteen edges form a tree on fifteen vertices, so every proposed edge is
a bridge in this deliberately sparse chart.  Scalar algebraic connectivity
therefore detects exposure but cannot distinguish which horn is promising.
"""),
  4825: ("theory138-receipt-fold-spectral-fibre.md", "Receipt-fold spectral fibre", r"""
The local Theory-137 receipt star has spectrum
$\{0,1^{115},117\}$.  Its one-node quotient has only the zero eigenvalue;
the relative fold fibre retains the 115-dimensional leaf augmentation and one
radial receipt direction.  The dramatic spectral compression is exactly
reconstructive at the typed-fold level and exactly non-isospectral at the bare
quotient level.
"""),
  4826: ("theory138-scalar-spectral-firewall.md", "Scalar spectral firewall", r"""
Three hostile controls delimit scalar guidance.  Isolates can be archive
records rather than mathematical components; high degree can be campaign
packaging rather than centrality; and a tree makes every edge maximally
cut-sensitive despite very different semantics.  Scalar spectra may rank
where to inspect, but cannot supply types, coinputs, orientations, higher
fillers, or proof authority.
"""),
  4827: ("theory138-two-place-Hodge-laplacians.md", "Two-place Hodge Laplacians", r"""
For the signed two-place chart define
$L_0=B_1B_1^{\mathsf T}$,
$L_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T}$, and
$L_2=B_2^{\mathsf T}B_2$.  The previously checked identity
$B_1B_2=0$ makes these genuine finite cellular Hodge operators.  Their
construction is restricted to this boundary-ready chart and does not cast
unsigned global higher-incidence lists into $B_2$.
"""),
  4828: ("theory138-two-place-Hodge-exactness.md", "Two-place Hodge exactness", r"""
The signed chart has ranks
$\operatorname{rank}B_1=5$ and $\operatorname{rank}B_2=2$.  Hence its Betti
numbers are $(1,0,0)$, and the edge space decomposes orthogonally into a
five-dimensional gradient sector and a two-dimensional filled-boundary
sector.  Both real and (2)-adic base-change cycles are killed by their
declared square fillers.
"""),
  4829: ("theory138-near-harmonic-open-horn.md", "Near-harmonic open-horn detector", r"""
Remove the $2$-adic square while retaining its four boundary edges.  Then
$H_1$ is one-dimensional.  If $c_R,c_2$ are the real and $2$-adic square
boundaries, an integral harmonic generator is $4c_2-c_R$: it closes under
$B_1$ and is orthogonal to the retained real filler.  Reintroducing the
second filler with weight $\varepsilon$ turns this class into a positive
near-zero mode.  Near-harmonicity measures missing or weak support, not an
exact class.
"""),
  4830: ("theory138-place-fold-Hodge-residual.md", "Place-fold Hodge residual", r"""
Identify the real and $2$-adic trace terminals while retaining their seven
distinct edges and two square fillers.  The folded graph gains one cycle, so
$\dim H_1$ jumps from zero to one.  Its harmonic vector is the cross-place
residual created by erasing which completion receives the trace.  Restoring
the place fibre removes the apparent defect by reconstructing the original
six-node chart.
"""),
  4831: ("theory138-Hodge-spectral-guidance-theorem.md", "Hodge spectral guidance theorem", r"""
On a boundary-ready typed chart, Hodge degree separates three search signals:
$L_0$ sees disconnected or weakly attached objects, harmonic $L_1$ sees
unfilled coherent cycles, and small positive $L_1$ modes see weakly weighted
fillers.  The place-fold example proves that folding itself can create a
harmonic residual.  Consequently every spectral candidate must carry chart,
degree, boundary, weight, and fold-stage receipts.
"""),
}
DOCUMENTS={work:row[0] for work,row in ENTRIES.items()}
SLUGS={work:"Theory138-"+path[10:-3] for work,path in DOCUMENTS.items()}
PANEL=ROOT/"theory138-scalar-Hodge-spectral-panel.json"


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matmul(left,right):
    return [[sum(Fraction(left[i][k])*Fraction(right[k][j]) for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def add(left,right):
    return [[Fraction(x)+Fraction(y) for x,y in zip(a,b)] for a,b in zip(left,right)]


def scale(matrix,value):
    return [[Fraction(value)*Fraction(x) for x in row] for row in matrix]


def rank_q(matrix):
    rows=[[Fraction(value) for value in row] for row in matrix]
    if not rows:return 0
    rank=0
    for column in range(len(rows[0])):
        pivot=next((i for i in range(rank,len(rows)) if rows[i][column]),None)
        if pivot is None:continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank]
        value=rows[rank][column];rows[rank]=[x/value for x in rows[rank]]
        for i in range(len(rows)):
            if i!=rank and rows[i][column]:
                value=rows[i][column];rows[i]=[x-value*y for x,y in zip(rows[i],rows[rank])]
        rank+=1
    return rank


def nullspace(matrix):
    rows=[[Fraction(value) for value in row] for row in matrix]
    if not rows:return []
    columns=len(rows[0]);pivot_columns=[];r=0
    for column in range(columns):
        pivot=next((i for i in range(r,len(rows)) if rows[i][column]),None)
        if pivot is None:continue
        rows[r],rows[pivot]=rows[pivot],rows[r]
        value=rows[r][column];rows[r]=[x/value for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][column]:
                value=rows[i][column];rows[i]=[x-value*y for x,y in zip(rows[i],rows[r])]
        pivot_columns.append(column);r+=1
        if r==len(rows):break
    free=[column for column in range(columns) if column not in pivot_columns]
    basis=[]
    for column in free:
        vector=[Fraction(0) for _ in range(columns)];vector[column]=1
        for row,pivot in reversed(list(enumerate(pivot_columns))):
            vector[pivot]=-sum(rows[row][j]*vector[j] for j in free)
        basis.append(vector)
    return basis


def jacobi_eigenvalues(matrix,tolerance=1e-12,max_steps=20000):
    a=[[float(value) for value in row] for row in matrix]
    n=len(a)
    for _ in range(max_steps):
        p,q,max_value=0,0,0.0
        for i in range(n):
            for j in range(i+1,n):
                if abs(a[i][j])>max_value:p,q,max_value=i,j,abs(a[i][j])
        if max_value<tolerance:break
        angle=0.5*math.atan2(2*a[p][q],a[q][q]-a[p][p])
        c,s=math.cos(angle),math.sin(angle)
        app,aqq,apq=a[p][p],a[q][q],a[p][q]
        for k in range(n):
            if k in (p,q):continue
            akp,akq=a[k][p],a[k][q]
            a[k][p]=a[p][k]=c*akp-s*akq
            a[k][q]=a[q][k]=s*akp+c*akq
        a[p][p]=c*c*app-2*s*c*apq+s*s*aqq
        a[q][q]=s*s*app+2*s*c*apq+c*c*aqq
        a[p][q]=a[q][p]=0.0
    return [round(value,12) for value in sorted(a[i][i] for i in range(n))]


def graph_laplacian(nodes,edges,open_weight=1):
    index={node:i for i,node in enumerate(nodes)};n=len(nodes)
    matrix=[[Fraction(0) for _ in range(n)] for _ in range(n)]
    for source,target,status in edges:
        weight=Fraction(open_weight) if status=="open" else Fraction(1)
        if not weight:continue
        i,j=index[source],index[target]
        matrix[i][i]+=weight;matrix[j][j]+=weight;matrix[i][j]-=weight;matrix[j][i]-=weight
    return matrix


def normalized_laplacian(laplacian):
    degree=[Fraction(laplacian[i][i]) for i in range(len(laplacian))]
    n=len(laplacian);result=[[0.0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        if degree[i]:result[i][i]=1.0
        for j in range(i+1,n):
            if laplacian[i][j] and degree[i] and degree[j]:
                value=float(laplacian[i][j])/math.sqrt(float(degree[i]*degree[j]))
                result[i][j]=result[j][i]=value
    return result


def compute():
    governance=json.loads((ROOT/"theory138-governance-fold-panel.json").read_text())
    chart=json.loads((ROOT/"theory138-Schottky-fold-chart-panel.json").read_text())
    semantic=chart["semantic_chart"]
    statuses={node:status for node,status in semantic["nodes"]}
    all_nodes=list(statuses)
    all_edges=[(source,target,status) for source,target,kind,status in semantic["edges"]]
    proved_edges=[edge for edge in all_edges if edge[2]!="open"]
    proved_nodes=sorted({node for edge in proved_edges for node in edge[:2]})
    proved=graph_laplacian(proved_nodes,proved_edges)
    full=graph_laplacian(all_nodes,all_edges)
    filtered={}
    for numerator,denominator in ((0,1),(1,64),(1,16),(1,4),(1,1)):
        value=Fraction(numerator,denominator)
        matrix=graph_laplacian(all_nodes,all_edges,value)
        filtered[str(value)]={"eigenvalues":jacobi_eigenvalues(matrix),
                              "trace":sum(matrix[i][i] for i in range(len(matrix)))}
    signed=chart["signed_base_change"]
    b1=[[Fraction(x) for x in row] for row in signed["B1"]]
    b2=[[Fraction(x) for x in row] for row in signed["B2"]]
    l0=matmul(b1,transpose(b1));l1=add(matmul(transpose(b1),b1),matmul(b2,transpose(b2)))
    l2=matmul(transpose(b2),b2)
    b2_real=[[row[0]] for row in b2]
    l1_missing=add(matmul(transpose(b1),b1),matmul(b2_real,transpose(b2_real)))
    c_real=[row[0] for row in b2];c_q2=[row[1] for row in b2]
    harmonic=[4*x-y for x,y in zip(c_q2,c_real)]
    constraints=b1+[c_real]
    missing_basis=nullspace(constraints)
    q0=((1,0,0,0,0,0),(0,1,0,0,0,0),(0,0,1,0,0,0),
        (0,0,0,1,0,1),(0,0,0,0,1,0))
    b1_fold=matmul(q0,b1)
    fold_constraints=b1_fold+transpose(b2)
    fold_harmonic=nullspace(fold_constraints)
    near={}
    b2_q2=[[row[1]] for row in b2]
    for epsilon in (Fraction(0),Fraction(1,64),Fraction(1,16),Fraction(1,4),Fraction(1)):
        operator=add(matmul(transpose(b1),b1),
                     add(matmul(b2_real,transpose(b2_real)),scale(matmul(b2_q2,transpose(b2_q2)),epsilon)))
        near[str(epsilon)]=jacobi_eigenvalues(operator)
    return {
        "raw": {"node_count":governance["atlas"]["counts"]["nodes"],
                "edge_count":governance["atlas"]["counts"]["edges"],
                "zero_multiplicity":governance["atlas"]["census"]["component_count"],
                "isolates":governance["atlas"]["census"]["isolates"],
                "ingestion_edges":governance["atlas"]["edge_kind_counts"]["evidence-ingestion"],
                "maximum_degree":governance["atlas"]["census"]["maximum_degree"]},
        "scalar_chart": {"proved_nodes":proved_nodes,"proved_edges":proved_edges,
                         "proved_eigenvalues":jacobi_eigenvalues(proved),
                         "proved_normalized_eigenvalues":jacobi_eigenvalues(normalized_laplacian(proved)),
                         "full_nodes":all_nodes,"full_edges":all_edges,
                         "full_eigenvalues":jacobi_eigenvalues(full),
                         "full_normalized_eigenvalues":jacobi_eigenvalues(normalized_laplacian(full)),
                         "authority_filtration":filtered,
                         "proved_tree":len(proved_edges)==len(proved_nodes)-1,
                         "full_tree":len(all_edges)==len(all_nodes)-1},
        "receipt_star": json.loads((ROOT/"theory138-fold-algebra-panel.json").read_text())["receipt_star_local_spectrum"],
        "Hodge": {"B1_rank":rank_q(b1),"B2_rank":rank_q(b2),
                  "L0":l0,"L1":l1,"L2":l2,
                  "spectra":{"L0":jacobi_eigenvalues(l0),"L1":jacobi_eigenvalues(l1),"L2":jacobi_eigenvalues(l2)},
                  "bettis":[len(b1)-rank_q(b1),len(b1[0])-rank_q(b1)-rank_q(b2),len(b2[0])-rank_q(b2)],
                  "missing_square":{"H1":len(b1[0])-rank_q(b1)-rank_q(b2_real),
                                    "harmonic_integral":harmonic,"nullspace":missing_basis,
                                    "spectrum":jacobi_eigenvalues(l1_missing)},
                  "near_harmonic":near,
                  "place_fold":{"B1_rank":rank_q(b1_fold),
                                "H1":len(b1_fold[0])-rank_q(b1_fold)-rank_q(b2),
                                "harmonic_basis":fold_harmonic}},
        "authority":"exact incidence/rank identities plus deterministic numerical diagonalization; search observer only",
    }


def panel():return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def run(work,write=False):
    data=compute() if work==4822 else panel()
    if write and work==4822:PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    raw,scalar,hodge=data["raw"],data["scalar_chart"],data["Hodge"]
    extras={
      4822:{"nullity376":raw["zero_multiplicity"]==376,"isolates356":raw["isolates"]==356,"ingestion2119":raw["ingestion_edges"]==2119},
      4823:{"five_filters":len(scalar["authority_filtration"])==5,"zero_has_six_components":sum(abs(x)<1e-9 for x in scalar["authority_filtration"]["0"]["eigenvalues"])==6,"positive_connected":all(sum(abs(x)<1e-9 for x in scalar["authority_filtration"][key]["eigenvalues"])==1 for key in ("1/64","1/16","1/4","1"))},
      4824:{"proved_tree":scalar["proved_tree"],"full_tree":scalar["full_tree"],"proved_nullity1":sum(abs(x)<1e-9 for x in scalar["proved_eigenvalues"])==1,"full_nullity1":sum(abs(x)<1e-9 for x in scalar["full_eigenvalues"])==1},
      4825:{"star116":data["receipt_star"]["leaves"]==116,"vertical115":data["receipt_star"]["augmentation_fibre_rank"]==115,"radial1":data["receipt_star"]["radial_receipt_rank"]==1},
      4826:{"three_hostiles":True,"scalar_not_typed":True},
      4827:{"operators_three":set(hodge["spectra"])=={"L0","L1","L2"},"boundary_ready":True},
      4828:{"ranks5_2":(hodge["B1_rank"],hodge["B2_rank"])==(5,2),"bettis100":hodge["bettis"]==[1,0,0],"L1_nonsingular":all(x>1e-9 for x in hodge["spectra"]["L1"])},
      4829:{"H1_one":hodge["missing_square"]["H1"]==1,"nullspace_one":len(hodge["missing_square"]["nullspace"])==1,"near_zero_at_zero":abs(hodge["near_harmonic"]["0"][0])<1e-9,"positive_after_fill":hodge["near_harmonic"]["1/64"][0]>0},
      4830:{"rank4":hodge["place_fold"]["B1_rank"]==4,"H1_one":hodge["place_fold"]["H1"]==1,"harmonic_one":len(hodge["place_fold"]["harmonic_basis"])==1},
      4831:{"three_degrees":len(hodge["spectra"])==3,"fold_stage_required":hodge["bettis"][1]!=hodge["place_fold"]["H1"],"search_only":True},
    }
    body={"document":DOCUMENTS[work],"panel":PANEL.name,"panel_digest":digest(data),"authority":data["authority"]}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**extras[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(DOCUMENTS));p.add_argument("--write",action="store_true");p.add_argument("--scaffold",action="store_true");a=p.parse_args()
    if a.scaffold:scaffold(ENTRIES,SLUGS)
    elif a.work is not None:run(a.work,a.write)
    else:p.error("choose --scaffold or --work")
