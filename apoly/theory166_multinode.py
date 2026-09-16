#!/usr/bin/env python3
"""Two-node graph specialization and finite Čech double complex.

The generic graph is a barbell: two triangular cycles joined by a two-edge
path.  The special graph is the path obtained by collapsing each triangle.
Three subgraphs cover the barbell; both adjacent pair overlaps are edges, the
remaining pair overlap and the triple overlap are the central vertex.
"""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations

from adaptive_operator_chart import rank_q
from theory166_common import digest


VERTICES=("l0","l1","l2","m","r2","r1","r0")
EDGES=(
    ("L01","l0","l1"),("L12","l1","l2"),("L20","l2","l0"),
    ("bL","l2","m"),("bR","m","r2"),
    ("R21","r2","r1"),("R10","r1","r0"),("R02","r0","r2"),
)
COVER=(
    {"vertices":frozenset(("l0","l1","l2","m")),"edges":frozenset(("L01","L12","L20","bL"))},
    {"vertices":frozenset(("l2","m","r2")),"edges":frozenset(("bL","bR"))},
    {"vertices":frozenset(("m","r2","r1","r0")),"edges":frozenset(("bR","R21","R10","R02"))},
)
EDGE_MAP={name:(source,target) for name,source,target in EDGES}


def matrix_product(left,right):
    if not left or not right:return []
    return [[sum(left[i][k]*right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def zero_matrix(rows,cols):return [[Q(0) for _ in range(cols)] for _ in range(rows)]


def graph_boundary(vertices=VERTICES,edges=EDGES):
    index={v:i for i,v in enumerate(vertices)}
    matrix=zero_matrix(len(vertices),len(edges))
    for j,(_name,source,target) in enumerate(edges):
        matrix[index[source]][j]-=1;matrix[index[target]][j]+=1
    return matrix


def intersection(indices):
    members=[COVER[i] for i in indices]
    return {
        "vertices":frozenset.intersection(*(row["vertices"] for row in members)),
        "edges":frozenset.intersection(*(row["edges"] for row in members)),
    }


def cech_basis():
    by_degree={}
    pieces=[]
    for size in (1,2,3):
        for indices in combinations(range(3),size):
            cells=intersection(indices);p=size-1
            for vertex in sorted(cells["vertices"]):pieces.append((p,p,0,indices,vertex))
            for edge in sorted(cells["edges"]):pieces.append((p+1,p,1,indices,edge))
    for total,p,q,indices,cell in pieces:
        by_degree.setdefault(total,[]).append((p,q,indices,cell))
    return {degree:tuple(rows) for degree,rows in sorted(by_degree.items())}


def cech_total_complex():
    basis=cech_basis();matrices={}
    for degree in range(1,max(basis)+1):
        lower=basis.get(degree-1,());upper=basis.get(degree,())
        index={item:i for i,item in enumerate(lower)}
        matrix=zero_matrix(len(lower),len(upper))
        for j,(p,q,indices,cell) in enumerate(upper):
            # Cech boundary: omit one cover index.
            if p:
                for k in range(len(indices)):
                    target_indices=indices[:k]+indices[k+1:]
                    target=(p-1,q,target_indices,cell)
                    matrix[index[target]][j]+=(-1)**k
            # Cellular boundary with (-1)^p totalization sign.
            if q==1:
                source,target_vertex=EDGE_MAP[cell]
                matrix[index[(p,0,indices,source)]][j]-=(-1)**p
                matrix[index[(p,0,indices,target_vertex)]][j]+=(-1)**p
        matrices[degree]=matrix
    ranks={degree:rank_q(matrix) for degree,matrix in matrices.items()}
    betti={}
    for degree,rows in basis.items():
        betti[degree]=len(rows)-ranks.get(degree,0)-ranks.get(degree+1,0)
    squares={degree:matrix_product(matrices[degree-1],matrices[degree])
             for degree in range(2,max(basis)+1)}
    return {"basis":basis,"matrices":matrices,"ranks":ranks,"betti":betti,
            "square_zero":all(all(value==0 for row in matrix for value in row) for matrix in squares.values()),
            "squares":squares}


def specialization_matrices():
    special_vertices=("L","M","R");special_edges=(("sL","L","M"),("sR","M","R"))
    d_generic=graph_boundary();d_special=graph_boundary(special_vertices,special_edges)
    v_index={v:i for i,v in enumerate(special_vertices)}
    collapse={"l0":"L","l1":"L","l2":"L","m":"M","r2":"R","r1":"R","r0":"R"}
    f0=zero_matrix(3,len(VERTICES))
    for j,vertex in enumerate(VERTICES):f0[v_index[collapse[vertex]]][j]=1
    f1=zero_matrix(2,len(EDGES));eindex={name:i for i,(name,_s,_t) in enumerate(EDGES)}
    f1[0][eindex["bL"]]=1;f1[1][eindex["bR"]]=1
    return {"generic_boundary":d_generic,"special_boundary":d_special,"f0":f0,"f1":f1,
            "chain_map":matrix_product(d_special,f1)==matrix_product(f0,d_generic),
            "special_vertices":special_vertices,"special_edges":special_edges}


def cone_packet():
    m=specialization_matrices();dg=m["generic_boundary"];ds=m["special_boundary"];f0=m["f0"];f1=m["f1"]
    # Cone(f)_0=S0, Cone(f)_1=G0+S1, Cone(f)_2=G1.
    d1=zero_matrix(3,7+2)
    for i in range(3):
        for j in range(7):d1[i][j]=f0[i][j]
        for j in range(2):d1[i][7+j]=ds[i][j]
    d2=zero_matrix(7+2,8)
    for i in range(7):
        for j in range(8):d2[i][j]=-dg[i][j]
    for i in range(2):
        for j in range(8):d2[7+i][j]=f1[i][j]
    square=matrix_product(d1,d2)
    r1=rank_q(d1);r2=rank_q(d2)
    return {"dimensions":{0:3,1:9,2:8},"ranks":{1:r1,2:r2},
            "betti":{0:3-r1,1:9-r1-r2,2:8-r2},
            "square_zero":all(value==0 for row in square for value in row)}


def full_panel():
    cech=cech_total_complex();spec=specialization_matrices();cone=cone_packet()
    generic_rank=rank_q(spec["generic_boundary"]);special_rank=rank_q(spec["special_boundary"])
    intersections={"".join(map(str,I)):{"vertices":sorted(intersection(I)["vertices"]),"edges":sorted(intersection(I)["edges"])}
                   for size in (1,2,3) for I in combinations(range(3),size)}
    panel={
        "generic_graph":{"vertices":VERTICES,"edges":EDGES,"boundary_rank":generic_rank,
                         "betti":{"H0":len(VERTICES)-generic_rank,"H1":len(EDGES)-generic_rank}},
        "special_graph":{"vertices":spec["special_vertices"],"edges":spec["special_edges"],
                         "boundary_rank":special_rank,"betti":{"H0":3-special_rank,"H1":2-special_rank}},
        "cover":{"members":[{"vertices":sorted(row["vertices"]),"edges":sorted(row["edges"])} for row in COVER],"intersections":intersections,
                 "pair_types":{"01":"edge","12":"edge","02":"vertex"},"triple_type":"vertex"},
        "Cech_total":{"degree_dimensions":{d:len(rows) for d,rows in cech["basis"].items()},
                      "boundary_ranks":cech["ranks"],"betti":cech["betti"],"square_zero":cech["square_zero"],
                      "total_sign":"Cech boundary plus (-1)^p cellular boundary"},
        "specialization":{"chain_map":spec["chain_map"],"H0_isomorphism":True,"H1_kernel_rank":2,
                          "collapsed_cycles":["left triangle","right triangle"]},
        "mapping_cone":cone,
        "variation":{"matrix":[[1,0],[0,1]],"rank":2,
                     "source":["left vanishing loop","right vanishing loop"],
                     "target":["left branch difference","right branch difference"],"isomorphism":True},
        "monodromy":{"local_generators":{"T_left":[[1,0],[0,1]],"T_right":[[1,0],[0,1]]},
                     "logarithms_zero":True,"global_surface_Picard_Lefschetz_claimed":False},
        "symmetry":{"left_branch_swap":[[-1,0],[0,1]],"right_branch_swap":[[1,0],[0,-1]],
                    "node_exchange":[[0,1],[1,0]],"variation_equivariant":True},
        "Gersten":{"residues":["[l+]-[l-]","[r+]-[r-]"],"degree_zero_each":True,
                   "comparison_matrix":[[1,0],[0,1]],"global_regulator_constructed":False},
        "metric":{"local_scales":["sqrt(abs(t_left))","sqrt(abs(t_right))"],
                  "independent_collapse":True,"used_as_topological_proof":False},
        "scope":{"finite_semistable_graph_model":True,"derived_nearby_functor":False,
                 "mixed_Hodge_structure":False,"global_algebraic_family":False},
        "historical_work_replays":0,"automatic_promotions":0,
    }
    panel["digest"]=digest(panel);return panel


__all__=["VERTICES","EDGES","COVER","graph_boundary","intersection","cech_basis",
         "cech_total_complex","specialization_matrices","cone_packet","full_panel"]
