"""Hypothesis-sensitive finite rank-law producers over exact rational data.

The executable certifies finite inputs. General all-arity conclusions refer to
the proofs in theory312-rank-laws.md, not an extrapolation from sampled arities.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json


def zero(n):
    return (Q(0),) * n


def basis(n, j):
    return tuple(Q(i == j) for i in range(n))


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def scale(q, x):
    return tuple(q * a for a in x)


def parity(degree):
    return -1 if degree % 2 else 1


def linear(columns, x):
    out = [Q(0)] * len(columns[0])
    for j, q in enumerate(x):
        if q:
            for i, v in enumerate(columns[j]):
                if v:
                    out[i] += q * v
    return tuple(out)


def rational_vector(x, n):
    if type(x) is not tuple or len(x) != n or any(
            type(a) not in (int, Q) for a in x):
        raise ValueError("exact tuple of rational coordinates required")


@dataclass(frozen=True)
class FiniteDGA:
    degrees: tuple
    differential: tuple
    multiplication: tuple
    unit: tuple

    def mul(self, x, y):
        n = len(self.degrees)
        out = [Q(0)] * n
        for i, a in enumerate(x):
            if a:
                for j, b in enumerate(y):
                    if b:
                        for k, v in enumerate(self.multiplication[i][j]):
                            if v:
                                out[k] += a * b * v
        return tuple(out)

    def d(self, x):
        return linear(self.differential, x)

    def validate(self):
        n = len(self.degrees)
        if not n or type(self.degrees) is not tuple or any(type(d) is not int for d in self.degrees):
            raise ValueError("nonempty integer grading required")
        if type(self.differential) is not tuple or len(self.differential) != n:
            raise ValueError("differential shape")
        if type(self.multiplication) is not tuple or len(self.multiplication) != n:
            raise ValueError("multiplication shape")
        rational_vector(self.unit, n)
        for i in range(n):
            rational_vector(self.differential[i], n)
            if type(self.multiplication[i]) is not tuple or len(self.multiplication[i]) != n:
                raise ValueError("multiplication row shape")
            if any(v and self.degrees[k] != self.degrees[i] + 1 for k, v in enumerate(self.differential[i])):
                raise ValueError("differential grading")
            for j in range(n):
                rational_vector(self.multiplication[i][j], n)
                if any(v and self.degrees[k] != self.degrees[i] + self.degrees[j]
                       for k, v in enumerate(self.multiplication[i][j])):
                    raise ValueError("product grading")
        if any(v and self.degrees[k] != 0 for k, v in enumerate(self.unit)):
            raise ValueError("unit grading")
        for i in range(n):
            a = basis(n, i)
            if self.d(self.d(a)) != zero(n) or self.mul(self.unit, a) != a or self.mul(a, self.unit) != a:
                raise ValueError("differential square or unit")
            for j in range(n):
                b = basis(n, j)
                if self.d(self.mul(a, b)) != add(self.mul(self.d(a), b), scale(parity(self.degrees[i]), self.mul(a, self.d(b)))):
                    raise ValueError("Leibniz")
                for k in range(n):
                    c = basis(n, k)
                    if self.mul(self.mul(a, b), c) != self.mul(a, self.mul(b, c)):
                        raise ValueError("associativity")
        return True


@dataclass(frozen=True)
class Contraction:
    algebra: FiniteDGA
    target_degrees: tuple
    target_d: tuple
    inclusion: tuple
    projection: tuple
    homotopy: tuple

    def i(self, x): return linear(self.inclusion, x)
    def p(self, x): return linear(self.projection, x)
    def h(self, x): return linear(self.homotopy, x)
    def db(self, x): return linear(self.target_d, x)
    def product(self, x, y): return self.p(self.algebra.mul(self.i(x), self.i(y)))

    def validate(self):
        self.algebra.validate()
        n, m = len(self.algebra.degrees), len(self.target_degrees)
        if not m or type(self.target_degrees) is not tuple or any(type(d) is not int for d in self.target_degrees):
            raise ValueError("target grading")
        for columns, source, target, shift in (
                (self.target_d, self.target_degrees, self.target_degrees, 1),
                (self.inclusion, self.target_degrees, self.algebra.degrees, 0),
                (self.projection, self.algebra.degrees, self.target_degrees, 0),
                (self.homotopy, self.algebra.degrees, self.algebra.degrees, -1)):
            if type(columns) is not tuple or len(columns) != len(source):
                raise ValueError("linear map shape")
            for j, col in enumerate(columns):
                rational_vector(col, len(target))
                if any(v and target[k] != source[j] + shift for k, v in enumerate(col)):
                    raise ValueError("map grading")
        for j in range(m):
            x = basis(m, j)
            if self.db(self.db(x)) != zero(m) or self.p(self.i(x)) != x:
                raise ValueError("target square or retraction")
            if self.algebra.d(self.i(x)) != self.i(self.db(x)) or self.h(self.i(x)) != zero(n):
                raise ValueError("inclusion chain map or h i")
        for j in range(n):
            x = basis(n, j)
            if self.p(self.algebra.d(x)) != self.db(self.p(x)):
                raise ValueError("projection chain map")
            if add(self.algebra.d(self.h(x)), self.h(self.algebra.d(x))) != add(x, scale(-1, self.i(self.p(x)))):
                raise ValueError("contraction identity")
            if self.p(self.h(x)) != zero(m) or self.h(self.h(x)) != zero(n):
                raise ValueError("p h or h squared")
        return True

    def strict_descent(self):
        """Actual matrix hypotheses for the two independently proved routes."""
        self.validate()
        n, m = len(self.algebra.degrees), len(self.target_degrees)
        defect_columns = tuple(add(basis(n, j), scale(-1, self.i(self.p(basis(n, j))))) for j in range(n))
        ideal_witness = None
        for j, k in product(range(n), repeat=2):
            a, z = basis(n, j), defect_columns[k]
            for side, value in (("left", self.p(self.algebra.mul(a, z))), ("right", self.p(self.algebra.mul(z, a)))):
                if value != zero(m) and ideal_witness is None:
                    ideal_witness = {"side": side, "ambient_basis": j, "kernel_generator": k, "projected_product": encode(value)}
        multiplicative = all(self.algebra.mul(self.i(basis(m, j)), self.i(basis(m, k))) ==
                             self.i(self.product(basis(m, j), basis(m, k))) for j, k in product(range(m), repeat=2))
        lift_zero = all(self.h(self.algebra.mul(self.i(basis(m, j)), self.i(basis(m, k)))) == zero(n)
                        for j, k in product(range(m), repeat=2))
        routes = (["ideal_kernel_and_p_h_zero"] if ideal_witness is None else []) + (["binary_lift_zero"] if lift_zero else [])
        return {"hypotheses_validated": True, "kernel_is_two_sided_ideal": ideal_witness is None,
                "ideal_failure": ideal_witness, "inclusion_multiplicative": multiplicative,
                "binary_lift_zero": lift_zero, "all_higher_transfer_vanish_by_proved_criterion": bool(routes),
                "applicable_routes": routes, "automatic_promotions": 0}

    def transfer(self, indices):
        """Finite exact rooted-tree construction, shifted signs, arities 2..6."""
        if type(indices) is not tuple or not 2 <= len(indices) <= 6 or any(
                type(j) is not int or not 0 <= j < len(self.target_degrees) for j in indices):
            raise ValueError("basis indices and arity 2..6 required")
        n = len(self.algebra.degrees)

        @lru_cache(None)
        def lift(args):
            return self.i(basis(len(self.target_degrees), args[0])) if len(args) == 1 else self.h(vertex(args))

        @lru_cache(None)
        def vertex(args):
            out = zero(n)
            for k in range(1, len(args)):
                degree = sum(self.target_degrees[j] for j in args[:k]) - k + 1
                out = add(out, scale(parity(degree), self.algebra.mul(lift(args[:k]), lift(args[k:]))))
            return out
        return self.p(vertex(indices))


def encode(x):
    return [str(Q(v)) for v in x]


def square_zero_ideal_example():
    """A=(1,x,u,v), d u=v, x*x=v; B=(1,x), x*x=0."""
    n = 4
    table = [[zero(n) for _ in range(n)] for _ in range(n)]
    for j in range(n):
        table[0][j] = table[j][0] = basis(n, j)
    table[1][1] = basis(n, 3)
    a = FiniteDGA((0, 1, 1, 2), (zero(n), zero(n), basis(n, 3), zero(n)), tuple(map(tuple, table)), basis(n, 0))
    return Contraction(a, (0, 1), (zero(2), zero(2)), (basis(n, 0), basis(n, 1)),
                       (basis(2, 0), basis(2, 1), zero(2), zero(2)),
                       (zero(n), zero(n), zero(n), basis(n, 2)))


def exterior_product(i, j):
    if i & j:
        return 0, 0
    inversions = sum(1 for a in range(4) for b in range(4) if i >> a & 1 and j >> b & 1 and a > b)
    return (-1) ** inversions, i | j


def heisenberg_contraction():
    """CE algebra Lambda(a,b,c,t), dc=ab; exact cohomology contraction."""
    masks = tuple(k for k in range(16) if k not in (3, 4, 11, 12))
    table = tuple(tuple(scale(q, basis(16, k)) for q, k in (exterior_product(i, j) for j in range(16))) for i in range(16))
    ds = [zero(16) for _ in range(16)]
    ds[4], ds[12] = basis(16, 3), basis(16, 11)
    a = FiniteDGA(tuple(k.bit_count() for k in range(16)), tuple(ds), table, basis(16, 0))
    hs = [zero(16) for _ in range(16)]
    hs[3], hs[11] = basis(16, 4), basis(16, 12)
    c = Contraction(a, tuple(k.bit_count() for k in masks), tuple(zero(len(masks)) for _ in masks),
                    tuple(basis(16, k) for k in masks),
                    tuple(basis(len(masks), masks.index(k)) if k in masks else zero(len(masks)) for k in range(16)), tuple(hs))
    return c, masks


def rref_rank(columns):
    if not columns:
        return 0
    rows = [list(row) for row in zip(*columns)]
    rank = 0
    for j in range(len(columns)):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        q = rows[rank][j]
        rows[rank] = [v / q for v in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][j]:
                q = rows[i][j]
                rows[i] = [a - q * b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def ternary_obstruction():
    """R3 modulo ALL f2 values relevant to (a,a,b) and (b,b,a).

    The source and strict target have b1=0 and identical b2, f1=id. Thus
    every homogeneous f2 satisfies arity2, and delta f3=0 identically.
    Since aa=ab=ba=bb=0 in H, all inserted-product f2 terms vanish.
    The four f2 slots (a,b),(a,a),(b,a),(b,b) are distinct and unrestricted.
    This is their full 12-parameter image, not one chosen defining system.
    """
    c, masks = heisenberg_contraction()
    c.validate()
    m = len(masks)
    a, b = masks.index(1), masks.index(2)
    h1 = [i for i, degree in enumerate(c.target_degrees) if degree == 1]
    for i, j, k in product(range(m), repeat=3):
        x, y, z = basis(m, i), basis(m, j), basis(m, k)
        assert c.product(c.product(x, y), z) == c.product(x, c.product(y, z))
    t = masks.index(8)
    assert c.product(basis(m, a), basis(m, t)) != c.product(basis(m, t), basis(m, a))
    reps = (c.transfer((a, a, b)), c.transfer((b, b, a)))
    columns = []
    for slot in range(4):
        for j in h1:
            x = basis(m, j)
            if slot == 0: value, out = c.product(basis(m, a), x), 0
            elif slot == 1: value, out = c.product(x, basis(m, b)), 0
            elif slot == 2: value, out = c.product(basis(m, b), x), 1
            else: value, out = c.product(x, basis(m, a)), 1
            columns.append(value + zero(m) if out == 0 else zero(m) + value)
    flattened = reps[0] + reps[1]
    # ac and bc are independent detecting coordinates; every ambiguity column
    # vanishes there, whereas the obstruction takes values (1,-1).
    witness_positions = (masks.index(5), m + masks.index(6))
    assert all(all(col[k] == 0 for k in witness_positions) for col in columns)
    assert tuple(flattened[k] for k in witness_positions) == (1, -1)
    one_columns = [col[:m] for col in columns[:6]]
    assert rref_rank(one_columns) == 2
    assert rref_rank(one_columns + list(reps)) == 4
    return {"coefficient_field": "Q", "receiver": "H(Lambda(a,b,c,t), dc=ab)",
            "ordinary_betti_numbers": [1, 3, 4, 3, 1], "cohomology_dimension": m,
            "strict_E4512_associativity_basis_triples": m ** 3,
            "ordinary_E43_commutativity": False, "E43_hostile": "a*t=at, t*a=-at over Q",
            "b1_zero": True, "f1": "identity", "arity2_places_no_restriction_on_f2": True,
            "full_relevant_f2_parameters": len(columns), "f2_slots": [["a", "b"], ["a", "a"], ["b", "a"], ["b", "b"]],
            "full_f2_image_rank_on_pair_of_triples": rref_rank(columns),
            "single_triple_full_ambiguity_rank": rref_rank(one_columns),
            "two_obstruction_classes_mod_common_ambiguity_rank": rref_rank(one_columns + list(reps)) - rref_rank(one_columns),
            "obstruction_representatives_in_mask_basis": [encode(v) for v in reps],
            "cohomology_masks": list(masks), "full_ambiguity_columns": [encode(v) for v in columns],
            "annihilating_coordinate_positions": list(witness_positions), "detected_R3_values": [1, -1],
            "delta_f3_image_rank": 0, "zero_in_full_affine_obstruction_set": False,
            "conclusion": "No A-infinity morphism to strict cohomology with f1=id, for ANY f2 or f3.",
            "nonclaim": "No universal obstruction solver in every arity or native CE-to-ordered strict DGA map.",
            "automatic_promotions": 0}


def derive_eckmann_hilton(horizontal, vertical, unit):
    """Reject absent common units/interchange, then return law derivations."""
    n = len(horizontal)
    if not n or type(horizontal) is not tuple or type(vertical) is not tuple or len(vertical) != n:
        raise ValueError("two finite total operations on the SAME doubly based carrier required")
    if type(unit) is not int or not 0 <= unit < n:
        raise ValueError("unit outside carrier")
    for op in (horizontal, vertical):
        if any(type(row) is not tuple or len(row) != n or any(type(v) is not int or not 0 <= v < n for v in row) for row in op):
            raise ValueError("total operation table required")
        if any(op[unit][a] != a or op[a][unit] != a for a in range(n)):
            raise ValueError("common two-sided unit missing")
    for a, b, c, d in product(range(n), repeat=4):
        if vertical[horizontal[a][b]][horizontal[c][d]] != horizontal[vertical[a][c]][vertical[b][d]]:
            raise ValueError(f"interchange fails at {(a, b, c, d)}")
    eq = all(horizontal[a][b] == vertical[a][b] for a, b in product(range(n), repeat=2))
    comm = all(horizontal[a][b] == horizontal[b][a] for a, b in product(range(n), repeat=2))
    assoc = all(horizontal[horizontal[a][b]][c] == horizontal[a][horizontal[b][c]] for a, b, c in product(range(n), repeat=3))
    assert eq and comm and assoc
    return {"carrier_size": n, "operation_equality": eq, "E43": comm, "E4512": assoc,
            "producer": "common-two-sided-unit plus interchange", "associativity_assumed": False,
            "scope": "one typed doubly based endomorphism carrier", "automatic_promotions": 0}


def qmul(a, b):
    # Signed quaternion units: positive 1,i,j,k are 0,1,2,3; negatives +4.
    units = ((0, 1, 2, 3), (1, 4, 3, 6), (2, 7, 4, 1), (3, 2, 5, 4))
    raw = units[a % 4][b % 4]
    return raw % 4 + 4 * ((a // 4 + b // 4 + raw // 4) % 2)


def qinv(a):
    return a if a % 4 == 0 else (a + 4) % 8


def qaction(g, h):
    return qmul(qmul(g, h), qinv(g))


def crossed_module_client():
    """The nonabelian central crossed module Q8 -> V4, kernel C2."""
    for h in range(8):
        assert qmul(0, h) == qmul(h, 0) == h
        assert qmul(h, qinv(h)) == qmul(qinv(h), h) == 0
    for h, k, l in product(range(8), repeat=3):
        assert qmul(qmul(h, k), l) == qmul(h, qmul(k, l))
        assert qmul(h, k) % 4 == (h % 4) ^ (k % 4)
    for g, h in product(range(4), range(8)):
        assert qaction(g, h) % 4 == h % 4
    for h, k in product(range(8), repeat=2):
        assert qaction(h % 4, k) == qmul(qmul(h, k), qinv(h))
    for g, l, h in product(range(4), range(4), range(8)):
        assert qaction(g ^ l, h) == qaction(g, qaction(l, h))
    for g, h, k in product(range(4), range(8), range(8)):
        assert qaction(g, qmul(h, k)) == qmul(qaction(g, h), qaction(g, k))

    def horizontal(x, y):
        h, g = x; k, l = y
        return qmul(h, qaction(g, k)), g ^ l

    def vertical(upper, lower):
        h, g = lower; k, target = upper
        if target != (h % 4) ^ g:
            raise ValueError("vertical source/target mismatch")
        return qmul(k, h), g

    count = 0
    for h, k, u, v, g, l in product(range(8), range(8), range(8), range(8), range(4), range(4)):
        a, b = (h, g), (k, l)
        c, d = (u, (h % 4) ^ g), (v, (k % 4) ^ l)
        assert horizontal(vertical(c, a), vertical(d, b)) == vertical(horizontal(c, d), horizontal(a, b))
        count += 1
    kernel = (0, 4)
    htable = tuple(tuple(kernel.index(horizontal((x, 0), (y, 0))[0]) for y in kernel) for x in kernel)
    vtable = tuple(tuple(kernel.index(vertical((x, 0), (y, 0))[0]) for y in kernel) for x in kernel)
    result = derive_eckmann_hilton(htable, vtable, 0)
    assert horizontal((0, 1), (0, 1))[1] != 1
    assert qaction(1, 2) != 2
    return {"crossed_module": "Q8 -> Q8/{+1,-1}=V4", "source_nonabelian": qmul(1, 2) != qmul(2, 1),
            "boundary_nontrivial": True, "kernel_size": 2, "typed_interchange_cases": count,
            "doubly_based_law_producer": result,
            "wrong_base_hostile": "End(g), g nonidentity: horizontal sends base g to g*g, not to g.",
            "missing_Peiffer_hostile": {"h": 1, "k": 2, "trivial_action_value": 2, "required_conjugation_value": qaction(1, 2)}}


def receipt():
    positive = square_zero_ideal_example()
    strict = positive.strict_descent()
    assert strict["kernel_is_two_sided_ideal"] and not strict["inclusion_multiplicative"] and not strict["binary_lift_zero"]
    checked = 0
    for arity in range(3, 7):
        for args in product(range(2), repeat=arity):
            assert positive.transfer(args) == zero(2)
            checked += 1
    negative, _ = heisenberg_contraction()
    return {"schema": "Theory312RankLawProducers-v1", "eckmann_hilton": crossed_module_client(),
            "strict_descent_positive": strict, "positive_higher_basis_checks_arities_3_to_6": checked,
            "nonformal_strict_descent_rejection": negative.strict_descent(),
            "noncontractible_ternary_obstruction": ternary_obstruction(),
            "Whitney_ideal_hostile": {"kernel_element": "t^2-t", "I_f": [0, 0], "I_f_dt": "-1/6"},
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
