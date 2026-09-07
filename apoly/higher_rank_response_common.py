"""Exact small-matrix helpers for Works 1745--1758."""
from __future__ import annotations
from fractions import Fraction as Q
from reflected_matrix_tropical_common import rank_q


def zeros(n,m=None):
    m=n if m is None else m
    return [[Q(0) for _ in range(m)] for _ in range(n)]


def adjoint(A):
    return [[A[i][j].conjugate() if hasattr(A[i][j],"conjugate") else A[i][j]
             for i in range(len(A))] for j in range(len(A[0]))]


def mm(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def add(A,B,scale=1):
    return [[A[i][j]+scale*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def comm(A,B): return add(mm(A,B),mm(B,A),-1)


def outer_row(row):
    return mm(adjoint([list(row)]),[list(row)])


def inner_rows(a,b):
    return sum(x.conjugate()*y if hasattr(x,"conjugate") else x*y for x,y in zip(a,b))


def embed_source_arrow(row, endpoint):
    """Rows 1,2 are the 2D source; endpoints are columns 0 or 3."""
    R=zeros(4)
    R[1][endpoint]=row[0];R[2][endpoint]=row[1]
    return R


def star_curvature(R): return add(mm(adjoint(R),R),mm(R,adjoint(R)),-1)


def source_flat_curvatures(a,b):
    Ra=embed_source_arrow(a,0);Rb=embed_source_arrow(b,3)
    source=add(star_curvature(Ra),star_curvature(Rb))
    T=add(Ra,Rb);flat=star_curvature(T)
    return source,flat,add(flat,source,-1)


def trace(A): return sum(A[i][i] for i in range(len(A)))


def frobenius_sq(A):
    return sum((x.conjugate()*x if hasattr(x,"conjugate") else x*x)
               for row in A for x in row)


def det2(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def char2(A): return (Q(1),-trace(A),det2(A))


def qjson(A): return tuple(tuple(x for x in row) for row in A)


def matrix_rank(A): return rank_q(A)


def gram_pair(a,b): return outer_row(a),outer_row(b)


def stacked_rank(a,b): return matrix_rank((tuple(a),tuple(b)))


def kernel_vector(row): return (-row[1],row[0])


def norm_sq(row): return inner_rows(row,row)


def projector_from_row(row):
    n=norm_sq(row)
    if n==0:return None
    return [[x/n for x in r] for r in outer_row(row)]


def projector_from_column(column):
    n=norm_sq(column)
    if n==0:return None
    C=[[x] for x in column]
    return [[x/n for x in r] for r in mm(C,adjoint(C))]
