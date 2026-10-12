"""Exact geometry of the existing fixed-metric Work2 sector minimizers.

This consumes a pinned previously verified receiver. It does not identify
cochain points with native geometric vertices or recompute the old optimizer.
"""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from math import factorial
import gzip
import json
import time

from sage.all import QQ, matrix, vector

ROOT = Path(__file__).resolve().parents[3]
SOURCE = "campaign-code/theory386/integral-history/work2-metric-v1.json.gz"
OUTPUT = Path(__file__).with_name("work2-cayley-menger-v1.json.gz")


def strings(M):
    return [[str(x) for x in row] for row in M.rows()]


def gram(D, vertices):
    base, *rest = vertices
    return matrix(QQ, [[(D[base, i]+D[base, j]-D[i, j])/2
                        for j in rest] for i in rest])


def cayley(D, vertices):
    n = len(vertices)
    C = matrix(QQ, n+1)
    for i in range(n):
        C[0, i+1] = C[i+1, 0] = 1
        for j in range(n):
            C[i+1, j+1] = D[vertices[i], vertices[j]]
    k = n-1
    return (-1)**(k+1)*C.det()/(2**k*factorial(k)**2)


def main():
    started = time.time()
    raw = (ROOT/SOURCE).read_bytes()
    source = json.loads(gzip.decompress(raw))
    p = source["points"][0]
    assert (p["a"], p["b"], p["weight_denominator"]) == ("9/20", "23/50", 5)
    entries = p["entire_sector_metric_minima"]
    assert len(entries) == 24
    U = matrix(QQ, [list(map(QQ, row["scaled_minimizer"])) for row in entries])
    assert U.dimensions() == (24, 324)
    norms = vector(QQ, [row*row for row in U.rows()])
    assert list(norms) == [QQ(row["energy"]) for row in entries]
    assert min(norms) == QQ(p["best_metric_energy"])
    winner = [i for i, value in enumerate(norms) if value == min(norms)]
    assert len(winner) == 1
    products = U*U.transpose()
    D = matrix(QQ, [[norms[i]+norms[j]-2*products[i,j]
                    for j in range(24)] for i in range(24)])
    E = matrix(QQ, [U.row(i)-U.row(0) for i in range(1,24)])
    G = E*E.transpose()
    assert G == gram(D, list(range(24)))
    row_indices = list(E.transpose().pivots())
    rank = len(row_indices)
    principal = G.matrix_from_rows_and_columns(row_indices, row_indices)
    determinant = principal.det()
    assert determinant > 0
    basis = E.matrix_from_rows(row_indices)
    # Retain an exact spanning certificate; a rank declaration alone is weaker.
    coeff = E*basis.transpose()*principal.inverse()
    assert coeff*basis == E
    print("exact distances/rank", rank, "winner", winner, flush=True)
    triangles = []
    for vertices in combinations(range(24), 3):
        g = gram(D, vertices)
        v = g.det()/4
        assert v >= 0 and cayley(D, vertices) == v
        triangles.append({"vertices": list(vertices), "volume_squared": str(v)})
    print("all triangle checks", len(triangles), flush=True)
    # All tetrahedra through the declared winner and vertices 0..7; no full
    # 24-choose-4 census is implied by this retained deterministic slice.
    tetra_vertices = sorted({tuple(sorted((winner[0], *t)))
                             for t in combinations(range(8), 3)
                             if winner[0] not in t})
    tetrahedra = []
    for vertices in tetra_vertices:
        g = gram(D, vertices)
        v = g.det()/36
        assert v >= 0 and cayley(D, vertices) == v
        tetrahedra.append({"vertices": list(vertices), "volume_squared": str(v)})
    # Exact scalar rescaling and a nonorthogonal change of coordinates on
    # an actual independent edge span: the metric must transform too.
    k = min(3, rank)
    H = principal[:k,:k]
    T = matrix.identity(QQ,k)
    if k > 1:
        T[0,1] = 2
    transported = T.transpose()*H*T
    assert transported.det() == T.det()**2*H.det()
    assert (4*H).det() == 4**k*H.det()
    # Schur factorization consumes the actual receiver Gram, not a lab form.
    if k >= 2:
        V = H[:1,:1]
        C = H[:1,1:]
        effective = H[1:,1:]-C.transpose()*V.inverse()*C
        assert H.det() == V.det()*effective.det()
        schur = {"vertical":strings(V),"coupling":strings(C),
                 "effective":strings(effective),"determinant":str(H.det())}
    else:
        schur = None
    payload = {
        "schema":"Theory387Work2CayleyMenger-v1", "automatic_promotions":0,
        "authority":"exact computational candidate; independent review and root adjudication pending",
        "source":{"path":SOURCE,"bytes":len(raw),"sha256":sha256(raw).hexdigest()},
        "parameters":{"a":p["a"],"b":p["b"],"weight_denominator":5},
        "metric":"Q=diag(w_i^-2); u_i=r_i/w_i; D_ab=sum_i(u_ai-u_bi)^2",
        "point_count":24,"ambient_cochain_dimension":324,
        "sector_markings":[row["integer_periods"] for row in entries],
        "unique_energy_winner":winner[0],"squared_distances":strings(D),
        "affine_rank":rank,"edge_basis_rows":row_indices,
        "independent_gram_determinant":str(determinant),
        "all_edge_span_coefficients":strings(coeff),
        "triangles":triangles,"tetrahedra":tetrahedra,
        "degenerate_triangles":sum(QQ(t["volume_squared"])==0 for t in triangles),
        "degenerate_tetrahedra":sum(QQ(t["volume_squared"])==0 for t in tetrahedra),
        "actual_span_schur":schur,
        "nonclaims":["No native geometric subcomplex realization.",
                     "No phase transition classification from a single fibre.",
                     "No canonical gauge quotient or metric-independent invariant.",
                     "No omitted-sector search; completeness is a pinned predecessor input."],
        "elapsed_seconds":time.time()-started,
    }
    OUTPUT.write_bytes(gzip.compress(json.dumps(payload,sort_keys=True).encode(),mtime=0))
    print(json.dumps({k:payload[k] for k in ["point_count","affine_rank","unique_energy_winner","degenerate_triangles","degenerate_tetrahedra","elapsed_seconds"]}),flush=True)


if __name__ == "__main__":
    main()
