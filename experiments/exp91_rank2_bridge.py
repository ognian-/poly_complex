"""Experiment 91 -- exact bounded Work-76 rank-two bridge gate.

Run in Environment A::

    python experiments/exp91_rank2_bridge.py

The gate independently replays the Legendre coefficient recurrence and
integral monodromy, screens exactly four Work-56/57 representatives against
the pinned Rowell--Stong--Wang data, and checks the sole enlarged relative
Hochschild box together with one explicit cluster-torus Poisson map.  Wrong
monodromy sign, rank-one, nonzero-HH3, and anti-Poisson substitutions are
mandatory fail-closed controls.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError, replace
from math import comb
import os
from pathlib import Path
import subprocess
import sys

from sage.all import QQ


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import deformation as D  # noqa: E402
from apoly import modular as M  # noqa: E402
from apoly import rank2_braiding as R2  # noqa: E402
from apoly import rank2_bridge as B  # noqa: E402
from apoly import realization_monodromy as RM  # noqa: E402


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS
    condition = bool(condition)
    print(f"  [{'PASS' if condition else 'FAIL'}] {label}"
          + (f" -- {detail}" if detail != "" else ""))
    if not condition:
        raise AssertionError(label)
    PASS += 1


def rejects(thunk, error: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except error as caught:
        return not text or text in str(caught)
    return False


def matrix_product(left, right):
    return (
        (left[0][0] * right[0][0] + left[0][1] * right[1][0],
         left[0][0] * right[0][1] + left[0][1] * right[1][1]),
        (left[1][0] * right[0][0] + left[1][1] * right[1][0],
         left[1][0] * right[0][1] + left[1][1] * right[1][1]),
    )


def matrix_det(value):
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def matrix_inverse(value):
    determinant = matrix_det(value)
    if determinant not in (-1, 1):
        raise ValueError("not unimodular")
    return (
        (value[1][1] // determinant, -value[0][1] // determinant),
        (-value[1][0] // determinant, value[0][0] // determinant),
    )


def conjugate(change, value):
    return matrix_product(matrix_product(change, value), matrix_inverse(change))


def freeze_matrix(value):
    return tuple(
        tuple(value[row, column] for column in range(value.ncols()))
        for row in range(value.nrows())
    )


def orbit(key: str):
    return next(item for item in R2.ribbon_orbits() if item.key == key)


def braid_for(item):
    return next(
        braid for braid in R2.braidings(item.associator_key)
        if braid.chirality == item.chirality
    )


def section_a(certificate: B.Rank2BridgeCertificate) -> None:
    section("A. Legendre Picard--Fuchs equation and integral monodromy")
    bridge = certificate.legendre
    pf = bridge.picard_fuchs
    monodromy = bridge.monodromy
    check("A1 the immutable Legendre bridge replays", bridge.verifies())
    check("A2 the exact hypergeometric parameters are (1/2,1/2;1)",
          pf.hypergeometric_parameters == (QQ(1) / 2, QQ(1) / 2, QQ(1)))
    check("A3 the stored period equation has the Legendre coefficients",
          pf.differential_equation
          == "lambda*(1-lambda)*f''+(1-2*lambda)*f'-(1/4)*f=0"
          and pf.hypergeometric_operator
          == "lambda*(1-lambda)*D^2+[c-(a+b+1)*lambda]*D-a*b"
          and pf.operator_specialization_residuals == (0, 0, 0))

    independent = tuple(
        QQ(comb(2 * n, n) ** 2) / QQ(16**n)
        for n in range(pf.coefficient_bound + 2)
    )
    check("A4 all retained period coefficients are independently rebuilt",
          independent == pf.period_coefficients,
          f"{len(independent)}/{len(independent)}")
    hypergeometric = []
    for n in range(pf.coefficient_bound + 2):
        value = QQ.one()
        for k in range(n):
            value *= QQ(2 * k + 1) / QQ(2 * k + 2)
        hypergeometric.append(value**2)
    check("A5 binomial and Pochhammer coefficient formulas agree exactly",
          tuple(hypergeometric) == independent)
    residuals = tuple(
        QQ((n + 1) ** 2) * independent[n + 1]
        - QQ(2 * n + 1) ** 2 / 4 * independent[n]
        for n in range(pf.coefficient_bound + 1)
    )
    check("A6 the Picard--Fuchs coefficient recurrence vanishes exactly",
          residuals == pf.recurrence_residuals
          and all(value == 0 for value in residuals),
          f"{len(residuals)}/{len(residuals)}")
    check("A7 the recurrence carries an unbounded rational identity",
          pf.exact_symbolic_identity
          and "for every n>=0" in pf.recurrence)

    legendre = dict(monodromy.legendre_monodromy)
    work65 = dict(monodromy.work65_monodromy)
    check("A8 the Picard--Lefschetz matrices at 0,1,infinity have fixed signs",
          legendre == {
              "gamma_0": ((1, 2), (0, 1)),
              "gamma_1": ((1, 0), (-2, 1)),
              "gamma_infinity": ((1, -2), (2, -3)),
          })
    check("A9 all three matrices are integral symplectic SL2 matrices",
          all(matrix_det(value) == 1 for value in legendre.values())
          and monodromy.intersection_form == ((0, 1), (-1, 0)))
    identity = ((1, 0), (0, 1))
    independent_product = matrix_product(
        matrix_product(legendre["gamma_0"], legendre["gamma_1"]),
        legendre["gamma_infinity"],
    )
    check("A10 gamma_0*gamma_1*gamma_infinity is literally the identity",
          independent_product == identity == monodromy.legendre_product)

    loops = (RM.zero_loop(), RM.one_loop(), RM.infinity_loop())
    independent_work65 = tuple(
        RM.artin_homology_matrix(3, RM.lift_ordered_loop(loop).word)
        for loop in loops
    )
    check("A11 Work-65 monodromy is independently replayed from pure braids",
          independent_work65 == tuple(work65[name] for name in (
              "gamma_0", "gamma_1", "gamma_infinity"
          )))
    check("A12 the Work-65 matrices retain their exact signed lifts",
          work65 == {
              "gamma_0": ((3, 2), (-2, -1)),
              "gamma_1": ((1, 0), (-2, 1)),
              "gamma_infinity": ((-1, -2), (0, -1)),
          })
    change = monodromy.intertwiner
    check("A13 the declared basis change is nonidentity and unimodular",
          change == ((1, 0), (-1, 1))
          and change != identity and matrix_det(change) == 1)
    replayed_conjugates = tuple(
        (name, conjugate(change, legendre[name]))
        for name in ("gamma_0", "gamma_1", "gamma_infinity")
    )
    check("A14 one simultaneous integral intertwiner gives all Work-65 matrices",
          replayed_conjugates == monodromy.conjugated_legendre
          == monodromy.work65_monodromy)
    check("A15 conjugacy invariants are (trace,det)=(2,1),(2,1),(-2,1)",
          monodromy.conjugacy_invariants
          == (("gamma_0", 2, 1), ("gamma_1", 2, 1),
              ("gamma_infinity", -2, 1)))
    check("A16 every stored PSL2 representative is independently canonicalized",
          all(
              left == RM.PSL2Element(legendre[name]).key
              and right == RM.PSL2Element(work65[name]).key
              for name, left, right in monodromy.projectivizations
          ) and monodromy.projective_intertwining)
    check("A17 basis, basepoint, path order, and rank are declared",
          monodromy.affine_chart == "(infinity,0,1,lambda)"
          and monodromy.basepoint == 2
          and monodromy.product_order
          == ("gamma_0", "gamma_1", "gamma_infinity")
          and len(monodromy.integral_basis) == 2
          and monodromy.local_system_rank == 2)
    check("A18 the Gauss--Manin name is licensed only with the explicit P",
          bridge.explicit_intertwiner_supplied
          and "Gauss--Manin" in bridge.promoted_name
          and "P*M_Legendre*P^-1" in monodromy.intertwiner_direction)

    wrong_zero = ((1, -2), (0, 1))
    wrong_legendre = tuple(
        (name, wrong_zero if name == "gamma_0" else value)
        for name, value in monodromy.legendre_monodromy
    )
    wrong_monodromy = replace(monodromy, legendre_monodromy=wrong_legendre)
    wrong_bridge = replace(bridge, monodromy=wrong_monodromy)
    check("A19 a wrong Picard--Lefschetz sign fails closed",
          not wrong_monodromy.verifies()
          and not replace(certificate, legendre=wrong_bridge).verifies())
    rank_one = replace(monodromy, local_system_rank=1)
    check("A20 a rank-one Legendre local system fails closed",
          not rank_one.verifies()
          and not replace(
              certificate, legendre=replace(bridge, monodromy=rank_one)
          ).verifies())


def section_b(certificate: B.Rank2BridgeCertificate) -> None:
    section("B. Four fixed braided/ribbon packages and the gauge obstruction")
    pins = {item.key: item for item in certificate.primary_sources}
    comparisons = {
        item.associator_key: item for item in certificate.package_comparisons
    }
    check("B1 all four primary pins are immutable and replayable",
          len(pins) == 4 and all(item.verifies() for item in pins.values()))
    check("B2 every source pin fixes arXiv:0712.1377v4 and its version date",
          all(item.identifier == "arXiv:0712.1377v4"
              and item.version_date == "2009-11-09"
              for item in pins.values()))
    check("B3 the required theorem and package locators are pinned",
          {item.locator for item in pins.values()}
          == {"Theorem 3.1", "Section 5.3.1", "Section 5.3.2",
              "Introduction and Theorem 3.1"})
    check("B4 exactly the four fixed Work-56 associators are screened",
          tuple(comparisons) == tuple(item.key for item in R2.fixed_associators()))
    check("B5 each comparison reconstructs from Work-56/57 APIs",
          all(item.verifies() for item in comparisons.values()))

    for item in comparisons.values():
        fixed_orbit = orbit(item.representative_orbit)
        associator = R2.associator_by_key(item.associator_key)
        braid = braid_for(fixed_orbit)
        modular = M.modular_datum(fixed_orbit)
        check(f"B6.{item.associator_key} F,R,d,theta,S are exact API data",
              item.f_block
              == freeze_matrix(associator.f_matrix(1, 1, 1, 1)[2])
              and item.r_eigenvalues == braid.r_values
              and item.monodromy_eigenvalues
              == R2.monodromy_eigenvalues(fixed_orbit)
              and item.quantum_dimensions == modular.dimensions
              and item.twists == modular.twists
              and item.s_hat == freeze_matrix(modular.s_hat))
    check("B7 every fixed associator passes its full 512-case pentagon panel",
          all(all(value == 0 for value in item.pentagon_residuals)
              and item.pentagon_residual_count == 512
              and item.pentagon_residuals_zero
              for item in comparisons.values()), "4*512/4*512")
    check("B8 pointed and nonpointed full hexagon panels have the expected sizes",
          tuple(item.hexagon_residual_counts for item in comparisons.values())
          == ((8, 8), (8, 8), (15, 15), (15, 15)))
    check("B9 all positive/negative hexagons vanish and both roots are complete",
          all(item.hexagon_residuals_zero and item.hexagon_solution_complete
              for item in comparisons.values()))

    field_data = R2.rank2_exact_field()
    field = field_data.field
    trivial = comparisons["z2_trivial"]
    semion = comparisons["z2_cocycle"]
    fibonacci = comparisons["fibonacci"]
    yang_lee = comparisons["yang_lee"]
    check("B10 the symmetric Z2 row is retained as a rank-one degenerate control",
          trivial.s_rank == 1 and not trivial.nondegenerate
          and not trivial.primary_compatible
          and trivial.disposition == "counterexample")
    check("B11 the cocycle Z2 representative exactly matches the semion row",
          semion.quantum_dimensions == (field.one(), field.one())
          and semion.twists == (field.one(), field_data.imaginary_unit)
          and semion.r_eigenvalues == ((0, field_data.imaginary_unit),)
          and semion.s_hat
          == ((field.one(), field.one()), (field.one(), -field.one()))
          and semion.primary_compatible)

    fib_a = R2.associator_by_key("fibonacci").a
    fib_b = R2.associator_by_key("fibonacci").b
    zeta = field_data.zeta5
    check("B12 Fibonacci dimensions and twist exactly match RSW Section 5.3.2",
          fibonacci.quantum_dimensions == (field.one(), 1 / fib_a)
          and fibonacci.quantum_dimensions[1] ** 2
          == fibonacci.quantum_dimensions[1] + 1
          and fibonacci.twists == (field.one(), zeta**2))
    check("B13 Fibonacci R and F entries exactly match the pinned gauge",
          fibonacci.r_eigenvalues
          == ((0, zeta**-2), (1, -zeta**-1))
          and fibonacci.f_block
          == ((fib_a, fib_b), (fib_b, -fib_a)))
    check("B14 Fibonacci S-hat is [[1,d],[d,-1]] and nondegenerate",
          fibonacci.s_hat
          == ((field.one(), 1 / fib_a), (1 / fib_a, -field.one()))
          and fibonacci.s_rank == 2 and fibonacci.nondegenerate
          and fibonacci.primary_compatible)

    sigma = field_data.galois_sigma
    check("B15 Yang--Lee is the exact semilinear image of all Fibonacci invariants",
          yang_lee.quantum_dimensions
          == tuple(sigma(value) for value in fibonacci.quantum_dimensions)
          and yang_lee.twists
          == tuple(sigma(value) for value in fibonacci.twists)
          and yang_lee.r_eigenvalues
          == tuple((channel, sigma(value))
                   for channel, value in fibonacci.r_eigenvalues)
          and yang_lee.f_block
          == tuple(tuple(sigma(value) for value in row)
                   for row in fibonacci.f_block)
          and yang_lee.s_hat
          == tuple(tuple(sigma(value) for value in row)
                   for row in fibonacci.s_hat))
    check("B16 the Yang--Lee match is not mislabeled as the unitary Fibonacci row",
          yang_lee.primary_compatible
          and "semilinear Galois" in yang_lee.comparison_kind
          and "not the unitary" in yang_lee.comparison_kind)

    gauge = certificate.fibonacci_yang_lee_gauge
    check("B17 the explicit Fibonacci/Yang--Lee gauge attempt replays",
          gauge.verifies()
          and gauge.candidate_gauge_block
          == freeze_matrix(R2.gauge_transform_f111(
              "fibonacci", gauge.candidate_scale, 1
          )))
    check("B18 the candidate scale matches the upper off-diagonal only",
          gauge.upper_right_residual == 0
          and gauge.diagonal_residual != 0
          and gauge.lower_left_residual != 0
          and gauge.offdiagonal_product_residual != 0)
    check("B19 gauge-invariant R symbols independently obstruct equivalence",
          gauge.r_symbols_gauge_invariant
          and all(value != 0 for value in gauge.r_symbol_residuals)
          and not gauge.linear_gauge_equivalent)
    galois = R2.galois_ribbon_orbit(orbit(gauge.source_orbit))
    check("B20 the actual relation is the named exact semilinear Galois map",
          gauge.semilinear and gauge.galois_exact
          and gauge.galois_operation == "galois-sigma"
          and galois.exact and galois.target_key == gauge.galois_target
          == gauge.target_orbit)

    rejected = certificate.kz_ek_sv
    check("B21 KZ/EK/SV is rejected without all three constructions",
          rejected.verifies() and rejected.disposition == "rejected"
          and rejected.supplied_constructions == ()
          and rejected.missing_constructions == rejected.required_constructions
          and len(rejected.missing_constructions) == 3)
    check("B22 a numerical source screen is not promoted to a tensor functor",
          rejected.numerical_screen_only
          and not rejected.equivalence_or_functor_claimed)


def section_c(certificate: B.Rank2BridgeCertificate) -> None:
    section("C. Relative HH2/Fitting data and the log-Poisson cluster chart")
    hh = certificate.relative_hh2
    check("C1 the capped relative-HH2 certificate replays", hh.verifies())
    check("C2 Work 76 uses exactly the sole 6-to-7 enlargement",
          hh.prior_box_bound == 6 and hh.enlarged_box_bound == 7
          and len(hh.pieces) == 64 and "sole" in hh.enlargement_justification)
    check("C3 every one of the 64 cyclic pieces has its exact Fitt_0 generator",
          all(
              piece.fitt0_generator
              == D.hh2_family_piece(*piece.target).annihilator
              and piece.shift == D.hh2_family_piece(*piece.target).shift
              and piece.boundary_coefficients
              == D.hh2_family_piece(*piece.target).boundary_coefficients
              and piece.verifies()
              for piece in hh.pieces
          ), "64/64")
    check("C4 only zeta_(0,0) and zeta_(1,1) are free generically",
          hh.free_targets == ((0, 0), (1, 1))
          and hh.generic_basis == ((0, 0), (1, 1)))
    check("C5 the exact box splits into two free and 62 torsion pieces",
          sum(piece.free_over_family for piece in hh.pieces) == 2
          and hh.torsion_piece_count == 62)
    check("C6 the bounded Fitting supports use q^k-1 for exactly k=1,...,6",
          len(hh.distinct_torsion_generators) == 6
          and tuple(map(str, hh.distinct_torsion_generators))
          == tuple(f"-1 + q^{k}" if k > 1 else "-1 + q"
                   for k in range(1, 7)))
    check("C7 generic, q=1, and q=-1 dimensions are exactly 2,64,17",
          hh.base_change_dimensions
          == (("Frac(QQ[q,q^-1])", 2), ("q=1", 64), ("q=-1", 17)))
    check("C8 named base changes are independently summed piece by piece",
          sum(piece.generic_dimension for piece in hh.pieces) == 2
          and sum(piece.q_one_dimension for piece in hh.pieces) == 64
          and sum(piece.q_minus_one_dimension for piece in hh.pieces) == 17)
    check("C9 support is retained over the parameter base before specialization",
          "Fitt_0=(g)" in hh.fitt0_convention
          and all("Spec(QQ[q,q^-1])" in piece.support for piece in hh.pieces))

    obstruction = certificate.deformation_obstruction
    formal = D.formal_obstruction_certificate(3)
    check("C10 the deformation-obstruction certificate independently replays",
          obstruction.verifies())
    check("C11 the first-order HH2 class is nonzero with orientation (1,0)",
          obstruction.hh2_nonzero
          and obstruction.first_order_relation_coefficients == (1, 0)
          == formal.first_order_relation_coefficients)
    check("C12 the Gerstenhaber square cochain is visibly nonzero",
          obstruction.square_cochain_nonzero
          and obstruction.gerstenhaber_square_sample[-1] != 0
          and obstruction.gerstenhaber_square_sample
          == formal.nonzero_square_sample)
    check("C13 its HH3 obstruction class is nevertheless exactly zero",
          obstruction.obstruction_identity
          and obstruction.hh3_obstruction_zero
          and obstruction.obstruction_coboundary
          == "[mu1,mu1]/2=delta(mu2)")
    forged_obstruction = replace(obstruction, hh3_obstruction_zero=False)
    check("C14 a substituted nonzero HH3 obstruction fails closed",
          not forged_obstruction.verifies()
          and not replace(certificate,
                          deformation_obstruction=forged_obstruction).verifies())

    poisson = certificate.log_poisson
    check("C15 the exact log-Poisson certificate replays", poisson.verifies())
    check("C16 the generator identity is literally {x,y}=x*y",
          B.log_poisson_bracket((1, 0), (0, 1)) == (1, (1, 1))
          == poisson.generator_bracket)
    check("C17 Work-64 mu1 fixes, rather than reverses, the bracket orientation",
          poisson.work64_mu1_values
          == (D.mu1_coefficient((0, 1), (1, 0)),
              D.mu1_coefficient((1, 0), (0, 1)))
          == (1, 0))
    check("C18 antisymmetry, Leibniz, and Jacobi hold as polynomial identities",
          poisson.symbolic_identities == (True, True, True)
          and poisson.poisson)
    exponents = tuple((a, b) for a in range(-2, 3) for b in range(-2, 3))
    jacobi = True
    for left in exponents:
        for middle in exponents:
            for right in exponents:
                def omega(u, v):
                    return u[0] * v[1] - u[1] * v[0]

                def add(u, v):
                    return (u[0] + v[0], u[1] + v[1])

                value = (
                    omega(middle, right) * omega(left, add(middle, right))
                    + omega(right, left) * omega(middle, add(right, left))
                    + omega(left, middle) * omega(right, add(left, middle))
                )
                jacobi = jacobi and value == 0
    check("C19 an independent Laurent panel replays all 15,625 Jacobi triples",
          jacobi, "15625/15625")

    cluster = certificate.cluster_map
    check("C20 the sole cluster chart map is U->x,V->x*y",
          cluster.verifies()
          and cluster.pullback == (("U", "x"), ("V", "x*y"))
          and cluster.exponent_matrix == ((1, 1), (0, 1)))
    check("C21 its determinant is +1 and all 625 bracket pairs are preserved",
          cluster.determinant == 1 and cluster.poisson
          and not cluster.anti_poisson and cluster.bracket_residuals_zero
          and cluster.sample_pair_count == 625)
    anti = B.cluster_torus_map_certificate(((0, 1), (1, 0)), 2)
    check("C22 swapping U,V is classified exactly as anti-Poisson",
          anti.verifies() and anti.determinant == -1
          and not anti.poisson and anti.anti_poisson
          and anti.pullback == (("U", "y"), ("V", "x")))
    falsely_poisson = replace(anti, poisson=True, anti_poisson=False)
    check("C23 an anti-Poisson map declared Poisson fails closed",
          not falsely_poisson.verifies())
    check("C24 substituting the valid anti-Poisson control into the bridge fails",
          not replace(certificate, cluster_map=anti).verifies())

    separation = certificate.moduli_separation
    check("C25 the moduli-separation certificate replays",
          separation.verifies())
    check("C26 dimensions 1,2 and surface chart rank 6 remain different types",
          separation.work65_base_dimension == 1
          and separation.work65_local_system_rank == 2
          and separation.selected_cluster_dimension == 2
          and separation.four_punctured_surface_x_chart_rank == 6)
    check("C27 Work-65 M_(0,4) is not identified with surface X-moduli",
          not separation.equality_claimed
          and separation.disposition == "rejected")


def section_d(certificate: B.Rank2BridgeCertificate) -> None:
    section("D. Independent exits, immutability, and theorem boundary")
    check("D1 the complete immutable certificate verifies", certificate.verifies())
    check("D2 all seven subtrack exits are stored independently",
          certificate.subtrack_exits == (
              ("A Legendre/hypergeometric", "computed"),
              ("B four-package primary screen", "computed"),
              ("B Fibonacci/Yang--Lee linear gauge", "counterexample"),
              ("B KZ/EK/SV bridge", "rejected"),
              ("C relative HH2 enlarged box", "finite evidence"),
              ("C log-Poisson cluster chart", "computed"),
              ("C Work-65/surface-cluster identification", "rejected"),
          ))
    check("D3 certificate payloads are frozen against mutation",
          rejects(lambda: setattr(certificate.legendre.monodromy,
                                  "local_system_rank", 1), FrozenInstanceError))
    check("D4 all four mandatory adversarial concepts are explicit nonclaims",
          any("rank-one" in item for item in certificate.nonclaims)
          and any("HH3" in item for item in certificate.nonclaims)
          and any("surface" in item for item in certificate.nonclaims)
          and not certificate.cluster_map.anti_poisson)
    scope = B.theorem_scope()
    check("D5 theorem scope preserves computed, finite, and rejected evidence levels",
          "simultaneous integral intertwiner" in scope["A"]
          and "screen of exactly four" in scope["B"]
          and "finite relative HH2/Fitting evidence" in scope["C"])
    check("D6 no forbidden general correspondence is promoted",
          all(fragment in certificate.nonclaims for fragment in (
              "no rank-one Legendre local system",
              "no linear gauge equivalence between Fibonacci and Yang--Lee",
              "no KZ, Etingof--Kazhdan, or Schechtman--Varchenko functor",
              "no nonzero HH3 obstruction",
              "no identification of Work-65 M_(0,4) with surface X-moduli",
          )))
    check("D7 malformed inexact bounds fail before changing the finite scope",
          rejects(lambda: B.build_picard_fuchs_certificate(3.0), TypeError)
          and rejects(lambda: B.build_relative_hh2_certificate(True), TypeError)
          and rejects(lambda: B.cluster_torus_map_certificate(
              ((1, 0), (0, 1)), 2.0
          ), TypeError))
    check("D8 a non-unimodular chart substitution is rejected",
          rejects(lambda: B.cluster_torus_map_certificate(
              ((2, 0), (0, 1)), 2
          ), ValueError, "unimodular"))


def run_regression(label: str, script: str, needle: str) -> None:
    environment = os.environ.copy()
    environment["PYTHONHASHSEED"] = "0"
    environment["PYTHONPYCACHEPREFIX"] = "/tmp/apoly-exp91-regression-pycache"
    result = subprocess.run(
        [sys.executable, "-u", str(ROOT / "experiments" / script)],
        cwd=ROOT,
        env=environment,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
        timeout=600,
    )
    tail = "\n".join(result.stdout.splitlines()[-8:])
    check(label, result.returncode == 0 and needle in result.stdout,
          tail if result.returncode != 0 or needle not in result.stdout else needle)


def section_e() -> None:
    section("E. Proportional predecessor regressions")
    run_regression("E1 Work-56 rank-two ribbon gate remains green",
                   "exp71_rank2_ribbon.py", "exp71 summary: 104 PASS, 0 FAIL")
    run_regression("E2 Work-57 modular gate remains green",
                   "exp72_modular_tube.py", "exp72 summary: 110 PASS, 0 FAIL")
    run_regression("E3 Work-64 Hochschild gate remains green",
                   "exp79_hochschild.py",
                   "Experiment 79 complete: 95 PASS, 0 FAIL")
    run_regression("E4 Work-65 monodromy gate remains green",
                   "exp80_realization_monodromy.py",
                   "Experiment 80 complete: 82 PASS, 0 FAIL")
    run_regression("E5 Detour-1 contract gate remains green",
                   "exp83_detour_contracts.py",
                   "All 80 Detour-1 contract checks passed")


def main() -> None:
    print("exp91 -- exact bounded rank-two bridge")
    certificate = B.build_rank2_bridge_certificate()
    section_a(certificate)
    section_b(certificate)
    section_c(certificate)
    section_d(certificate)
    section_e()
    print(f"\nexp91 summary: {PASS} PASS, 0 FAIL")
    print("Disposition: A computed; B computed/counterexample/rejected; C finite")
    print("evidence/computed/rejected. No KZ functor, nonzero HH3 obstruction,")
    print("rank-one local system, or Work-65/surface-X identification is claimed.")


if __name__ == "__main__":
    main()
