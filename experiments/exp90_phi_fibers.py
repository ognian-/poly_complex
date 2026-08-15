"""Experiment 90 -- typed Phi fibres, boundary moduli, and spectrum screen.

Run in Environment A::

    python experiments/exp90_phi_fibers.py

This gate keeps the Work-59, Work-65, and Work-58 sources separately typed.
It independently rebuilds the finite normalized nerve, the realization
presentation homology, and the weighted-boundary Groebner schemes.  Explicit
structural maps put the three scalar functors over ``QQ[a,b,c,d]`` before any
cross-source equality is tested.  The
spatial-refinement section is a fail-closed data inventory: no framed flow or
Burnside lift is present, so no Lipshitz--Sarkar/``Phi`` spectrum is built.
"""

from __future__ import annotations

from dataclasses import replace
import os
from pathlib import Path
import subprocess
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import boundary_moduli as BM  # noqa: E402
from apoly import detour_dictionary as DD  # noqa: E402
from apoly import filtered_cat as FC  # noqa: E402
from apoly import phi_fiber_types as PF  # noqa: E402
from apoly import realization_monodromy as RM  # noqa: E402
from apoly import realization_scheme as RS  # noqa: E402


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: bool, detail: object = "") -> None:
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


def smith_nonzero(matrix: sp.MatrixBase) -> tuple[int, ...]:
    diagonal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.shape))
        if diagonal[index, index] != 0
    )


def independent_components(category: FC.NamedMoveCategory) -> tuple[tuple[int, ...], ...]:
    adjacency = {index: set() for index in range(len(category.objects))}
    for morphism in category.morphisms:
        if morphism.source != morphism.target:
            adjacency[morphism.source].add(morphism.target)
    unseen = set(adjacency)
    result = []
    while unseen:
        start = min(unseen)
        stack = [start]
        unseen.remove(start)
        component = []
        while stack:
            current = stack.pop()
            component.append(current)
            for neighbor in sorted(adjacency[current], reverse=True):
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        result.append(tuple(sorted(component)))
    return tuple(result)


def independent_nerve_boundaries(category: FC.NamedMoveCategory):
    arrows = tuple(sorted(
        (morphism.source, morphism.target)
        for morphism in category.morphisms
        if morphism.source != morphism.target
    ))
    d1 = sp.zeros(len(category.objects), len(arrows))
    for column, (source, target) in enumerate(arrows):
        d1[target, column] = 1
        d1[source, column] = -1
    sources = tuple(source for source, _ in arrows)
    opposite = {source: target for source, target in arrows}
    position = {source: index for index, source in enumerate(sources)}
    matrices = [sp.ImmutableMatrix(d1)]
    for degree in (2, 3):
        matrix = sp.zeros(len(arrows), len(arrows))
        for column, source in enumerate(sources):
            # The interior face composes inverse arrows to an identity and is
            # degenerate in the normalized nerve.
            matrix[position[opposite[source]], column] += 1
            matrix[position[source], column] += (-1) ** degree
        matrices.append(sp.ImmutableMatrix(matrix))
    return arrows, tuple(matrices)


def matrix_product(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def section_a():
    section("A. Work-59 M0 as a finite groupoid over the typed scalar base")
    certificate = PF.build_m0_fiber_certificate()
    category = FC.build_named_move_category()
    check("A1 the replayable typed M0 certificate verifies",
          certificate.verifies())
    check("A2 the source is exactly 14 objects, 18 arrows, and 12 components",
          len(category.objects) == 14
          and len(category.morphisms) == 18
          and independent_components(category) == certificate.components
          and len(certificate.components) == 12)
    check("A3 every named arrow preserves its literal QQ[a,b] scalar",
          certificate.scalar_functor.verifies()
          and all(
              certificate.scalar_functor.image_map[source].same_point(
                  certificate.scalar_functor.image_map[target]
              )
              for _, source, target in certificate.scalar_functor.arrows
          ))
    arrows, boundaries = independent_nerve_boundaries(category)
    check("A4 independent normalized simplex counts are 14,4,4,4",
          tuple(map(len, certificate.nerve.simplex_labels)) == (14, 4, 4, 4)
          and len(arrows) == 4)
    check("A5 all three stored normalized boundaries are independently rebuilt",
          boundaries == certificate.nerve.boundaries)
    check("A6 the normalized nerve is an exact chain complex through degree three",
          boundaries[0] * boundaries[1] == sp.zeros(14, 4)
          and boundaries[1] * boundaries[2] == sp.zeros(4, 4))
    check("A7 every nonzero Smith factor is one and every boundary rank is two",
          tuple(smith_nonzero(item) for item in boundaries)
          == ((1, 1), (1, 1), (1, 1))
          and tuple(int(item.rank()) for item in boundaries) == (2, 2, 2))
    check("A8 H0=Z^12 and H1=H2=0 for the finite groupoid nerve",
          certificate.nerve.homology
          == PF.IntegralHomologyProfile((12, 0, 0), ((), (), ())))
    check("A9 every object stabilizer is trivial",
          certificate.stabilizers == ("trivial",) * 14)

    separators = certificate.separators
    check("A10 the exact Work-59 separator pairs remain (0,9),(2,10),(5,11)",
          tuple((item.left, item.right) for item in separators)
          == ((0, 9), (2, 10), (5, 11)))
    check("A11 each separator has equal Phi and lies across two components",
          all(
              item.scalar.same_point(PF.ScalarPoint(
                  "QQ", ("a", "b"), category.objects[item.left].phi
              ))
              and sp.expand(category.objects[item.left].phi
                            - category.objects[item.right].phi) == 0
              and item.left_component != item.right_component
              for item in separators
          ))
    check("A12 no larger move family or hidden arrow is supplied",
          not certificate.larger_move_family_supplied
          and all(rejects(lambda item=item: category.morphism(
              item.left, item.right), ValueError, "outside")
                  for item in separators))
    laws = certificate.functor_laws
    check("A13 the source-specific functor table exhausts identities, inverses, and composition",
          laws.verifies_for(certificate.scalar_functor)
          and len(laws.identity_records) == 14
          and len(laws.inverse_records) == 18
          and len(laws.composition_records) == 26
          and len(laws.arrow_identity_images) == 18)
    identity_names = {arrow for _, arrow in laws.identity_records}
    check("A14 every stored inverse composite is an appropriate source identity",
          all(left_composite in identity_names
              and right_composite in identity_names
              for _, _, left_composite, right_composite
              in laws.inverse_records))
    return certificate


def section_b():
    section("B. Work-65 based realization loops and rank-two local system")
    certificate = PF.build_realization_fiber_certificate()
    presentation = RS.ordered_fundamental_group()
    check("B1 the based realization certificate verifies",
          certificate.verifies())
    check("B2 the exact puncture presentation has three generators and one primitive relator",
          presentation.generators
          == ("gamma_0", "gamma_1", "gamma_infinity")
          and certificate.relator_exponent_boundary
          == sp.ImmutableMatrix([[1], [1], [1]])
          and smith_nonzero(certificate.relator_exponent_boundary) == (1,))
    check("B3 its presentation 2-complex has H0=Z,H1=Z^2,H2=0",
          certificate.presentation_homology
          == PF.IntegralHomologyProfile((1, 2, 0), ((), (), ())))
    check("B4 the one based-object stabilizer is the finitely presented F2",
          certificate.stabilizer_presentation
          == "<gamma_0,gamma_1 | > = F2 (gamma_infinity eliminated)")
    matrices = dict(certificate.monodromy)
    check("B5 the rank-two matrices are the exact Work-65 projective lifts",
          certificate.local_system_rank == 2
          and matrices["gamma_0"] == ((3, 2), (-2, -1))
          and matrices["gamma_1"] == ((1, 0), (-2, 1))
          and matrices["gamma_infinity"] == ((1, 2), (0, 1)))
    relation = matrix_product(matrix_product(
        matrices["gamma_0"], matrices["gamma_1"]
    ), matrices["gamma_infinity"])
    check("B6 gamma0 gamma1 gamma-infinity acts projectively as identity",
          relation in (((1, 0), (0, 1)), ((-1, 0), (0, -1))))
    state = RM.RefinedState(("a", "b", "c", "d"), RM.PrimitiveSlope(0, 1))
    actions = tuple(RM.monodromy_action_certificate(loop, state)
                    for loop in (RM.zero_loop(), RM.one_loop(),
                                 RM.infinity_loop()))
    check("B7 all puncture loops fix colors and Phi entry by entry",
          all(item.colors_fixed and item.scalar_fixed for item in actions))
    check("B8 the selected local-system state has genuine monodromy",
          actions[0].after.slope.vector == (2, 1)
          and actions[0].refinement_changed
          and certificate.moved_slopes[0] == ("gamma_0", (2, 1)))
    check("B9 the group nerve is infinite; the displayed homology is explicitly the presentation complex",
          certificate.nerve_is_infinite
          and len(presentation.relators) == 1
          and certificate.relator_exponent_boundary.shape == (3, 1))
    check("B10 scalar forgetting kills monodromy but remains a literal functor",
          certificate.scalar_functor.verifies()
          and len(certificate.scalar_functor.object_images) == 1
          and len(certificate.scalar_functor.arrows) == 4)
    laws = certificate.functor_laws
    check("B11 only the displayed generators and puncture relator are replayed",
          laws.verifies_for(certificate.scalar_functor)
          and tuple(name for name, _ in laws.generator_images)
          == presentation.generators
          and laws.relator == presentation.relators[0]
          and laws.relator_image.same_point(laws.identity_image))
    return certificate


def independent_groebner(equations):
    u, v, d, a, b = sp.symbols("u v d a b")
    return tuple(sp.expand(item.as_expr()) for item in sp.groebner(
        equations, u, v, d, a, b, order="lex"
    ).polys)


def section_c():
    section("C. One predeclared boundary freedom and its exact solution scheme")
    certificate = BM.build_boundary_moduli_certificate()
    fib = certificate.fibonacci_scheme
    pointed = certificate.pointed_scheme
    check("C1 the only enlargement is independent central weights u,v",
          certificate.declared_enlargement
          == "independent central insertion weights u and v for a->uX and b->vX"
          and certificate.added_module_objects == 0
          and certificate.added_boundary_vectors == 0)
    check("C2 the complete boundary-moduli certificate verifies",
          certificate.verifies())
    check("C3 both exact Groebner bases are independently reproduced",
          fib.groebner_basis == independent_groebner(fib.equations)
          and pointed.groebner_basis == independent_groebner(pointed.equations))
    u, v, d, a, b = sp.symbols("u v d a b")
    check("C4 the Fibonacci basis solves u=a(d-1),v=b(d-1) without division",
          fib.groebner_basis
          == (-a*d + a + u, -b*d + b + v, d**2 - d - 1))
    bezout = sp.expand(-sp.Rational(4, 5) * (d**2-d-1)
                       + (sp.Rational(2, 5)*d-sp.Rational(1, 5))*(2*d-1))
    check("C5 discriminant 5 and an exact Bezout identity prove the degree-two scheme reduced/etale",
          sp.discriminant(d**2-d-1, d) == 5
          and bezout == 1 and fib.reduced and fib.finite_etale
          and fib.relative_rank == 2)
    check("C6 the two Fibonacci sections exist only after the explicit quadratic base change",
          fib.geometric_base_change is not None
          and fib.geometric_base_change.verifies()
          and fib.geometric_base_change.source_domain == "QQ"
          and fib.geometric_base_change.target_domain == "QQ(sqrt(5))"
          and all(section.verifies() for section in fib.geometric_sections)
          and all(section.coefficient_ring == "QQ(sqrt(5))[a,b]"
                  for section in fib.geometric_sections))
    check("C7 its two geometric sections form one size-two arithmetic Galois orbit",
          fib.geometric_dimension_roots
          == ((1 + sp.sqrt(5))/2, (1 - sp.sqrt(5))/2)
          and fib.galois_orbit_size == 2
          and sp.expand(fib.geometric_sections[0].dimension.xreplace({
              sp.sqrt(5): -sp.sqrt(5)
          }) - fib.geometric_sections[1].dimension) == 0)
    check("C8 only the positive Fibonacci root carries the checked Work-58 datum",
          fib.work58_realized_roots == (fib.geometric_dimension_roots[0],)
          and fib.unconstructed_roots == (fib.geometric_dimension_roots[1],)
          and tuple(item.work58_datum_constructed
                    for item in fib.geometric_sections) == (True, False)
          and "only the positive" in fib.classification)
    check("C9 the pointed scheme is one reduced rational section per external cocycle",
          pointed.groebner_basis == (-a + u, -b + v, d - 1)
          and pointed.relative_rank == pointed.galois_orbit_size == 1
          and pointed.reduced and pointed.finite_etale
          and pointed.geometric_base_change is None
          and pointed.geometric_sections[0].coefficient_ring == "QQ[a,b]")

    phi = (1 + sp.sqrt(5))/2
    panels = []
    for i in range(5):
        for j in range(5):
            fib_pair = BM.weighted_monomial_pairing(
                1, phi, (i, j), a/phi, b/phi
            )
            pointed_pair = BM.weighted_monomial_pairing(
                0, 1, (i, j), a, b
            )
            panels.append((sp.simplify(fib_pair-a**i*b**j) == 0,
                           sp.expand(pointed_pair-a**i*b**j) == 0))
    check("C10 all 25 bidegrees independently retain formal a,b in both realized branches",
          all(left and right for left, right in panels))
    check("C11 multiplicativity survives the weighted insertion on a nontrivial panel",
          sp.simplify(
              BM.weighted_monomial_pairing(1, phi, (4, 3), a/phi, b/phi)
              - BM.weighted_monomial_pairing(1, phi, (1, 2), a/phi, b/phi)
              * BM.weighted_monomial_pairing(1, phi, (3, 1), a/phi, b/phi)
          ) == 0)
    selected = a*b + a + b + 1
    check("C12 the selected face pairing is exactly formal Phi, not a specialization",
          sp.simplify(BM.weighted_face_pairing(
              1, phi, certificate.selected_terms, a/phi, b/phi
          ) - selected) == 0
          and sp.expand(BM.weighted_face_pairing(
              0, 1, certificate.selected_terms, a, b
          ) - selected) == 0)
    check("C13 the unweighted negative control still specializes both variables",
          sp.simplify(BM.weighted_face_pairing(
              1, phi, certificate.selected_terms, 1, 1
          ) - selected) != 0)
    check("C14 all three original Work-58 profiles still contain the a=b collision",
          len(certificate.original_profiles) == 3
          and all(item.variable_collision
                  and sp.expand(item.state_kernel[0] - (a-b)) == 0
                  for item in certificate.original_profiles))
    solution = certificate.solution_groupoid
    check("C15 the categorical portion is an identity-only subgroupoid on three selected records",
          solution.verifies()
          and len(solution.object_names) == 3
          and solution.components == tuple((name,) for name in solution.object_names)
          and all(record.verifies() for record in solution.records)
          and solution.morphism_classes == ("selected identity morphisms",)
          and not solution.full_ambient_groupoid_constructed
          and not solution.full_stabilizers_computed)
    check("C16 its identity-law table and selected nerve profile replay exactly",
          solution.functor_laws.verifies_for(
              solution.scalar_functor, solution.records
          )
          and len(solution.functor_laws.identity_records) == 3
          and len(solution.functor_laws.composition_records) == 3
          and solution.nerve_homology
          == PF.IntegralHomologyProfile((3, 0, 0), ((), (), ())))
    check("C17 all three selected records forget to one alpha/beta scalar",
          all(point.variables == ("alpha", "beta")
              for _, point in solution.scalar_functor.object_images)
          and
          solution.nerve_homology
          == PF.IntegralHomologyProfile((3, 0, 0), ((), (), ()))
          and len({sp.srepr(point.expression)
                   for _, point in solution.scalar_functor.object_images}) == 1)
    check("C18 the scope explicitly refuses ambient stabilizers, rigidity, and spectrum data",
          certificate.formal_variables_survive_gluing
          and not certificate.categorical_rigidity_claimed
          and not certificate.spectrum_data_supplied
          and solution.pointed_cocycle_is_external
          and "ambient morphisms and automorphism groups are not classified"
          in solution.morphism_scope)
    return certificate


def section_d(m0, realization, boundary):
    section("D. Explicit common-base maps and exact comparison scope")
    comparison = BM.build_cross_fiber_comparison()
    check("D1 the cross-fibre certificate verifies",
          comparison.verifies())
    check("D2 all three source rings map structurally into QQ[a,b,c,d]",
          comparison.common_target_domain == "QQ"
          and comparison.common_target_variables == ("a", "b", "c", "d")
          and all(ring_map.verifies() for ring_map in (
              comparison.m0_base_map,
              comparison.boundary_base_map,
              comparison.realization_base_map,
          )))
    check("D3 the boundary map explicitly alpha-renames both source generators",
          comparison.boundary_base_map.source_variables == ("alpha", "beta")
          and comparison.boundary_base_map.generator_images
          == sp.symbols("a b")
          and comparison.m0_base_map.generator_images == sp.symbols("a b")
          and comparison.realization_base_map.generator_images
          == sp.symbols("a b c d"))
    check("D4 precisely T0,T9 and the three selected boundary records share the mapped scalar",
          comparison.m0_objects_over_common_scalar == ("T0", "T9")
          and comparison.boundary_objects_over_common_scalar
          == boundary.solution_groupoid.object_names)
    check("D5 Work-65 remains the distinct value a*b*c*d in that same target",
          comparison.realization_image_is_distinct
          and comparison.realization_mapped_scalar.variables
          == ("a", "b", "c", "d")
          and comparison.realization_mapped_scalar.expression
          == sp.prod(sp.symbols("a b c d"))
          and not comparison.realization_mapped_scalar.same_point(
              comparison.m0_boundary_common_scalar))
    check("D6 the mapped functors preserve every selected source arrow",
          all(functor.verifies() for functor in (
              comparison.mapped_m0_functor,
              comparison.mapped_boundary_functor,
              comparison.mapped_realization_functor,
          )))
    check("D7 the three low-homology profiles remain visibly different",
          tuple(profile.free_ranks for _, profile in comparison.source_homology)
          == ((12, 0, 0), (3, 0, 0), (1, 2, 0)))
    check("D8 the common scalar target creates no cross-source arrows or equivalence",
          comparison.cross_source_arrows == ()
          and comparison.common_scalar_type_exists
          and not comparison.common_scalar_point_for_all_three
          and not comparison.scalar_forgetting_is_equivalence)
    check("D9 the exact status refuses an unearned common fibre category",
          comparison.comparison_status
          == "three explicit structural maps land in QQ[a,b,c,d]; equality there supplies no cross-source functor, move, or equivalence")
    check("D10 scalar forgetting loses both M0 components and Work-65 monodromy",
          m0.nerve.homology.free_ranks[0] == 12
          and realization.presentation_homology.free_ranks[1] == 2
          and all(functor.verifies() for functor in (
              m0.scalar_functor, realization.scalar_functor,
              boundary.solution_groupoid.scalar_functor,
          )))
    return comparison


def section_e():
    section("E. Lipshitz-Sarkar/Burnside viability and chain profile")
    screen = PF.build_spatial_refinement_screen()
    check("E1 the spatial-refinement inventory verifies against Work 59",
          screen.verifies())
    pin = next(item for item in DD.source_manifest()
               if item.identifier == screen.source_pin)
    check("E2 the exact primary-source pin requires the framed Khovanov flow category",
          pin.locator == "Theorem 1.1 and Definition 5.5"
          and "framed Khovanov flow-category" in pin.hypotheses[0])
    check("E3 Work 59 supplies chains, filtration, maps/homotopies, and spectral pages",
          len(screen.available_data) == 4
          and "chain generators" in screen.available_data[0]
          and "filtration" in screen.available_data[1])
    check("E4 the missing tuple is exactly the ordered non-object flow data plus all Burnside data",
          screen.missing_data
          == screen.required_flow_data[1:] + screen.required_burnside_data
          and len(screen.missing_data) == len(set(screen.missing_data)))
    check("E5 no Burnside correspondences or coherent face 2-isomorphisms are smuggled in",
          all(item in screen.missing_data
              for item in screen.required_burnside_data))
    check("E6 the minimal missing structure begins already at signed moduli points",
          "signed zero-dimensional moduli points" in screen.minimal_missing_structure
          and "higher moduli spaces" in screen.minimal_missing_structure
          and "framings" in screen.minimal_missing_structure)
    obj = FC.build_filtered_functor().objects[0]
    check("E7 the rank/homology profile records the actual underlying chain ranks",
          screen.chain_profile.chain_ranks
          == tuple(sorted(obj.complex.chain.ranks.items()))
          and screen.chain_profile.homology_free_ranks
          == tuple(sorted(obj.complex.chain.free_homology_ranks().items())))
    check("E8 no differential, filtration, HZ realization, or spectrum is claimed by that profile",
          not screen.chain_profile.differential_matrices_serialized
          and not screen.chain_profile.filtration_serialized
          and not screen.chain_profile.hz_realization_constructed
          and not screen.chain_profile.claimed_lipshitz_sarkar_spectrum)
    check("E9 no Phi spectrum is constructed",
          not screen.spectrum_constructed)
    return screen


def section_f(m0, realization, boundary, comparison, screen):
    section("F. Malformed, forged, and overclaim controls")
    a, b, c, d, alpha, beta = sp.symbols("a b c d alpha beta")
    check("F1 exact constants and the required alpha/beta polynomial ring are accepted",
          PF.ScalarPoint("ZZ", (), 2).expression == 2
          and PF.ScalarPoint("QQ", (), sp.Rational(1, 2)).expression
          == sp.Rational(1, 2)
          and PF.ScalarPoint("QQ(sqrt(5))", (), sp.sqrt(5)).expression
          == sp.sqrt(5)
          and PF.ScalarPoint(
              "QQ", ("alpha", "beta"), alpha + beta
          ).variables == ("alpha", "beta"))
    check("F2 coefficient-domain violations and nonpolynomials fail actual membership",
          rejects(lambda: PF.ScalarPoint("QQ", (), sp.sqrt(2)), ValueError,
                  "not an element")
          and rejects(lambda: PF.ScalarPoint(
              "ZZ", (), sp.Rational(1, 2)), ValueError, "not an element")
          and rejects(lambda: PF.ScalarPoint(
              "ZZ", ("a",), a/2), ValueError, "not an element")
          and rejects(lambda: PF.ScalarPoint(
              "QQ", ("a",), 1/a), ValueError, "not an element")
          and rejects(lambda: PF.ScalarPoint(
              "QQ", ("a",), sp.sin(a)), ValueError, "not an element")
          and rejects(lambda: PF.ScalarPoint(
              "QQ(sqrt(5))", (), sp.sqrt(2)), ValueError, "not an element"))
    check("F3 bad domains, parser-collision names, and text expressions fail closed",
          rejects(lambda: PF.ScalarPoint(" QQ", (), 1), ValueError,
                  "exactly")
          and rejects(lambda: PF.ScalarPoint("QQ", ("I",), 1), ValueError,
                      "parser collision")
          and rejects(lambda: PF.ScalarPoint("QQ", (), "Q"), TypeError,
                      "exact")
          and rejects(lambda: PF.ScalarPoint("QQ", (" a",), 1), TypeError,
                      "identifier"))
    check("F4 undeclared symbols and inexact scalar values fail closed",
          rejects(lambda: PF.ScalarPoint("QQ", ("a",), a+b), ValueError,
                  "undeclared")
          and rejects(lambda: PF.ScalarPoint("QQ", ("a",), 0.5*a), TypeError,
                      "exact"))
    check("F5 ring/arity mismatch cannot pass point equality by expression coincidence",
          not PF.ScalarPoint("QQ", ("a", "b"), a*b).same_point(
              PF.ScalarPoint("QQ", ("x",), sp.Symbol("x"))))
    check("F6 a scalar-changing source arrow is rejected at construction",
          rejects(lambda: PF.ScalarForgetfulFunctor(
              "bad", (("x", PF.ScalarPoint("QQ", ("a",), a)),
                      ("y", PF.ScalarPoint("QQ", ("a",), a+1))),
              (("f", "x", "y"),)), ValueError, "changes"))
    swap = PF.ScalarRingMap(
        "simultaneous swap", "QQ", ("a", "b"),
        "QQ", ("a", "b"), (b, a),
    )
    rename = comparison.boundary_base_map
    check("F7 structural maps substitute simultaneously and alpha-rename explicitly",
          swap.apply(PF.ScalarPoint(
              "QQ", ("a", "b"), a**2 + b
          )).same_point(PF.ScalarPoint(
              "QQ", ("a", "b"), b**2 + a
          ))
          and rename.apply(PF.ScalarPoint(
              "QQ", ("alpha", "beta"), alpha**2 + beta
          )).same_point(PF.ScalarPoint(
              "QQ", ("a", "b", "c", "d"), a**2 + b
          )))
    check("F8 incompatible coefficient directions and wrong map sources are rejected",
          rejects(lambda: PF.ScalarRingMap(
              "forbidden", "QQ", ("a",), "ZZ", ("a",), (a,)
          ), ValueError, "reverse")
          and rejects(lambda: rename.apply(PF.ScalarPoint(
              "QQ", ("a", "b"), a+b
          )), ValueError, "source ring"))
    check("F9 forged M0 source laws and scope fields fail exhaustive replay",
          not replace(m0, functor_laws=replace(
              m0.functor_laws,
              composition_records=m0.functor_laws.composition_records[:-1],
          )).verifies()
          and
          not replace(m0, larger_move_family_supplied=True).verifies()
          and not replace(realization, local_system_rank=1).verifies())
    check("F10 a forged Work-65 relator image or presentation word fails replay",
          not replace(realization, functor_laws=replace(
              realization.functor_laws,
              relator=(("gamma_0", 1),),
          )).verifies()
          and not replace(realization, functor_laws=replace(
              realization.functor_laws,
              relator_image=PF.ScalarPoint(
                  "QQ", ("a", "b", "c", "d"), a*b*c*d + 1
              ),
          )).verifies())
    solution = boundary.solution_groupoid
    check("F11 forged boundary identity laws or ambient-stabilizer claims fail replay",
          not replace(solution, functor_laws=replace(
              solution.functor_laws,
              composition_records=solution.functor_laws.composition_records[:-1],
          )).verifies()
          and not replace(solution, full_stabilizers_computed=True).verifies()
          and not replace(solution, morphism_scope="all ambient morphisms").verifies())
    negative = (1 - sp.sqrt(5)) / 2
    negative_record = replace(
        solution.records[0],
        object_name="fibonacci-negative-weighted",
        categorical_dimension=negative,
        insertion_weight_u=sp.expand(alpha * (negative - 1)),
        insertion_weight_v=sp.expand(beta * (negative - 1)),
        source_section_name="fibonacci-negative-section",
        complete_work58_datum=False,
    )
    check("F12 the negative algebraic section cannot be promoted to a selected categorical record",
          boundary.fibonacci_scheme.geometric_sections[1].verifies()
          and not boundary.fibonacci_scheme.geometric_sections[1].work58_datum_constructed
          and not negative_record.verifies()
          and not replace(
              solution,
              records=(negative_record,) + solution.records[1:],
          ).verifies())
    fib_positive, fib_negative = boundary.fibonacci_scheme.geometric_sections
    pointed_section = boundary.pointed_scheme.geometric_sections[0]
    check("F13 each public geometric-section verifier binds its exact name, root, weights, and Work-58 flag",
          not replace(
              fib_negative, work58_datum_constructed=True
          ).verifies()
          and not replace(
              fib_positive, work58_datum_constructed=False
          ).verifies()
          and not replace(
              fib_positive, name="fibonacci-negative-section"
          ).verifies()
          and not replace(
              pointed_section,
              dimension=-1,
              weight_u=-a,
              weight_v=-b,
          ).verifies())
    check("F14 forged splitting fields, reduced flags, and Galois sizes fail replay",
          not replace(
              boundary.fibonacci_scheme,
              geometric_sections=(replace(
                  boundary.fibonacci_scheme.geometric_sections[0],
                  coefficient_ring="QQ[a,b]",
              ),) + boundary.fibonacci_scheme.geometric_sections[1:],
          ).verifies()
          and
          not replace(boundary.fibonacci_scheme, reduced=False).verifies()
          and not replace(boundary.fibonacci_scheme,
                          galois_orbit_size=1).verifies())
    check("F15 malformed exponents, fusion parameters, and face terms fail closed",
          rejects(lambda: BM.weighted_monomial_state(2, (1, 1), a, b),
                  ValueError, "supports")
          and rejects(lambda: BM.weighted_monomial_state(1, (True, 1), a, b),
                      TypeError, "literal")
          and rejects(lambda: BM.weighted_face_pairing(
              1, 1, ((1, 0),), a, b), TypeError, "term"))
    check("F16 a forged categorical-rigidity promotion fails replay",
          not replace(boundary, categorical_rigidity_claimed=True).verifies())
    check("F17 forged common-base maps, cross-source arrows, and common-point claims fail replay",
          not replace(comparison, boundary_base_map=PF.ScalarRingMap(
              "boundary alpha/beta renaming into QQ[a,b,c,d]",
              "QQ", ("alpha", "beta"),
              "QQ", ("a", "b", "c", "d"),
              (b, a),
          )).verifies()
          and
          not replace(comparison, cross_source_arrows=(("M0", "Work65"),)).verifies()
          and not replace(comparison, common_scalar_point_for_all_three=True).verifies())
    reordered = (screen.missing_data[1], screen.missing_data[0]) \
        + screen.missing_data[2:]
    duplicated = screen.missing_data[:-1] + (screen.missing_data[0],)
    check("F18 forged spectrum flags and deleted, reordered, or duplicated missing data fail",
          not replace(screen, spectrum_constructed=True).verifies()
          and not replace(screen, missing_data=screen.missing_data[:-1]).verifies()
          and not replace(screen, missing_data=reordered).verifies()
          and not replace(screen, missing_data=duplicated).verifies())
    check("F19 a rank/homology profile cannot be relabelled as HZ or a spectrum",
          not replace(screen, chain_profile=replace(
              screen.chain_profile, hz_realization_constructed=True
          )).verifies()
          and not replace(screen, chain_profile=replace(
              screen.chain_profile, claimed_lipshitz_sarkar_spectrum=True
          )).verifies())


def run_regression(label: str, script: str, needle: str) -> None:
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONPYCACHEPREFIX"] = "/tmp/apoly-exp90-regression-pycache"
    result = subprocess.run(
        [sys.executable, str(ROOT / "experiments" / script)],
        cwd=ROOT,
        env=environment,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    check(label, result.returncode == 0 and needle in result.stdout,
          f"returncode={result.returncode}")


def section_g():
    section("G. Proportional predecessor regressions")
    run_regression("G1 Work-58 boundary pairing remains green",
                   "exp73_boundary_pairing.py", "WORK-58 ASSERTIONS PASSED")
    run_regression("G2 Work-59 filtered categorification remains green",
                   "exp74_filtered_categorification.py",
                   "filtered-categorification checks passed")
    run_regression("G3 Work-65 realization monodromy remains green",
                   "exp80_realization_monodromy.py", "PASS, 0 FAIL")


def main() -> None:
    print("Experiment 90 -- typed Phi fibres and spatial-refinement screen")
    m0 = section_a()
    realization = section_b()
    boundary = section_c()
    comparison = section_d(m0, realization, boundary)
    screen = section_e()
    section_f(m0, realization, boundary, comparison, screen)
    section_g()
    section("H. Exact exit")
    check("H1 the richer weighted boundary certificate is positive but explicitly noncategorical",
          boundary.formal_variables_survive_gluing
          and not boundary.categorical_rigidity_claimed)
    check("H2 the three source homotopy/moduli types remain separate",
          comparison.cross_source_arrows == ()
          and not comparison.scalar_forgetting_is_equivalence)
    check("H3 spatial refinement exits with a precise missing-data inventory",
          not screen.spectrum_constructed and len(screen.missing_data) == 7)
    print(f"\nExperiment 90 complete: {PASS} PASS, 0 FAIL (fail-fast).")


if __name__ == "__main__":
    main()
