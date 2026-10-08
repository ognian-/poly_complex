"""Theory292: actual orthogonal complement, Hodge limit and flat-type bound.

All matrix checks use the actual Theory290 residue connection.  In particular
the Hodge flag is specified by pole order, not guessed from residue spectra.
The geometric identification of the projector and the Betti real-structure
argument are proved in theory292-hodge.md, not inferred by this executable.
"""
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
import sys

import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from apoly.theory290_hodge_gm import BASIS, T, block_key, connection
from apoly.theory291_hodge import cancel_matrix, normalized_blocks, serialize

BASELINE = "396544ed7a16d16c1f3ea611f6314e70f5ce98fa"
Z = s.Symbol("z")


def projector():
    result = s.zeros(24)
    for i, j in ((8, 9), (12, 13)):
        result[i, i] = result[j, j] = s.Rational(1, 2)
        result[i, j] = result[j, i] = -s.Rational(1, 2)
    return result


def complement_embedding():
    """Actual orthogonal kernel, NOT a deletion of two coordinate columns."""
    columns, labels = [], []
    for i in range(24):
        if i in (9, 13):
            continue
        column = s.eye(24)[:, i]
        label = "b" + str(i)
        if i in (8, 12):
            column += s.eye(24)[:, i + 1]
            label += "+b" + str(i + 1)
        columns.append(column)
        labels.append(label)
    return s.Matrix.hstack(*columns), labels


@lru_cache(maxsize=1)
def complement_connection():
    embedding, labels = complement_embedding()
    matrix = connection()
    induced = cancel_matrix(embedding.gauss_jordan_solve(matrix * embedding)[0])
    assert matrix * projector() == projector() * matrix
    assert projector() * embedding == s.zeros(24, 22)
    assert cancel_matrix(matrix * embedding - embedding * induced) == s.zeros(24, 22)
    return embedding, labels, induced


def order_and_lead(value, variable=Z):
    value = s.cancel(value)
    if value == 0:
        return s.oo, s.S.Zero
    numerator, denominator = map(lambda p: s.Poly(p, variable), s.fraction(value))
    n = min(m[0] for m, c in numerator.terms())
    d = min(m[0] for m, c in denominator.terms())
    return n - d, numerator.nth(n) / denominator.nth(d)


def grassmann_limit(matrix):
    """Saturate a rational Laurent frame using its minimal Pluecker valuation."""
    n, k = matrix.shape
    if k == 0:
        return {"basis": s.zeros(n, 0), "pivot_rows": [], "pluecker_order": 0,
                "leading_pluecker": []}
    if k == n:
        return {"basis": s.eye(n), "pivot_rows": list(range(n)),
                "pluecker_order": order_and_lead(matrix.det())[0],
                "leading_pluecker": [{"rows": list(range(n)), "coefficient": 1}]}
    minors = [(rows, *order_and_lead(matrix.extract(rows, range(k)).det()))
              for rows in combinations(range(n), k)]
    least = min(order for rows, order, lead in minors)
    assert least != s.oo
    pivot = next(rows for rows, order, lead in minors if order == least)
    selected_lead = next(lead for rows, order, lead in minors if rows == pivot)
    normal = cancel_matrix(matrix * matrix.extract(pivot, range(k)).inv())
    limit = s.Matrix(n, k, lambda i, j: (lambda data:
        data[1] if data[0] == 0 else s.S.Zero)(order_and_lead(normal[i, j])))
    assert all(order_and_lead(value)[0] >= 0 for value in normal)
    assert limit.extract(pivot, range(k)) == s.eye(k)
    assert limit.rank() == k
    return {"basis": limit, "pivot_rows": list(pivot), "pluecker_order": least,
            "leading_pluecker": [{"rows": list(rows), "coefficient": lead / selected_lead}
                                   for rows, order, lead in minors if order == least]}


@lru_cache(maxsize=1)
def limiting_flags():
    result = []
    for block in normalized_blocks():
        indices = block["indices"]
        n = len(indices)
        eigenbasis, diagonal = block["canonical_residue"].diagonalize()
        weights = [4 * diagonal[i, i] for i in range(n)]
        assert all(w.is_integer and 0 <= w < 4 for w in weights)
        weighted = s.diag(*(Z ** w for w in weights))
        gauge = block["rational_gauge"] * eigenbasis
        frame = cancel_matrix(gauge.inv()).subs(T, 2 + Z ** 4)
        flags = {}
        for p in (3, 2):
            columns = [j for j, index in enumerate(indices) if BASIS[index][0] <= 5 - p]
            flags[p] = grassmann_limit(weighted * frame[:, columns])
        pi = projector().extract(indices, indices)
        normalized_pi = cancel_matrix(weighted * frame * pi * frame.inv() * weighted.inv())
        assert all(order_and_lead(value)[0] >= 0 for value in normalized_pi)
        pi_limit = normalized_pi.applyfunc(lambda value: (lambda data:
            data[1] if data[0] == 0 else s.S.Zero)(order_and_lead(value)))
        assert pi_limit ** 2 == pi_limit
        for p in (3, 2):
            flags[p]["complement_basis"] = s.Matrix.hstack(
                *((s.eye(n) - pi_limit) * flags[p]["basis"]).columnspace()
            ) if ((s.eye(n) - pi_limit) * flags[p]["basis"]).rank() else s.zeros(n, 0)
        result.append({"character": block["character"], "indices": indices,
            "residue_diagonalizer": eigenbasis, "ramified_weights_z4": weights,
            "limiting_plane_projector": pi_limit, "flags": flags})
    assert sum(b["flags"][3]["basis"].cols for b in result) == 6
    assert sum(b["flags"][2]["basis"].cols for b in result) == 18
    assert sum(b["flags"][3]["complement_basis"].cols for b in result) == 6
    assert sum(b["flags"][2]["complement_basis"].cols for b in result) == 16
    return result


def independent_rows(matrix):
    return matrix[list(matrix.T.rref()[1]), :]


@lru_cache(maxsize=1)
def flat_f2_obstruction():
    """Exact differential closure of the annihilator of the ACTUAL F^2."""
    matrix = connection()
    blocks = {}
    for i, entry in enumerate(BASIS):
        blocks.setdefault(block_key(entry), []).append(i)
    result = []
    for character, indices in sorted(blocks.items()):
        n = len(indices)
        block = matrix.extract(indices, indices)
        bad = [j for j, i in enumerate(indices) if BASIS[i][0] == 4]
        rows = s.eye(n)[bad, :]
        stages = []
        for step in range(n + 1):
            rank = rows.rank()
            pivot_rows = list(rows.T.rref()[1])
            selected = rows[pivot_rows, :]
            pivot_cols = list(selected.rref()[1])
            minor = s.factor(selected[:, pivot_cols].det()) if rank else s.S.One
            stages.append({"step": step, "rank": rank, "selected_rows": pivot_rows,
                           "minor_columns": pivot_cols, "nonzero_minor": minor})
            differentiated = cancel_matrix(selected.diff(T) - selected * block)
            enlarged = s.Matrix.vstack(selected, differentiated)
            if enlarged.rank() == rank:
                stable_rows = selected
                stable_derivative_coordinates = (cancel_matrix(
                    selected.T.gauss_jordan_solve(differentiated.T)[0].T)
                    if rank else s.zeros(0))
                break
            rows = enlarged
        else:
            raise AssertionError("dual closure exceeded ambient dimension")
        kernel_columns = stable_rows.nullspace()
        kernel = s.Matrix.hstack(*kernel_columns) if kernel_columns else s.zeros(n, 0)
        assert stable_rows * kernel == s.zeros(stable_rows.rows, kernel.cols)
        assert cancel_matrix(stable_rows.diff(T) - stable_rows * block
            - stable_derivative_coordinates * stable_rows) == s.zeros(stable_rows.rows, n)
        result.append({"character": character, "indices": indices,
            "F2_annihilator_rows": bad, "rank_stages": stages,
            "stable_annihilator": stable_rows,
            "stable_derivative_coordinates": stable_derivative_coordinates,
            "flat_F2_kernel_basis": kernel, "flat_F2_rank": kernel.cols,
            "Betti_conjugate_character": tuple((-a) % m for a, m in zip(character, (4, 4, 8)))})
    rank_by_character = {item["character"]: item["flat_F2_rank"] for item in result}
    assert sum(rank_by_character.values()) == 10
    surviving = [item for item in result if item["flat_F2_rank"]
        and rank_by_character[item["Betti_conjugate_character"]]]
    assert {item["character"] for item in surviving} == {(3, 3, 2), (1, 1, 6)}
    assert sum(item["flat_F2_rank"] for item in surviving) == 2
    return result


def geometric_involution_audit():
    """Use zeta8 and reduction zeta8^4=-1, not an invented basis permutation."""
    x = s.symbols("x0:6")
    zeta = s.Symbol("zeta")
    F = x[0]**8+x[1]**8+T*x[0]**4*x[1]**4+x[3]**8+x[4]**8-T*x[3]**4*x[4]**4-x[2]**8-x[5]**8
    substitution = {x[0]: zeta*x[3], x[1]: x[4], x[3]: -zeta**3*x[0], x[4]: x[1]}
    reduced = lambda value: s.rem(s.expand(value), zeta**4+1, zeta)
    assert reduced(F.subs(substitution, simultaneous=True) - F) == 0
    linear = s.Matrix([substitution.get(y, y) for y in x]).jacobian(x)
    assert reduced(linear.det()) == 1
    assert (linear*linear).applyfunc(reduced) == s.eye(6)
    for left, right in ((2,2),(8,9),(9,8),(18,18),(5,5),(12,13),(13,12),(19,19)):
        def numerator(index):
            pole, e, exponents = BASIS[index]
            return x[2]**e*x[5]**e*s.prod(x[j]**a for j,a in zip((0,1,3,4),exponents))
        assert reduced(numerator(left).subs(substitution, simultaneous=True)-numerator(right)) == 0
    return {"actual_F_invariant": True, "linear_determinant": 1, "order": 2,
            "substitution_x0_x1_x3_x4": ["zeta8*x3", "x4", "zeta8^-1*x0", "x1"]}


def receipt():
    embedding, labels, induced = complement_connection()
    return serialize({"schema": "Theory292HodgeComplementAndLimit-v1",
        "baseline": BASELINE, "automatic_promotions": 0,
        "parameter_guard": "T*(T^2-4)!=0; local flag at T=2 via T-2=z^4",
        "actual_geometric_involution": geometric_involution_audit(),
        "projector": projector(), "projector_rank": 2,
        "projector_geometric_formula": "alpha |-> ((alpha.A)*A+(alpha.B)*B)/32",
        "complement_basis_labels": labels, "complement_embedding": embedding,
        "rank22_induced_connection": induced,
        "limiting_flags": limiting_flags(),
        "full_F3_F2_F1_dimensions": [6,18,24],
        "complement_F3_F2_F1_dimensions": [6,16,22],
        "flat_F2_obstruction": flat_f2_obstruction(),
        "maximal_complex_flat_F2_rank": 10,
        "maximal_real_flat_H22_rank": 2,
        "rational_cycle_plane_monodromy_columns": [[0,-1],[1,0]],
        "minimal_local_class_trivializing_cover_degree": 4,
        "ambient_complement_residue_multiplicities": {"0":4,"1/4":5,"1/2":8,"3/4":5},
        "geometric_scope": "all locally flat real (2,2) sections over an open base; no claim about exceptional individual fibres",
        "old_W_exclusion_unchanged": True, "all_fibre_Hodge_generation_claimed": False,
        "integral_saturation_claimed": False, "Lean_formalization": False})


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
