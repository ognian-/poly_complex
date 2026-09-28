"""Independent Fano-table reconstruction of Theory315's law spectrum.

Does not import the producer, its table, or its receipts to build operators.
Only the final comparison reads the candidate receipt.
"""
from itertools import combinations, product
from pathlib import Path
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
FANO = ((1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6),
        (2, 5, 7), (3, 4, 7), (3, 6, 5))
TABLE = {(0, i): (i, 1) for i in range(8)}
TABLE.update({(i, 0): (i, 1) for i in range(8)})
TABLE.update({(i, i): (0, -1) for i in range(1, 8)})
for a, b, c in FANO:
    for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
        TABLE[x, y] = (z, 1)
        TABLE[y, x] = (z, -1)
assert len(TABLE) == 64


def unit(i):
    return s.eye(8)[:, i]


def multiply(a, b):
    out = s.zeros(8, 1)
    for i, j in product(range(8), repeat=2):
        k, sign = TABLE[i, j]
        out[k] += sign*a[i]*b[j]
    return out


def flat(M):
    return s.Matrix([M[i, j] for i, j in product(range(8), repeat=2)])


def unflat(v):
    return s.Matrix(8, 8, list(v))


def reconstruct():
    basis = tuple(unit(i) for i in range(8))
    columns = []
    for u, v in product(range(8), repeat=2):
        D = s.zeros(8)
        D[u, v] = 1
        column = []
        for i, j in product(range(8), repeat=2):
            defect = D*multiply(basis[i], basis[j])
            defect -= multiply(D*basis[i], basis[j])+multiply(basis[i], D*basis[j])
            column.extend(defect)
        columns.append(s.Matrix(column))
    L = s.Matrix.hstack(*columns)
    G = L.T*L
    # Reconstruct spectral blocks geometrically, not by asking for eigenvalues.
    A = s.zeros(8)
    A[0, 0] = 1
    B = s.diag(0, *([1]*7))
    S = s.Matrix.hstack(flat(A), flat(B))
    trivial = (S.T*S).inv()*S.T*G*S
    assert G*S == S*trivial
    triple_blocks = []
    triple_spaces = []
    J_matrices = []
    for i in range(1, 8):
        U, V, J = s.zeros(8), s.zeros(8), s.zeros(8)
        U[i, 0] = 1
        V[0, i] = 1
        for j in range(1, 8):
            k, sign = TABLE[i, j]
            if k:
                J[k, j] = sign
        T = s.Matrix.hstack(flat(U), flat(V), flat(J))
        block = (T.T*T).inv()*T.T*G*T
        assert G*T == T*block
        triple_blocks.append(block)
        triple_spaces.append(T)
        J_matrices.append(J)
    assert all(b == triple_blocks[0] for b in triple_blocks)
    # 27 independent symmetric trace-free imaginary endomorphisms.
    symmetric = []
    for i, j in combinations(range(1, 8), 2):
        T = s.zeros(8)
        T[i, j] = T[j, i] = 1
        symmetric.append(flat(T))
    for i in range(1, 7):
        T = s.zeros(8)
        T[i, i], T[7, 7] = 1, -1
        symmetric.append(flat(T))
    assert len(symmetric) == 27
    assert all(G*v == 24*v for v in symmetric)
    # Kernel reconstructed from the skew imaginary subspace perpendicular to
    # the seven cross-product matrices; no producer nullspace is consumed.
    skew = []
    for i, j in combinations(range(1, 8), 2):
        T = s.zeros(8)
        T[i, j], T[j, i] = 1, -1
        skew.append(flat(T))
    K = s.Matrix.hstack(*skew)
    Jflat = s.Matrix.hstack(*(flat(J) for J in J_matrices))
    conditions = Jflat.T*K
    derivations = [K*v for v in conditions.nullspace()]
    assert len(derivations) == 14 and all(L*v == s.zeros(512, 1) for v in derivations)
    assert s.Matrix.hstack(S, *triple_spaces, *symmetric, *derivations).rank() == 64
    x = s.symbols('x')
    spectrum = s.factor(trivial.charpoly(x).as_expr()
                        *triple_blocks[0].charpoly(x).as_expr()**7
                        *(x-24)**27*x**14)
    expected = x**14*(x-8)*(x-20)**7*(x-24)**35*(x-36)**7
    assert s.expand(spectrum-expected) == 0
    # Independent norms of the multiplication and associator maps.
    mu = s.Matrix.hstack(*(multiply(a, b) for a, b in product(basis, repeat=2)))
    assoc_cols = [multiply(multiply(a, b), c)-multiply(a, multiply(b, c))
                  for a, b, c in product(basis, repeat=3)]
    associator = s.Matrix.hstack(*assoc_cols)
    assert mu*mu.T == 8*s.eye(8)
    assert associator*associator.T == s.diag(0, *([96]*7))
    for i, j, k in product(range(8), repeat=3):
        assert assoc_cols[64*i+8*j+k] == -assoc_cols[64*j+8*i+k]
        assert assoc_cols[64*i+8*j+k] == -assoc_cols[64*i+8*k+j]
    def alpha(i, j):
        return TABLE[i, j][1]
    def phi(i, j, k):
        return alpha(i, j)*alpha(i^j, k)*alpha(j, k)*alpha(i, j^k)
    for a, b, c, d in product(range(8), repeat=4):
        assert phi(b, c, d)*phi(a, b^c, d)*phi(a, b, c) == phi(a^b, c, d)*phi(a, b, c^d)
    # Compare only after the independent reconstruction is complete.
    original = json.loads((ROOT/'theory315-rdic-v2.json').read_text())['tensor']
    assert original['structure_constants'] == [[i, j, *TABLE[i, j]]
                                              for i, j in product(range(8), repeat=2)]
    assert original['Leibniz_Laplacian_spectrum'] == [[0,14],[8,1],[20,7],[24,35],[36,7]]
    return {'schema': 'Theory315IndependentRDICReview-v1',
            'construction': 'oriented Fano lines, evaluated matrix-unit defects, invariant blocks',
            'Fano_oriented_lines': [list(t) for t in FANO],
            'trivial_block': [list(map(int, row)) for row in trivial.tolist()],
            'seven_equal_three_by_three_blocks': [list(map(int, row)) for row in triple_blocks[0].tolist()],
            'trivial_characteristic_polynomial': str(s.factor(trivial.charpoly(x).as_expr())),
            'three_by_three_characteristic_polynomial': str(s.factor(triple_blocks[0].charpoly(x).as_expr())),
            'symmetric_tracefree_rank': 27, 'symmetric_eigenvalue': 24,
            'skew_orthogonal_derivation_rank': 14,
            'full_characteristic_polynomial': str(spectrum),
            'multiplication_Gram': 8, 'associator_Gram_diagonal': [0]+[96]*7,
            'pentagon_checks': 4096, 'table_matches_after_reconstruction': True,
            'automatic_promotions': 0}


if __name__ == '__main__':
    data = reconstruct()
    (ROOT/'theory315-review-rdic.json').write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')
    print(json.dumps(data, sort_keys=True))
