"""Experiment 80 -- saturated U_(2,4) quotient and braid monodromy.

Every algebraic calculation is over exact ``QQ``/``ZZ`` data.  SymPy performs
the saturation/elimination and rational-function checks; Sage independently
supplies Work 45's Garside normal forms and reduced Burau matrices.  The only
inexact values appearing below are deliberately malformed inputs that must be
rejected before entering a computation.
"""

from __future__ import annotations

import itertools
import os
import sys
from dataclasses import replace

import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import realization_monodromy as rm
from apoly import realization_scheme as rs
from apoly.braid import braid_nf_key
from apoly.braid_groupoid import (
    ColoredBraidMorphism,
    apply_braid_to_word,
    is_pure_braid,
)


N_PASS = 0


def check(label: str, condition: bool, detail: str = "") -> None:
    global N_PASS
    if not condition:
        raise AssertionError(f"{label}: {detail}")
    N_PASS += 1
    suffix = f" -- {detail}" if detail else ""
    print(f"  [PASS] {label}{suffix}")


def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def rejected(thunk, text: str) -> bool:
    try:
        thunk()
    except (TypeError, ValueError, ZeroDivisionError) as error:
        return text in str(error)
    return False


def _projective_key(point: tuple[sp.Expr, sp.Expr]) -> tuple[sp.Expr, sp.Expr]:
    left, right = (sp.Rational(value) for value in point)
    if left == right == 0:
        raise ValueError("zero is not a projective point")
    if right:
        return (sp.cancel(left / right), sp.Integer(1))
    return (sp.Integer(1), sp.Integer(0))


def scheme_panel() -> dict[str, object]:
    section("A. Homogeneous U_(2,4) brackets and exact saturation")

    p12, p13, p14, p23, p24, p34 = rs.plucker_symbols()
    expected_relation = p12 * p34 - p13 * p24 + p14 * p23
    check("the Pluecker ring has the six ordered bracket coordinates",
          tuple(str(symbol) for symbol in rs.plucker_symbols())
          == rs.PLUCKER_NAMES)
    check("the homogeneous Gr(2,4) equation has the fixed sign convention",
          rs.plucker_relation() == expected_relation)

    equations = rs.incidence_equations()
    check("six bracket-incidence equations are constructed from a 2x4 matrix",
          len(equations) == 6
          and equations[0] == p12 - sp.Symbol("x1") * sp.Symbol("y2")
          + sp.Symbol("x2") * sp.Symbol("y1"))
    check("the six incidence equations have their exact column multidegrees",
          rs.incidence_multidegrees()
          == ((1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1),
              (0, 1, 1, 0), (0, 1, 0, 1), (0, 0, 1, 1)))

    scheme = rs.realization_scheme_certificate()
    check("the complete saturation payload replays", scheme.verifies())
    check("inverting all six forbidden minors leaves the prime Pluecker ideal",
          scheme.forbidden_saturated_basis == scheme.raw_basis
          == (expected_relation,)
          and scheme.forbidden_product
          == p12 * p13 * p14 * p23 * p24 * p34)
    check("saturation by every coordinate separately removes no valid component",
          len(scheme.coordinate_saturated_bases) == 6
          and all(basis == scheme.raw_basis
                  for basis in scheme.coordinate_saturated_bases),
          "the projective irrelevant component is absent")
    check("the determinant incidence map satisfies Pluecker identically",
          scheme.incidence_plucker_residual == 0
          and scheme.incidence_forbidden_saturated_basis
          == scheme.incidence_raw_basis
          and scheme.incidence_homogeneous and scheme.plucker_homogeneous)
    check("full forbidden-minor saturation removes a planted p12 component",
          scheme.contaminated_basis != scheme.raw_basis
          and scheme.contaminated_saturated_basis == scheme.raw_basis)
    check("omitting p12 from the saturation product preserves the bad component",
          scheme.missing_minor_saturated_basis == scheme.contaminated_basis,
          "negative control against partial saturation")
    check("the planted-component control is replayed for every forbidden minor",
          len(scheme.all_contaminated_bases) == 6
          and all(basis != scheme.raw_basis
                  for basis in scheme.all_contaminated_bases)
          and all(basis == scheme.raw_basis
                  for basis in scheme.all_contaminated_saturated_bases)
          and scheme.all_omitted_minor_saturated_bases
          == scheme.all_contaminated_bases,
          "each omitted factor leaves its corresponding bad component")
    check("incidence elimination recovers exactly the Pluecker ideal before and after saturation",
          scheme.incidence_elimination_basis == scheme.raw_basis
          and scheme.incidence_saturated_elimination_basis
          == scheme.raw_basis)

    x, y = sp.symbols("x y")
    check("principal saturation uses exact elimination rather than sampling",
          rs.principal_saturation_basis((x * y,), y, (x, y)) == (x,))
    check("saturation rejects zero, floats, and undeclared variables",
          rejected(lambda: rs.principal_saturation_basis((x,), 0, (x,)),
                   "nonzero")
          and rejected(lambda: rs.principal_saturation_basis((x + 0.5,), x,
                                                              (x,)),
                       "floating")
          and rejected(lambda: rs.principal_saturation_basis((x + y,), x,
                                                              (x,)),
                       "undeclared"))

    L, M = sp.symbols("L M")
    minors = rs.projective_frame_minors(L, M)
    expected_minors = (("p12", 1), ("p13", 1), ("p14", M),
                       ("p23", -1), ("p24", -L), ("p34", M - L))
    check("the homogeneous frame (infinity,0,1,[L:M]) has exact minors",
          minors == expected_minors)
    minor_values = dict(minors)
    check("the frame brackets satisfy Pluecker without affine division",
          sp.expand(expected_relation.subs({
              p12: minor_values["p12"], p13: minor_values["p13"],
              p14: minor_values["p14"], p23: minor_values["p23"],
              p24: minor_values["p24"], p34: minor_values["p34"],
          })) == 0)
    check("all six minors are nonzero exactly off 0,1,infinity",
          sp.expand(sp.prod(minor_values.values())
                    + rs.frame_puncture_divisor(L, M)) == 0
          and sp.expand(rs.frame_puncture_divisor(L, M)
                        - L * M * (L - M)) == 0)
    check("the homogeneous bracket formula recovers lambda=L/M",
          sp.cancel(rs.cross_ratio_from_minors((1, 2, 3, 4), minors)
                    - L / M) == 0)

    forged = replace(scheme, incidence_homogeneous=False)
    forged_product = replace(scheme,
                             forbidden_product=scheme.forbidden_product / p34)
    forged_elimination = replace(scheme, incidence_elimination_basis=())
    check("forged saturation, open-divisor, and elimination fields fail closed",
          not forged.verifies() and not forged_product.verifies()
          and not forged_elimination.verifies())
    check("malformed frame and bracket payloads are rejected",
          rejected(lambda: rs.projective_frame_columns(True, 1), "exact")
          and rejected(lambda: rs.cross_ratio_from_minors(
              (1, 2, 3, 4), (("wrong", 1),) * 6), "names/order"))

    return {"certificate": scheme, "minors": minors}


def quotient_panel() -> dict[str, object]:
    section("B. Ordered M_(0,4), six transforms, and the orbifold quotient")

    lam = sp.Symbol("lambda")
    transforms = rs.anharmonic_transforms(lam)
    expected = (
        lam, 1 - lam, 1 / lam, 1 / (1 - lam),
        lam / (lam - 1), (lam - 1) / lam,
    )
    check("the anharmonic orbit contains the six exact transforms",
          all(sp.cancel(left - right) == 0
              for left, right in zip(transforms, expected)))

    partition = rs.anharmonic_partition(lam)
    check("all 24 S4 permutations are partitioned into six four-element fibers",
          len(partition) == 6
          and all(len(permutations) == 4 for _value, permutations in partition)
          and len(set(itertools.chain.from_iterable(
              permutations for _value, permutations in partition))) == 24)
    klein = set(partition[0][1])
    check("the ineffective cross-ratio kernel is exactly the Klein four group",
          klein == {(1, 2, 3, 4), (2, 1, 4, 3),
                    (3, 4, 1, 2), (4, 3, 2, 1)})
    generic_orbit = {sp.cancel(value.subs({lam: 3})) for value in transforms}
    check("a generic exact cross ratio has a six-point effective S3 orbit",
          generic_orbit == {sp.Integer(3), sp.Integer(-2), sp.Rational(1, 3),
                            sp.Rational(-1, 2), sp.Rational(3, 2),
                            sp.Rational(2, 3)})

    alternate = (1, 3, 2, 4)
    alternate_value = rs.cross_ratio_transform(alternate, lam)
    numerator, denominator = rs.homogeneous_mobius_pair(alternate_value)
    check("an alternate projective frame gives 1-lambda, not lambda",
          sp.cancel(alternate_value - (1 - lam)) == 0
          and sp.cancel(numerator / denominator - (1 - sp.Symbol("L")
                                                    / sp.Symbol("M"))) == 0,
          "negative control against identifying labelled frames")

    j = rs.coarse_j_invariant(lam)
    check("the coarse j-map is invariant under all six transforms",
          all(sp.cancel(rs.coarse_j_invariant(transform) - j) == 0
              for transform in transforms))
    check("the order-two branch orbit maps exactly to j=1728",
          all(sp.cancel(j.subs({lam: value}) - 1728) == 0
              for value in (-1, sp.Rational(1, 2), 2)))
    numerator_j, denominator_j = sp.fraction(sp.cancel(j))
    check("the order-three divisor maps exactly to j=0",
          sp.rem(sp.Poly(numerator_j, lam),
                 sp.Poly(lam ** 2 - lam + 1, lam)) == 0)
    check("0,1,infinity are the single coarse cusp orbit",
          sp.factor(denominator_j) == lam ** 2 * (lam - 1) ** 2
          and sp.degree(numerator_j, lam) - sp.degree(denominator_j, lam) == 2)

    L, M = sp.symbols("L M")
    punctures = {(sp.Integer(0), sp.Integer(1)),
                 (sp.Integer(1), sp.Integer(1)),
                 (sp.Integer(1), sp.Integer(0))}
    punctures_preserved = True
    for transform in transforms:
        top, bottom = rs.homogeneous_mobius_pair(transform, L, M)
        image = {
            _projective_key((top.subs({L: left, M: right}),
                             bottom.subs({L: left, M: right})))
            for left, right in punctures
        }
        punctures_preserved &= image == punctures
    check("every homogeneous transform permutes the three punctures exactly",
          punctures_preserved)

    moduli = rs.moduli_quotient_certificate()
    check("the ordered/effective/coarse quotient payload replays", moduli.verifies())
    check("ordinary pi1(M_0,4) is <g0,g1,ginf | g0*g1*ginf=1>",
          len(moduli.ordered_pi1.generators) == 3
          and tuple(len(word) for word in moduli.ordered_pi1.relators) == (3,))
    check("the effective orbifold pi1 is C2*C3 with one cusp",
          moduli.effective_orbifold_pi1.generators == ("s", "r")
          and tuple(len(word) for word
                    in moduli.effective_orbifold_pi1.relators) == (2, 3))
    check("the coarse j-line and orbifold quotient remain distinct objects",
          moduli.coarse_pi1.generators == ()
          and moduli.effective_orbifold_pi1.generators != ())
    check("the S4 stack records its generic V4 kernel separately",
          moduli.stack_exact_sequence
          == ("V4", "pi1_orb([M_0,4/S4])", "PSL(2,Z)"))

    forged = replace(moduli, coarse_j=sp.cancel(moduli.coarse_j + 1))
    check("a forged quotient certificate fails closed", not forged.verifies())
    check("malformed permutations and inexact transforms are rejected",
          rejected(lambda: rs.cross_ratio_transform((True, 2, 3, 4)),
                   "integer labels")
          and rejected(lambda: replace(
              moduli,
              ineffective_kernel=((True, 2, 3, 4),)
              + moduli.ineffective_kernel[1:]), "integer labels")
          and rejected(lambda: rs.homogeneous_mobius_pair(lam + 0.25),
                       "floating"))
    check("malformed group presentations are rejected",
          rejected(lambda: rs.GroupPresentation(
              "bad", ("g",), ((("g", 2),),), "bad exponent"),
                   "unit exponents"))

    return {"certificate": moduli, "transforms": transforms, "j": j}


def braid_panel() -> dict[str, object]:
    section("C. Spherical braid/mapping-class monodromy and the Work-45 lift")

    zero, one, infinity = rm.zero_loop(), rm.one_loop(), rm.infinity_loop()
    check("the three puncture loops satisfy gamma0*gamma1*gammainfinity=1",
          zero.then(one).then(infinity) == rm.OrderedLoop.identity())
    check("the framed lifts are the declared A13 and A23 pure braids",
          rm.lift_ordered_loop(zero).word == rm.ZERO_LIFT
          and rm.lift_ordered_loop(one).word == rm.ONE_LIFT
          and all(is_pure_braid(3, rm.lift_ordered_loop(loop).word)
                  for loop in (zero, one, infinity)))
    check("each puncture lift is a Work-45 isotropy morphism",
          all(rm.lift_ordered_loop(loop).source
              == rm.lift_ordered_loop(loop).target == ("b", "c", "d")
              for loop in (zero, one, infinity)))

    sample = rm.OrderedLoop.from_letters((
        ("zero", 1), ("one", -1), ("zero", 1), ("one", 1)))
    lift = rm.lift_ordered_loop(sample).word
    inverse_lift = rm.lift_ordered_loop(sample.inverse()).word
    check("inverse loops cancel in Work 45's faithful Garside quotient",
          braid_nf_key(3, lift + inverse_lift) == braid_nf_key(3, ()))
    sample_matrix = rm.PSL2Element(rm.artin_homology_matrix(3, lift))
    inverse_matrix = rm.PSL2Element(rm.artin_homology_matrix(3, inverse_lift))
    check("inverse loops cancel in the projective homology local system",
          sample_matrix.then(inverse_matrix) == rm.PSL2Element(
              rm.IDENTITY_MATRIX))

    yb_left = ((0, 1), (1, 1), (0, 1))
    yb_right = ((1, 1), (0, 1), (1, 1))
    check("the integral generator matrices satisfy Yang-Baxter exactly",
          rm.artin_homology_matrix(3, yb_left)
          == rm.artin_homology_matrix(3, yb_right))
    oracle_words = ((), ((0, 1),), ((0, -1),),
                    ((1, 1),), ((1, -1),), rm.ZERO_LIFT,
                    rm.ONE_LIFT, rm.full_twist_word(3), lift)
    check("Sage reduced Burau at t=-1 agrees after one exact basis change",
          all(rm.verify_burau_basis_comparison(word) for word in oracle_words))

    comparison = rm.framed_comparison_certificate()
    check("the framed disk/sphere comparison payload replays",
          comparison.verifies())
    center = rm.full_twist_word(3)
    check("the cap-kernel generator is nontrivial in Work 45's disk B3",
          comparison.disk_full_twist_key != comparison.disk_identity_key)
    check("the disk full twist is central by exact Garside equality",
          all(braid_nf_key(3, center + generator)
              == braid_nf_key(3, generator + center)
              for generator in (((0, 1),), ((1, 1),))))
    check("the same full twist acts as -I on oriented double-cover homology",
          comparison.full_twist_matrix == rm.NEGATIVE_IDENTITY_MATRIX)
    check("modulo slope sign, the spherical full twist acts identically",
          comparison.full_twist_projective_key == rm.IDENTITY_MATRIX)

    presentations = rm.spherical_presentation_certificate()
    check("all disk, spherical-braid, and mapping-class presentations replay",
          presentations.verifies())
    check("capping the framed disk adds exactly the central full-twist relator",
          len(presentations.disk_b3.relators) == 1
          and len(presentations.framed_mapping_class.relators) == 2)
    check("B4(S2) adds the sphere relator before Mod(S2,4) kills Delta4^2",
          len(presentations.spherical_b4.relators) == 4
          and len(presentations.spherical_mapping_class.relators) == 5)
    check("the spherical relation is deliberately false in ordinary disk B4",
          braid_nf_key(4, presentations.sphere_relator_b4)
          != braid_nf_key(4, ()))
    check("Delta4^2 is also deliberately nontrivial in ordinary disk B4",
          braid_nf_key(4, presentations.full_twist_b4)
          != braid_nf_key(4, ()))
    check("both spherical relators have identity strand permutation",
          is_pure_braid(4, presentations.sphere_relator_b4)
          and is_pure_braid(4, presentations.full_twist_b4))
    check("the four-branch-point homology action kills both spherical relators projectively",
          presentations.sphere_relator_projective_key == rm.IDENTITY_MATRIX
          and presentations.full_twist_projective_key == rm.IDENTITY_MATRIX)
    check("the finite label action has exactly the cross-ratio V4 kernel",
          set(presentations.label_mod_two_kernel)
          == set(rs.moduli_quotient_certificate().ineffective_kernel)
          and len(presentations.label_mod_two_image) == 6,
          "S4 -> PSL2(F2)=S3 matches the anharmonic quotient")

    half = ((0, 1),)
    check("a half twist is full/unlabelled, while its square is pure",
          not is_pure_braid(3, half)
          and is_pure_braid(3, half + half))
    full_arrow = ColoredBraidMorphism.from_word(("b", "c", "d"), half)
    check("Work 45 records the label permutation of a full half twist",
          full_arrow.target == ("c", "b", "d")
          and not full_arrow.is_isotropy)

    s_word = ((0, 1), (1, 1), (0, 1))
    r_word = ((0, 1), (1, 1))
    s_element = rm.PSL2Element(rm.artin_homology_matrix(3, s_word))
    r_element = rm.PSL2Element(rm.artin_homology_matrix(3, r_word))
    identity = rm.PSL2Element(rm.IDENTITY_MATRIX)
    check("the effective orbifold generators have exact projective orders 2 and 3",
          s_element != identity and r_element != identity
          and s_element.then(s_element) == identity
          and r_element.then(r_element).then(r_element) == identity)

    changed_word, changed_matrix = rm.alternate_frame_transport(zero, half)
    expected_matrix = rm.PSL2Element(rm.artin_homology_matrix(3, half)).then(
        rm.PSL2Element(rm.artin_homology_matrix(3, rm.ZERO_LIFT))).then(
            rm.PSL2Element(rm.artin_homology_matrix(3, half)).inverse())
    check("a chosen framed base-configuration transport conjugates monodromy",
          is_pure_braid(3, changed_word)
          and changed_matrix == expected_matrix
          and braid_nf_key(3, changed_word) != braid_nf_key(3, rm.ZERO_LIFT),
          "the algebraic relabelling alone does not choose this transport")

    forged = replace(comparison, full_twist_matrix=rm.IDENTITY_MATRIX)
    forged_spherical = replace(
        presentations, sphere_relator_projective_key=rm.SIGMA0_MATRIX)
    check("a forged disk/sphere kernel certificate fails closed",
          not forged.verifies() and not forged_spherical.verifies()
          and rejected(lambda: replace(
              presentations,
              label_mod_two_kernel=((True, 2, 3, 4),)
              + presentations.label_mod_two_kernel[1:]), "S4 permutations"))
    check("malformed and inexact Artin words are rejected before Work 45",
          rejected(lambda: rm.strict_artin_word(3, ((0.0, 1),)),
                   "exact integer")
          and rejected(lambda: rm.strict_artin_word(3, ((0, True),)),
                       "exact integer")
          and rejected(lambda: rm.strict_artin_word(3, ((2, 1),)),
                       "bad Artin index"))

    return {"comparison": comparison, "presentations": presentations,
            "sample": sample}


def action_panel() -> dict[str, object]:
    section("D. Nontrivial refined action with fixed colors and fixed Phi")

    state = rm.RefinedState(("a", "b", "c", "d"), rm.PrimitiveSlope(0, 1))
    a, b, c, d = sp.symbols("a b c d")
    check("the declared scalar-forgetting map is the fixed monomial a*b*c*d",
          state.scalar_phi == a * b * c * d)

    separator = rm.equal_phi_separator()
    check("the equal-Phi separator certificate replays", separator.verifies())
    check("gamma0 changes the primitive slope nontrivially",
          separator.before.slope == rm.PrimitiveSlope(0, 1)
          and separator.after.slope == rm.PrimitiveSlope(2, 1)
          and separator.refinement_changed)
    check("gamma0 fixes every ordered color label and scalar Phi",
          separator.colors_fixed and separator.scalar_fixed
          and separator.before.colors == separator.after.colors
          and separator.before.scalar_phi == separator.after.scalar_phi)

    generator_certificates = tuple(
        rm.monodromy_action_certificate(loop, state)
        for loop in (rm.zero_loop(), rm.zero_loop().inverse(),
                     rm.one_loop(), rm.one_loop().inverse(),
                     rm.infinity_loop(), rm.infinity_loop().inverse())
    )
    check("every oriented puncture generator/inverse fixes labels entry by entry",
          all(certificate.colors_fixed for certificate in generator_certificates))
    check("every oriented puncture generator/inverse fixes scalar Phi exactly",
          all(certificate.scalar_fixed for certificate in generator_certificates))
    check("the second free generator also acts nontrivially on the chosen slope",
          rm.monodromy_action(rm.one_loop(), state).slope
          == rm.PrimitiveSlope(2, -1))
    check("row-slope monodromy composes in Work 45's path order",
          rm.monodromy_action(rm.zero_loop().then(rm.one_loop()), state)
          == rm.monodromy_action(
              rm.one_loop(), rm.monodromy_action(rm.zero_loop(), state)))

    sample = rm.OrderedLoop.from_letters((
        ("zero", 1), ("one", 1), ("zero", -1), ("one", 1)))
    moved = rm.monodromy_action(sample, state)
    returned = rm.monodromy_action(sample.inverse(), moved)
    check("an inverse realization loop returns the complete refined state",
          returned == state)

    center_action = rm.braid_on_refined_state(
        rm.full_twist_word(3), state, require_ordered=True)
    check("the cap-kernel full twist fixes colors and projective slope",
          center_action == state)

    half = ((0, 1),)
    check("an unlabelled half twist is rejected as an ordered monodromy loop",
          rejected(lambda: rm.braid_on_refined_state(
              half, state, require_ordered=True), "does not preserve"))
    full_state = rm.braid_on_refined_state(half, state, require_ordered=False)
    check("scalar forgetting alone cannot detect the half-twist label permutation",
          full_state.colors == ("a", "c", "b", "d")
          and full_state.colors != state.colors
          and sp.expand(full_state.scalar_phi - state.scalar_phi) == 0,
          "negative control: equal Phi does not certify fixed labels")
    check("pure versus full behavior is checked on the actual colored endpoint",
          apply_braid_to_word(state.colors[1:], rm.ONE_LIFT) == state.colors[1:]
          and apply_braid_to_word(state.colors[1:], half) != state.colors[1:])

    forged = replace(separator, projective_matrix=rm.IDENTITY_MATRIX)
    check("a forged monodromy-action certificate fails closed",
          not forged.verifies())
    check("nonprimitive, zero, and inexact slopes are rejected",
          rejected(lambda: rm.PrimitiveSlope(2, 2), "primitive")
          and rejected(lambda: rm.PrimitiveSlope(0, 0), "primitive")
          and rejected(lambda: rm.PrimitiveSlope(1.0, 1), "exact integer"))
    check("malformed color states are rejected",
          rejected(lambda: rm.RefinedState(
              ("a", "a", "c", "d"), rm.PrimitiveSlope(1, 0)),
                   "distinct"))
    check("raw unreduced loop data is rejected while the smart constructor cancels",
          rejected(lambda: rm.OrderedLoop(
              (("zero", 1), ("zero", -1))), "freely reduced")
          and rm.OrderedLoop.from_letters(
              (("zero", 1), ("zero", -1))) == rm.OrderedLoop.identity())

    return {"separator": separator, "generators": generator_certificates}


def main() -> None:
    print("Experiment 80 -- saturated realization quotient + braid monodromy")
    scheme = scheme_panel()
    quotient = quotient_panel()
    braid = braid_panel()
    action = action_panel()

    section("E. Certified theorem boundary")
    check("all four exact panels returned their replayable witnesses",
          scheme["certificate"].verifies()
          and quotient["certificate"].verifies()
          and braid["comparison"].verifies()
          and action["separator"].verifies())
    print("\n  Computed: the represented U_(2,4) open Pluecker scheme, ordered")
    print("  M_(0,4), its six anharmonic transforms, the effective orbifold")
    print("  quotient, exact pi1 presentations, the framed Work-45 cap, and a")
    print("  nontrivial projective-homology monodromy with fixed labels and Phi.")
    print("  Not claimed: components/fundamental groups for arbitrary realization")
    print("  spaces, a faithful invariant of the full noneffective S4 stack, or a")
    print("  classification of arbitrary spherical braid representations.")
    print(f"\nExperiment 80 complete: {N_PASS} PASS, 0 FAIL (fail-fast).")


if __name__ == "__main__":
    main()
