"""exp72 -- exact modular, tube/center, FS, surgery, and TV checks.

The experiment exhausts the twelve Work-56 ribbon orbits.  Direct RT and
Verlinde calculations are gated by exact nondegeneracy; the closed spherical
state sum and Drinfeld-center profile are checked for every orbit, including
the four degenerate pointed branches.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import itertools
from math import lcm
import sys
from pathlib import Path

from sage.all import QQbar, RDF, RR, ZZ, identity_matrix, matrix

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import apoly.modular as M
import apoly.rank2_braiding as R2


PASS = 0

EXPECTED_ORBIT_KEYS = frozenset({
    "z2_trivial.chi+1.p+1",
    "z2_trivial.chi+1.p-1",
    "z2_trivial.chi-1.p+1",
    "z2_trivial.chi-1.p-1",
    "z2_cocycle.chi+1.p+1",
    "z2_cocycle.chi+1.p-1",
    "z2_cocycle.chi-1.p+1",
    "z2_cocycle.chi-1.p-1",
    "fibonacci.chi+1.p+1",
    "fibonacci.chi-1.p+1",
    "yang_lee.chi+1.p+1",
    "yang_lee.chi-1.p+1",
})


def section(title: str) -> None:
    print()
    print(title)
    print("=" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(label + (f": {detail}" if detail else ""))
    PASS += 1
    print(f"  [PASS] {label}" + (f" -- {detail}" if detail else ""))


def rejects(label: str, exception: type[BaseException], thunk) -> None:
    try:
        thunk()
    except exception:
        check(label, True)
    else:
        raise AssertionError(f"{label}: expected {exception.__name__}")


def orbit_by_key(key: str):
    return tuple(orbit for orbit in R2.ribbon_orbits() if orbit.key == key)[0]


def expected_fusion(orbit) -> tuple:
    associator = R2.associator_by_key(orbit.associator_key)
    return tuple(
        tuple(int(target in associator.fusion(left, right)) for target in (0, 1))
        for left, right in itertools.product((0, 1), repeat=2)
    )


def center_verlinde(center) -> tuple:
    coefficients = []
    for left, right, target in itertools.product(range(4), repeat=3):
        value = sum(
            center.s_hat[left, channel]
            * center.s_hat[right, channel]
            * center.s_hat[target, channel]
            / center.dimensions[channel]
            for channel in range(4)
        ) / center.global_dimension
        integer = ZZ(value)
        if integer != value or integer < 0:
            raise AssertionError("center Verlinde coefficient is not nonnegative integral")
        coefficients.append(int(integer))
    return tuple(coefficients)


def matching_product_permutations(orbit, center) -> tuple[tuple[int, ...], ...]:
    """Independently enumerate every explicit-center/product identification."""

    product = M._product_center_arrays(orbit)
    return tuple(
        tuple(permutation)
        for permutation in itertools.permutations(range(4))
        if all(
            center.dimensions[index]
            == product["dimensions"][permutation[index]]
            and center.twists[index] == product["twists"][permutation[index]]
            and all(
                center.s_hat[index, other]
                == product["s_hat"][permutation[index], permutation[other]]
                for other in range(4)
            )
            for index in range(4)
        )
    )


def overwrite_first_matrix_entry(value) -> None:
    value[0, 0] = value[0, 0] + 1


def forged_orbit_payload(orbit):
    """Bypass dataclass construction so public canonicalization is exercised."""

    forged = object.__new__(R2.RibbonOrbit)
    for name in (
        "associator_key", "chirality", "pivotal_sign", "twists", "disposition"
    ):
        object.__setattr__(forged, name, getattr(orbit, name))
    object.__setattr__(
        forged, "twists", (orbit.twists[0], -orbit.twists[1])
    )
    return forged


def bare_two_three_failures(orbit) -> int:
    """Independent negative control with the internal-edge dimension omitted."""

    associator = R2.associator_by_key(orbit.associator_key)
    pivot = tuple(
        item for item in R2.pivotal_structures(associator.key)
        if item.sign == orbit.pivotal_sign
    )[0]
    gauge = M._validated_gauge(associator, None)
    boundary_edges = tuple(
        tuple(sorted((left, right)))
        for left in range(5) for right in range(left + 1, 5)
        if {left, right} != {3, 4}
    )

    def edges(tetrahedron, labels):
        vertices = tuple(tetrahedron)
        return tuple(
            labels[tuple(sorted((vertices[left], vertices[right])))]
            for left in range(4) for right in range(left + 1, 4)
        )

    failures = 0
    for boundary in itertools.product((0, 1), repeat=9):
        labels = dict(zip(boundary_edges, boundary))
        left = M._tetrahedral_weight(
            associator, pivot, gauge, edges((0, 1, 2, 3), labels), 1
        )
        left *= M._tetrahedral_weight(
            associator, pivot, gauge, edges((0, 1, 2, 4), labels), 1
        )
        right = R2.rank2_exact_field().field.zero()
        for internal in (0, 1):
            extended = dict(labels)
            extended[(3, 4)] = internal
            term = R2.rank2_exact_field().field.one()
            for tetrahedron in (
                (0, 1, 3, 4), (1, 2, 3, 4), (0, 2, 3, 4)
            ):
                term *= M._tetrahedral_weight(
                    associator, pivot, gauge, edges(tetrahedron, extended), 1
                )
            right += term
        failures += left != right
    return failures


def gauged_pachner_failures(orbit, *, coherent_orientations: bool) -> tuple[int, int]:
    """Componentwise generic-gauge 2<->3 and 1<->4 failure counts."""

    associator = R2.associator_by_key(orbit.associator_key)
    pivot = tuple(
        item for item in R2.pivotal_structures(associator.key)
        if item.sign == orbit.pivotal_sign
    )[0]
    gauge = M._validated_gauge(associator, M.VertexGauge(2, 3))
    field = R2.rank2_exact_field().field

    def edges(tetrahedron, labels):
        return tuple(
            labels[tuple(sorted((tetrahedron[left], tetrahedron[right])))]
            for left in range(4) for right in range(left + 1, 4)
        )

    boundary_two_three = tuple(
        (left, right)
        for left in range(5) for right in range(left + 1, 5)
        if (left, right) != (3, 4)
    )
    left_tetrahedra = ((0, 1, 2, 3), (0, 1, 2, 4))
    right_tetrahedra = ((0, 1, 3, 4), (1, 2, 3, 4), (0, 2, 3, 4))
    if coherent_orientations:
        left_signs = (1, -1)
        right_signs = (-1, -1, 1)
    else:
        left_signs = (1, 1)
        right_signs = (1, 1, 1)
    two_three_failures = 0
    for boundary in itertools.product((0, 1), repeat=9):
        labels = dict(zip(boundary_two_three, boundary))
        left = field.one()
        for tetrahedron, sign in zip(left_tetrahedra, left_signs):
            left *= M._tetrahedral_weight(
                associator, pivot, gauge, edges(tetrahedron, labels), sign
            )
        right = field.zero()
        for internal in (0, 1):
            extended = dict(labels)
            extended[(3, 4)] = internal
            term = pivot.dimensions[internal]
            for tetrahedron, sign in zip(right_tetrahedra, right_signs):
                term *= M._tetrahedral_weight(
                    associator, pivot, gauge, edges(tetrahedron, extended), sign
                )
            right += term
        two_three_failures += left != right

    boundary_one_four = tuple(
        (left, right)
        for left in range(4) for right in range(left + 1, 4)
    )
    children = (
        (0, 1, 2, 4), (0, 1, 3, 4),
        (0, 2, 3, 4), (1, 2, 3, 4),
    )
    child_signs = (1, -1, 1, -1) if coherent_orientations else (1, 1, 1, 1)
    global_dimension = sum(
        (dimension**2 for dimension in pivot.dimensions), field.zero()
    )
    one_four_failures = 0
    for boundary in itertools.product((0, 1), repeat=6):
        labels = dict(zip(boundary_one_four, boundary))
        left = M._tetrahedral_weight(
            associator, pivot, gauge, edges((0, 1, 2, 3), labels), 1
        )
        right = field.zero()
        for internal in itertools.product((0, 1), repeat=4):
            extended = dict(labels)
            term = field.one()
            for vertex, label in enumerate(internal):
                extended[(vertex, 4)] = label
                term *= pivot.dimensions[label]
            for tetrahedron, sign in zip(children, child_signs):
                term *= M._tetrahedral_weight(
                    associator, pivot, gauge, edges(tetrahedron, extended), sign
                )
            right += term
        one_four_failures += left != right / global_dimension
    return two_three_failures, one_four_failures


orbits = R2.ribbon_orbits()
modular = {orbit.key: M.modular_datum(orbit) for orbit in orbits}
nondegenerate = tuple(orbit for orbit in orbits if modular[orbit.key].nondegenerate)
degenerate = tuple(orbit for orbit in orbits if not modular[orbit.key].nondegenerate)


section("A. Exact direct S/T data and the nondegeneracy gate")

check(
    "the Work-56 input is exactly twelve fixed ribbon gauge orbits",
    len(orbits) == 12 and {orbit.key for orbit in orbits} == EXPECTED_ORBIT_KEYS,
)
check(
    "det(s_hat) promotes exactly eight candidates and leaves four degenerate",
    len(nondegenerate) == 8 and len(degenerate) == 4
    and all(orbit.disposition == "modular-candidate" for orbit in nondegenerate)
    and all(orbit.disposition == "degenerate" for orbit in degenerate),
)
check(
    "every Hopf-link matrix is symmetric with vacuum row equal to dimensions",
    all(
        datum.s_hat == datum.s_hat.transpose()
        and tuple(datum.s_hat[0, label] for label in (0, 1)) == datum.dimensions
        for datum in modular.values()
    ),
)
check(
    "the four transparent pointed matrices have exact rank one and determinant zero",
    all(modular[orbit.key].rank == 1 and modular[orbit.key].determinant == 0
        for orbit in degenerate),
)
check(
    "every promoted matrix has det(s_hat)=-Dim(C) and exact rank two",
    all(
        modular[orbit.key].rank == 2
        and modular[orbit.key].determinant
        == -modular[orbit.key].global_dimension
        for orbit in nondegenerate
    ),
)
check(
    "normalized modular S squares to charge conjugation exactly",
    all(
        modular[orbit.key].s_normalized**2 == identity_matrix(2)
        for orbit in nondegenerate
    ),
    "all simples in the fixed rank-two rules are self-dual",
)
check(
    "T is the unshifted diagonal twist matrix in every branch",
    all(
        tuple(modular[orbit.key].t_matrix[label, label] for label in (0, 1))
        == orbit.twists
        and modular[orbit.key].t_matrix[0, 1]
        == modular[orbit.key].t_matrix[1, 0] == 0
        for orbit in orbits
    ),
)
check(
    "modular Gauss sums obey p_plus*p_minus=Dim(C)",
    all(
        modular[orbit.key].gauss_plus * modular[orbit.key].gauss_minus
        == modular[orbit.key].global_dimension
        for orbit in nondegenerate
    ),
)
exact = R2.rank2_exact_field()
check(
    "unshifted exact S,T obey the projective modular relation with the recorded anomaly",
    all(
        (
            modular[orbit.key].s_normalized
            * matrix.diagonal(QQbar, [
                QQbar(exact.embedding(twist)) for twist in orbit.twists
            ])
        )**3
        == modular[orbit.key].projective_anomaly
        * modular[orbit.key].s_normalized**2
        for orbit in nondegenerate
    )
    and all(
        modular[orbit.key].projective_anomaly is None for orbit in degenerate
    ),
)
check(
    "every cached direct S/T matrix is immutable against certificate poisoning",
    all(
        datum.s_hat.is_immutable()
        and datum.s_normalized.is_immutable()
        and datum.t_matrix.is_immutable()
        for datum in modular.values()
    ),
)
check(
    "balancing independently reconstructs every direct Hopf-link entry",
    all(
        modular[orbit.key].s_hat[left, right]
        == sum(
            modular[orbit.key].dimensions[channel]
            * orbit.twists[channel] / orbit.twists[left] / orbit.twists[right]
            for channel in R2.associator_by_key(orbit.associator_key).fusion(left, right)
        )
        for orbit in orbits for left, right in itertools.product((0, 1), repeat=2)
    ),
)

quotients = {orbit.key: M.premodular_quotient(orbit) for orbit in orbits}
check(
    "the exact transparent sector agrees orbitwise with the determinant gate",
    Counter(item.muger_center_rank for item in quotients.values())
    == Counter({1: 8, 2: 4})
    and all(
        quotients[orbit.key].transparent_labels
        == ((0,) if modular[orbit.key].nondegenerate else (0, 1))
        for orbit in orbits
    ),
)
check(
    "only the twist-trivial bosonic transparent row receives a rank-one ribbon quotient",
    sum(item.quotient_status == "tannakian-ribbon-modularization"
        and item.quotient_rank == 1 for item in quotients.values()) == 1,
)
check(
    "the other degenerate rows record twist or super-transparent obstructions",
    Counter(
        item.quotient_status for orbit, item in (
            (orbit, quotients[orbit.key]) for orbit in degenerate
        )
    ) == Counter({
        "tannakian-ribbon-modularization": 1,
        "braided-tannakian-but-twist-obstructed": 1,
        "super-transparent-no-bosonic-quotient": 2,
    }),
)
check(
    "Verlinde recovers the supplied fusion rule on every nondegenerate branch",
    all(M.verlinde_coefficients(orbit) == expected_fusion(orbit)
        for orbit in nondegenerate),
)


section("B. Tube/center simples and Frobenius--Schur indicators")

centers = {orbit.key: M.center_datum(orbit) for orbit in orbits}
check(
    "every fixed spherical input has four explicitly listed center simples",
    all(len(center.simple_keys) == len(center.dimensions)
        == len(center.twists) == 4
        and len(set(center.simple_keys)) == 4 for center in centers.values()),
)
check(
    "each center has Dim(Z(C))=Dim(C)^2 and nonsingular exact S",
    all(
        center.global_dimension == modular[key].global_dimension**2
        and center.s_hat**2
        == center.global_dimension * identity_matrix(4)
        for key, center in centers.items()
    ),
)
check(
    "every center has trivial anomaly and satisfies the exact modular S,T relation",
    all(
        sum(
            center.dimensions[index]**2 * center.twists[index]
            for index in range(4)
        ) == modular[key].global_dimension
        and sum(
            center.dimensions[index]**2 / center.twists[index]
            for index in range(4)
        ) == modular[key].global_dimension
        and (
            center.s_hat / modular[key].global_dimension
            * matrix.diagonal(R2.rank2_exact_field().field, center.twists)
        )**3
        == (center.s_hat / modular[key].global_dimension)**2
        for key, center in centers.items()
    ),
)
check(
    "every cached center S matrix is immutable against certificate poisoning",
    all(center.s_hat.is_immutable() for center in centers.values()),
)
check(
    "pointed centers use projective half-braidings and nonpointed centers use C x C^rev",
    Counter(
        "half" if "half-braidings" in center.construction else "product"
        for center in centers.values()
    ) == Counter({"half": 8, "product": 4}),
)
check(
    "tube algebra dimensions are four for pointed and seven for 1+X",
    all(
        center.tube_dimension
        == (4 if R2.associator_by_key(orbit.associator_key).rule == "pointed_z2" else 7)
        for orbit in orbits for center in (centers[orbit.key],)
    ),
)
check(
    "tube block sizes square-sum to the independently enumerated tube dimension",
    all(sum(size**2 for size in center.tube_block_sizes) == center.tube_dimension
        for center in centers.values()),
)
check(
    "nonpointed tube blocks are exactly 1,1,1,2",
    all(tuple(sorted(center.tube_block_sizes)) == (1, 1, 1, 2)
        for orbit in orbits if orbit.associator_key in {"fibonacci", "yang_lee"}
        for center in (centers[orbit.key],)),
)
check(
    "the direct braided embedding preserves dimensions, twists, and S exactly",
    all(center.direct_embedding_ok for center in centers.values()),
)
center_fusion = {key: center_verlinde(center) for key, center in centers.items()}
check(
    "center Verlinde gives 64 nonnegative integral fusion coefficients in every row",
    all(len(coefficients) == 64 and all(value >= 0 for value in coefficients)
        for coefficients in center_fusion.values()),
)
check(
    "the direct center embedding also preserves the complete rank-two fusion rule",
    all(
        all(
            tuple(
                center_fusion[orbit.key][
                    16 * centers[orbit.key].direct_embedding[left]
                    + 4 * centers[orbit.key].direct_embedding[right]
                    + target
                ]
                for target in range(4)
            )
            == tuple(
                sum(
                    int(target == centers[orbit.key].direct_embedding[summand])
                    for summand in R2.associator_by_key(
                        orbit.associator_key
                    ).fusion(left, right)
                )
                for target in range(4)
            )
            for left, right in itertools.product((0, 1), repeat=2)
        )
        for orbit in orbits
    ),
)
check(
    "the explicit pointed modular centers agree with C x C^rev by a unique permutation",
    all(
        matching_product_permutations(orbit, centers[orbit.key])
        == (centers[orbit.key].product_comparison_permutation,)
        for orbit in nondegenerate if orbit.associator_key == "z2_cocycle"
    ),
)

indicators = {orbit.key: M.frobenius_schur_datum(orbit) for orbit in orbits}
check(
    "center twist traces give nu_2(1)=1 in every branch",
    all(item.second_indicators[0] == 1 for item in indicators.values()),
)
check(
    "pointed nu_2(X)=p_X*lambda and both nonpointed indicators equal +1",
    all(
        indicators[orbit.key].second_indicators[1]
        == (
            orbit.pivotal_sign
            * R2.associator_by_key(orbit.associator_key).pointed_lambda
            if R2.associator_by_key(orbit.associator_key).rule == "pointed_z2"
            else 1
        )
        for orbit in orbits
    ),
)
check(
    "FS exponents are 2, 4, and 5 on the trivial-pointed, twisted-pointed, and nonpointed inputs",
    all(
        indicators[orbit.key].fs_exponent
        == ({"z2_trivial": 2, "z2_cocycle": 4}.get(orbit.associator_key, 5))
        == lcm(*(
            int(twist.multiplicative_order())
            for twist in centers[orbit.key].twists
        ))
        for orbit in orbits
    ),
)
check(
    "the Ng--Schauenburg modular formula independently matches all eight center traces",
    all(indicators[orbit.key].modular_formula_ok is True for orbit in nondegenerate),
)
check(
    "degenerate indicators come only from the center formula, never a forged modular formula",
    all(indicators[orbit.key].modular_formula_ok is None for orbit in degenerate),
)


section("C. Trefoil, RT surgery, Poincare, mirror, and Galois checks")

trefoils = {orbit.key: M.trefoil_datum(orbit) for orbit in orbits}
check(
    "reverse, complex-mirror, and nonpointed Galois certificates are exact before reuse",
    all(
        R2.reverse_ribbon_orbit(orbit).exact
        and R2.complex_mirror_ribbon_orbit(orbit).exact
        for orbit in orbits
    )
    and all(
        R2.galois_ribbon_orbit(orbit).exact
        for orbit in orbits
        if orbit.associator_key in {"fibonacci", "yang_lee"}
    ),
)
check(
    "the zero-framed unit-colored right and left trefoils both evaluate to one",
    all(item.right_zero_framed[0] == item.left_zero_framed[0] == 1
        for item in trefoils.values()),
)
check(
    "ribbon link values exist on all four degenerate branches while surgery stays unavailable",
    all(not trefoils[orbit.key].direct_modular
        and trefoils[orbit.key].plus_one_right_surgery is None
        for orbit in degenerate),
)
check(
    "all eight modular rows have exact +/-1 trefoil-surgery values",
    all(trefoils[orbit.key].direct_modular
        and trefoils[orbit.key].plus_one_right_surgery is not None
        and trefoils[orbit.key].minus_one_right_surgery is not None
    for orbit in nondegenerate),
)
check(
    "the chosen Kirby normalization sends both +/-1 framed unknots to tau(S3)=1",
    all(
        sum(
            modular[orbit.key].dimensions[label]**2
            * modular[orbit.key].twists[label]**framing
            for label in (0, 1)
        )
        / (modular[orbit.key].gauss_plus if framing == 1
           else modular[orbit.key].gauss_minus)
        == 1
        for orbit in nondegenerate for framing in (-1, 1)
    ),
)
e8_linking = {
    sign: M.e8_plumbing_linking_matrix(sign) for sign in (-1, 1)
}
check(
    "the two E8 plumbing links have exact unimodular definite linking lattices",
    all(
        e8_linking[sign].det() == 1
        and e8_linking[sign].is_immutable()
        and all(
            sign**size * e8_linking[sign][:size, :size].det() > 0
            for size in range(1, 9)
        )
        for sign in (-1, 1)
    ),
)
check(
    "the independent 256-color +E8 plumbing sum reproduces every +1 RH-trefoil Poincare value",
    all(trefoils[orbit.key].independent_poincare_match
        and trefoils[orbit.key].plus_e8_value
        == trefoils[orbit.key].plus_one_right_surgery
        for orbit in nondegenerate),
)
check(
    "the -E8 value is the +E8 value of the reverse ribbon category",
    all(
        M.e8_plumbing_value(orbit, -1)
        == M.e8_plumbing_value(
            orbit_by_key(R2.reverse_ribbon_orbit(orbit).target_key), 1
        )
        for orbit in nondegenerate
    ),
)
check(
    "categorical reversal turns the source left trefoil into the target right trefoil",
    all(
        trefoils[orbit.key].left_zero_framed
        == trefoils[R2.reverse_ribbon_orbit(orbit).target_key].right_zero_framed
        for orbit in orbits
    ),
)
check(
    "orientation reversal sends +1 right-trefoil surgery to -1 left-trefoil surgery",
    all(
        M.trefoil_surgery_value(orbit, 1, "right")
        == M.trefoil_surgery_value(
            orbit_by_key(R2.reverse_ribbon_orbit(orbit).target_key), -1, "left"
        )
        for orbit in nondegenerate
    ),
)
check(
    "all four semion pivotal/chirality rows give normalized Poincare value one",
    all(trefoils[orbit.key].plus_one_right_surgery == 1
        for orbit in nondegenerate if orbit.associator_key == "z2_cocycle"),
)
check(
    "Fibonacci chirality is detected by the oriented Poincare RT value",
    trefoils["fibonacci.chi+1.p+1"].plus_one_right_surgery
    != trefoils["fibonacci.chi-1.p+1"].plus_one_right_surgery,
)

conjugate = R2.rank2_exact_field().complex_conjugation
check(
    "coefficientwise complex mirror sends every right-trefoil value to the mirror orbit",
    all(
        tuple(conjugate(value) for value in trefoils[orbit.key].right_zero_framed)
        == trefoils[R2.complex_mirror_ribbon_orbit(orbit).target_key].right_zero_framed
        for orbit in orbits
    ),
)
check(
    "complex mirror conjugates every available normalized surgery value",
    all(
        conjugate(trefoils[orbit.key].plus_one_right_surgery)
        == trefoils[R2.complex_mirror_ribbon_orbit(orbit).target_key].plus_one_right_surgery
        for orbit in nondegenerate
    ),
)

sigma = R2.rank2_exact_field().galois_sigma
nonpointed = tuple(
    orbit for orbit in orbits if orbit.associator_key in {"fibonacci", "yang_lee"}
)
check(
    "the named Galois automorphism carries exact S, T, and FS data around the four-cycle",
    all(
        all(
            sigma(modular[orbit.key].s_hat[row, column])
            == modular[R2.galois_ribbon_orbit(orbit).target_key].s_hat[row, column]
            for row, column in itertools.product((0, 1), repeat=2)
        )
        and tuple(sigma(value) for value in orbit.twists)
        == modular[R2.galois_ribbon_orbit(orbit).target_key].twists
        and tuple(sigma(value) for value in indicators[orbit.key].second_indicators)
        == indicators[R2.galois_ribbon_orbit(orbit).target_key].second_indicators
        for orbit in nonpointed
    ),
)
check(
    "the same exact Galois action carries trefoil and Poincare surgery values",
    all(
        sigma(trefoils[orbit.key].plus_one_right_surgery)
        == trefoils[R2.galois_ribbon_orbit(orbit).target_key].plus_one_right_surgery
        for orbit in nonpointed
    ),
)


section("D. Exact local Pachner identities and closed finite state sums")

profiles = {orbit.key: M.local_move_profile(orbit) for orbit in orbits}
check(
    "the twelve ribbon rows reduce to exactly six spherical input conventions",
    len({item.spherical_key for item in profiles.values()}) == 6,
)
check(
    "all six spherical inputs pass all 512 dimension-weighted 2<->3 identities",
    all(item.two_three_count == 512 and item.two_three_exact
        for item in profiles.values()),
)
check(
    "all six spherical inputs pass all 64 vertex-normalized 1<->4 identities",
    all(item.one_four_count == 64 and item.one_four_exact
    for item in profiles.values()),
)

nonpointed_move_representatives = (
    orbit_by_key("fibonacci.chi+1.p+1"),
    orbit_by_key("yang_lee.chi+1.p+1"),
)
coherent_gauged_moves = {
    orbit.associator_key: gauged_pachner_failures(
        orbit, coherent_orientations=True
    )
    for orbit in nonpointed_move_representatives
}
all_positive_gauged_moves = {
    orbit.associator_key: gauged_pachner_failures(
        orbit, coherent_orientations=False
    )
    for orbit in nonpointed_move_representatives
}
check(
    "generic-gauge coherent orientations pass componentwise 2<->3 and 1<->4 identities",
    all(counts == (0, 0) for counts in coherent_gauged_moves.values()),
)
check(
    "reusing positive tetrahedra breaks 13 and 11 generic-gauge Pachner components",
    all(counts == (13, 11) for counts in all_positive_gauged_moves.values()),
)

base = M.boundary_four_simplex()
subdivided = M.subdivide_tetrahedron(base, 4, 5)
relabeling = {0: 9, 1: -3, 2: 7, 3: 20, 4: 0, 5: 11}
relabeled = M.relabel_triangulation(subdivided, relabeling)
check(
    "the base closed S3 fixture has 5 vertices, 10 edges, and 5 tetrahedra",
    len(base.vertices) == 5 and len(base.tetrahedra) == 5,
)
check(
    "one stellar move gives 6 vertices, 14 edges, and 8 tetrahedra",
    len(subdivided.vertices) == 6 and len(subdivided.tetrahedra) == 8,
)
check(
    "the original, subdivided, and relabeled carriers replay as oriented closed triangulations",
    M.validate_triangulation(base)
    and M.validate_triangulation(subdivided)
    and M.validate_triangulation(relabeled),
)

base_evaluations = {
    orbit.key: M.closed_state_sum(orbit, base) for orbit in orbits
}
representatives = {}
for orbit in orbits:
    representatives.setdefault(
        (orbit.associator_key, orbit.pivotal_sign), orbit
    )
subdivision_evaluations = {
    key: M.closed_state_sum(orbit, subdivided)
    for key, orbit in representatives.items()
}
check(
    "all twelve explicit 1024-color sums equal TV(S3)=Dim(C)^-1",
    all(
        evaluation.coloring_count == 1024
        and evaluation.value == 1 / modular[key].global_dimension
        for key, evaluation in base_evaluations.items()
    ),
)
check(
    "all six 16384-color stellar subdivisions retain the exact closed value",
    all(
        evaluation.coloring_count == 16384
        and evaluation.value
        == base_evaluations[representatives[key].key].value
        for key, evaluation in subdivision_evaluations.items()
    ),
)

gauged_evaluations = {}
for key, orbit in representatives.items():
    associator = R2.associator_by_key(orbit.associator_key)
    gauge = M.VertexGauge(7, None) if associator.rule == "pointed_z2" \
        else M.VertexGauge(2, 3)
    gauged_evaluations[key] = M.closed_state_sum(orbit, subdivided, gauge)
check(
    "generic exact vertex-basis gauges leave every closed subdivided sum invariant",
    all(gauged_evaluations[key].value == subdivision_evaluations[key].value
        for key in representatives),
)

relabeled_evaluations = {
    key: M.closed_state_sum(orbit, relabeled)
    for key, orbit in representatives.items()
}
check(
    "a non-order-preserving vertex relabeling leaves every finite sum unchanged",
    all(relabeled_evaluations[key].value == subdivision_evaluations[key].value
        for key in representatives),
)
check(
    "braiding chirality is absent from the spherical state sum but retained by RT",
    all(
        base_evaluations[left.key].value == base_evaluations[right.key].value
        for associator_key in ("z2_trivial", "z2_cocycle", "fibonacci", "yang_lee")
        for pivotal_sign in {orbit.pivotal_sign for orbit in orbits
                             if orbit.associator_key == associator_key}
        for left, right in [tuple(
            orbit for orbit in orbits
            if orbit.associator_key == associator_key
            and orbit.pivotal_sign == pivotal_sign
        )]
    ),
)
check(
    "the vertex normalizer is load-bearing under stellar subdivision",
    all(
        subdivision_evaluations[key].unnormalized_sum
        == base_evaluations[representatives[key].key].unnormalized_sum
        * modular[representatives[key].key].global_dimension
        for key in representatives
    ),
)

fib = orbit_by_key("fibonacci.chi+1.p+1")
fib_assoc = R2.associator_by_key("fibonacci")
fib_pivot = R2.pivotal_structures("fibonacci")[0]
canonical_gauge = M._validated_gauge(fib_assoc, None)
generic_gauge = M._validated_gauge(fib_assoc, M.VertexGauge(2, 3))
sample_edges = (1, 0, 1, 1, 1, 1)
check(
    "generic gauge changes individual oriented tetrahedral coordinates",
    M._tetrahedral_weight(fib_assoc, fib_pivot, canonical_gauge, sample_edges, 1)
    != M._tetrahedral_weight(fib_assoc, fib_pivot, generic_gauge, sample_edges, 1),
)
check(
    "positive and negative tetrahedra use mutually inverse gauge transport",
    (
        M._tetrahedral_weight(
            fib_assoc, fib_pivot, generic_gauge, sample_edges, 1
        )
        / M._tetrahedral_weight(
            fib_assoc, fib_pivot, canonical_gauge, sample_edges, 1
        )
        * M._tetrahedral_weight(
            fib_assoc, fib_pivot, generic_gauge, sample_edges, -1
        )
        / M._tetrahedral_weight(
            fib_assoc, fib_pivot, canonical_gauge, sample_edges, -1
        )
        == 1
    ),
)
check(
    "dropping the internal-edge dimension breaks exactly 40 Fibonacci and 40 Yang--Lee 2<->3 cases",
    bare_two_three_failures(fib) == 40
    and bare_two_three_failures(orbit_by_key("yang_lee.chi+1.p+1")) == 40,
)


section("E. Standard closed-manifold panel and separating values")

panels = {orbit.key: M.closed_manifold_panel(orbit) for orbit in orbits}
check(
    "every panel contains the same six explicitly named closed manifolds",
    all(tuple(name for name, _ in panel.values) == (
        "S3", "S2xS1", "RP3", "L(5,1)", "T3",
        "Poincare(+1 RH trefoil)",
    ) for panel in panels.values()),
)
check(
    "the panel normalization is TV(S3)=Dim^-1, TV(S2xS1)=1, and TV(T3)=4",
    all(
        panel.value("S3") == 1 / modular[key].global_dimension
        and panel.value("S2xS1") == 1
        and panel.value("T3") == 4
        for key, panel in panels.items()
    ),
)
check(
    "RP3 separates the two pointed associators exactly as 1 versus 0",
    all(
        panels[orbit.key].value("RP3")
        == (1 if orbit.associator_key == "z2_trivial" else 0)
        for orbit in orbits
        if orbit.associator_key in {"z2_trivial", "z2_cocycle"}
    ),
)
sqrt5 = 2 * R2.associator_by_key("fibonacci").a + 1
check(
    "the nonpointed RP3 values are the Galois-paired (5+/-sqrt(5))/10 and both L(5,1) values are one",
    all(
        panels[orbit.key].value("RP3")
        == ((5 + sqrt5) / 10 if orbit.associator_key == "fibonacci"
            else (5 - sqrt5) / 10)
        and panels[orbit.key].value("L(5,1)") == 1
        for orbit in nonpointed
    ),
)
check(
    "the doubled Poincare values are 1+2/sqrt(5) for Fibonacci and 1-2/sqrt(5) for Yang--Lee",
    all(
        panels[orbit.key].value("Poincare(+1 RH trefoil)")
        == (1 + 2 / sqrt5 if orbit.associator_key == "fibonacci"
            else 1 - 2 / sqrt5)
        for orbit in nonpointed
    ),
)
check(
    "the Poincare value is a nontrivial exact Fibonacci/Yang--Lee separator",
    panels["fibonacci.chi+1.p+1"].value("Poincare(+1 RH trefoil)")
    != panels["yang_lee.chi+1.p+1"].value("Poincare(+1 RH trefoil)"),
)
check(
    "TV panels forget chirality but preserve associator and pivotal input scope",
    all(
        panels[left.key].values == panels[right.key].values
        for associator_key in ("z2_trivial", "z2_cocycle", "fibonacci", "yang_lee")
        for pivotal_sign in {orbit.pivotal_sign for orbit in orbits
                             if orbit.associator_key == associator_key}
        for left, right in [tuple(
            orbit for orbit in orbits
            if orbit.associator_key == associator_key
            and orbit.pivotal_sign == pivotal_sign
        )]
    ),
)
check(
    "all closed TV panels explicitly record orientation independence",
    all(panel.orientation_independent for panel in panels.values()),
)
check(
    "direct RT availability is exactly the eight-row modular gate",
    all(panel.direct_rt_available == modular[key].nondegenerate
        for key, panel in panels.items()),
)
check(
    "Galois carries the complete nonpointed closed panel entrywise",
    all(
        tuple((name, sigma(value)) for name, value in panels[orbit.key].values)
        == panels[R2.galois_ribbon_orbit(orbit).target_key].values
        for orbit in nonpointed
    ),
)
check(
    "every cached/output certificate retains its canonical Work-56 orbit provenance",
    all(
        modular[key].orbit_key == key
        and centers[key].orbit_key == key
        and indicators[key].orbit_key == key
        and trefoils[key].orbit_key == key
        and panels[key].orbit_key == key
        and base_evaluations[key].orbit_key == key
        for key in EXPECTED_ORBIT_KEYS
    ),
)


section("F. Fail-closed convention and malformed-input controls")

rejects(
    "the ribbon dataclass constructor rejects inconsistent coordinates",
    ValueError,
    lambda: M.modular_datum(replace(
        orbits[0], twists=(orbits[0].twists[0], -orbits[0].twists[1])
    )),
)
rejects(
    "constructor-bypassed forged ribbon payloads fail public provenance checks",
    ValueError,
    lambda: M.modular_datum(forged_orbit_payload(orbits[0])),
)
rejects(
    "an untyped object cannot masquerade as a Work-56 ribbon orbit",
    TypeError,
    lambda: M.center_datum(("fibonacci", 1)),
)
rejects(
    "an exposed cached modular matrix cannot be overwritten",
    ValueError,
    lambda: overwrite_first_matrix_entry(modular[orbits[0].key].s_hat),
)
rejects(
    "an exposed cached center matrix cannot be overwritten",
    ValueError,
    lambda: overwrite_first_matrix_entry(centers[orbits[0].key].s_hat),
)
rejects(
    "Verlinde fails closed on a singular premodular S matrix",
    ValueError,
    lambda: M.verlinde_coefficients(degenerate[0]),
)
rejects(
    "direct RT surgery fails closed on a degenerate branch",
    ValueError,
    lambda: M.trefoil_surgery_value(degenerate[0], 1),
)
rejects(
    "the direct E8 RT sum also rejects a degenerate branch",
    ValueError,
    lambda: M.e8_plumbing_value(degenerate[0]),
)
rejects(
    "zero framing is outside the declared +/-1 surgery panel",
    ValueError,
    lambda: M.trefoil_surgery_value(nondegenerate[0], 0),
)
rejects(
    "Boolean framing aliases are rejected",
    TypeError,
    lambda: M.trefoil_surgery_value(nondegenerate[0], True),
)
rejects(
    "an unknown trefoil handedness is rejected",
    ValueError,
    lambda: M.zero_framed_trefoil(orbits[0], 1, "clockwise"),
)
rejects(
    "Boolean simple-label aliases are rejected",
    TypeError,
    lambda: M.zero_framed_trefoil(orbits[0], True),
)
rejects(
    "an invalid E8 sign is rejected",
    ValueError,
    lambda: M.e8_plumbing_value(nondegenerate[0], 0),
)
rejects(
    "Boolean E8 signs cannot alias exact +/-1",
    TypeError,
    lambda: M.e8_plumbing_linking_matrix(True),
)

open_carrier = replace(base, tetrahedra=base.tetrahedra[:-1])
rejects(
    "a carrier with an open triangular face is rejected",
    ValueError,
    lambda: M.validate_triangulation(open_carrier),
)
bad_tetrahedron = replace(base.tetrahedra[0], vertices=(0, 0, 1, 2))
rejects(
    "a tetrahedron with a repeated vertex is rejected",
    ValueError,
    lambda: M.validate_triangulation(replace(
        base, tetrahedra=(bad_tetrahedron,) + base.tetrahedra[1:]
    )),
)
rejects(
    "a mutable forged carrier vertex payload is rejected",
    TypeError,
    lambda: M.validate_triangulation(replace(base, vertices=list(base.vertices))),
)
rejects(
    "a mutable forged tetrahedron vertex payload is rejected",
    TypeError,
    lambda: M.validate_triangulation(replace(
        base,
        tetrahedra=(replace(base.tetrahedra[0], vertices=[0, 1, 2, 3]),)
        + base.tetrahedra[1:],
    )),
)
rejects(
    "a forged non-string manifold provenance payload is rejected",
    ValueError,
    lambda: M.validate_triangulation(replace(base, certified_manifold=0)),
)
rejects(
    "a zero tetrahedron orientation is rejected",
    ValueError,
    lambda: M.validate_triangulation(replace(
        base,
        tetrahedra=(replace(base.tetrahedra[0], orientation=0),)
        + base.tetrahedra[1:],
    )),
)
rejects(
    "incomplete vertex relabeling is rejected",
    ValueError,
    lambda: M.relabel_triangulation(base, {0: 1}),
)
rejects(
    "noninjective vertex relabeling is rejected",
    ValueError,
    lambda: M.relabel_triangulation(base, {vertex: 0 for vertex in base.vertices}),
)
rejects(
    "an existing stellar vertex is rejected",
    ValueError,
    lambda: M.subdivide_tetrahedron(base, 0, 4),
)
rejects(
    "an out-of-range tetrahedron index is rejected",
    IndexError,
    lambda: M.subdivide_tetrahedron(base, 20, 8),
)
rejects(
    "a finite coloring cap is enforced before enumeration",
    ValueError,
    lambda: M.closed_state_sum(orbits[0], subdivided, max_colorings=100),
)
rejects(
    "a zero pointed gauge coordinate is rejected",
    ZeroDivisionError,
    lambda: M.closed_state_sum(
        orbit_by_key("z2_trivial.chi+1.p+1"), base, M.VertexGauge(0)
    ),
)
rejects(
    "floating-point gauge coordinates are rejected",
    TypeError,
    lambda: M.closed_state_sum(fib, base, M.VertexGauge(2.0, 3)),
)
rejects(
    "Sage real-field gauge coordinates cannot be silently rationalized",
    TypeError,
    lambda: M.closed_state_sum(fib, base, M.VertexGauge(RR("0.1"), 3)),
)
rejects(
    "Sage double-field gauge coordinates cannot be silently rationalized",
    TypeError,
    lambda: M.closed_state_sum(fib, base, M.VertexGauge(RDF(0.1), 3)),
)
rejects(
    "a pointed gauge cannot invent a one-channel coordinate",
    ValueError,
    lambda: M.closed_state_sum(
        orbit_by_key("z2_cocycle.chi+1.p+1"), base, M.VertexGauge(2, 3)
    ),
)
rejects(
    "a nonpointed gauge must supply both exact coordinates",
    ValueError,
    lambda: M.closed_state_sum(fib, base, M.VertexGauge(2)),
)
rejects(
    "unknown manifold-panel names are rejected",
    ValueError,
    lambda: panels[orbits[0].key].value("homology-sphere-by-name-only"),
)


section("G. Exact scope boundary")

check(
    "the public module states that direct RT/Verlinde are gated by nonsingular S",
    "Reshetikhin--Turaev surgery and Verlinde are exposed only"
    in (M.__doc__ or ""),
)
check(
    "no branch outside the four fixed associators entered the classification",
    {orbit.associator_key for orbit in orbits}
    == {"z2_trivial", "z2_cocycle", "fibonacci", "yang_lee"},
)


print()
print("=" * 78)
print(f"exp72 summary: {PASS} PASS, 0 FAIL")
print("Exact bounded result: 8/12 direct ribbon rows are modular and 4/12")
print("remain degenerate/premodular; all 12 have exact center, FS, trefoil,")
print("and closed TV profiles.  No arbitrary modular or Morita classification")
print("is claimed beyond the four fixed Work-56 associators.")
print("=" * 78)
