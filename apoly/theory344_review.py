"""Independent tiny-module enumeration and integral cubical review for344.

No native candidate generation, promotion, atlas mutation or receipt writes.
Polynomial arithmetic and section enumeration below do not call the native
Smith/RREF routines; only the final comparison invokes the changed receiver.
"""
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
import json

BASELINE = "0f1ce7377c7e119d811b1a3617b83ff320656bc0"
FOUNDATION = "14f680b01682bc7cae1e88d740a04c0c9626b7be"


def padd(a, b, ell):
    return tuple((x+y) % ell for x, y in zip(a, b))


def pmul(a, b, ell):
    return tuple(sum(a[j]*b[k-j] for j in range(k+1)) % ell
                 for k in range(len(a)))


def act(A, v, ell, B):
    return tuple(tuple(sum(pmul(p, q, ell)[k] for p, q in zip(row, v)) % ell
                       for k in range(B)) for row in A)


def vectors(n, ell, B):
    return tuple(product(tuple(product(range(ell), repeat=B)), repeat=n))


def xpower(v, k, B):
    return tuple((0,)*min(k, B)+p[:max(B-k, 0)] for p in v)


def field_dimension(cardinality, ell):
    answer = 0
    while cardinality > 1:
        assert cardinality % ell == 0
        cardinality //= ell
        answer += 1
    return answer


def independent_profiles(D, ell, B):
    n, m = len(D[0]), len(D)
    domain, codomain = vectors(n, ell, B), vectors(m, ell, B)
    z = ((0,)*B,)*m
    kernel = tuple(v for v in domain if act(D, v, ell, B) == z)
    image = tuple(sorted({act(D, v, ell, B) for v in domain}))
    def quotient_class(v):
        return min(tuple(padd(a, b, ell) for a, b in zip(v, y)) for y in image)
    representatives = tuple(sorted({quotient_class(v) for v in codomain}))
    out = {}
    for name, elements in (("kernel", kernel), ("image", image),
                           ("cokernel", representatives)):
        ranks = []
        for k in range(B+1):
            vals = {xpower(v, k, B) for v in elements}
            if name == "cokernel":
                vals = {quotient_class(v) for v in vals}
            ranks.append(field_dimension(len(vals), ell))
        lengths = []
        for k in range(1, B+1):
            multiplicity = ranks[k-1]-2*ranks[k]+(ranks[k+1] if k < B else 0)
            lengths.extend([k]*multiplicity)
        out[name] = dict(dimension=ranks[0], x_power_ranks=ranks,
                         cyclic_lengths=lengths)
    return out, image


def actual_sections(D, ell, B):
    """Enumerate actual restrictions im(D)->domain, deduping phantom columns."""
    n, m = len(D[0]), len(D)
    _, image = independent_profiles(D, ell, B)
    choices = {}
    for coefficients in product(range(ell), repeat=n*m*B):
        S = [[coefficients[(i*m+j)*B:(i*m+j+1)*B] for j in range(m)]
             for i in range(n)]
        restriction = tuple(act(S, y, ell, B) for y in image)
        if all(act(D, s, ell, B) == y for s, y in zip(restriction, image)):
            choices[restriction] = dict(zip(image, restriction))
    return tuple(choices.values()), image


def actual_diagram_count(p):
    ell, B = p["ell"], p["B"]
    objects = {v["id"]: v["D"] for v in p["objects"]}
    ids = list(objects)
    pools, images = {}, {}
    for v, D in objects.items():
        pools[v], images[v] = actual_sections(D, ell, B)
    count = 0
    for section_tuple in product(*(pools[v] for v in ids)):
        sections = dict(zip(ids, section_tuple))
        compatible = True
        for e in p["arrows"]:
            u, v = e["source"], e["target"]
            for y in images[u]:
                py = act(e["target_map"], y, ell, B)
                if act(e["source_map"], sections[u][y], ell, B) != sections[v][py]:
                    compatible = False
                    break
            if not compatible:
                break
        count += compatible
    return count, {v: len(pools[v]) for v in ids}


def packet(objects, arrows, B=1, mode="noninvertible-square"):
    import theory344_uniform as native
    p = native.fixture(mode)
    p.update(ell=2, B=B, objects=objects, arrows=arrows)
    return p


def module_cases():
    def node(i, D):
        return dict(id=i, D=D)
    def edge(i, u, v, T, P):
        return dict(id=i, source=u, target=v, source_map=T, target_map=P)
    z, one, x = [0, 0], [1, 0], [0, 1]
    D = [[one, z]]
    def retract(h):
        return [[one, z], [h, z]]
    return {
        "disappearing-kernel": packet([node("s", [[[0]]]), node("t", [[[1]]])],
            [edge("e", "s", "t", [[[0]]], [[[0]]])]),
        "disappearing-image": packet([node("s", [[[1]]]), node("t", [[[0]]])],
            [edge("e", "s", "t", [[[0]]], [[[0]]])]),
        "zero-source-cokernel": packet([node("s", [[[1]]]), node("t", [[[1]], [[0]]])],
            [edge("e", "s", "t", [[[0]]], [[[0]], [[0]]])]),
        "changed-rectangular-shapes": packet(
            [node("s", [[[1], [0]]]), node("t", [[[1]], [[0]]])],
            [edge("e", "s", "t", [[[1], [0]]], [[[1]], [[0]]])]),
        "noninvertible-split-square": packet([node("s", D), node("t", D)],
            [edge("e", "s", "t", retract(x), [[one]])], B=2),
        "parallel-local-global-obstruction": packet([node("v", D)],
            [edge("e0", "v", "v", retract(z), [[one]]),
             edge("ex", "v", "v", retract(x), [[one]])],
            B=2, mode="parallel-choice"),
        "compatible-three-stage-tower": packet(
            [node("v0", D), node("v1", D), node("v2", D)],
            [edge("e01", "v0", "v1", retract(x), [[one]]),
             edge("e12", "v1", "v2", retract(z), [[one]])],
            B=2, mode="finite-tower"),
        "unsplit-image-x": packet([node("v", [[x]])], [], B=2),
        "zero-image-unique-section": packet([node("v", [[[0], [0]]])], []),
        "phantom-off-image-excluded": packet(
            [node("v", [[[1], [0]], [[0], [0]]])], []),
    }


def review_modules():
    import theory344_uniform as native
    results = {}
    for name, p in module_cases().items():
        expected_count, local_counts = actual_diagram_count(p)
        row = dict(expected_actual_section_count=expected_count,
                   independent_object_section_counts=local_counts,
                   exhaustive_polynomial_arithmetic=True)
        try:
            result = native.receive_packet(deepcopy(p))["analysis"]["result"]
            choice = result["finite_section_choices"]
            native_count = choice.get("solution_count", 0)
            assert native_count == expected_count, (native_count, expected_count)
            for obj in p["objects"]:
                independent, _ = independent_profiles(obj["D"], p["ell"], p["B"])
                actual = result["objects"][obj["id"]]["profiles"]
                for label, profile in independent.items():
                    assert all(actual[label][k] == v for k, v in profile.items())
            row.update(status="independently-checked", native_section_count=native_count)
        except Exception as exc:
            row.update(status="receiver-defect", error_type=type(exc).__name__,
                       error_message=str(exc))
        results[name] = row
    p = module_cases()["parallel-local-global-obstruction"]
    individually = []
    for e in p["arrows"]:
        local = deepcopy(p)
        local["arrows"] = [deepcopy(e)]
        individually.append(actual_diagram_count(local)[0])
    assert individually == [1, 1]
    results["parallel-local-global-obstruction"]["single_arrow_actual_counts"] = individually
    return results


def cubical_matrices(axes):
    """Independent oriented vertices/axis edges/squares, no native simplex calls."""
    from itertools import combinations
    vertices = tuple(product(*(range(a) for a in axes)))
    vi = {v: i for i, v in enumerate(vertices)}
    edges = tuple((v, a) for v in vertices for a in range(len(axes)))
    ei = {e: i for i, e in enumerate(edges)}
    squares = tuple((v, a, b) for v in vertices for a, b in combinations(range(len(axes)), 2))
    def moved(v, axis):
        out = list(v)
        out[axis] = (out[axis]+1) % axes[axis]
        return tuple(out)
    d1 = [[0]*len(edges) for _ in vertices]
    for j, (v, a) in enumerate(edges):
        d1[vi[v]][j] -= 1
        d1[vi[moved(v, a)]][j] += 1
    d2 = [[0]*len(squares) for _ in edges]
    for j, (v, a, b) in enumerate(squares):
        for e, coefficient in (((v, a), 1), ((moved(v, a), b), 1),
                               ((moved(v, b), a), -1), ((v, b), -1)):
            d2[ei[e]][j] += coefficient
    return d1, d2


def review_cubical_integral():
    from sage.all import matrix, ZZ
    result = {}
    for axes in ((3, 3), (3, 3, 3), (3, 3, 3, 3)):
        d1, d2 = cubical_matrices(axes)
        A, B = matrix(ZZ, d1), matrix(ZZ, d2)
        assert not A*B
        smith = B.smith_form()[0]
        nonzero = [abs(int(smith[i, i])) for i in range(min(smith.dimensions())) if smith[i, i]]
        assert all(x == 1 for x in nonzero)
        V, d = len(d1), len(axes)
        rank1, rank2 = A.rank(), len(nonzero)
        assert rank1 == V-1 and rank2 == (d-1)*V+1-d
        # Compute actual integral images from saturated integer cycle lattices.
        fold1 = matrix(ZZ, d, d*V, lambda i, j: int(i == j % d))
        image1 = fold1*A.right_kernel_matrix().transpose()
        smith1 = image1.smith_form()[0]
        fold1_diagonal = [abs(int(smith1[i, i])) for i in range(d)]
        pairs = tuple(combinations(range(d), 2))
        fold2 = matrix(ZZ, len(pairs), len(d2[0]), lambda i, j: int(i == j % len(pairs)))
        image2 = fold2*B.right_kernel_matrix().transpose()
        smith2 = image2.smith_form()[0]
        fold2_diagonal = [abs(int(smith2[i, i])) for i in range(len(pairs))]
        assert fold1_diagonal == [3]*d and fold2_diagonal == [9]*len(pairs)
        result["x".join(map(str, axes))] = dict(vertices=V, axes=d,
            boundary1_rank=int(rank1), boundary2_rank=rank2,
            nonzero_boundary2_smith_diagonal=sorted(set(nonzero)),
            graph_H1_rank=d*V-int(rank1), filled_H1_rank=d,
            filled_two_skeleton_H2_rank=len(d2[0])-rank2,
            full_torus_H2_rank=d*(d-1)//2,
            integral_fold_image_diagonal=list(axes),
            integral_fold_cokernel_cyclic_orders=list(axes),
            computed_integral_H1_fold_image_smith_diagonal=fold1_diagonal,
            computed_integral_H2_fold_image_smith_diagonal=fold2_diagonal,
            fold_space_map_exists_for_bouquet_after_fills=False)
    return result


def metric_exponents(n=4):
    """Independent density/Hilbert exponents for g_c=c²g, not a force sample."""
    return {str(q): dict(form_density_exponent=n-2*q,
        fixed_marked_current_coefficient_exponent=2*q-n,
        identity_form_Hilbert_unitary_exponent=q-n//2,
        fixed_marked_current_unitary_pullback_exponent=q-n//2)
        for q in range(n+1)}


def chain_sum(*terms):
    answer = {}
    for chain, coefficient in terms:
        for k, v in chain.items():
            answer[k] = answer.get(k, 0)+coefficient*v
    return {k: v for k, v in answer.items() if v}


def oriented_sign(vertices):
    return (-1)**sum(a > b for i, a in enumerate(vertices) for b in vertices[i+1:])


def face_boundary(cell):
    return [(cell[:i]+cell[i+1:], (-1)**i) for i in range(len(cell))] if len(cell) > 1 else []


def independent_tensor_boundary(chain):
    terms = []
    for (left, right), c in chain.items():
        terms.extend(({(face, right): c*s}, 1) for face, s in face_boundary(left))
        terms.extend(({(left, face): c*s*(-1)**(len(left)-1)}, 1)
                     for face, s in face_boundary(right))
    return chain_sum(*terms)


def encode_vertex(point, axes):
    index, multiplier = 0, 1
    for p, a in zip(point, axes):
        index += (p % a)*multiplier
        multiplier *= a
    return index


def decode_vertex(index, axes):
    point = []
    for a in axes:
        point.append(index % a)
        index //= a
    assert index == 0
    return tuple(point)


@lru_cache(None)
def independent_simplices(axes):
    levels = [set() for _ in range(len(axes)+1)]
    for origin in product(*(range(a) for a in axes)):
        for order in permutations(range(len(axes))):
            point = list(origin)
            entered = [encode_vertex(point, axes)]
            for a in order:
                point[a] += 1
                entered.append(encode_vertex(point, axes))
            for size in range(1, len(axes)+2):
                levels[size-1].update(tuple(sorted(t)) for t in combinations(entered, size))
    return tuple(frozenset(s) for s in levels)


def independent_lifts(target, source, cell):
    anchor = decode_vertex(cell[0], target)
    lifted = []
    for vertex in cell:
        point = decode_vertex(vertex, target)
        differences = tuple((p-a) % period for p, a, period in zip(point, anchor, target))
        assert all(v in (0, 1, a-1) for v, a in zip(differences, target))
        lifted.append(tuple(a+(-1 if v == period-1 else v)
                            for a, v, period in zip(anchor, differences, target)))
    result = []
    for digits in product(*(range(b//a) for a, b in zip(target, source))):
        entered = tuple(encode_vertex(tuple(p+d*a for p, d, a in zip(point, digits, target)), source)
                        for point in lifted)
        sigma, epsilon = tuple(sorted(entered)), oriented_sign(entered)
        assert sigma in independent_simplices(tuple(source))[len(sigma)-1]
        result.append((sigma, epsilon))
    return result


def independent_first_projection(chain, source, target):
    terms = []
    for (left, right), c in chain.items():
        entered = tuple(encode_vertex(decode_vertex(v, source), target) for v in left)
        assert len(set(entered)) == len(left)
        terms.append(({(tuple(sorted(entered)), right): c*oriented_sign(entered)}, 1))
    return chain_sum(*terms)


def independent_right_transfer(chain, target, source):
    return chain_sum(*[({(left, sigma): c*epsilon}, 1) for (left, right), c in chain.items()
                       for sigma, epsilon in independent_lifts(target, source, right)])


def independent_diagonal(cell):
    return {(cell[:i+1], cell[i:]): 1 for i in range(len(cell))}


def independent_hierarchy_residual(chart, points, cell):
    n, i, j = len(points)-1, points[0], points[-1]
    dims = chart.dimensions
    if n == 1:
        lhs = chain_sum(*[(independent_first_projection(independent_diagonal(sigma), dims[j], dims[i]), epsilon)
                          for sigma, epsilon in independent_lifts(dims[i], dims[j], cell)])
        rhs = independent_right_transfer(independent_diagonal(cell), dims[i], dims[j])
        return chain_sum((lhs, 1), (rhs, -1))
    k = points[1]
    terms = [(chain_sum(*[(independent_first_projection(chart.H(points[1:], sigma), dims[k], dims[i]), epsilon)
                         for sigma, epsilon in independent_lifts(dims[i], dims[k], cell)]), 1)]
    terms.extend((chart.H(points[:k]+points[k+1:], cell), (-1)**k) for k in range(1, n))
    terms.append((independent_right_transfer(chart.H(points[:-1], cell), dims[points[-2]], dims[j]), (-1)**n))
    delta = chain_sum(*terms)
    return chain_sum((delta, -1 if n == 2 else 1))


def review_native_square_maps():
    import theory344_overlap as native
    axes = (3,)*4
    inventory = independent_simplices(axes)
    vertices = tuple(product(range(3), repeat=4))
    vi = {v: i for i, v in enumerate(vertices)}
    pairs = tuple(combinations(range(4), 2))
    def move(v, a):
        p = list(v)
        p[a] = (p[a]+1) % 3
        return tuple(p)
    def edge(v, a):
        entered = (encode_vertex(v, axes), encode_vertex(move(v, a), axes))
        return {tuple(sorted(entered)): oriented_sign(entered)}
    seam_squares = 0
    for v in vertices:
        for pair_index, (a, b) in enumerate(pairs):
            address = 6*vi[v]+pair_index
            square = native.native_square(address)
            assert all(t in inventory[2] for t in square)
            observed = chain_sum(*[({f: c*s}, 1) for t, c in square.items()
                                  for f, s in face_boundary(t)])
            expected = chain_sum((edge(v, a), 1), (edge(move(v, a), b), 1),
                                 (edge(move(v, b), a), -1), (edge(v, b), -1))
            assert observed == expected
            seam_squares += v[a] == 2 or v[b] == 2
    return dict(independently_generated_native_cell_counts=[len(s) for s in inventory],
                exact_native_square_chain_maps=486, seam_square_chain_maps=seam_squares,
                native_membership_and_signed_boundary_checked=True,
                graph_order_not_native_vertex_order=True)


def review_hierarchy():
    import theory344_overlap as native
    result = {}
    for axes in ((3,), (3, 4), (3, 3, 3)):
        levels = independent_simplices(axes)
        addresses = []
        for degree, level in enumerate(levels):
            decoded = {tuple(native.cell_record(axes, degree, k)["vertices"])
                       for k in range(len(level))}
            assert decoded == set(level)
            addresses.append(len(level))
        assert list(native.cell_counts(axes)) == addresses
        d = len(axes)
        stages = tuple(tuple(2 if a == i else 1 for a in range(d)) for i in reversed(range(d)))
        # The final identity occurrence tests n>d vanishing without occurrence erasure.
        chart = native.IndexedHierarchy(axes, stages+((1,)*d,))
        witness_chart = native.IndexedHierarchy(axes, stages)
        cell = native.witness_cell(witness_chart)
        closure = tuple(f for size in range(1, len(cell)+1) for f in combinations(cell, size))
        checked, nonclosed, nonzero, erased_input_failures = 0, 0, 0, 0
        for n in range(1, d+2):
            for points in combinations(range(d+2), n+1):
                local_cell = independent_lifts(axes, chart.dimensions[points[0]], cell)[0][0]
                local_closure = tuple(f for size in range(1, len(local_cell)+1)
                                      for f in combinations(local_cell, size))
                for face in local_closure:
                    H = chart.H(points, face)
                    input_faces = chain_sum(*[(chart.H(points, f), s) for f, s in face_boundary(face)])
                    expected = independent_hierarchy_residual(chart, points, face)
                    observed = chain_sum((independent_tensor_boundary(H), 1), (input_faces, -(-1)**n))
                    assert observed == expected, (axes, points, face)
                    for left, right in H:
                        assert left in independent_simplices(chart.dimensions[points[0]])[len(left)-1]
                        assert right in independent_simplices(chart.dimensions[points[-1]])[len(right)-1]
                    checked += 1
                    nonclosed += bool(input_faces)
                    nonzero += bool(H)
                    erased_input_failures += independent_tensor_boundary(H) != expected
        result["x".join(map(str, axes))] = dict(all_native_cell_decoder_counts=addresses,
            independently_reconstructed_Hom_columns=checked, nonzero_columns=nonzero,
            nonzero_input_differential_columns=nonclosed,
            erased_input_differential_counterexamples=erased_input_failures,
            final_identity_occurrence_retained=True, signs_and_all_input_faces_checked=True)
    return result


def complex_norm(z):
    return z[0]**2+z[1]**2


def review_metric():
    import theory344_pole as native
    comparisons, finite_exterior = 0, 0
    for c in map(Fraction, ("1/4", "1/2", "1", "2", "4")):
        for convention in native.CONVENTIONS:
            fixed = convention == "fixed-marked-functionals"
            for eps in ((Fraction(0), Fraction(0)), (Fraction(-3), Fraction(0)),
                        (Fraction(1, 5), Fraction(1, 3))):
                p = native.fixture()
                p.update(scale=str(c), force_convention=convention,
                         epsilon=[str(z) for z in eps])
                r = native.receive_packet(p)["analysis"]["result"]
                a = (1+(eps[0]-1)/c**2, eps[1]/c**2) if fixed else eps
                scale = c**-4 if fixed else Fraction(1)
                t, b0, q0 = Fraction(p["model_time"]), Fraction(p["model_b0"]), Fraction(p["model_q0"])
                tau = t/c**2
                expected_model = scale*b0*q0/(tau**3*(b0*complex_norm(a)+q0*tau))
                assert Fraction(r["model"]["without_mass_factor"]) == expected_model
                assert [Fraction(z) for z in r["effective_old_epsilon"]] == list(a)
                assert Fraction(r["native_wall_center"]) == (1-c**2 if fixed else 0)
                assert r["fixed_epsilon_heat_threshold"] == (3 if complex_norm(a) else 4)
                assert all(Fraction(r["form_density_scales"][str(q)]) == c**(4-2*q) for q in range(5))
                # Independently selected 2-mode real forces B=(1,1),Q=(1,-1).
                # This control is not an actual Abel eigencomponent extraction.
                w1, w2 = Fraction(1, 4), Fraction(1, 32)
                energy_first = w1*complex_norm((a[0]+1, a[1]))+w2*complex_norm((a[0]-1, a[1]))
                energy_second = scale*(w1+w2)
                cross = ((w1*(a[0]+1)+w2*(a[0]-1)), (w1+w2)*a[1])
                determinant = energy_first*energy_second-scale*complex_norm(cross)
                assert determinant == 4*scale*w1*w2
                assert determinant/energy_first == scale*(4*w1*w2/energy_first)
                comparisons += 1
                finite_exterior += 1
        for lam in (Fraction(2), Fraction(5)):
            actual = Fraction(1)+(lam-1)/c**2
            assert native.affine_eigenvalue(lam, c) == actual
            assert actual-lam/c**2 == 1-c**-2
    return dict(independent_density_clock_wall_model_comparisons=comparisons,
        independent_two_mode_complex_Gram_and_exterior_checks=finite_exterior,
        source_force_degrees=[1, 2], ambient_real_dimension=4,
        fixed_current_B_scale="c^-2", fixed_current_Q_added_B="1-c^-2",
        fixed_current_ordinary_leading_coefficients={"EB":"c^4*b0", "Delta":"c^10*b0*q0", "Sigma":"c^6*q0"},
        covariant_ordinary_leading_coefficients={"EB":"c^8*b0", "Delta":"c^14*b0*q0", "Sigma":"c^6*q0"},
        actual_operator_clock="A_c=1+c^-2*(A-1)",
        joint_fixed_current_wall="epsilon=1-c^2", joint_covariant_wall="epsilon=0",
        Mellin_mass_tilt="exp[-(c^2-1)*tau];cannot-be-omitted",
        exterior_spectral_pushforward="lambda->2+c^-2*(lambda-2)",
        compact_window_guard="analytic-t<=c_min^2*t0;1/16-only-model-clock-diagnostic",
        collapse_reopening="new-uniform-heat-remainders-required;along-c^2=t-the-old-clock-tau=1",
        eigenvalue_one_not_claimed_native_degree_two_cube_mode=True,
        controls_are_actual_Abel_eigencomponents=False,
        full_Fox_spectrum_or_Schur_positive_spectral_measure_inferred=False)


def review_finite_hodge():
    from math import comb
    from sage.all import matrix, ZZ
    d0, d1 = cubical_matrices((3,)*4)
    A, B = matrix(ZZ, d0), matrix(ZZ, d1)
    L0, G1 = A*A.transpose(), A.transpose()*A
    L1 = G1+B*B.transpose()
    # Stronger than comparing finite eigenvalues: verify the actual degree-one
    # operator in the supplied vertex-major/axis-slot basis is four copies L0.
    assert all(L1[4*v+i, 4*w+j] == (L0[v, w] if i == j else 0)
               for v in range(81) for w in range(81) for i in range(4) for j in range(4))
    p0 = {3*r: comb(4, r)*2**r for r in range(5)}
    polynomial = L0.charpoly()
    z = polynomial.parent().gen()
    expected = polynomial.parent()(1)
    for lam, multiplicity in p0.items():
        expected *= (z-lam)**multiplicity
    assert polynomial == expected
    # AB and BA have the same nonzero singular spectrum; no d2 computation
    # or atlas-metadata incidence is required for the graph-only profile.
    assert A.rank() == 80
    traces = {str(k): [int((M**k).trace()) for M in (L0, G1, L1)] for k in range(1, 5)}
    assert all(vals[0] == vals[1] and vals[2] == 4*vals[0] for vals in traces.values())
    vertices = tuple(product(range(3), repeat=4))
    winding = matrix(ZZ, 4, 324, lambda i, j: int(j % 4 == i and vertices[j//4][i] == 2))
    assert winding*B == 0
    loops = matrix(ZZ, 324, 4)
    for i in range(4):
        for k in range(3):
            v = tuple(k if a == i else 0 for a in range(4))
            loops[4*vertices.index(v)+i, i] = 1
    assert winding*loops == matrix.identity(ZZ, 4)
    pulledback = matrix(ZZ, 4, 324, lambda i, j: int(j % 4 == i))
    assert pulledback*loops == 3*matrix.identity(ZZ, 4)
    isolated_coboundary = list(B.row(0))
    assert sum(bool(x) for x in isolated_coboundary) == 6
    return dict(actual_operator_identity="L1[(v,i),(w,j)]=delta_ij*L0[v,w]",
        independent_integer_vertex_characteristic_polynomial_verified=True,
        independent_first_four_trace_moments=traces,
        vertex_multiplicities=[1, 8, 24, 32, 16],
        graph_one_multiplicities=[244, 8, 24, 32, 16],
        filled_one_multiplicities=[4, 32, 96, 128, 64],
        eigenvalues=[0, 3, 6, 9, 12], winding_pairing="I4", quotient_pullback_pairing="3I4",
        isolated_edge_native_square_coboundaries=6,
        unit_cell_inner_product_required=True, finite_not_Abel_or_tracial=True)


def review_resource_guards():
    import theory344_overlap as native
    from theory316_services import literal
    axes = (3,)*5
    count = native.cell_counts(axes)[2]
    assert count == 43740
    values = [(i*i+3*i+1) % 23-11 for i in range(count)]
    chunks = [[start, values[start:start+4000]] for start in range(0, count, 4000)]
    recipe = native.coefficient_recipe(axes, 2, "chunks", chunks)
    literal(recipe)
    a = native.IndexedCochain(recipe, axes, 2)
    assert all(a.at_index(i) == v for i, v in enumerate(values))
    rejections = []
    def reject(label, fn):
        try:
            fn()
        except ValueError:
            rejections.append(label)
        else:
            raise AssertionError("missing resource guard: "+label)
    reject("flat43740coefficients", lambda: literal({"coefficients": values}))
    reject("flat933120topcoefficients", lambda: literal({"coefficients": [0]*933120}))
    for label in ("missing-chunk", "reordered-chunks", "boolean-coefficient"):
        wrong = deepcopy(recipe)
        if label == "missing-chunk":
            wrong["chunks"].pop()
        elif label == "reordered-chunks":
            wrong["chunks"].reverse()
        else:
            wrong["chunks"][0][1][0] = True
        reject(label, lambda w=wrong: native.IndexedCochain(w, axes, 2))
    wrong = native.fixture("arbitrary-dimensional-hierarchy")
    wrong["recipe"]["global_mesh_materialized"] = False
    reject("nested-false-not-integer-zero", lambda: native.receive_packet(wrong))
    wrong2 = native.fixture("arbitrary-dimensional-hierarchy")
    wrong2["address_budget"] = 1
    reject("public-budget-is-frozen", lambda: native.receive_packet(wrong2))
    chart = native.IndexedHierarchy((3, 3), ((2, 1), (1, 2)), address_budget=1)
    cell = native.witness_cell(chart)
    reject("class-recursive-address-budget", lambda: chart.H((0, 1, 2), cell))
    sheet_chart = native.IndexedHierarchy((3,), ((257,),))
    reject("class-full-sheet-budget", lambda: sheet_chart.H((0, 1), (0,)))
    return dict(arbitrary_integer_coefficients_losslessly_checked=count,
        accepted_contiguous_chunk_count=len(chunks), hostile_rejections=rejections,
        ingress_envelope_unchanged=True, sparse_or_affine_substitution_for_rejected_vector=False,
        public_default_recipe_not_general_variable_dimension_port=True)


def certificate():
    return dict(schema="Theory344IndependentReview-v1", baseline=BASELINE,
        foundation=FOUNDATION, automatic_promotions=0,
        authority="independent-bounded-exact-enumeration-and-integral-incidence;advisory",
        modules=review_modules(), cubical=review_cubical_integral(), hierarchy=review_hierarchy(),
        native_square_maps=review_native_square_maps(),
        metric=review_metric(),
        finite_Hodge=review_finite_hodge(),
        resource_guards=review_resource_guards(),
        homothety_density_exponents=metric_exponents(),
        unchanged_clients=["Hodge", "categorical-Kahler", "discrete-Lie", "superrigidity"])


if __name__ == "__main__":
    result = certificate()
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))
    if any(row["status"] != "independently-checked" for row in result["modules"].values()):
        raise SystemExit(1)
