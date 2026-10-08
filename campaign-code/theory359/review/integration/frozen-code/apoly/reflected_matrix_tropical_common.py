"""Exact helpers for Works 1682--1726.

The Work 1727 independent reconstruction must not import this module.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import permutations
from math import atan2, cos, hypot
from typing import Iterable, Sequence

Q = Fraction

ORIENTATIONS = {
    "chain-right": ((0, 1, "a"), (1, 2, "b")),
    "chain-left": ((1, 0, "a"), (2, 1, "b")),
    "fork-source": ((1, 0, "a"), (1, 2, "b")),
    "fork-sink": ((0, 1, "a"), (2, 1, "b")),
}


def zeros(rows: int, columns: int | None = None):
    columns = rows if columns is None else columns
    return [[0j for _ in range(columns)] for _ in range(rows)]


def incidence(edges, vertices=3):
    answer = [[0 for _ in edges] for _ in range(vertices)]
    for column, (tail, head, _label) in enumerate(edges):
        answer[tail][column] = -1
        answer[head][column] = 1
    return tuple(tuple(row) for row in answer)


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0]))) if matrix else ()


def matvec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix)


def matmul(left, right):
    if not left: return []
    if not right: return [[] for _ in left]
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))] for i in range(len(left))]


def adjoint(matrix):
    return [[complex(matrix[i][j]).conjugate() for i in range(len(matrix))] for j in range(len(matrix[0]))]


def madd(left, right, scale=1):
    return [[left[i][j] + scale * right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def arrow_matrix(tail: int, head: int, value: complex, vertices=3):
    answer = zeros(vertices); answer[tail][head] = complex(value); return answer


def commutator_star(matrix):
    star = adjoint(matrix)
    return madd(matmul(star, matrix), matmul(matrix, star), -1)


def matrix_sum(matrices, size=3):
    answer=zeros(size)
    for matrix in matrices: answer=madd(answer,matrix)
    return answer


def orientation_matrices(name: str, a: complex, b: complex):
    values={"a":a,"b":b}
    return tuple(arrow_matrix(t,h,values[label]) for t,h,label in ORIENTATIONS[name])


def source_curvature(name: str, a: complex, b: complex):
    return matrix_sum(tuple(commutator_star(m) for m in orientation_matrices(name,a,b)))


def flat_curvature(name: str, a: complex, b: complex):
    return commutator_star(matrix_sum(orientation_matrices(name,a,b)))


def cross_residual(name: str, a: complex, b: complex):
    return madd(flat_curvature(name,a,b),source_curvature(name,a,b),-1)


def diagonal(matrix):
    return tuple(matrix[i][i] for i in range(len(matrix)))


def trace(matrix):
    return sum(diagonal(matrix))


def determinant3(matrix):
    return sum(((-1)**j)*matrix[0][j]*(matrix[1][(j+1)%3]*matrix[2][(j+2)%3]-matrix[1][(j+2)%3]*matrix[2][(j+1)%3]) for j in range(3))


def characteristic_coefficients3(matrix):
    tr=trace(matrix); square=matmul(matrix,matrix); e2=(tr*tr-trace(square))/2; det=determinant3(matrix)
    return (1, -tr, e2, -det)


def frobenius_sq(matrix):
    return sum(abs(complex(entry))**2 for row in matrix for entry in row)


def clean_number(value, tolerance=1e-12):
    value=complex(value); r=0.0 if abs(value.real)<tolerance else value.real; i=0.0 if abs(value.imag)<tolerance else value.imag
    if i==0.0 and float(r).is_integer(): return int(r)
    return (r,i) if i else r


def matrix_json(matrix):
    return tuple(tuple(clean_number(entry) for entry in row) for row in matrix)


def permutation_matrix(order):
    answer=zeros(len(order))
    for i,j in enumerate(order): answer[i][j]=1
    return answer


def conjugate_by_permutation(matrix, order):
    p=permutation_matrix(order); return matmul(matmul(p,matrix),adjoint(p))


def matrix_close(left,right,tol=1e-10):
    return len(left)==len(right) and all(abs(left[i][j]-right[i][j])<=tol for i in range(len(left)) for j in range(len(left[0])))


def all_permutations3():
    return tuple(permutations(range(3)))


def weighted_initial(terms: Iterable[dict], weights: Sequence[int|Fraction]):
    normalized=[]
    for term in terms:
        exponents=tuple(int(x) for x in term["exponents"]); valuation=Q(term.get("valuation",0)); score=valuation+sum(Q(e)*Q(w) for e,w in zip(exponents,weights))
        normalized.append({**term,"exponents":exponents,"valuation":valuation,"score":score})
    minimum=min(row["score"] for row in normalized)
    return minimum,tuple(row for row in normalized if row["score"]==minimum)


def rank_q(matrix):
    if not matrix:return 0
    work=[[Q(x) for x in row] for row in matrix]; rank=0
    for column in range(len(work[0])):
        pivot=next((i for i in range(rank,len(work)) if work[i][column]),None)
        if pivot is None:continue
        work[rank],work[pivot]=work[pivot],work[rank]; q=work[rank][column];work[rank]=[x/q for x in work[rank]]
        for i in range(len(work)):
            if i!=rank and work[i][column]:
                q=work[i][column];work[i]=[x-q*y for x,y in zip(work[i],work[rank])]
        rank+=1
    return rank


def graphic_rank(vertices: int, edge_set, all_edges):
    chosen=[all_edges[i] for i in edge_set]
    return rank_q(incidence(tuple((u,v,str(i)) for i,(u,v) in enumerate(chosen)),vertices))


def incidence_state(B, beta, x: float, y: float):
    r = matvec(B, beta)
    theta = tuple(atan2(y, x + value) for value in r)
    gamma = tuple((x + value) / hypot(x + value, y) for value in r)
    mass = sum(hypot(x + value, y) for value in r)
    rates = matvec(transpose(B), theta)
    velocity = tuple(beta[i] * rates[i] for i in range(len(beta)))
    dgamma = matvec(transpose(B), gamma)
    mass_derivative = sum(beta[i] * rates[i] * dgamma[i] for i in range(len(beta)))
    return {"r": r, "theta": theta, "gamma": gamma, "mass": mass,
            "log_rates": rates, "velocity": velocity,
            "mass_derivative": mass_derivative}


def emit_artifact(identifier: str, archive_path: str, body: dict, checks: dict,
                  *, write: bool = False):
    """Seal, optionally write, and verify a deterministic campaign artifact."""
    from cotangent_ramification_common import (
        check_all, payload_bytes, root, seal_payload, sha256_bytes,
    )
    passed, failures = check_all(checks)
    data = seal_payload({
        "format_version": 1, "identifier": identifier.replace("/v1", "-evidence/v1"),
        **body, "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })
    raw = payload_bytes(data); target = root() / archive_path
    if write: target.write_bytes(raw)
    committed = target.exists() and target.read_bytes() == raw
    report = {
        "identifier": identifier, "archive_path": archive_path,
        "archive_sha256": sha256_bytes(raw), "checks": len(checks)+1,
        "passed": passed+int(committed), "failures": failures+int(not committed),
    }
    print(report)
    if report["failures"]: raise SystemExit(1)
    return data
