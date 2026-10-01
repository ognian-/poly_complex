"""Bounded source-instance checks, not whole-paper or atlas theorem promotion."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product


P1 = ["00000", "10000", "01000", "10100", "01100", "10010", "01010",
      "11110", "00001", "10001", "01001", "00101", "00011"]
PSTAR = ["0000", "0001", "1100", "1010", "1001", "0110", "0101", "0011", "1111"]
HEIGHT_ROWS = [("01100", "10001", "10100", "01001"),
               ("10100", "00011", "10010", "00101"),
               ("01010", "00101", "01100", "00011"),
               ("10010", "01001", "01010", "10001")]


def check_02778():
    vectors = [tuple(map(int, vertex)) for vertex in P1]
    target = (1, 1, 1, 1, 2)
    fiber = [c for c in combinations_with_replacement(range(len(vectors)), 3)
             if tuple(sum(vectors[i][j] for i in c) for j in range(5)) == target]
    counts = [tuple(c.count(i) for i in range(len(vectors))) for c in fiber]
    # At fixed multidegree the positive difference has the same degree as the
    # negative difference. A common monomial factor leaves a degree<=2 move.
    edges = [(i, j) for i, j in combinations(range(len(fiber)), 2)
             if sum(max(0, a - b) for a, b in zip(counts[i], counts[j])) <= 2]
    remaining = set(range(len(fiber)))
    components = []
    while remaining:
        todo, component = [min(remaining)], set()
        while todo:
            current = todo.pop()
            if current in component:
                continue
            component.add(current)
            todo.extend(b if a == current else a for a, b in edges
                        if a == current or b == current)
        remaining -= component
        components.append(sorted(component))
    star_vectors = [tuple(map(int, vertex)) for vertex in PSTAR]
    hole = (1, 1, 1, 0)
    decompositions = [(a, b) for a, b in combinations_with_replacement(range(9), 2)
                      if tuple(star_vectors[a][j] + star_vectors[b][j]
                               for j in range(4)) == hole]
    cone_vertices = ["0000", "1100", "1010", "0110"]
    cone_sum = tuple(sum(Fraction(int(vertex[j]), 2) for vertex in cone_vertices)
                     for j in range(4))
    height_sum = dict.fromkeys(P1, 0)
    for a, b, c, d in HEIGHT_ROWS:
        height_sum[a] += 1
        height_sum[b] += 1
        height_sum[c] -= 1
        height_sum[d] -= 1
    assert len(fiber) == 5 and sorted(map(len, components)) == [1, 4]
    assert not decompositions and cone_sum == hole
    assert all(value == 0 for value in height_sum.values())
    return {"fiber_monomials": [[P1[i] for i in c] for c in fiber],
            "quadratic_edges": edges, "components": components,
            "Pstar_decompositions": decompositions, "height_sum": height_sum,
            "scope": "exact displayed instances only; no census or atlas binding",
            "automatic_promotions": 0}


def check_matrix_mechanisms():
    """Finite real-matrix controls, not the general analytic source theorem.

    For phi(T)=tr(TT*)+tr((TT*)^2), the z*zbar coefficient follows
    directly by multiplying A+zB+zbar C+z*zbar D, independently of
    the source's spectral functional calculus.
    """
    def transpose(a):
        return tuple(zip(*a))

    def multiply(a, b):
        return tuple(tuple(sum(x * y for x, y in zip(row, column))
                           for column in zip(*b)) for row in a)

    def trace(a):
        return sum(a[i][i] for i in range(len(a)))

    def inspect(t, s):
        tt, st = transpose(t), transpose(s)
        a, b = multiply(t, tt), multiply(s, tt)
        c, d = multiply(t, st), multiply(s, st)
        direct = trace(d) + trace(multiply(a, d)) + trace(multiply(d, a))
        direct += trace(multiply(b, c)) + trace(multiply(c, b))
        spectral = trace(d) + 2 * trace(multiply(a, d))
        spectral += 2 * trace(multiply(multiply(s, multiply(tt, t)), st))
        assert direct == spectral
        assert direct >= trace(d)
        return direct

    matrices = [((a,), (b,)) for a, b in product((-1, 0, 1), repeat=2)]
    count = 0
    for t, s in product(matrices, repeat=2):
        inspect(t, s)
        count += 1
    identity = ((1, 0), (0, 1))
    repeated_value = inspect(identity, identity)
    assert repeated_value == 10
    # Erasing the linear term gives phi=tr((TT*)^2). At T=0 its
    # mixed Hessian is zero even for nonzero S, not strictly positive.
    zero_limit_hostile = inspect(((0,), (0,)), ((1,), (0,))) - 1
    assert zero_limit_hostile == 0
    # A complemented isometry alone does not make compression multiplicative.
    swap = ((0, 1), (1, 0))
    compressed_swap = swap[0][0]
    compressed_product = multiply(swap, swap)[0][0]
    assert compressed_swap == 0 and compressed_product == 1
    return {"schema": "SeptemberFiniteMatrixControls-v1",
            "real_two_by_one_hessian_cases": count,
            "repeated_singular_value_control": repeated_value,
            "zero_limit_hostile_hessian": zero_limit_hostile,
            "compression_of_swap": compressed_swap,
            "compression_of_swap_squared": compressed_product,
            "authority": "exact-finite-computational",
            "scope": "displayed real finite matrix instances; no general source theorem or atlas binding",
            "automatic_promotions": 0}


def check_commutator_encoding_and_witness():
    """Exact finite controls for 05386; not its primary-decomposition theorem."""
    def multiply(a, b):
        return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                           for j in range(2)) for i in range(2))

    def encode(a):
        return (a[0][0] - a[1][1], a[0][1] + a[1][0],
                a[0][1] - a[1][0])

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1],
                a[2] * b[0] - a[0] * b[2],
                a[0] * b[1] - a[1] * b[0])

    def twist(a):
        return (-a[0], -a[1], a[2])

    matrices = [((a, b), (c, d))
                for a, b, c, d in product((-1, 0, 1), repeat=4)]
    count = 0
    for a, b in product(matrices, repeat=2):
        ab, ba = multiply(a, b), multiply(b, a)
        bracket = tuple(tuple(ab[i][j] - ba[i][j] for j in range(2))
                        for i in range(2))
        assert encode(bracket) == twist(cross(encode(a), encode(b)))
        count += 1

    basis = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

    def recursive_value(vectors):
        value = cross(vectors[0], vectors[1])
        for vector in vectors[2:]:
            value = cross(twist(value), vector)
        return value

    def jacobian(vectors):
        # Each variable block occurs linearly. Replacing a block by a basis
        # vector evaluates its exact partial derivative, not a numerical step.
        columns = []
        for index in range(len(vectors)):
            for vector in basis:
                replaced = list(vectors)
                replaced[index] = vector
                columns.append(recursive_value(replaced))
        return [list(row) for row in zip(*columns)]

    def rank(matrix):
        rows = [[Fraction(value) for value in row] for row in matrix]
        pivot_row = 0
        for column in range(len(rows[0])):
            found = next((i for i in range(pivot_row, len(rows))
                          if rows[i][column]), None)
            if found is None:
                continue
            rows[pivot_row], rows[found] = rows[found], rows[pivot_row]
            pivot = rows[pivot_row][column]
            rows[pivot_row] = [value / pivot for value in rows[pivot_row]]
            for i in range(len(rows)):
                if i != pivot_row:
                    scale = rows[i][column]
                    rows[i] = [x - scale * y
                               for x, y in zip(rows[i], rows[pivot_row])]
            pivot_row += 1
            if pivot_row == len(rows):
                break
        return pivot_row

    q = (basis[0], basis[0])
    zero = (0, 0, 0)
    ranks = [rank(jacobian(vectors))
             for vectors in (q, (*q, zero), (*q, basis[0]))]
    assert ranks == [2, 0, 2]
    assert all(recursive_value(vectors) == zero
               for vectors in (q, (*q, zero), (*q, basis[0])))
    # The traceless-coordinate map (x,y,z)->(2x,y+z,y-z) is
    # not injective mod2: nonzero (1,0,0) has zero image.
    characteristic_two_image = tuple(value % 2 for value in (2, 0, 0))
    assert characteristic_two_image == zero
    return {"schema": "SeptemberCommutatorFiniteControls-v1",
            "matrix_pair_cases": count,
            "inherited_rank": ranks[0], "zero_padding_rank": ranks[1],
            "transverse_extension_rank": ranks[2],
            "characteristic_two_nonzero_preimage": [1, 0, 0],
            "characteristic_two_image": list(characteristic_two_image),
            "authority": "exact-finite-computational",
            "scope": "finite encoding and k2-to-k3 witness controls only; no general radicality, component count or atlas binding",
            "automatic_promotions": 0}


if __name__ == "__main__":
    import json
    print(json.dumps(check_02778(), sort_keys=True, indent=2))
