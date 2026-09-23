"""Theory 253: finite two-term HPL receiver and an addressed ETP path diagnostic.

All arithmetic is exact.  The HPL theorem here is receiver-local over Q[t]/t^A.
The ETP filtration belongs to a finite free *path-search* module, not to the
ambient polynomial proof system.  Neither construction promotes atlas claims.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Jet:
    """Canonical coefficient vector in Q[t]/(t^A), A >= 1."""

    c: tuple[Fraction, ...]

    def __post_init__(self) -> None:
        if not self.c:
            raise ValueError("A must be positive")
        object.__setattr__(self, "c", tuple(Fraction(v) for v in self.c))

    @property
    def A(self) -> int:
        return len(self.c)

    @classmethod
    def of(cls, A: int, values: Iterable[int | Fraction]) -> Jet:
        if A < 1:
            raise ValueError("A must be positive")
        given = tuple(Fraction(v) for v in values)
        return cls((given + (Fraction(0),) * A)[:A])

    @classmethod
    def monomial(cls, A: int, k: int, value: int | Fraction = 1) -> Jet:
        if k < 0:
            raise ValueError("negative degree")
        return cls.of(A, (0,) * min(k, A) + (() if k >= A else (value,)))

    def _check(self, other: Jet) -> None:
        if self.A != other.A:
            raise ValueError("different target quotients")

    def __add__(self, other: Jet) -> Jet:
        self._check(other)
        return Jet(tuple(x + y for x, y in zip(self.c, other.c)))

    def __neg__(self) -> Jet:
        return Jet(tuple(-x for x in self.c))

    def __sub__(self, other: Jet) -> Jet:
        return self + -other

    def __mul__(self, other: Jet) -> Jet:
        self._check(other)
        return Jet(tuple(sum((self.c[j] * other.c[k - j]
                              for j in range(k + 1)), Fraction(0))
                         for k in range(self.A)))

    def valuation(self) -> int:
        return next((k for k, x in enumerate(self.c) if x), self.A)

    def project(self, target: int) -> Jet:
        if not 1 <= target <= self.A:
            raise ValueError("projection target outside 1..A")
        return Jet.of(target, self.c)

    def inv_unit(self) -> Jet:
        """Triangular inverse, used only when the constant is nonzero."""
        if self.c[0] == 0:
            raise ValueError("unsolved degree-zero scalar block")
        out = [1 / self.c[0]]
        for k in range(1, self.A):
            out.append(-sum((self.c[j] * out[k - j]
                             for j in range(1, k + 1)), Fraction(0)) / self.c[0])
        result = Jet(tuple(out))
        assert self * result == Jet.monomial(self.A, 0)
        return result

    def display(self) -> list[str]:
        return [str(x) for x in self.c]


Matrix = tuple[tuple[Jet, ...], ...]


def matrix(rows: Iterable[Iterable[Jet]]) -> Matrix:
    out = tuple(tuple(row) for row in rows)
    if not out or not out[0] or len({len(row) for row in out}) != 1:
        raise ValueError("nonempty rectangular matrix required")
    if len({x.A for row in out for x in row}) != 1:
        raise ValueError("mixed quotient targets")
    return out


def zero(A: int, rows: int, cols: int) -> Matrix:
    return matrix((Jet.monomial(A, A) for _ in range(cols)) for _ in range(rows))


def eye(A: int, n: int) -> Matrix:
    return matrix((Jet.monomial(A, 0 if i == j else A)
                   for j in range(n)) for i in range(n))


def madd(left: Matrix, right: Matrix) -> Matrix:
    if len(left) != len(right) or len(left[0]) != len(right[0]):
        raise ValueError("matrix dimensions differ")
    return matrix((x + y for x, y in zip(lrow, rrow))
                  for lrow, rrow in zip(left, right))


def mneg(value: Matrix) -> Matrix:
    return matrix((-x for x in row) for row in value)


def msub(left: Matrix, right: Matrix) -> Matrix:
    return madd(left, mneg(right))


def mmul(left: Matrix, right: Matrix) -> Matrix:
    if len(left[0]) != len(right):
        raise ValueError("matrix product dimensions differ")
    A = left[0][0].A
    if right[0][0].A != A:
        raise ValueError("mixed quotient targets")
    return matrix((sum((left[i][k] * right[k][j] for k in range(len(right))),
                       Jet.monomial(A, A)) for j in range(len(right[0])))
                  for i in range(len(left)))


def project(value: Matrix, target: int) -> Matrix:
    return matrix((x.project(target) for x in row) for row in value)


def neumann_inverse(M: Matrix) -> Matrix:
    """(I+M)^-1 by the finite positive-grade expansion."""
    if len(M) != 2 or len(M[0]) != 2:
        raise ValueError("this receiver has a two-dimensional contractible block")
    A = M[0][0].A
    if any(x.c[0] for row in M for x in row):
        raise ValueError("return has no certified one-grade gain")
    term = eye(A, 2)
    result = term
    for _ in range(1, A):
        term = mmul(mneg(M), term)
        result = madd(result, term)
    assert mmul(madd(eye(A, 2), M), result) == eye(A, 2)
    return result


def determinant_inverse(U: Matrix) -> Matrix:
    """Independent 2x2 adjugate/determinant local solve."""
    if len(U) != 2 or len(U[0]) != 2:
        raise ValueError("need 2x2 matrix")
    a, b = U[0]
    c, d = U[1]
    det_inverse = (a * d - b * c).inv_unit()
    answer = matrix(((d * det_inverse, -b * det_inverse),
                     (-c * det_inverse, a * det_inverse)))
    assert mmul(U, answer) == eye(a.A, 2)
    assert mmul(answer, U) == eye(a.A, 2)
    return answer


def coefficient_solve(M: Matrix, rhs: Matrix) -> Matrix:
    """Solve (I+M)z=rhs coefficient-by-coefficient, independently of inverses."""
    if len(M) != 2 or len(M[0]) != 2 or len(rhs) != 2:
        raise ValueError("wrong block dimensions")
    A = M[0][0].A
    if any(x.c[0] for row in M for x in row):
        raise ValueError("this triangular solver requires M(0)=0")
    columns = len(rhs[0])
    result = [[[Fraction(0) for _ in range(A)] for _ in range(columns)]
              for _ in range(2)]
    for k in range(A):
        for i in range(2):
            for col in range(columns):
                result[i][col][k] = rhs[i][col].c[k] - sum(
                    (M[i][j].c[s] * result[j][col][k - s]
                     for j in range(2) for s in range(1, k + 1)), Fraction(0))
    answer = matrix((Jet(tuple(result[i][col])) for col in range(columns))
                    for i in range(2))
    assert mmul(madd(eye(A, 2), M), answer) == rhs
    return answer


def iterate_correction(M: Matrix, C: Matrix) -> tuple[Matrix, int]:
    """SPC return z -> -C-Mz, with the sharp r0=delta=1 target depth."""
    A = M[0][0].A
    if any(x.c[0] for row in M for x in row):
        raise ValueError("return has no certified one-grade gain")
    if any(x.c[0] for row in C for x in row):
        raise ValueError("forcing does not start in F^1")
    z = zero(A, 2, len(C[0]))
    depth = max(0, A - 1)
    for _ in range(depth):
        z = msub(mneg(C), mmul(M, z))
    assert madd(C, mmul(madd(eye(A, 2), M), z)) == zero(A, 2, len(C[0]))
    return z, depth


def hpl_data(A: int) -> dict[str, Matrix]:
    """A concrete 3-by-3 two-term contraction with coupled graded returns."""
    t = Jet.monomial(A, 1)
    t2 = Jet.monomial(A, 2)
    one = Jet.monomial(A, 0)
    z = Jet.monomial(A, A)
    alpha = matrix(((t,),))
    B = matrix(((t, t2),))
    C = matrix(((t,), (t,)))
    M = matrix(((t, t), (t2, z)))
    U = madd(eye(A, 2), M)
    D = matrix(((alpha[0][0], B[0][0], B[0][1]),
                (C[0][0], U[0][0], U[0][1]),
                (C[1][0], U[1][0], U[1][1])))
    inverse = neumann_inverse(M)
    assert inverse == determinant_inverse(U)
    correction = mmul(mneg(inverse), C)
    assert correction == coefficient_solve(M, mneg(C))
    assert correction == iterate_correction(M, C)[0]
    transfer = madd(alpha, mmul(B, correction))
    i1 = matrix(((one,), (correction[0][0],), (correction[1][0],)))
    i0 = matrix(((one,), (z,), (z,)))
    p1 = matrix(((one, z, z),))
    B_Uinverse = mmul(B, inverse)
    p0 = matrix(((one, -B_Uinverse[0][0], -B_Uinverse[0][1]),))
    h = matrix(((z, z, z),
                (z, inverse[0][0], inverse[0][1]),
                (z, inverse[1][0], inverse[1][1])))
    data = {"D": D, "U": U, "M": M, "B": B, "C": C,
            "inverse": inverse, "correction": correction, "transfer": transfer,
            "i1": i1, "i0": i0, "p1": p1, "p0": p0, "h": h}
    verify_chain_identities(data)
    return data


def verify_chain_identities(data: dict[str, Matrix]) -> None:
    """Exact maps in degrees 1 and 0; square-zero is two-term by typing."""
    D, i1, i0 = data["D"], data["i1"], data["i0"]
    p1, p0, h = data["p1"], data["p0"], data["h"]
    DH = data["transfer"]
    A = D[0][0].A
    assert mmul(D, i1) == mmul(i0, DH)
    assert mmul(p0, D) == mmul(DH, p1)
    assert mmul(p1, i1) == eye(A, 1)
    assert mmul(p0, i0) == eye(A, 1)
    assert madd(mmul(i1, p1), mmul(h, D)) == eye(A, 3)
    assert madd(mmul(i0, p0), mmul(D, h)) == eye(A, 3)
    assert mmul(h, i0) == zero(A, 3, 1)
    assert mmul(p1, h) == zero(A, 1, 3)
    # h|C1=0, so the graded composition h^2 is zero by type.
    # D|C0=0, so D^2 is zero by type (not a hidden matrix assertion).


def hpl_hostiles() -> dict[str, object]:
    A = 4
    z, one, t = Jet.monomial(A, A), Jet.monomial(A, 0), Jet.monomial(A, 1)
    zero_gain = matrix(((one, z), (z, z)))
    try:
        neumann_inverse(zero_gain)
    except ValueError:
        rejected = True
    else:
        rejected = False
    assert rejected
    # U=diag(0,1), C=(t,0): the first equation is 0*z1=-t.
    singular_U = matrix(((z, z), (z, one)))
    rhs = matrix(((-t,), (z,)))
    assert (singular_U[0][0] * Jet.monomial(A, 0)) != rhs[0][0]
    try:
        determinant_inverse(singular_U)
    except ValueError:
        singular_rejected = True
    else:
        singular_rejected = False
    assert singular_rejected
    return {"zero_gain_M_constant": "1", "zero_gain_rejected": rejected,
            "singular_U_constant": [["0", "0"], ["0", "1"]],
            "unsolved_equation": "0*z_1=-t", "singular_rejected": singular_rejected}


def hpl_receipt() -> dict[str, object]:
    targets = (1, 2, 4, 7, 11)
    rows = []
    for A in targets:
        d = hpl_data(A)
        assert d["inverse"] == coefficient_solve(d["M"], eye(A, 2))
        residual = madd(d["C"], mmul(d["U"], d["correction"]))
        assert residual == zero(A, 2, 1)
        rows.append({"A": A, "correction": [row[0].display() for row in d["correction"]],
                     "transfer": d["transfer"][0][0].display(),
                     "target_depth": iterate_correction(d["M"], d["C"])[1],
                     "target_residual_zero": True, "chain_identities": True})
    largest = hpl_data(max(targets))
    for A in targets[:-1]:
        smaller = hpl_data(A)
        for name in ("D", "inverse", "correction", "transfer", "i1", "i0", "p1", "p0", "h"):
            assert project(largest[name], A) == smaller[name]
    return {"receiver": "Q[t]/(t^A), C1=H1+K1, C0=H0+K0, dim(K)=2",
            "targets": rows, "hostiles": hpl_hostiles(),
            "all_projection_checks": True,
            "square_zero_guard": "D|C0=0 in a two-term complex; D^2 is by typing",
            "authority": "receiver-local exact finite computation and algebraic derivation"}


def _polynomial_key(poly: dict[tuple[int, ...], Fraction]) -> tuple:
    return tuple(sorted((mon, Fraction(coef).numerator, Fraction(coef).denominator)
                        for mon, coef in poly.items() if coef))


def addressed_fibre(reverse: bool = False) -> dict[str, object]:
    """Rebuild only the addressed 1432/0,2 reduction fibre, retaining prefixes."""
    from bounded_antidiagonal_groebner import (
        add, divides, key, leading, minus, multiply_monomial, s_polynomial,
    )
    from matrix_schubert_determinantal_ideals import generators

    n, w = 4, (1, 4, 3, 2)
    basis = tuple(row["polynomial"] for row in generators(w))
    root = s_polynomial(basis[0], basis[2], n)
    archive = json.loads((ROOT / "evidence/matrix-Schubert-ETP-critical-coherence-v1.json").read_text())
    row = next(x for x in archive["fibres"] if x["id"] == "ETP-Coh-4-1-4-3-2-0-2")
    nodes: dict[tuple[int, ...], dict] = {(): root}
    children: dict[tuple[int, ...], tuple[tuple[int, ...], ...]] = {}
    todo = [()]
    divisibility_checks = exact_reductions = 0
    while todo:
        prefix = todo.pop(0)
        poly = nodes[prefix]
        if not poly:
            children[prefix] = ()
            continue
        if len(prefix) >= 8:
            raise AssertionError("bounded fibre exceeded declared depth cap")
        lead = leading(poly, n)
        coefficient = Fraction(poly[lead])
        outgoing = []
        indices = reversed(range(len(basis))) if reverse else range(len(basis))
        for index in indices:
            divisor = basis[index]
            divisibility_checks += 1
            leading_divisor = leading(divisor, n)
            if not divides(lead, leading_divisor):
                continue
            ratio = coefficient / Fraction(divisor[leading_divisor])
            next_poly = add(poly, multiply_monomial(divisor, minus(lead, leading_divisor), ratio), -1)
            exact_reductions += 1
            assert not next_poly or key(leading(next_poly, n), n) < key(lead, n)
            new_prefix = prefix + (index,)
            nodes[new_prefix] = next_poly
            outgoing.append(new_prefix)
            todo.append(new_prefix)
        children[prefix] = tuple(outgoing)
    complete = tuple(sorted(prefix for prefix, poly in nodes.items() if not poly))
    assert complete == ((2, 0), (2, 3))
    assert [list(p) for p in complete] == sorted(row["paths"])
    assert len(nodes) == 4 and sum(map(len, children.values())) == 3
    assert all(children[p] for p, poly in nodes.items() if poly)
    assert len(row["higher_cells"]) == 1
    peak = row["higher_cells"][0]
    assert tuple(peak["reducers"]) == (0, 3) and peak["boundary_closed"]
    middle = nodes[(2,)]
    lm = leading(middle, n)
    lm0, lm3 = leading(basis[0], n), leading(basis[3], n)
    lcm = tuple(max(x, y) for x, y in zip(lm0, lm3))
    multiplier = minus(lm, lcm)
    scalar = Fraction(middle[lm])
    rhs = multiply_monomial(s_polynomial(basis[0], basis[3], n), multiplier, scalar)
    difference = add(nodes[(2, 3)], nodes[(2, 0)], -1)
    assert difference == rhs
    assert list(multiplier) == peak["multiplier"]
    assert [scalar.numerator, scalar.denominator] == peak["scalar"]

    # Coheight is computed from the frozen native reduction DAG, not postulated
    # from a path's raw hop count.  Its coincidence with length in this fibre
    # does not give a global ETP proof-obligation filtration.
    height: dict[tuple[int, ...], int] = {}

    def get_height(prefix: tuple[int, ...]) -> int:
        if prefix not in height:
            height[prefix] = 0 if not children[prefix] else 1 + max(
                get_height(child) for child in children[prefix])
        return height[prefix]

    H = get_height(())
    addresses = tuple(sorted(nodes, key=lambda p: (len(p), p)))
    grades = tuple(H - get_height(p) for p in addresses)
    assert H == 2 and grades == (0, 1, 2, 2)
    for parent, outgoing in children.items():
        for child in outgoing:
            assert grades[addresses.index(child)] >= grades[addresses.index(parent)] + 1
    state_keys = tuple(dict.fromkeys(_polynomial_key(nodes[p]) for p in addresses))
    assert len(state_keys) == 3
    state_grades = tuple(grades[addresses.index(next(
        p for p in addresses if _polynomial_key(nodes[p]) == key_))] for key_ in state_keys)
    assert state_grades == (0, 1, 2)
    assert all(grades[addresses.index(p)] == state_grades[state_keys.index(_polynomial_key(nodes[p]))]
               for p in addresses)
    Q = tuple(tuple(Fraction(int(_polynomial_key(nodes[p]) == state)) for p in addresses)
              for state in state_keys)
    R = tuple(tuple(Fraction(int(child in children[parent])) for parent in addresses)
              for child in addresses)
    state_children = {state: tuple(_polynomial_key(nodes[p]) for p in children[next(
        x for x in addresses if _polynomial_key(nodes[x]) == state)]) for state in state_keys}
    Rbar = tuple(tuple(Fraction(state_children[parent].count(child)) for parent in state_keys)
                 for child in state_keys)
    assert _qmatmul(Q, R) == _qmatmul(Rbar, Q)
    kernel = (Fraction(0), Fraction(0), Fraction(1), Fraction(-1))
    assert _qapply(Q, kernel) == (Fraction(0),) * 3
    assert _qapply(Q, _qapply(R, kernel)) == (Fraction(0),) * 3
    assert _qapply(R, kernel) == (Fraction(0),) * 4
    b = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
    x = (Fraction(0),) * 4
    residuals = []
    for A in (1, 2, 3):
        x = (Fraction(0),) * 4
        for _ in range(A):
            Rx = _qapply(R, x)
            x = tuple(bi + ri for bi, ri in zip(b, Rx))
        Rx = _qapply(R, x)
        residual = tuple(xi - bi - ri for xi, bi, ri in zip(x, b, Rx))
        assert all(value == 0 for value, grade in zip(residual, grades) if grade < A)
        residuals.append({"target_A": A, "iterates": A,
                          "quotient_coordinates": [str(v) for v, g in zip(x, grades) if g < A],
                          "residual_mod_F_A_zero": True})
    assert x == (Fraction(1),) * 4

    # Repeated homogeneous polynomial degree is an exact failed candidate:
    # root -> middle is a legal reduction but changes no total degree.
    root_degrees = {sum(mon) for mon in root}
    middle_degrees = {sum(mon) for mon in middle}
    assert root_degrees == middle_degrees and len(root_degrees) == 1
    # A leading-monomial filtration on the ambient polynomial space also
    # fails the one-grade *difference* condition for a same-leading pair.
    root_lead = leading(root, n)
    low = next(mon for mon in root if mon != root_lead)
    lower = {low: Fraction(1, 2)}
    other = add(root, lower)
    assert leading(other, n) == root_lead
    divisor = basis[2]
    lead_divisor = leading(divisor, n)
    quotient = minus(root_lead, lead_divisor)
    ratio = Fraction(root[root_lead], divisor[lead_divisor])
    reduced_root = add(root, multiply_monomial(divisor, quotient, ratio), -1)
    reduced_other = add(other, multiply_monomial(divisor, quotient, ratio), -1)
    assert add(reduced_other, reduced_root, -1) == lower
    return {"archive_id": row["id"], "addresses": [list(p) for p in addresses],
            "grades": list(grades), "state_grades": list(state_grades),
            "paths": [list(p) for p in complete], "higher_cell": peak,
            "grade_source": "coheight of exact frozen reduction DAG on free addressed-prefix Q-module",
            "positive_gain": True, "effective_quotient": "drop addressed basis coordinates of grade >= A",
            "endpoint_kernel_generator": [str(v) for v in kernel],
            "kernel_stable": True, "quotient_intertwining": True,
            "residuals": residuals, "divisibility_checks": divisibility_checks,
            "exact_reductions": exact_reductions,
            "failed_candidate_total_degree": next(iter(root_degrees)),
            "failed_candidate_leading_difference": {
                "difference_monomial": list(low), "difference_coefficient": "1/2",
                "post_reduction_difference_unchanged": True},
            "authority": "bounded path-search receiver only; no ambient-polynomial or global ETP SPC certificate"}


def _qmatmul(left: tuple[tuple[Fraction, ...], ...],
             right: tuple[tuple[Fraction, ...], ...]) -> tuple[tuple[Fraction, ...], ...]:
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def _qapply(M: tuple[tuple[Fraction, ...], ...], vector: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return tuple(sum((a * b for a, b in zip(row, vector)), Fraction(0)) for row in M)


def etp_hostiles() -> dict[str, object]:
    from bounded_antidiagonal_groebner import reduce_poly, s_polynomial
    from cyclotomic_recursive_common import RULES
    from matrix_schubert_determinantal_ideals import generators
    from tame_factorization_relation_disk import relation_maps
    from valuation_coset_common import compose, degree_tuple, map_key

    basis = tuple(row["polynomial"] for row in generators((1, 3, 4, 2)))[1:]
    remainder, steps = reduce_poly(s_polynomial(basis[0], basis[1], 4), basis, 4)
    assert remainder
    tame = json.loads((ROOT / "evidence/Tame-relation-ETP-proof-cell-v1.json").read_text())
    assert tame["path_peak_degrees"] == [2, 4]
    assert tame["checks"]["proof_histories_remain_distinct"]
    maps = relation_maps()
    assert compose(maps["B"], maps["A"]) == maps["left"]
    assert compose(maps["C"], maps["B"]) == maps["right"]
    assert maps["left"] == maps["right"]
    assert map_key(maps["A"]) != map_key(maps["B"])
    assert max(degree_tuple(maps["A"])) == 2
    assert max(degree_tuple(maps["C"])) == 4
    forest = json.loads((ROOT / "evidence/recursive-proof-forest-scc-v1.json").read_text())
    pair = next(row for row in forest["nontrivial_components"]
                if row["nodes"] == ["stratified_coefficient_atlas", "unit_orbit_reconstruction"])
    assert pair["external_support_boundary"]
    # With the external premises removed, both cyclic rules have false
    # antecedents at the least fixed point; packing cannot create a seed.
    local_rules = [rule for rule in RULES if rule["id"] in ("R14", "R22", "R33")]
    assert len(local_rules) == 3
    known: set[str] = set()
    for _ in range(3):
        for rule in local_rules:
            if set(rule["premises"]) <= known:
                known.add(rule["conclusion"])
    assert not known
    # Linear swap at grade zero has no F^0 -> F^1 gain and x=Rx has
    # infinitely many rational fixed points, so no unique compiler output.
    swap = ((Fraction(0), Fraction(1)), (Fraction(1), Fraction(0)))
    assert _qapply(swap, (Fraction(1), Fraction(1))) == (Fraction(1), Fraction(1))
    return {"omitted_1342_generator_nonzero_remainder": True,
            "omitted_1342_remainder_terms": len(remainder), "omitted_1342_steps": steps,
            "omitted_1342_remainder": [
                {"monomial": list(mon), "coefficient": str(coef)}
                for mon, coef in sorted(remainder.items())],
            "tame_two_ordered_routes_retained": True, "tame_peak_degrees": [2, 4],
            "seedless_scc_least_fixed_point": [], "zero_grade_swap_nonunique": True,
            "seedless_rule_ids": [rule["id"] for rule in local_rules],
            "scc_external_boundary": pair["external_support_boundary"]}


def etp_receipt() -> dict[str, object]:
    forward = addressed_fibre(False)
    reverse = addressed_fibre(True)
    assert forward["paths"] == reverse["paths"]
    assert forward["higher_cell"] == reverse["higher_cell"]
    assert forward["grades"] == reverse["grades"]
    assert forward["exact_reductions"] == reverse["exact_reductions"] == 3
    return {"selected": forward, "order_perturbation": {
                "forward_and_reverse_path_sets_equal": True,
                "forward_and_reverse_higher_cells_equal": True,
                "exact_route_recall": "2/2", "exact_higher_comparison_recall": "1/1",
                "false_history_merges": 0,
                "forward_exact_reductions": forward["exact_reductions"],
                "reverse_exact_reductions": reverse["exact_reductions"],
                "forward_divisibility_checks": forward["divisibility_checks"],
                "reverse_divisibility_checks": reverse["divisibility_checks"],
                "measured_speedup": None},
            "hostiles": etp_hostiles(), "automatic_promotions": 0}


def build_receipt() -> dict[str, object]:
    return {"schema": "Theory253-HPL-ETP-advisory-v1", "hpl": hpl_receipt(),
            "etp": etp_receipt(), "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(build_receipt(), indent=2, sort_keys=True))
