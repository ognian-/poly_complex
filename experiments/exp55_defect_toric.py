"""Experiment 55 -- Work 40: defect, Orlik--Terao, and toric move algebra.

The experiment is deterministic and uses exact integer/rational/SymPy
arithmetic throughout.  Its assertions are the executable acceptance test for
``apoly.defect_algebra``; no finite output is promoted to a theorem about
geometric realization spaces or higher rewrite coherence.
"""

from __future__ import annotations

import os
import sys
from itertools import combinations, product

import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import defect_algebra as da
from apoly.secondary import (
    flip_graph,
    secondary_polytope_2faces,
    triangulation_value,
)


N_CHECKS = 0


def check(label: str, condition: bool, detail: str = "") -> None:
    global N_CHECKS
    N_CHECKS += 1
    if not condition:
        raise AssertionError(f"{label}: {detail}")
    suffix = f" -- {detail}" if detail else ""
    print(f"  [PASS] {label}{suffix}")


def section(title: str) -> None:
    print("\n" + "=" * 76)
    print(title)
    print("=" * 76)


def induced_square_cycles(adjacency) -> tuple[tuple[int, ...], ...]:
    """All induced four-cycles of the finite hexagon flip graph."""

    vertices = tuple(sorted(adjacency))
    squares = []
    for chosen in combinations(vertices, 4):
        chosen_set = set(chosen)
        neighbours = {
            vertex: sorted(set(adjacency[vertex]) & chosen_set)
            for vertex in chosen
        }
        if not all(len(neighbours[vertex]) == 2 for vertex in chosen):
            continue
        start = min(chosen)
        second = neighbours[start][0]
        third = next(v for v in neighbours[second] if v != start)
        fourth = next(v for v in neighbours[third] if v != second)
        if start not in neighbours[fourth]:
            raise AssertionError("induced degree-two quadruple was not a cycle")
        squares.append((start, second, third, fourth, start))
    return tuple(squares)


def universal_valuation_demo() -> dict:
    section("A. Universal signed-face valuation and its precise no-go scope")

    K = (
        da.SignedFace("a", +1, (1, 0)),
        da.SignedFace("b", +1, (0, 1)),
        da.SignedFace("unit-", -1, (0, 0)),
    )
    L = (
        da.SignedFace("ab", +1, (1, 1)),
        da.SignedFace("unit+", +1, (0, 0)),
    )
    sig_k = da.signed_face_signature(K)
    sig_l = da.signed_face_signature(L)

    check("disjoint union is signature addition",
          da.signed_face_signature(K + L)
          == da.add_signatures(sig_k, sig_l))
    check("orientation reversal is additive inverse",
          da.signed_face_signature(da.reverse_faces(K))
          == da.negate_signature(sig_k))
    check("face product is monoid-ring convolution",
          da.signed_face_signature(da.product_faces(K, L))
          == da.convolve_signatures(sig_k, sig_l))

    weight = lambda exponent: 2 ** exponent[0] * 3 ** exponent[1]
    check("every tested additive sign-local valuation factors through c_K",
          da.face_local_valuation(K, weight)
          == da.evaluate_signature(sig_k, weight),
          f"c_K={sig_k}, value={da.evaluate_signature(sig_k, weight)}")

    cancel = (
        da.SignedFace("cancel+", +1, (1, 1)),
        da.SignedFace("cancel-", -1, (1, 1)),
    )
    presentations = {"K": K, "K+cancel": K + cancel,
                     "reordered": tuple(reversed(K))}
    signature_key = lambda name: tuple(sorted(
        da.signed_face_signature(presentations[name]).items()))
    local_invariant = lambda name: da.evaluate_signature(
        da.signed_face_signature(presentations[name]), weight)
    relation = [("K", "K+cancel"), ("K+cancel", "reordered")]
    factor = da.finite_complete_no_go(
        tuple(presentations), relation, signature_key, local_invariant)
    check("complete sound relation forces the invariant through Phi",
          len(factor.quotient_values) == 1 and len(factor.components) == 1)

    rejected = False
    try:
        da.finite_complete_no_go(
            tuple(presentations), relation, signature_key,
            lambda name: len(presentations[name]))
    except ValueError as error:
        rejected = "not move-invariant" in str(error)
    check("presentation size is excluded because it is not move-invariant",
          rejected,
          "the no-go theorem needs both invariance and fiber completeness")
    return {"signature": sig_k, "factor_classes": len(factor.quotient_values)}


def orlik_terao_demo() -> dict:
    section("B. Coefficient-sensitive circuits and reciprocal linear space")

    # Four represented points/vectors of rank two.  Its circuit coefficients
    # include 2 and 3, so sign-only formulas are decisively insufficient.
    A = sp.Matrix([[1, 0, 1, 1],
                   [0, 1, 2, 3]])
    variables = sp.symbols("x0:4")
    pairs = da.orlik_terao_polynomials(A, variables)
    circuits = tuple(circuit for circuit, _ in pairs)
    polynomials = tuple(poly for _, poly in pairs)

    check("represented U(2,4) example has all four 3-circuits",
          len(circuits) == 4,
          f"coefficients={[c.coefficients for c in circuits]}")
    check("circuit coefficients are genuinely non-unimodular",
          any(abs(coefficient) > 1 for circuit in circuits
              for coefficient in circuit.coefficients))
    check("every primitive circuit vector is in ker(A)",
          all(A * sp.Matrix(c.coefficients) == sp.zeros(A.rows, 1)
              for c in circuits))
    check("D_lambda=(product x)(sum lambda/x) on the torus",
          all(da.torus_circuit_identity(c, variables) == 0 for c in circuits))

    # y=(2,5)A=(2,5,12,17), x_i=1/y_i.
    good = tuple(sp.Rational(1, y) for y in (2, 5, 12, 17))
    bad = (sp.Integer(1),) * 4
    check("all OT defects vanish at a reciprocal-rowspace torus point",
          da.reciprocal_in_rowspace(A, good)
          and da.circuit_zeroes_on_torus(A, good, variables))
    check("a point outside the reciprocal rowspace violates a circuit",
          not da.reciprocal_in_rowspace(A, bad)
          and not da.circuit_zeroes_on_torus(A, bad, variables))

    grid = (sp.Integer(-1), sp.Integer(1),
            sp.Rational(-1, 2), sp.Rational(1, 2))
    grid_agreement = 0
    grid_zeroes = 0
    for point in product(grid, repeat=4):
        in_space = da.reciprocal_in_rowspace(A, point)
        substitutions = dict(zip(variables, point))
        defects_zero = all(poly.subs(substitutions) == 0
                           for poly in polynomials)
        grid_agreement += in_space == defects_zero
        grid_zeroes += defects_zero
    check("reciprocal rowspace iff all defects vanish on a 256-point torus grid",
          grid_agreement == 256 and grid_zeroes == 2,
          "256/256 equivalences; 2 points on the reciprocal plane")

    first = circuits[0]
    sign_only = da.CircuitRelation(tuple(
        0 if coefficient == 0 else (1 if coefficient > 0 else -1)
        for coefficient in first.coefficients))
    substitutions = dict(zip(variables, good))
    check("discarding circuit magnitudes changes the torus zero set",
          da.circuit_polynomial(sign_only, variables).subs(substitutions) != 0)

    broken = da.broken_circuits(circuits)
    leading = da.groebner_leading_exponents(polynomials, variables)
    expected_leading = tuple(sorted(
        tuple(1 if i in bc else 0 for i in range(4)) for bc in broken))
    check("OT initial monomials equal the minimal broken-circuit monomials",
          leading == expected_leading,
          f"broken={broken}")

    t = sp.Symbol("t")
    hilbert = da.nbc_hilbert_series(4, broken, t)
    expected_series = (1 + 2 * t) / (1 - t) ** 2
    counts = da.monomial_ideal_hilbert_counts(leading, 6)
    check("NBC Hilbert series is (1+2t)/(1-t)^2",
          sp.factor(hilbert - expected_series) == 0,
          f"H(t)={hilbert}")
    check("standard-monomial Hilbert counts match 1,3d+1",
          counts == (1, 4, 7, 10, 13, 16, 19),
          f"degrees 0..6: {counts}")
    tx, ty, q = sp.symbols("T_x T_y q")
    tutte = da.matroid_tutte_polynomial(A, tx, ty)
    characteristic = da.matroid_characteristic_polynomial(A, q)
    check("the represented support matroid has the U(2,4) Tutte polynomial",
          tutte == tx ** 2 + 2 * tx + 2 * ty + ty ** 2,
          f"T={tutte}")
    check("its characteristic polynomial is q^2-4q+3 and matches Tutte",
          characteristic == q ** 2 - 4 * q + 3
          and characteristic
          == sp.expand((-1) ** A.rank()
                       * tutte.subs({tx: 1 - q, ty: 0})),
          f"chi={characteristic}")
    return {"circuits": len(circuits), "broken": len(broken),
            "hilbert_counts": counts, "tutte": tutte,
            "characteristic": characteristic}


def toric_hexagon_demo() -> dict:
    section("C. Work-10 hexagon as a toric fiber with a realization filter")

    a, b = sp.symbols("a b")
    labels = [1, a, b, 1, 1, 1]

    # The generic constructor is signed.  This small example displays an
    # actual negative column and checks the exact signed-unit basis theorem.
    signed = da.build_signature_matrix((
        da.SignatureColumn("a+", +1, (1,)),
        da.SignatureColumn("a+'", +1, (1,)),
        da.SignatureColumn("a-", -1, (1,)),
    ))
    signed_graver = da.signed_unit_graver_basis(signed.matrix)
    signed_markov = da.signed_unit_markov_basis(signed.matrix)
    check("signed B=[1,1,-1] has 2 minimal Markov moves and 3 Graver reps",
          len(signed_markov) == 2 and len(signed_graver) == 3
          and da.verify_signed_unit_markov_basis(
              signed.matrix, signed_markov)
          and da.verify_signed_unit_graver_basis(
              signed.matrix, signed_graver),
          f"Markov={signed_markov}, Graver modulo sign={signed_graver}")

    # A consistently oriented polygon uses the positive orientation columns.
    config = da.polygon_triangle_signature_configuration(labels, (a, b))
    B = config.matrix
    fg = flip_graph(6)
    triangulations = fg["triangulations"]
    vectors = tuple(da.triangulation_incidence_vector(t, config)
                    for t in triangulations)
    images = tuple(da.matrix_image(B, vector) for vector in vectors)
    row_sizes = tuple(sum(B[i, j] == 1 for j in range(B.cols))
                      for i in range(B.rows))
    check("hexagon signature matrix has shape 4x20 and kernel rank 16",
          B.shape == (4, 20) and B.rank() == 4 and B.cols - B.rank() == 16,
          f"rows={config.row_exponents}, class sizes={row_sizes}")
    check("monomial column classes have sizes 4,6,6,4",
          row_sizes == (4, 6, 6, 4))

    markov = da.signed_unit_markov_basis(B)
    graver = da.signed_unit_graver_basis(B)
    check("hexagon matrix has 16 minimal Markov moves and 42 Graver reps",
          len(markov) == 16 and len(graver) == 42
          and da.verify_signed_unit_markov_basis(B, markov)
          and da.verify_signed_unit_graver_basis(B, graver))

    source, target = vectors[0], vectors[9]
    source_image = images[0]
    check("T0 and T9 have equal integer signature (1,1,1,1)",
          source_image == images[9] == (1, 1, 1, 1))
    macro = tuple(v - u for u, v in zip(source, target))
    check("their 8-support macro difference lies in ker_Z(B)",
          sum(x != 0 for x in macro) == 8
          and da.is_kernel_move(B, macro))

    fiber = da.enumerate_positive_unit_fiber(B, source_image)
    geometric = da.geometric_fiber_points(fiber, vectors)
    geometric_indices = tuple(sorted(vectors.index(v) for v in geometric))
    check("the full nonnegative toric fiber has 576 lattice points",
          len(fiber) == 576 and da.markov_fiber_connected(fiber, markov),
          "connected by the 16-move minimal Markov basis")
    check("only T0 and T9 in that fiber pass the triangulation filter",
          geometric_indices == (0, 9),
          f"2 geometric versus {len(fiber) - 2} non-geometric points")
    check("the atomic Graver graph becomes disconnected after realization",
          da.induced_move_edges(geometric, graver) == tuple(),
          "lattice connectivity does not imply geometric connectivity")

    steps = da.decompose_positive_unit_move(B, macro)
    lattice_path = da.apply_move_path(source, steps)
    realization_flags = tuple(point in set(vectors) for point in lattice_path)
    swaps = tuple(
        (config.columns[next(i for i, x in enumerate(step) if x == -1)].name,
         config.columns[next(i for i, x in enumerate(step) if x == 1)].name)
        for step in steps
    )
    check("the macro decomposes into four exact Graver swaps",
          len(steps) == 4 and lattice_path[-1] == target
          and all(da.move_in_basis(step, graver) for step in steps)
          and swaps == (("+345", "+045"), ("+235", "+234"),
                        ("+015", "+014"), ("+125", "+124")),
          f"swaps={swaps}")
    check("every proper intermediate of that Graver path is non-geometric",
          realization_flags == (True, False, False, False, True),
          f"realization flags={realization_flags}")

    return {
        "symbols": (a, b), "labels": labels, "flip_graph": fg,
        "triangulations": triangulations, "vectors": vectors,
        "markov_count": len(markov), "graver_count": len(graver),
        "fiber_count": len(fiber),
        "geometric_count": len(geometric), "macro": macro,
        "graver_steps": len(steps), "swaps": swaps,
    }


def debt_and_cochain_demo(hexagon: dict) -> dict:
    section("D. Exact defect cochain, selected scalar ideal, and debt height")

    a, b = hexagon["symbols"]
    labels = hexagon["labels"]
    fg = hexagon["flip_graph"]
    triangulations = hexagon["triangulations"]
    potential = {
        i: sp.expand(triangulation_value(triangulation, labels))
        for i, triangulation in enumerate(triangulations)
    }
    oriented_edges = tuple((i, j) for i, j, _ in fg["edges"])
    cochain = da.graph_defect_cochain(potential, oriented_edges)

    check("the work-10 pair has equal endpoint potential",
          potential[0] == potential[9] == a * b + a + b + 1)
    zero_path = da.zero_debt_path(fg["adj"], 0, 9, potential)
    check("no individually zero-defect flip path connects T0 to T9",
          zero_path is None)

    balanced = da.semantic_debt_profile((0, 1, 3, 9), potential, (a, b))
    minimax = da.minimax_semantic_debt_path(
        fg["adj"], 0, 9, potential, (a, b))
    macro = da.semantic_debt_profile((0, 9), potential, (a, b))
    check("the known balanced path has debts 0,1-b,1-a,0 and height 2",
          balanced.debts == (0, 1 - b, 1 - a, 0)
          and balanced.balanced and balanced.height == 2)
    check("exact minimax search proves semantic-debt height h(T0,T9)=2",
          minimax.height == 2 and minimax.path == (0, 1, 3, 9))
    check("admitting the classified endpoint macro gives zero debt",
          macro.height == 0 and macro.balanced,
          "this does not make its Graver intermediates geometric")

    pentagons = tuple(tuple(face) + (face[0],)
                      for face in secondary_polytope_2faces(6))
    squares = induced_square_cycles(fg["adj"])
    cycles = pentagons + squares
    check("D=dPhi telescopes on all 6 pentagons and 3 squares",
          len(pentagons) == 6 and len(squares) == 3
          and da.verify_exact_graph_cochain(potential, cochain, cycles))
    check("the balanced path integral is its endpoint difference, hence zero",
          da.path_defect_integral((0, 1, 3, 9), cochain) == 0)

    ideal = da.universal_defect_ideal(cochain.values(), (a, b))
    reduced_values = {ideal.reduce(value) for value in potential.values()}
    check("the 21 selected flip defects generate <a-1,b-1> over QQ",
          set(ideal.basis) == {a - 1, b - 1},
          f"{len(ideal.generators)} nonzero oriented generators")
    check("every triangulation potential has the same quotient class 4",
          reduced_values == {sp.Integer(4)})

    print("\n  Scope: D=dPhi proves scalar telescoping for every graph cycle.")
    print("  It does not prove that cycles are filled, that Markov points are")
    print("  triangulations, or that local defects possess higher syzygy cells.")
    return {"edges": len(oriented_edges), "cycles": len(cycles),
            "ideal_generators": len(ideal.generators),
            "ideal_basis": ideal.basis, "minimax_height": minimax.height}


def main() -> None:
    print("Experiment 55 -- defect / Orlik--Terao / toric move algebra")
    valuation = universal_valuation_demo()
    ot = orlik_terao_demo()
    toric = toric_hexagon_demo()
    debt = debt_and_cochain_demo(toric)

    section("E. Deterministic summary")
    print(f"  assertions passed                 : {N_CHECKS}")
    print(f"  represented circuits / NBC gens   : "
          f"{ot['circuits']} / {ot['broken']}")
    print(f"  hexagon B shape / kernel rank      : 4x20 / 16")
    print(f"  minimal Markov moves               : {toric['markov_count']}")
    print(f"  Graver representatives modulo sign : {toric['graver_count']}")
    print(f"  algebraic / geometric fiber points : "
          f"{toric['fiber_count']} / {toric['geometric_count']}")
    print(f"  macro Graver decomposition length  : {toric['graver_steps']}")
    print(f"  flip edges / checked 2-faces       : "
          f"{debt['edges']} / {debt['cycles']}")
    print(f"  minimax semantic-debt height       : {debt['minimax_height']}")
    print(f"  selected defect ideal over QQ      : "
          f"<{', '.join(map(str, debt['ideal_basis']))}>")
    print("\n  Result: T0 and T9 are joined by an integer-kernel macro move and")
    print("  by the balanced flip path of minimax height 2, but neither the")
    print("  atomic Graver path nor the algebraic fiber stays geometric.")
    print("  No completeness, realization-space, or higher-coherence claim is made.")


if __name__ == "__main__":
    main()
