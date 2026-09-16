#!/usr/bin/env python3
"""Sparse exact matrices and verified atlas sidecars for Theory 164."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path

from adaptive_operator_chart import (
    AtlasOperatorChartDecoder, BoundarySidecar, OperatorChart,
    add as dense_add, matmul as dense_matmul, rank_q, trace_power, transpose,
)
from persistent_federated_atlas import PersistentFederatedAtlas
from theory164_isotypic import nullspace


@dataclass(frozen=True)
class SparseMatrixQ:
    nrows: int
    ncols: int
    entries: tuple[tuple[int, int, Q], ...]

    def __post_init__(self):
        if self.nrows < 0 or self.ncols < 0:
            raise ValueError("negative sparse shape")
        clean = {}
        for i,j,value in self.entries:
            if not (0 <= i < self.nrows and 0 <= j < self.ncols):
                raise ValueError("sparse index outside shape")
            value=Q(value)
            if value: clean[(i,j)] = clean.get((i,j),Q(0))+value
        object.__setattr__(self,"entries",tuple((i,j,v) for (i,j),v in sorted(clean.items()) if v))

    @classmethod
    def from_dense(cls,matrix,ncols=None):
        nrows=len(matrix)
        cols=len(matrix[0]) if matrix else int(ncols or 0)
        if any(len(row)!=cols for row in matrix): raise ValueError("ragged matrix")
        return cls(nrows,cols,tuple((i,j,Q(value)) for i,row in enumerate(matrix)
                                    for j,value in enumerate(row) if Q(value)))

    @classmethod
    def zero(cls,nrows,ncols): return cls(nrows,ncols,())

    def to_dense(self):
        out=[[Q(0) for _ in range(self.ncols)] for _ in range(self.nrows)]
        for i,j,value in self.entries: out[i][j]=value
        return out

    def transpose(self):
        return SparseMatrixQ(self.ncols,self.nrows,tuple((j,i,v) for i,j,v in self.entries))

    def add(self,other):
        if (self.nrows,self.ncols)!=(other.nrows,other.ncols): raise ValueError("shape mismatch")
        return SparseMatrixQ(self.nrows,self.ncols,self.entries+other.entries)

    def matmul(self,other):
        if self.ncols!=other.nrows: raise ValueError("shape mismatch")
        right={}
        for i,j,v in other.entries:right.setdefault(i,[]).append((j,v))
        out={}
        for i,k,a in self.entries:
            for j,b in right.get(k,()):out[(i,j)]=out.get((i,j),Q(0))+a*b
        return SparseMatrixQ(self.nrows,other.ncols,tuple((i,j,v) for (i,j),v in out.items()))

    def matvec(self,vector):
        if len(vector)!=self.ncols:raise ValueError("vector shape mismatch")
        out=[Q(0)]*self.nrows
        for i,j,v in self.entries:out[i]+=v*Q(vector[j])
        return out

    def rank(self):
        rows={}
        for i,j,v in self.entries:rows.setdefault(i,{})[j]=v
        pivot_rows=[]
        for col in range(self.ncols):
            chosen=next((i for i in sorted(rows) if i not in pivot_rows and rows[i].get(col,Q(0))),None)
            if chosen is None:continue
            row=rows[chosen];scale=row[col]
            row={j:v/scale for j,v in row.items() if v}
            rows[chosen]=row
            for i,other in list(rows.items()):
                if i==chosen or not other.get(col,Q(0)):continue
                factor=other[col]
                merged=dict(other)
                for j,v in row.items():merged[j]=merged.get(j,Q(0))-factor*v
                rows[i]={j:v for j,v in merged.items() if v}
            pivot_rows.append(chosen)
        return len(pivot_rows)

    def trace(self):
        if self.nrows!=self.ncols:raise ValueError("trace needs square matrix")
        return sum(v for i,j,v in self.entries if i==j)

    def power(self,exponent):
        if self.nrows!=self.ncols:raise ValueError("power needs square matrix")
        result=SparseMatrixQ(self.nrows,self.ncols,tuple((i,i,Q(1)) for i in range(self.nrows)))
        for _ in range(exponent):result=result.matmul(self)
        return result

    def symmetric(self): return self==self.transpose()

    def row_abs_sums(self):
        out=[Q(0)]*self.nrows
        for i,_j,v in self.entries:out[i]+=abs(v)
        return tuple(out)


def sparse_boundary(chart:OperatorChart,degree:int):
    dense,lower,upper,authority=chart.boundary_matrix(degree)
    return SparseMatrixQ.from_dense(dense,ncols=len(upper)),lower,upper,authority


def sparse_hodge(chart:OperatorChart,degree:int):
    dimension=len(chart.cells_at(degree))
    lap=SparseMatrixQ.zero(dimension,dimension)
    if degree>0:
        b,*_=sparse_boundary(chart,degree);lap=lap.add(b.transpose().matmul(b))
    if degree<chart.max_degree:
        b,*_=sparse_boundary(chart,degree+1);lap=lap.add(b.matmul(b.transpose()))
    return lap


def psd_row_sum_certificate(matrix:SparseMatrixQ):
    if not matrix.symmetric():raise ValueError("certificate requires symmetric matrix")
    upper=max(matrix.row_abs_sums(),default=Q(0))
    return {"interval":(Q(0),upper),"reason":"Hodge construction is a sum of B^T B and B B^T; absolute row sum bounds the top eigenvalue"}


def rayleigh_residual_certificate(matrix:SparseMatrixQ,vector):
    if not matrix.symmetric():raise ValueError("certificate requires symmetric matrix")
    vector=tuple(map(Q,vector));norm2=sum(v*v for v in vector)
    if not norm2:raise ValueError("zero test vector")
    av=matrix.matvec(vector);lam=sum(v*w for v,w in zip(vector,av))/norm2
    residual=tuple(w-lam*v for v,w in zip(vector,av))
    radius2=sum(v*v for v in residual)/norm2
    return {"rayleigh":lam,"residual_squared_over_norm":radius2,
            "conclusion":"some real eigenvalue lambda satisfies (lambda-rayleigh)^2 <= residual_squared_over_norm"}


def _signed_cycle(atlas,higher_id):
    higher=atlas.load(atlas.handle(higher_id));edge_ids=tuple(map(str,higher.get("incidence",())))
    edges=[]
    for edge_id in edge_ids:
        pointer=atlas.handle(edge_id)
        if pointer.collection!="edges":return {"higher":higher_id,"reason":"non-edge-incidence","kernel_dimension":0}
        edge=atlas.load(pointer)
        if "source" not in edge or "target" not in edge:return {"higher":higher_id,"reason":"edge-without-endpoints","kernel_dimension":0}
        edges.append(edge)
    nodes=sorted({str(edge["source"]) for edge in edges}|{str(edge["target"]) for edge in edges})
    index={node:i for i,node in enumerate(nodes)}
    boundary=[[Q(0) for _ in edges] for _ in nodes]
    for j,edge in enumerate(edges):
        boundary[index[str(edge["source"])]][j]-=1
        boundary[index[str(edge["target"])]][j]+=1
    kernel=nullspace(boundary);dimension=len(kernel[0]) if kernel and kernel[0] else 0
    vector=None
    for column in range(dimension):
        candidate=[kernel[i][column] for i in range(len(edges))]
        if all(candidate):vector=candidate;break
    if vector:
        first=next(value for value in vector if value)
        vector=[value/first for value in vector]
    return {"higher":higher_id,"name":higher.get("name"),"edge_ids":edge_ids,
            "nodes":nodes,"boundary_matrix":boundary,"kernel_dimension":dimension,
            "full_support_cycle":tuple(vector) if vector else None,
            "coefficients":{edge_id:value for edge_id,value in zip(edge_ids,vector or ()) if value}}


def atlas_sidecar_census(root:Path,manifest:str):
    atlas=PersistentFederatedAtlas(root,manifest)
    try:
        cycles={identifier:_signed_cycle(atlas,identifier) for identifier in ("h01","dH01")}
        rejected=_signed_cycle(atlas,"t163-h-phase-rank-calculus")
        payload={"source":"Theory164 exact endpoint-cycle reconstruction","entries":{
            identifier:{"boundary":row["coefficients"],"verified":True,
                        "authority":"reconstructed-from-canonical-atlas-edge-endpoints",
                        "address":f"native-atlas:{identifier}"}
            for identifier,row in cycles.items()}}
        sidecar=BoundarySidecar.from_dict(payload)
        payload["source_digest"]=sidecar.source_digest
        chart=AtlasOperatorChartDecoder(atlas).decode(
            "Theory164-two-native-atlas-squares",tuple(cycles),sidecar)
        return {"manifest":manifest,"atlas_root":atlas.root_digest,"cycles":cycles,
                "rejected_phase_star":rejected,"sidecar":payload,
                "chart":{"cells":len(chart.cells),"authority":chart.operator_authority(),
                         "boundary_square_failures":list(chart.boundary_square_failures())},
                "payloads_copied":0}
    finally:atlas.connection.close()


def dense_sparse_crosscheck(chart:OperatorChart):
    rows=[]
    for degree in range(chart.max_degree+1):
        lap=sparse_hodge(chart,degree);dense=lap.to_dense()
        rows.append({"degree":degree,"shape":[lap.nrows,lap.ncols],"nnz":len(lap.entries),
                     "dense_slots":lap.nrows*lap.ncols,"rank_sparse":lap.rank(),
                     "rank_dense":rank_q(dense),
                     "traces_sparse":[lap.power(k).trace() for k in range(1,4)],
                     "traces_dense":[trace_power(dense,k) for k in range(1,4)],
                     "certificate":psd_row_sum_certificate(lap),
                     "rayleigh":rayleigh_residual_certificate(lap,[1]+[0]*(lap.ncols-1)) if lap.ncols else None})
    return {"chart":chart.name,"rows":rows,"all_exact":all(r["rank_sparse"]==r["rank_dense"] and r["traces_sparse"]==r["traces_dense"] for r in rows)}


__all__=["SparseMatrixQ","sparse_boundary","sparse_hodge","psd_row_sum_certificate","rayleigh_residual_certificate","atlas_sidecar_census","dense_sparse_crosscheck"]
