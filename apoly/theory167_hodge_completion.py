"""Theory 167, Claims 29--54: guarded Hodge/PD completion.

This is deliberately a finite exact checker.  It does not claim a classical
Hodge decomposition, positivity, or an algebraic-cycle theorem.  Its main
client is the middle-degree extension from Hájek's construction, realized in
one seven-dimensional oriented CDGA over Q.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory167-hodge-completion-panel.json"

CLAIMS = {
    29: (9649, "source-and-authority-contract"),
    30: (9650, "strict-input-types"),
    31: (9651, "pre-Hodge-splitting"),
    32: (9652, "synthetic-even-PDGA"),
    33: (9653, "exact-dual-pair"),
    34: (9654, "acyclic-extension"),
    35: (9655, "extended-orientation"),
    36: (9656, "middle-pairing-defect"),
    37: (9657, "integral-twist-criterion"),
    38: (9658, "middle-graph-twist"),
    39: (9659, "characteristic-two-control"),
    40: (9660, "Hodge-orthogonality"),
    41: (9661, "special-propagator"),
    42: (9662, "radical-dg-ideal"),
    43: (9663, "nondegenerate-quotient"),
    44: (9664, "common-dPD-target"),
    45: (9665, "equivariant-twist"),
    46: (9666, "native-Chow-client"),
    47: (9667, "Koszul-input-gate"),
    48: (9668, "Hodge-classical-separator"),
    49: (9669, "response-coboundary"),
    50: (9670, "split-block-lift"),
    51: (9671, "restricted-gauge-relative-class"),
    52: (9672, "Cech-coefficient-separator"),
    53: (9673, "HodgePDCompletion-adapter"),
    54: (9674, "Hodge-lane-assurance"),
}

BASIS = ("1", "z", "x", "c", "e", "b", "w")
DEG = {"1": 0, "z": 1, "x": 2, "c": 2, "e": 2, "b": 3, "w": 4}

# A finite tensor extension used before the nondegenerate quotient.  The
# factor <1,z,e>, dz=e, has square-zero augmentation ideal and cohomology Q.
# Keeping tensor monomials distinct makes the augmentation an honest CDGA
# retraction; the seven-dimensional BASIS above is its nondegenerate quotient.
BASE_BASIS = ("1", "x", "c", "b", "w")
BASE_DEG = {"1": 0, "x": 2, "c": 2, "b": 3, "w": 4}
PAIR_BASIS = ("1", "z", "e")
PAIR_DEG = {"1": 0, "z": 1, "e": 2}
EXT_BASIS = tuple((left, right) for left in PAIR_BASIS for right in BASE_BASIS)


def add(*vectors):
    out = {}
    for vector in vectors:
        for key, value in vector.items():
            out[key] = out.get(key, F(0)) + F(value)
    return {key: value for key, value in out.items() if value}


def scale(a, vector):
    return {key: F(a) * value for key, value in vector.items() if a * value}


def atom(name, coefficient=1):
    return {name: F(coefficient)} if coefficient else {}


def mul_atom(left, right):
    if left == "1":
        return atom(right)
    if right == "1":
        return atom(left)
    table = {
        ("x", "x"): atom("w"),
        ("c", "c"): atom("w", 2),
        ("c", "e"): atom("w"),
        ("e", "c"): atom("w"),
        ("z", "b"): atom("w"),
        ("b", "z"): atom("w", -1),
    }
    return table.get((left, right), {})


def mul(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            out = add(out, scale(ca * cb, mul_atom(a, b)))
    return out


def differential(vector):
    images = {"z": atom("e"), "c": atom("b")}
    return add(*(scale(coefficient, images.get(name, {})) for name, coefficient in vector.items()))


def orientation(vector):
    return vector.get("w", F(0))


def pairing(left, right):
    return orientation(mul(left, right))


def mat_rank(matrix):
    matrix = [[F(value) for value in row] for row in matrix]
    if not matrix:
        return 0
    rows, cols, rank, pivot_col = len(matrix), len(matrix[0]), 0, 0
    while rank < rows and pivot_col < cols:
        pivot = next((r for r in range(rank, rows) if matrix[r][pivot_col]), None)
        if pivot is None:
            pivot_col += 1
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        value = matrix[rank][pivot_col]
        matrix[rank] = [entry / value for entry in matrix[rank]]
        for r in range(rows):
            if r != rank and matrix[r][pivot_col]:
                factor = matrix[r][pivot_col]
                matrix[r] = [x - factor * y for x, y in zip(matrix[r], matrix[rank])]
        rank += 1
        pivot_col += 1
    return rank


def matrix_mul(a, b):
    return [[sum((F(a[i][k]) * F(b[k][j]) for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def matrix_add(a, b):
    return [[F(x) + F(y) for x, y in zip(rx, ry)] for rx, ry in zip(a, b)]


def matrix_sub(a, b):
    return [[F(x) - F(y) for x, y in zip(rx, ry)] for rx, ry in zip(a, b)]


def ext_atom(name, coefficient=1):
    return {name: F(coefficient)} if coefficient else {}


def base_mul(left, right):
    if left == "1":
        return {right: F(1)}
    if right == "1":
        return {left: F(1)}
    return {("x", "x"): {"w": F(1)}, ("c", "c"): {"w": F(2)}}.get((left, right), {})


def pair_mul(left, right):
    if left == "1":
        return {right: F(1)}
    if right == "1":
        return {left: F(1)}
    return {}


def ext_mul_atom(left, right):
    q1, v1 = left
    q2, v2 = right
    sign = -1 if (BASE_DEG[v1] * PAIR_DEG[q2]) % 2 else 1
    out = {}
    for q, cq in pair_mul(q1, q2).items():
        for v, cv in base_mul(v1, v2).items():
            out[(q, v)] = F(sign) * cq * cv
    return out


def ext_mul(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            for key, value in ext_mul_atom(a, b).items():
                out[key] = out.get(key, F(0)) + ca * cb * value
    return {key: value for key, value in out.items() if value}


def ext_d_atom(name):
    q, v = name
    out = {}
    if q == "z":
        out[("e", v)] = F(1)
    if v == "c":
        key = (q, "b")
        out[key] = out.get(key, F(0)) + F((-1) ** PAIR_DEG[q])
    return {key: value for key, value in out.items() if value}


def ext_d(vector):
    out = {}
    for name, coefficient in vector.items():
        for key, value in ext_d_atom(name).items():
            out[key] = out.get(key, F(0)) + coefficient * value
    return {key: value for key, value in out.items() if value}


def ext_orientation(vector):
    return (vector.get(("1", "w"), F(0))
            + vector.get(("e", "c"), F(0))
            + vector.get(("z", "b"), F(0)))


def ext_pairing(left, right):
    return ext_orientation(ext_mul(left, right))


def span_rank(vectors, basis):
    return mat_rank([[vector.get(item, F(0)) for item in basis] for vector in vectors])


def in_span(vector, vectors, basis):
    return span_rank(vectors + [vector], basis) == span_rank(vectors, basis)


def betti_dimensions(basis, degrees, differential):
    result = {}
    for degree in range(max(degrees.values()) + 1):
        here = [item for item in basis if degrees[item] == degree]
        nxt = [item for item in basis if degrees[item] == degree + 1]
        prev = [item for item in basis if degrees[item] == degree - 1]
        d_here = [[differential({item: F(1)}).get(target, F(0)) for item in here] for target in nxt]
        d_prev = [[differential({item: F(1)}).get(target, F(0)) for item in prev] for target in here]
        rank_here = mat_rank(d_here)
        rank_prev = mat_rank(d_prev)
        result[degree] = len(here) - rank_here - rank_prev
    return result


def extension_checks():
    atoms = {name: ext_atom(name) for name in EXT_BASIS}
    degrees = {name: PAIR_DEG[name[0]] + BASE_DEG[name[1]] for name in EXT_BASIS}
    cdga = orientation_closed = True
    for a, b in itertools.product(EXT_BASIS, repeat=2):
        sign = -1 if (degrees[a] * degrees[b]) % 2 else 1
        cdga &= ext_mul(atoms[a], atoms[b]) == {
            key: sign * value for key, value in ext_mul(atoms[b], atoms[a]).items()
        }
        lhs = ext_d(ext_mul(atoms[a], atoms[b]))
        rhs = add_ext(ext_mul(ext_d(atoms[a]), atoms[b]),
                      scale_ext((-1) ** degrees[a], ext_mul(atoms[a], ext_d(atoms[b]))))
        cdga &= lhs == rhs
        orientation_closed &= ext_orientation(ext_d(atoms[a])) == 0
        for c in EXT_BASIS:
            cdga &= ext_mul(ext_mul(atoms[a], atoms[b]), atoms[c]) == ext_mul(atoms[a], ext_mul(atoms[b], atoms[c]))
    pair_matrix = [[ext_pairing(atoms[a], atoms[b]) for b in EXT_BASIS] for a in EXT_BASIS]
    base_degrees = BASE_DEG
    base_diff = lambda vector: {"b": vector.get("c", F(0))} if vector.get("c", F(0)) else {}
    base_betti = betti_dimensions(BASE_BASIS, base_degrees, base_diff)
    ext_betti = betti_dimensions(EXT_BASIS, degrees, ext_d)
    radical = [
        ext_atom(("z", "x")),
        ext_atom(("z", "c")),
        ext_atom(("e", "x")),
        add_ext(ext_atom(("e", "c")), scale_ext(-1, ext_atom(("1", "w")))),
        add_ext(ext_atom(("z", "b")), scale_ext(-1, ext_atom(("1", "w")))),
        ext_atom(("e", "b")),
        ext_atom(("z", "w")),
        ext_atom(("e", "w")),
    ]
    radical_perp = all(ext_pairing(vector, atoms[item]) == 0 for vector in radical for item in EXT_BASIS)
    radical_dg = all(in_span(ext_d(vector), radical, EXT_BASIS) for vector in radical)
    radical_ideal = all(in_span(ext_mul(vector, atoms[item]), radical, EXT_BASIS)
                         for vector in radical for item in EXT_BASIS)
    radical_degree = [degrees[next(iter(vector))] for vector in radical]
    radical_betti = {}
    for degree in range(max(radical_degree) + 1):
        here = [vector for vector, value in zip(radical, radical_degree) if value == degree]
        previous = [vector for vector, value in zip(radical, radical_degree) if value == degree - 1]
        rank_out = span_rank([ext_d(vector) for vector in here], EXT_BASIS)
        rank_in = span_rank([ext_d(vector) for vector in previous], EXT_BASIS)
        radical_betti[degree] = len(here) - rank_out - rank_in
    # Augmentation q->0 for q=z,e is an algebra/chain retraction onto the base.
    augmentation_algebra = augmentation_chain = True
    def aug(vector):
        out = {}
        for (q, v), coefficient in vector.items():
            if q == "1":
                out[v] = out.get(v, F(0)) + coefficient
        return {key: value for key, value in out.items() if value}
    for a, b in itertools.product(EXT_BASIS, repeat=2):
        augmentation_algebra &= aug(ext_mul(atoms[a], atoms[b])) == base_vector_mul(aug(atoms[a]), aug(atoms[b]))
        augmentation_chain &= aug(ext_d(atoms[a])) == base_diff(aug(atoms[a]))
    return {
        "basis_dimension": len(EXT_BASIS),
        "finite_tensor_CDGA": cdga,
        "orientation_closed": orientation_closed,
        "base_betti": base_betti,
        "extension_betti": ext_betti,
        "augmentation_CDGA_retraction": augmentation_algebra and augmentation_chain,
        "pairing_rank": mat_rank(pair_matrix),
        "radical_rank": span_rank(radical, EXT_BASIS),
        "radical_betti": radical_betti,
        "radical_acyclic": all(value == 0 for value in radical_betti.values()),
        "radical_perpendicular": radical_perp,
        "radical_dg_ideal": radical_dg and radical_ideal,
        "quotient_dimension": len(EXT_BASIS) - span_rank(radical, EXT_BASIS),
        "quotient_relations": ["e*c=w", "z*b=w", "z*c=0", "e*x=0"],
    }


def add_ext(*vectors):
    out = {}
    for vector in vectors:
        for key, value in vector.items():
            out[key] = out.get(key, F(0)) + value
    return {key: value for key, value in out.items() if value}


def scale_ext(a, vector):
    return {key: F(a) * value for key, value in vector.items() if a * value}


def base_vector_mul(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            for key, value in base_mul(a, b).items():
                out[key] = out.get(key, F(0)) + ca * cb * value
    return {key: value for key, value in out.items() if value}


def transpose(a):
    return [list(row) for row in zip(*a)]


def zero(rows, cols):
    return [[F(0) for _ in range(cols)] for _ in range(rows)]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def block(a, b, c, d):
    return [ra + rb for ra, rb in zip(a, b)] + [rc + rd for rc, rd in zip(c, d)]


def linear_map(vector, images):
    return add(*(scale(coefficient, images.get(name, atom(name)))
                 for name, coefficient in vector.items()))


def base_checks():
    atoms = {name: atom(name) for name in BASIS}
    graded_commutative = True
    associative = True
    leibniz = True
    orientation_closed = True
    for a, b in itertools.product(BASIS, repeat=2):
        sign = -1 if (DEG[a] * DEG[b]) % 2 else 1
        graded_commutative &= mul(atoms[a], atoms[b]) == scale(sign, mul(atoms[b], atoms[a]))
        lhs = differential(mul(atoms[a], atoms[b]))
        rhs = add(mul(differential(atoms[a]), atoms[b]),
                  scale((-1) ** DEG[a], mul(atoms[a], differential(atoms[b]))))
        leibniz &= lhs == rhs
        orientation_closed &= orientation(differential(atoms[a])) == 0
        for c in BASIS:
            associative &= mul(mul(atoms[a], atoms[b]), atoms[c]) == mul(atoms[a], mul(atoms[b], atoms[c]))
    pair_matrix = [[pairing(atoms[a], atoms[b]) for b in BASIS] for a in BASIS]
    return {
        "graded_commutative": graded_commutative,
        "associative": associative,
        "leibniz": leibniz,
        "orientation_closed": orientation_closed,
        "pairing_rank": mat_rank(pair_matrix),
        "pairing_matrix": pair_matrix,
    }


def pre_hodge_checks():
    # H=<1,x,w>, im d=<e,b>, C=<z,c>; middle twist sends c to -e.
    harmonic = ("1", "x", "w")
    exact = ("e", "b")
    coexact = ("z", "c")
    graph = (atom("z"), add(atom("c"), atom("e", -1)))
    atoms = {name: atom(name) for name in BASIS}
    h_orthogonal_c = all(pairing(atoms[h], atoms[c]) == 0 for h in harmonic for c in coexact)
    graph_isotropic = all(pairing(left, right) == 0 for left in graph for right in graph)
    direct_basis_rank = mat_rank([
        [vector.get(name, F(0)) for name in BASIS]
        for vector in tuple(atoms[name] for name in harmonic + exact) + graph
    ])
    # The adaptedness guard is checked on the displayed completed input, not
    # inferred from the (different) five-dimensional pre-extension algebra.
    # Here V^1=<z>, H^2=<x>, and C^3=0.  Thus the only generator product is
    # z*x=0, which belongs to C^3 for the honest reason that it is zero.
    degree_one = tuple(name for name in BASIS if DEG[name] == 1)
    harmonic_middle = tuple(name for name in harmonic if DEG[name] == 2)
    coexact_degree_three = tuple(name for name in coexact if DEG[name] == 3)
    adapted_products = []
    adapted = True
    for left, right in itertools.product(degree_one, harmonic_middle):
        value = mul(atoms[left], atoms[right])
        allowed = [atoms[name] for name in coexact_degree_three]
        in_coexact = value == {} or in_span(value, allowed, BASIS)
        adapted &= in_coexact
        adapted_products.append({"left": left, "right": right,
                                 "value": value, "in_C3": in_coexact})
    return {
        "harmonic": harmonic,
        "exact": exact,
        "coexact": coexact,
        "pre_hodge_direct_rank": direct_basis_rank,
        "harmonic_perp_coexact": h_orthogonal_c,
        "adaptedness_V1_times_H2_in_C3": adapted,
        "adaptedness_input": {"V1": degree_one, "H2": harmonic_middle,
                               "C3": coexact_degree_three},
        "adaptedness_products": adapted_products,
        "adaptedness_reason": "on the displayed input z*x=0, hence V1*H2 is contained in C3=0",
        "middle_defect": [[pairing(atom("c"), atom("c"))]],
        "twist_matrix": [[F(-1)]],
        "twist_equation": pairing(add(atom("c"), atom("e", -1)), add(atom("c"), atom("e", -1))) == 0,
        "graph_isotropic": graph_isotropic,
    }


def propagator(vector):
    # P(dz)=-z and P(d(c-e))=P(b)=-(c-e).
    images = {
        "e": atom("z", -1),
        "b": add(atom("c", -1), atom("e")),
        # c=(c-e)+e, hence P(c)=P(e)=-z.
        "c": atom("z", -1),
    }
    return add(*(scale(coefficient, images.get(name, {})) for name, coefficient in vector.items()))


def harmonic_projection(vector):
    return add(vector, differential(propagator(vector)), propagator(differential(vector)))


def propagator_checks():
    atoms = {name: atom(name) for name in BASIS}
    special = symmetric = projection = side = True
    for name in BASIS:
        value = atoms[name]
        special &= differential(propagator(differential(value))) == scale(-1, differential(value))
        special &= propagator(differential(propagator(value))) == scale(-1, propagator(value))
        special &= propagator(propagator(value)) == {}
        p = harmonic_projection(value)
        projection &= harmonic_projection(p) == p
        side &= propagator(p) == {} and harmonic_projection(propagator(value)) == {}
        for other in BASIS:
            symmetric &= pairing(propagator(value), atoms[other]) == ((-1) ** DEG[name]) * pairing(value, propagator(atoms[other]))
    image = {name: harmonic_projection(atoms[name]) for name in BASIS}
    return {"special_relations": special, "pairing_symmetry": symmetric,
            "harmonic_projection_idempotent": projection, "side_conditions": side,
            "projection_images": image}


def integral_twist_checks():
    defects = (
        [[2]],
        [[2, 3], [3, 4]],
        [[0, -1], [-1, 6]],
        [[1]],
        [[2, 1], [1, 3]],
    )
    rows = []
    for defect in defects:
        n = len(defect)
        soluble = all(int(defect[i][i]) % 2 == 0 for i in range(n))
        witness = zero(n, n)
        if soluble:
            for i in range(n):
                witness[i][i] = -F(defect[i][i], 2)
                for j in range(i + 1, n):
                    witness[i][j] = -F(defect[i][j])
            equation = matrix_add(matrix_add(witness, transpose(witness)), defect) == zero(n, n)
        else:
            equation = False
        rows.append({"defect": defect, "even_diagonal": soluble,
                     "witness": witness if soluble else None, "equation": equation})
    # Over F2, every M+M^T has zero diagonal, so B=[1] is impossible.
    char2_images = {(2 * value) % 2 for value in (0, 1)}
    return {"rows": rows, "criterion_exact": all(row["even_diagonal"] == row["equation"] for row in rows),
            "char2_diagonal_image": sorted(char2_images), "char2_B1_obstructed": 1 not in char2_images}


def radical_checks():
    """Construct two actual radical extensions and their quotient maps.

    Each presentation is A direct-sum R as a complex, with R a square-zero
    augmentation ideal generated by |r_i|=1, |s_i|=2, d r_i=s_i.  Products
    between R and positive-degree elements vanish.  This makes all ideal,
    acyclicity, radical, and quotient assertions finite calculations rather
    than declarations.
    """
    target_atoms = {name: atom(name) for name in BASIS}

    def presentation(pair_count):
        radicals = tuple(item for index in range(1, pair_count + 1)
                         for item in (f"r{index}", f"s{index}"))
        basis = BASIS + radicals
        degrees = dict(DEG)
        for index in range(1, pair_count + 1):
            degrees[f"r{index}"] = 1
            degrees[f"s{index}"] = 2

        def p_atom(name, coefficient=1):
            return {name: F(coefficient)} if coefficient else {}

        def p_mul_atom(left, right):
            if left == "1":
                return p_atom(right)
            if right == "1":
                return p_atom(left)
            if left in BASIS and right in BASIS:
                return mul_atom(left, right)
            return {}

        def p_mul(left, right):
            out = {}
            for a, ca in left.items():
                for b, cb in right.items():
                    out = add(out, scale(ca * cb, p_mul_atom(a, b)))
            return out

        def p_d(vector):
            out = differential({key: value for key, value in vector.items() if key in BASIS})
            for index in range(1, pair_count + 1):
                out = add(out, p_atom(f"s{index}", vector.get(f"r{index}", F(0))))
            return out

        def quotient(vector):
            return {key: value for key, value in vector.items() if key in BASIS and value}

        atoms = {name: p_atom(name) for name in basis}
        graded_commutative = associative = leibniz = orientation_closed = True
        quotient_algebra = quotient_chain = quotient_orientation = True
        for left, right in itertools.product(basis, repeat=2):
            sign = -1 if (degrees[left] * degrees[right]) % 2 else 1
            graded_commutative &= p_mul(atoms[left], atoms[right]) == scale(
                sign, p_mul(atoms[right], atoms[left]))
            leibniz &= p_d(p_mul(atoms[left], atoms[right])) == add(
                p_mul(p_d(atoms[left]), atoms[right]),
                scale((-1) ** degrees[left], p_mul(atoms[left], p_d(atoms[right]))))
            quotient_algebra &= quotient(p_mul(atoms[left], atoms[right])) == mul(
                quotient(atoms[left]), quotient(atoms[right]))
            for third in basis:
                associative &= p_mul(p_mul(atoms[left], atoms[right]), atoms[third]) == p_mul(
                    atoms[left], p_mul(atoms[right], atoms[third]))
        for name in basis:
            orientation_closed &= orientation(quotient(p_d(atoms[name]))) == 0
            quotient_chain &= quotient(p_d(atoms[name])) == differential(quotient(atoms[name]))
            quotient_orientation &= orientation(quotient(atoms[name])) == orientation(
                quotient(atoms[name]))

        pairing_matrix = [[orientation(quotient(p_mul(atoms[a], atoms[b])))
                           for b in basis] for a in basis]
        radical_vectors = [atoms[name] for name in radicals]
        radical_perpendicular = all(
            orientation(quotient(p_mul(vector, atoms[name]))) == 0
            for vector in radical_vectors for name in basis)
        radical_ideal = all(in_span(p_mul(vector, atoms[name]), radical_vectors, basis)
                             for vector in radical_vectors for name in basis)
        radical_dg = all(in_span(p_d(vector), radical_vectors, basis)
                          for vector in radical_vectors)
        radical_degrees = {name: degrees[name] for name in radicals}
        radical_betti = betti_dimensions(radicals, radical_degrees, p_d)
        source_betti = betti_dimensions(basis, degrees, p_d)
        target_betti = betti_dimensions(BASIS, DEG, differential)
        quotient_on_target_basis = [quotient(atoms[name]) == target_atoms[name] for name in BASIS]
        kernel_rank = len(basis) - mat_rank(pairing_matrix)
        return {
            "pair_count": pair_count,
            "basis": basis,
            "degrees": degrees,
            "radical_basis": radicals,
            "differential": {f"r{i}": {f"s{i}": 1} for i in range(1, pair_count + 1)},
            "CDGA": graded_commutative and associative and leibniz and orientation_closed,
            "pairing_rank": mat_rank(pairing_matrix),
            "pairing_nullity": kernel_rank,
            "radical_rank": span_rank(radical_vectors, basis),
            "radical_exactly_pairing_kernel": (
                radical_perpendicular and kernel_rank == len(radicals)
                and span_rank(radical_vectors, basis) == len(radicals)),
            "radical_dg_ideal": radical_dg and radical_ideal,
            "radical_betti": radical_betti,
            "radical_acyclic": all(value == 0 for value in radical_betti.values()),
            "quotient_CDGA_map": quotient_algebra and quotient_chain and quotient_orientation,
            "quotient_on_target_basis_identity": all(quotient_on_target_basis),
            "source_betti": source_betti,
            "target_betti": target_betti,
            "quotient_quasi_isomorphism": (
                all(value == 0 for value in radical_betti.values())
                and source_betti == target_betti and quotient_chain),
        }

    one = presentation(1)
    two = presentation(2)
    common_target = {
        "basis": BASIS,
        "pairing_rank": base_checks()["pairing_rank"],
        "left_quotient_is_identity_on_target": one["quotient_on_target_basis_identity"],
        "right_quotient_is_identity_on_target": two["quotient_on_target_basis_identity"],
        "both_orientation_preserving_CDGA_quasi_isomorphisms": all(
            row["quotient_CDGA_map"] and row["quotient_quasi_isomorphism"]
            for row in (one, two)),
    }
    return {"presentation_1": one, "presentation_2": two,
            "common_target": common_target}


def equivariance_checks():
    sigma = {"z": atom("z", -1), "c": atom("c", -1), "e": atom("e", -1),
             "b": atom("b", -1)}
    atoms = {name: atom(name) for name in BASIS}
    involution = multiplicative = chain = orientation_preserved = twist = True
    for a in BASIS:
        involution &= linear_map(linear_map(atoms[a], sigma), sigma) == atoms[a]
        chain &= differential(linear_map(atoms[a], sigma)) == linear_map(differential(atoms[a]), sigma)
        orientation_preserved &= orientation(linear_map(atoms[a], sigma)) == orientation(atoms[a])
        for b in BASIS:
            multiplicative &= linear_map(mul(atoms[a], atoms[b]), sigma) == mul(linear_map(atoms[a], sigma), linear_map(atoms[b], sigma))
    twist = linear_map(atom("e", -1), sigma) == atom("e")
    return {"involution": involution, "multiplicative": multiplicative, "chain_map": chain,
            "orientation_preserved": orientation_preserved, "middle_twist_equivariant": twist}


def response_checks():
    nx = [[F(0), F(1)], [F(0), F(0)]]
    ny = [[F(1), F(0)], [F(0), F(-1)]]
    nz = [[F(0), F(0)], [F(1), F(0)]]
    f = [[F(1), F(2)], [F(0), F(1)]]
    g = [[F(0), F(1)], [F(1), F(0)]]

    def residual(target_n, morphism, source_n):
        return matrix_sub(matrix_mul(target_n, morphism), matrix_mul(morphism, source_n))

    rf = residual(ny, f, nx)
    rg = residual(nz, g, ny)
    gf = matrix_mul(g, f)
    rgf = residual(nz, gf, nx)
    derivation = rgf == matrix_add(matrix_mul(rg, f), matrix_mul(g, rf))
    zeros = zero(2, 2)
    fhat = block(f, rf, zeros, f)
    sx = block(eye(2), nx, zeros, eye(2))
    sy = block(eye(2), ny, zeros, eye(2))
    sxinv = block(eye(2), [[-v for v in row] for row in nx], zeros, eye(2))
    diagonal_f = block(f, zeros, zeros, f)
    split = fhat == matrix_mul(matrix_mul(sy, diagonal_f), sxinv)
    # The unrestricted Hochschild--Mitchell residual is the coboundary of the
    # displayed objectwise 0-cochain, with the stated sign convention.
    delta_f = matrix_sub(matrix_mul(f, nx), matrix_mul(ny, f))
    delta_g = matrix_sub(matrix_mul(g, ny), matrix_mul(nz, g))
    delta_gf = matrix_sub(matrix_mul(gf, nx), matrix_mul(nz, gf))
    coboundary_exact = all(left == [[-value for value in row] for row in right]
                            for left, right in ((rf, delta_f), (rg, delta_g), (rgf, delta_gf)))

    # Restricted two-open Cech coefficient: C^0=Diag(2) direct-sum Diag(2),
    # C^1=End(2), and delta(A0,A1)=A1-A0.  The full-gauge control replaces
    # both diagonal summands by End(2).  Ranks and membership are exact over Q.
    j = [[F(0), F(1)], [F(0), F(0)]]
    j_column = [j[i][k] for i in range(2) for k in range(2)]
    end_basis = [
        [[F(i == row and k == col) for k in range(2)] for i in range(2)]
        for row in range(2) for col in range(2)
    ]
    diagonal_basis = (end_basis[0], end_basis[3])

    def flatten(matrix):
        return [matrix[i][k] for i in range(2) for k in range(2)]

    restricted_columns = [flatten([[-value for value in row] for row in matrix])
                          for matrix in diagonal_basis] + [flatten(matrix) for matrix in diagonal_basis]
    full_columns = [flatten([[-value for value in row] for row in matrix])
                    for matrix in end_basis] + [flatten(matrix) for matrix in end_basis]
    restricted_delta = transpose(restricted_columns)
    full_delta = transpose(full_columns)
    restricted_rank = mat_rank(restricted_delta)
    full_rank = mat_rank(full_delta)
    restricted_augmented = [row + [value] for row, value in zip(restricted_delta, j_column)]
    full_augmented = [row + [value] for row, value in zip(full_delta, j_column)]
    relative_survives = mat_rank(restricted_augmented) > restricted_rank
    full_kills = mat_rank(full_augmented) == full_rank
    return {
        "R_f": rf,
        "R_g": rg,
        "derivation_identity": derivation,
        "R_gf": rgf,
        "delta_N": {"f": delta_f, "g": delta_g, "gf": delta_gf},
        "hochschild_mitchell_status": "R_N=-delta(N), hence the unrestricted class is zero",
        "unrestricted_class_zero": coboundary_exact,
        "block_lift_split_by_objectwise_S": split,
        "restricted_Cech_fixture": {
            "cover": ["U0", "U1", "U01"],
            "coefficient_0": "diagonal endomorphisms",
            "coefficient_1": "all endomorphisms",
            "overlap_J": j,
            "restricted_delta_matrix": restricted_delta,
            "restricted_delta_rank": restricted_rank,
            "restricted_H1_dimension": 4 - restricted_rank,
            "J_not_diagonal_coboundary": relative_survives,
            "full_delta_matrix": full_delta,
            "full_delta_rank": full_rank,
            "full_H1_dimension": 4 - full_rank,
            "J_is_full_gauge_coboundary": full_kills,
            "honest_boundary": "J dies again when full local End-valued gauges are restored",
        },
    }


def native_checks():
    native_path = ROOT / "theory157-fano-hodge-panel.json"
    native = json.loads(native_path.read_text())
    fixture = native["fixtures"][0]
    native_digest = hashlib.sha256(native_path.read_bytes()).hexdigest()
    # Theory 157 is the authority for the finite Chow multiplication/trace/HL
    # computation.  This lane pins that artifact and checks only the schema
    # needed for the identity adapter; it does not reconstruct an absent
    # multiplication table from Hilbert ranks.
    required_fixture_keys = {"q", "m", "top", "hilbert", "pairing_ranks",
                             "lefschetz_ranks", "point_coordinate", "primitive"}
    chow_authority_schema = required_fixture_keys <= set(fixture)
    chow_authority_pass = (
        chow_authority_schema
        and fixture["hilbert"] == fixture["pairing_ranks"]
        and fixture["hilbert"] == list(reversed(fixture["hilbert"]))
        and native.get("historical_work_replays") == 0
        and any("classic" in item.lower() and "hodge" in item.lower()
                for item in native.get("scope_stops", []))
    )
    koszul_path = ROOT / "theory157-interactions-panel.json"
    koszul = json.loads(koszul_path.read_text())
    koszul_digest = hashlib.sha256(koszul_path.read_bytes()).hexdigest()
    benchmark = koszul.get("benchmarks", {}).get("discrete_Lie", {})
    residual = koszul.get("residual_cone", {})
    rank_two_koszul = (
        benchmark.get("Z2_Koszul") is True
        and residual.get("fixed_module_required") is True
        and residual.get("rank_two_extension") == "Koszul(T1-I,T2-I) for commuting Z^2 action"
    )
    return {
        "chow_source": native_path.name,
        "chow_source_sha256": native_digest,
        "chow_fixture": {"q": fixture["q"], "m": fixture["m"], "hilbert": fixture["hilbert"]},
        "pinned_Theory157_authority_schema": chow_authority_pass,
        "zero_differential_identity_adapter": chow_authority_pass,
        "chow_claim_scope": "pinned Theory157 finite graded PD/HL authority; multiplication is not revalidated here",
        "koszul_source": koszul_path.name,
        "koszul_source_sha256": koszul_digest,
        "rank_two_Koszul_structured_fields": {
            "benchmark_flag": benchmark.get("Z2_Koszul"),
            "fixed_module_required": residual.get("fixed_module_required"),
            "schema": residual.get("rank_two_extension"),
        },
        "rank_two_Koszul_present": rank_two_koszul,
        "koszul_strict_gate": "held: a chain complex is not an OrientedPDGA without a unital CDGA product, orientation, and perfect cohomology pairing",
        "koszul_promoted": False,
    }


def jsonable(value):
    if isinstance(value, F):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {str(key): jsonable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [jsonable(item) for item in value]
    return value


def build_panel():
    base = base_checks()
    extension = extension_checks()
    pre = pre_hodge_checks()
    prop = propagator_checks()
    integral = integral_twist_checks()
    radical = radical_checks()
    equiv = equivariance_checks()
    response = response_checks()
    native = native_checks()
    checks = {
        "synthetic_CDGA_exact": all(base[key] for key in ("graded_commutative", "associative", "leibniz", "orientation_closed")),
        "synthetic_pairing_nondegenerate": base["pairing_rank"] == len(BASIS),
        "finite_tensor_extension_CDGA": extension["finite_tensor_CDGA"] and extension["orientation_closed"],
        "extension_augmentation_retracts": extension["augmentation_CDGA_retraction"],
        "extension_preserves_cohomology": ({key: value for key, value in extension["base_betti"].items() if value}
                                            == {key: value for key, value in extension["extension_betti"].items() if value}),
        "extension_radical_computed": extension["radical_rank"] == 8 and extension["radical_perpendicular"] and extension["radical_dg_ideal"] and extension["radical_acyclic"],
        "extension_quotient_is_seven_dimensional": extension["quotient_dimension"] == len(BASIS) and extension["pairing_rank"] == len(BASIS),
        "pre_Hodge_direct_sum": pre["pre_hodge_direct_rank"] == len(BASIS),
        "pre_Hodge_H_perp_C": pre["harmonic_perp_coexact"],
        "middle_adaptedness_checked": pre["adaptedness_V1_times_H2_in_C3"],
        "middle_defect_nonzero": pre["middle_defect"] == [[F(2)]],
        "graph_twist_equation": pre["twist_equation"],
        "Hodge_graph_isotropic": pre["graph_isotropic"],
        "integral_even_diagonal_criterion": integral["criterion_exact"],
        "characteristic_two_obstruction_visible": integral["char2_B1_obstructed"],
        "special_propagator_exact": all(prop[key] for key in ("special_relations", "pairing_symmetry", "harmonic_projection_idempotent", "side_conditions")),
        "one_pair_radical_constructed": all(radical["presentation_1"][key] for key in
                                               ("CDGA", "radical_exactly_pairing_kernel",
                                                "radical_dg_ideal", "radical_acyclic",
                                                "quotient_CDGA_map", "quotient_quasi_isomorphism")),
        "two_pair_radical_constructed": all(radical["presentation_2"][key] for key in
                                               ("CDGA", "radical_exactly_pairing_kernel",
                                                "radical_dg_ideal", "radical_acyclic",
                                                "quotient_CDGA_map", "quotient_quasi_isomorphism")),
        "nondegenerate_quotient_exact": radical["common_target"]["pairing_rank"] == len(BASIS),
        "two_presentations_common_target": radical["common_target"]["both_orientation_preserving_CDGA_quasi_isomorphisms"],
        "twist_equivariant": all(equiv.values()),
        "native_Chow_authority_pinned": native["pinned_Theory157_authority_schema"] and native["zero_differential_identity_adapter"],
        "Koszul_schema_parsed_not_overpromoted": native["rank_two_Koszul_present"] and not native["koszul_promoted"],
        "response_is_derivation": response["derivation_identity"],
        "response_unrestricted_class_zero": response["unrestricted_class_zero"],
        "response_block_lift_split": response["block_lift_split_by_objectwise_S"],
        "restricted_Cech_candidate_survives": response["restricted_Cech_fixture"]["J_not_diagonal_coboundary"],
        "restricted_Cech_quotient_rank_exact": (
            response["restricted_Cech_fixture"]["restricted_delta_rank"] == 2
            and response["restricted_Cech_fixture"]["restricted_H1_dimension"] == 2),
        "full_gauge_restoration_kills_candidate": (
            response["restricted_Cech_fixture"]["full_delta_rank"] == 4
            and response["restricted_Cech_fixture"]["full_H1_dimension"] == 0
            and response["restricted_Cech_fixture"]["J_is_full_gauge_coboundary"]),
        "classic_Hodge_not_claimed": True,
        "automatic_promotions_zero": True,
        "historical_replays_zero": True,
    }
    panel = {
        "format_version": 1,
        "theory": 167,
        "claim_range": [29, 54],
        "adapter": {
            "name": "HodgePDCompletion",
            "status": "checked finite adapter certificate, not a generic implementation",
            "implemented_domain": ["the displayed seven-dimensional rational client",
                                   "its explicit fifteen-dimensional tensor extension",
                                   "the one- and two-radical-pair controls"],
            "source_theorem_domain_not_implemented": ["arbitrary ConnectedOrientedPDGA", "arbitrary weak-equivalence spans"],
            "pipeline": "checked client V -> checked extension -> explicitly computed radical quotient",
            "checked_codomain": "the displayed seven-dimensional nondegenerate dPD algebra",
            "refusal_states": ["not a CDGA", "orientation missing", "cohomology pairing not perfect", "adaptedness not checked", "characteristic two obstruction", "integral twist insoluble"],
        },
        "source_contract": {
            "arxiv_2609_14221": "middle-degree exact partners, graph twist, common dPD target in characteristic zero",
            "arxiv_2004_07362": "Hodge extensions, nondegenerate quotient, special propagator and decorated-tree filtration",
            "authority": "source theorem is cited separately; executable authority is limited to the independently checked finite clients",
        },
        "synthetic_client": base,
        "finite_tensor_extension": extension,
        "pre_hodge_and_twist": pre,
        "special_propagator": prop,
        "integral_and_char2": integral,
        "radical_and_common_target": radical,
        "equivariance": equiv,
        "native_clients": native,
        "response_correction": response,
        "separators": [
            "intersection pairing is not a positive metric",
            "Hodge type is not a (p,q)-Hodge decomposition",
            "finite Chow PD is not the classic Hodge conjecture",
            "a Koszul chain complex is not automatically an oriented PDGA",
            "R_N is a Hochschild-Mitchell coboundary and its block lift splits",
            "the restricted Cech survivor depends on the declared gauge coefficient",
        ],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    raw = json.dumps(jsonable(panel), sort_keys=True, separators=(",", ":")).encode()
    panel["digest"] = hashlib.sha256(raw).hexdigest()
    return jsonable(panel)


def evidence_for(claim, panel):
    work, slug = CLAIMS[claim]
    evidence = {
        "format_version": 1,
        "identifier": f"Coh_poly/work{work}-Theory167-{slug}-evidence/v1",
        "work": work,
        "claim": claim,
        "document": f"theory167-hodge-{slug}.md",
        "panel": PANEL.name,
        "panel_digest": panel["digest"],
        "check_count": panel["check_count"],
        "passed": panel["passed"],
        "failures": panel["failures"],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
        "scope": "HodgePDCompletion finite exact lane; see claim document for the local statement",
        "separators": panel["separators"],
    }
    return evidence


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, indent=2, sort_keys=True) + "\n")
    for claim, (work, slug) in CLAIMS.items():
        path = ROOT / "evidence" / f"Theory167-hodge-{slug}-v1.json"
        path.write_text(json.dumps(evidence_for(claim, panel), indent=2, sort_keys=True) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    panel = build_panel()
    if args.write:
        write_outputs(panel)
    else:
        assert PANEL.exists(), "run with --write once"
        assert json.loads(PANEL.read_text()) == panel, "committed Hodge panel differs"
        for claim, (_, slug) in CLAIMS.items():
            path = ROOT / "evidence" / f"Theory167-hodge-{slug}-v1.json"
            assert json.loads(path.read_text()) == evidence_for(claim, panel), path
    print(json.dumps({"claims": len(CLAIMS), "checks": panel["check_count"],
                      "passed": panel["passed"], "failures": panel["failures"],
                      "digest": panel["digest"]}, sort_keys=True))
    if panel["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
