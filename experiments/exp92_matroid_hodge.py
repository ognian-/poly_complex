"""Experiment 92 -- bounded matroid/reciprocal/Hodge/rigidity bridge.

Run in Environment A::

    sage -python experiments/exp92_matroid_hodge.py

The gate uses exact rational arithmetic throughout.  SymPy independently
enumerates represented circuits and NBC data; Sage/Singular independently
checks saturation, inverse-graph elimination, Hilbert series, resolutions,
and syzygies.  The Chow-ring rows are finite rank-two instances of imported
AHK theorems, not a proof of those theorems.  The attempted Work-69 bridge
exits with a typed endpoint/rank obstruction and constructs no natural map.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
from fractions import Fraction
import os
from pathlib import Path
import subprocess
import sys

import sympy as sp
from sage.all import PolynomialRing, QQ, ZZ, matrix, prod, vector
from sage.interfaces.singular import singular


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import defect_algebra as DA  # noqa: E402
from apoly import defect_resolution as DR  # noqa: E402
from apoly import matroid_hodge_bridge as MH  # noqa: E402
from apoly.associahedral_gap import build_associahedral_gap  # noqa: E402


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


def sympy_matrix(spec: MH.RepresentationSpec) -> sp.Matrix:
    return sp.Matrix([
        [sp.Rational(value.numerator, value.denominator) for value in row]
        for row in spec.matrix_rows
    ])


def independent_sympy_circuits(row: MH.RepresentationCertificate):
    represented = sympy_matrix(row.spec)
    variables = sp.symbols(f"x0:{row.spec.n}")
    circuits = DA.represented_circuits(represented)
    return tuple(
        (
            item.support,
            item.coefficients,
            str(DA.circuit_polynomial(item, variables)).replace("**", "^"),
        )
        for item in circuits
    )


def sage_ring(row: MH.RepresentationCertificate):
    return PolynomialRing(
        QQ, names=tuple(f"x{index}" for index in range(row.spec.n)),
        order="degrevlex",
    )


def independent_ideal(row: MH.RepresentationCertificate):
    ring = sage_ring(row)
    return ring, ring.ideal([ring(item.polynomial) for item in row.circuits])


def independent_elimination(row: MH.RepresentationCertificate):
    n = row.spec.n
    elimination_ring = PolynomialRing(
        QQ,
        names=("s0", "s1") + tuple(f"x{index}" for index in range(n)),
        order="lex",
    )
    all_variables = elimination_ring.gens()
    s0, s1 = all_variables[:2]
    inverse_variables = all_variables[2:]
    represented = row.spec.sage_matrix()
    equations = tuple(
        inverse_variables[index]
        * (represented[0, index] * s0 + represented[1, index] * s1) - 1
        for index in range(n)
    )
    eliminated = elimination_ring.ideal(equations).elimination_ideal([s0, s1])
    ring = sage_ring(row)
    ideal = ring.ideal([ring(str(item)) for item in eliminated.groebner_basis()])
    return tuple(map(str, equations)), tuple(map(str, ideal.groebner_basis()))


def expected_rank_signature(kind: MH.RankTwoMatroidType):
    classes = {
        MH.RankTwoMatroidType.UNIFORM_2_4: ((0,), (1,), (2,), (3,)),
        MH.RankTwoMatroidType.PARALLEL_01_2_4: ((0, 1), (2,), (3,)),
        MH.RankTwoMatroidType.UNIFORM_2_5: ((0,), (1,), (2,), (3,), (4,)),
    }[kind]
    n = sum(len(item) for item in classes)
    class_of = {
        element: class_index
        for class_index, parallel_class in enumerate(classes)
        for element in parallel_class
    }
    from itertools import combinations

    return tuple(
        (subset, min(2, len({class_of[element] for element in subset})))
        for size in range(n + 1)
        for subset in combinations(range(n), size)
    ), classes


def same_column_module(left, right) -> bool:
    if left.nrows() != right.nrows():
        return False
    ring = left.base_ring()
    left_rows = left.transpose()
    right_rows = right.transpose()
    left_module = left_rows.row_module()
    right_module = right_rows.row_module()
    return (
        all(vector(ring, row) in right_module for row in left_rows.rows())
        and all(vector(ring, row) in left_module for row in right_rows.rows())
    )


def singular_kernel_columns(value):
    ring = value.base_ring()
    ring._singular_()
    raw = singular(value).syz().sage()
    return matrix(
        ring, raw.nrows(), raw.ncols(),
        [ring(str(item)) for item in raw.list()],
    )


def independent_resolution_audit(row: MH.RepresentationCertificate):
    ring, ideal = independent_ideal(row)
    certificate = row.minimal_resolution
    matrices = tuple(
        differential.sage_matrix(ring)
        for differential in certificate.differentials
    )
    fresh = ideal.graded_free_resolution(algorithm="heuristic")
    literal_fresh_match = (
        len(fresh) == len(matrices)
        and all(matrices[index - 1] == fresh.matrix(index)
                for index in range(1, len(fresh) + 1))
    )
    module_data_match = all(
        tuple(item.shift for item in module.basis)
        == tuple(map(int, fresh.shifts(module.homological_degree)))
        and tuple(item.label for item in module.basis)
        == tuple(f"F{module.homological_degree}.e{index}"
                 for index in range(len(module.basis)))
        for module in certificate.modules
    )
    chain = all(
        matrices[index] * matrices[index + 1]
        == matrix(ring, matrices[index].nrows(),
                  matrices[index + 1].ncols(), 0)
        for index in range(len(matrices) - 1)
    )
    exact = bool(matrices and ring.ideal(matrices[0].list()) == ideal)
    for index, displayed in enumerate(matrices):
        kernel = singular_kernel_columns(displayed)
        if index + 1 < len(matrices):
            exact = exact and same_column_module(matrices[index + 1], kernel)
        else:
            exact = exact and all(item == 0 for item in kernel.list())

    ranks = tuple(int(item.change_ring(ring.fraction_field()).rank())
                  for item in matrices)
    generic_exact = ranks[0] == len(certificate.modules[0].basis)
    for degree in range(1, len(certificate.modules)):
        generic_exact = generic_exact and (
            ranks[degree - 1]
            + (ranks[degree] if degree < len(ranks) else 0)
            == len(certificate.modules[degree].basis)
        )
    betti = tuple(
        (module.homological_degree, shift, multiplicity)
        for module in certificate.modules
        for shift, multiplicity in sorted(
            Counter(item.shift for item in module.basis).items()
        )
    )
    irrelevant = ring.ideal(ring.gens())
    entry_minimality = True
    grading = True
    entry_ideals = True
    for differential, displayed in zip(certificate.differentials, matrices):
        entries = tuple(item for item in displayed.list() if item)
        entry_ideal = ring.ideal(entries)
        entry_minimality = entry_minimality and all(
            item in irrelevant for item in entries
        )
        entry_ideals = entry_ideals and (
            differential.entry_ideal_groebner_basis
            == tuple(map(str, entry_ideal.groebner_basis()))
        )
        for target_index in range(displayed.nrows()):
            for source_index in range(displayed.ncols()):
                entry = displayed[target_index, source_index]
                if entry:
                    grading = grading and entry.is_homogeneous() and (
                        int(entry.degree())
                        == differential.source_shifts[source_index]
                        - differential.target_shifts[target_index]
                    )
    return {
        "matrices": matrices,
        "literal_fresh_match": literal_fresh_match,
        "module_data_match": module_data_match,
        "chain": chain,
        "exact": exact,
        "ranks": ranks,
        "generic_exact": generic_exact,
        "betti": betti,
        "entry_minimality": entry_minimality,
        "entry_ideals": entry_ideals,
        "grading": grading,
    }


def section_a(panel: MH.MatroidHodgePanel):
    section("A. Primary sources, exact cap, and five represented fixtures")
    check("A1 the complete immutable panel verifies",
          panel.verifies())
    sources = {item.identifier: item for item in panel.sources}
    ps = sources["proudfoot-speyer-broken-circuit-v2"]
    ahk = sources["ahk-hodge-combinatorial-geometries-v2"]
    check("A2 Proudfoot-Speyer is pinned to the requested v2 theorem boundary",
          ps.url == "https://arxiv.org/abs/math/0410069v2"
          and ps.version == "arXiv:math/0410069v2"
          and ps.locator == "Theorem 4 and Proposition 7")
    check("A3 the PS source separates its universal theorem from this panel",
          "universal Groebner" in ps.imported_statement
          and "independently recomputed" in ps.use_here
          and "not a new proof" in ps.nonclaim)
    check("A4 AHK is pinned separately to PD and HL/HR",
          ahk.url == "https://arxiv.org/abs/1511.02888v2"
          and ahk.locator == "Theorems 6.19 and 8.8"
          and "Poincare duality" in ahk.imported_statement
          and "Hard Lefschetz" in ahk.imported_statement)
    check("A5 the resource cap is literal and no general theorem is claimed",
          panel.resource_cap
          == "loopless rational rank two, four or five elements, exact homological degrees only"
          and not panel.general_theorem_claimed)
    names = tuple(row.spec.name for row in panel.representations)
    check("A6 the panel has exactly the five predeclared representations",
          names == ("historical-u24", "rational-u24",
                    "parallel-pair-rank2", "generic-u25-a", "generic-u25-b"))
    check("A7 every matrix is exact rank two on at most five nonzero columns",
          all(row.spec.sage_matrix().base_ring() == QQ
              and row.spec.sage_matrix().rank() == 2
              and row.spec.n <= 5
              and all(not row.spec.sage_matrix().column(index).is_zero()
                      for index in range(row.spec.n))
              for row in panel.representations))
    check("A8 the second U24 representation is genuinely different but rational",
          panel.representations[1].spec.matrix_rows[1][-1] == Fraction(3, 2)
          and panel.representations[0].spec.matrix_rows
          != panel.representations[1].spec.matrix_rows)
    check("A9 the two generic U25 matrices are distinct exact rational examples",
          panel.representations[3].spec.matrix_rows
          != panel.representations[4].spec.matrix_rows
          and panel.representations[3].spec.expected_type
          == panel.representations[4].spec.expected_type
          == MH.RankTwoMatroidType.UNIFORM_2_5)
    check("A10 every typed abstract label matches all subset ranks and parallel classes",
          all(
              isinstance(row.spec.expected_type, MH.RankTwoMatroidType)
              and (row.rank_signature, row.parallel_classes)
              == expected_rank_signature(row.spec.expected_type)
              for row in panel.representations
          ))


def section_b(panel: MH.MatroidHodgePanel):
    section("B. Circuits, saturation, and independent reciprocal elimination")
    rows = panel.representations
    check("B1 independent SymPy enumeration matches every Sage circuit support/coefficient",
          all(
              tuple((record.support, record.coefficients)
                    for record in row.circuits)
              == tuple((support, coefficients)
                       for support, coefficients, _ in independent_sympy_circuits(row))
              for row in rows
          ))
    check("B2 circuit counts are 4,4,3,10,10",
          tuple(len(row.circuits) for row in rows) == (4, 4, 3, 10, 10))
    check("B3 U24/U25 supports are all triples while the parallel fixture has one pair",
          all(len(item.support) == 3 for row in rows[:2]
              for item in row.circuits)
          and tuple(item.support for item in rows[2].circuits)
          == ((0, 1), (0, 2, 3), (1, 2, 3))
          and all(len(item.support) == 3 for row in rows[3:]
                  for item in row.circuits))
    check("B4 every displayed primitive coefficient vector lies in the exact kernel",
          all(
              sympy_matrix(row.spec) * sp.Matrix(record.coefficients)
              == sp.zeros(2, 1)
              and sp.gcd_list([abs(value) for value in record.coefficients if value]) == 1
              for row in rows for record in row.circuits
          ))
    check("B5 the historical non-unimodular coefficients replay literally",
          tuple(item.coefficients for item in rows[0].circuits)
          == ((1, 2, -1, 0), (1, 3, 0, -1),
              (1, 0, -3, 2), (0, 1, 1, -1)))
    check("B6 both same-matroid realization pairs change circuit coefficients",
          tuple(item.coefficients for item in rows[0].circuits)
          != tuple(item.coefficients for item in rows[1].circuits)
          and tuple(item.coefficients for item in rows[3].circuits)
          != tuple(item.coefficients for item in rows[4].circuits))

    saturation_checks = []
    elimination_checks = []
    for row in rows:
        ring, ideal = independent_ideal(row)
        variables = ring.gens()
        saturated, exponent = ideal.saturation(ring.ideal(prod(variables)))
        equations, elimination = independent_elimination(row)
        saturation_checks.append(
            tuple(map(str, ideal.groebner_basis()))
            == row.circuit_groebner_basis
            and tuple(map(str, saturated.groebner_basis()))
            == row.saturated_groebner_basis
            and saturated == ideal
            and int(exponent) == row.saturation_exponent == 0
        )
        elimination_checks.append(
            equations == row.inverse_graph_equations
            and elimination == row.elimination_groebner_basis
            == row.saturated_groebner_basis
        )
    check("B7 all five circuit ideals are already coordinate-product saturated",
          all(saturation_checks))
    check("B8 all five independent inverse-graph eliminations equal saturation",
          all(elimination_checks))
    check("B9 every reciprocal closure has exact dimension two",
          tuple(row.quotient_dimension for row in rows) == (2, 2, 2, 2, 2))
    check("B10 every inverse graph has one equation per represented element",
          all(len(row.inverse_graph_equations) == row.spec.n for row in rows))

    historical = DR.represented_u24_reciprocal_closure()
    check("B11 the historical row agrees with the independent Work-53 closure",
          rows[0].saturated_groebner_basis
          == tuple(map(str, historical.saturation.groebner_basis()))
          and rows[0].elimination_groebner_basis
          == tuple(map(str, historical.elimination_closure.groebner_basis())))
    check("B12 the full product is stored literally, not inferred from dimension",
          tuple(row.coordinate_product for row in rows)
          == ("x0*x1*x2*x3", "x0*x1*x2*x3", "x0*x1*x2*x3",
              "x0*x1*x2*x3*x4", "x0*x1*x2*x3*x4"))


def section_c(panel: MH.MatroidHodgePanel):
    section("C. NBC/Hilbert data, minimal resolutions, and displayed syzygies")
    rows = panel.representations
    check("C1 broken circuits are independently recovered by the legacy SymPy backend",
          all(
              row.broken_circuits
              == tuple(tuple(sorted(item)) for item in DA.broken_circuits(
                  DA.represented_circuits(sympy_matrix(row.spec))))
              for row in rows
          ))
    check("C2 the ordered broken-circuit sets are the expected three types",
          rows[0].broken_circuits == rows[1].broken_circuits
          == ((1, 2), (1, 3), (2, 3))
          and rows[2].broken_circuits == ((1,), (2, 3))
          and rows[3].broken_circuits == rows[4].broken_circuits
          == ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)))
    check("C3 reverse-variable lex initials are exactly the NBC monomials",
          all(
              row.nbc_initial_exponents
              == tuple(sorted(tuple(1 if index in item else 0
                                    for index in range(row.spec.n))
                              for item in row.broken_circuits))
              for row in rows
          ))
    check("C4 NBC f-vectors are U24=(1,4,3), parallel=(1,3,2), U25=(1,5,4)",
          tuple(row.nbc_f_vector for row in rows)
          == ((1, 4, 3), (1, 4, 3), (1, 3, 2),
              (1, 5, 4), (1, 5, 4)))
    t = sp.Symbol("t")
    expected_hilbert = (
        (1 + 2*t)/(1-t)**2,
        (1 + 2*t)/(1-t)**2,
        (1 + t)/(1-t)**2,
        (1 + 3*t)/(1-t)**2,
        (1 + 3*t)/(1-t)**2,
    )
    check("C5 NBC and quotient Hilbert series match the exact closed forms",
          all(sp.factor(row.hilbert_series-expected) == 0
              for row, expected in zip(rows, expected_hilbert)))
    check("C6 characteristic polynomials are q2-4q+3, q2-3q+2, q2-5q+4",
          tuple(row.characteristic_polynomial for row in rows)
          == (sp.Symbol("q")**2-4*sp.Symbol("q")+3,
              sp.Symbol("q")**2-4*sp.Symbol("q")+3,
              sp.Symbol("q")**2-3*sp.Symbol("q")+2,
              sp.Symbol("q")**2-5*sp.Symbol("q")+4,
              sp.Symbol("q")**2-5*sp.Symbol("q")+4))
    u24_betti = ((0, 0, 1), (1, 2, 3), (2, 3, 2))
    parallel_betti = ((0, 0, 1), (1, 1, 1), (1, 2, 1), (2, 3, 1))
    u25_betti = ((0, 0, 1), (1, 2, 6), (2, 3, 8), (3, 4, 3))
    check("C7 Singular minimal graded Betti tables have the expected pure/mixed shapes",
          tuple(row.graded_betti for row in rows)
          == (u24_betti, u24_betti, parallel_betti, u25_betti, u25_betti))
    audits = tuple(independent_resolution_audit(row) for row in rows)
    check("C8 every complete serialized minimal resolution intrinsically replays",
          all(
              row.minimal_resolution.verifies_for(independent_ideal(row)[1])
              and row.minimal_resolution.graded_betti == row.graded_betti
              and row.minimal_resolution.chain_identities_zero
              and row.minimal_resolution.exact_over_polynomial_ring
              and row.minimal_resolution.minimal_over_standard_grading
              for row in rows
          ))
    check("C9 matrix orientation is target-by-source and U25 exposes 1x6,6x8,8x3",
          all(row.minimal_resolution.matrix_orientation
              == "d_i:F_i->F_(i-1); rows=target basis, columns=source basis"
              for row in rows)
          and tuple(item.shape for item in rows[3].minimal_resolution.differentials)
          == ((1, 6), (6, 8), (8, 3))
          == tuple(item.shape for item in rows[4].minimal_resolution.differentials))
    check("C10 all ordered bases and shifts serialize the three resolution profiles",
          tuple(
              tuple(tuple(item.shift for item in module.basis)
                    for module in row.minimal_resolution.modules)
              for row in rows
          ) == (
              ((0,), (2, 2, 2), (3, 3)),
              ((0,), (2, 2, 2), (3, 3)),
              ((0,), (1, 2), (3,)),
              ((0,), (2, 2, 2, 2, 2, 2),
               (3, 3, 3, 3, 3, 3, 3, 3), (4, 4, 4)),
              ((0,), (2, 2, 2, 2, 2, 2),
               (3, 3, 3, 3, 3, 3, 3, 3), (4, 4, 4)),
          )
          and all(audit["module_data_match"] for audit in audits))
    check("C11 every serialized polynomial matrix equals a fresh pinned Singular map",
          all(audit["literal_fresh_match"] for audit in audits))
    check("C12 all adjacent serialized differentials compose literally to zero",
          all(audit["chain"] for audit in audits))
    check("C13 Singular independently proves image equals polynomial kernel at every stage",
          all(audit["exact"] for audit in audits))
    check("C14 module shifts and generic exact ranks independently recover every Betti row",
          all(audit["betti"] == row.graded_betti
              and audit["generic_exact"]
              and audit["ranks"] == tuple(
                  item.generic_rank
                  for item in row.minimal_resolution.differentials)
              for audit, row in zip(audits, rows)))
    check("C15 each stored entry ideal lies in the irrelevant ideal and maps are graded-minimal",
          all(audit["entry_minimality"] and audit["entry_ideals"]
              and audit["grading"] for audit in audits))
    check("C16 circuit-presentation syzygy row counts are 3,3,2,12,12",
          tuple(len(row.circuit_syzygy_rows) for row in rows)
          == (3, 3, 2, 12, 12))
    check("C17 every stored coefficient-sensitive syzygy independently annihilates its generators",
          all(
              sum(ring(entry) * generator
                  for entry, generator in zip(stored, generators)) == 0
              for row in rows
              for ring, ideal in (independent_ideal(row),)
              for generators in (tuple(ideal.gens()),)
              for stored in row.circuit_syzygy_rows
          ))
    check("C18 every circuit syzygy is homogeneous in its displayed presentation",
          tuple(row.syzygy_total_degrees for row in rows)
          == ((2, 3, 3), (2, 3, 3), (2, 3),
              (2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3),
              (2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3)))

    classification = panel.classification
    check("C19 same abstract U24 and U25 pairs are grouped by exact rank signature",
          any(set(group) == {"historical-u24", "rational-u24"}
              for group in classification.groups)
          and any(set(group) == {"generic-u25-a", "generic-u25-b"}
                  for group in classification.groups))
    check("C20 all same-matroid abstract invariants agree while embedded data differ",
          classification.verifies(rows)
          and all(abstract and embedded for _, _, abstract, embedded
                  in classification.same_matroid_checks))
    check("C21 the invariant/coefficient-sensitive field split is explicit",
          len(classification.representation_independent_fields) == 4
          and len(classification.coefficient_sensitive_fields) == 5
          and any("minimal-resolution" in item
                  for item in classification.coefficient_sensitive_fields)
          and "coefficients" in classification.conclusion)


def section_d(panel: MH.MatroidHodgePanel):
    section("D. Exact rank-two Chow/Artinian controls")
    rows = panel.representations
    controls = panel.chow_controls
    check("D1 all five Chow controls replay from their rank-one flats",
          all(control.verifies_for(row) for control, row in zip(controls, rows)))
    check("D2 rank-one flats remember the parallel class and otherwise are singletons",
          controls[2].rank_one_flats == ((0, 1), (2,), (3,))
          and all(control.rank_one_flats
                  == tuple((index,) for index in range(row.spec.n))
                  for control, row in zip(
                      (controls[0], controls[1], controls[3], controls[4]),
                      (rows[0], rows[1], rows[3], rows[4]))))
    check("D3 every Chow presentation reduces to QQ[h]/(h^2)",
          all(control.hilbert_vector == (1, 1)
              and any(item.endswith("^2") for item in control.chow_groebner_basis)
              for control in controls))
    check("D4 full characteristic coefficient rows are exact and log-concave",
          tuple(control.full_characteristic_coefficients for control in controls)
          == ((1, 4, 3), (1, 4, 3), (1, 3, 2),
              (1, 5, 4), (1, 5, 4))
          and all(left >= right for control in controls
                  for left, right in (control.full_log_concavity_inequality,)))
    check("D5 reduced characteristic rows are (1,3),(1,2),(1,4)",
          tuple(control.reduced_characteristic_coefficients for control in controls)
          == ((1, 3), (1, 3), (1, 2), (1, 4), (1, 4)))
    check("D6 reduced log-concavity has no interior inequality in rank two",
          all(control.reduced_log_concavity_is_vacuous_in_rank_two
              for control in controls))
    check("D7 the top-degree pairing is the exact unimodular matrix [1]",
          all(control.poincare_pairing_matrix == ((1,),)
              for control in controls))
    check("D8 multiplication by ell=sum_F x_F has matrices [4],[4],[3],[5],[5]",
          tuple(control.lefschetz_matrix for control in controls)
          == (((4,),), ((4,),), ((3,),), ((5,),), ((5,),)))
    check("D9 the rank-two Hodge-Riemann control is positive in the same basis",
          all(control.hodge_riemann_matrix == control.lefschetz_matrix
              and control.hodge_riemann_matrix[0][0] > 0
              for control in controls))
    check("D10 every Hodge interpretation is labelled a finite imported AHK instance",
          all(control.imported_source_id
              == "ahk-hodge-combinatorial-geometries-v2"
              and control.finite_instance_only for control in controls)
          and not panel.general_theorem_claimed)


def section_e(panel: MH.MatroidHodgePanel):
    section("E. Incidence rigidity and the typed Work-69 obstruction")
    rows = panel.representations
    check("E1 rigidity matrices have shapes 4x4,4x4,3x4,10x5,10x5",
          tuple((len(row.rigidity.matrix_rows), len(row.rigidity.matrix_rows[0]))
                for row in rows)
          == ((4, 4), (4, 4), (3, 4), (10, 5), (10, 5)))
    check("E2 their ranks are n-2 and their kernels all have rank two",
          tuple((row.rigidity.rank, row.rigidity.kernel_rank) for row in rows)
          == ((2, 2), (2, 2), (2, 2), (3, 2), (3, 2)))
    check("E3 all Smith images are saturated with only unit factors",
          tuple(row.rigidity.smith_nonzero for row in rows)
          == ((1, 1), (1, 1), (1, 1),
              (1, 1, 1), (1, 1, 1))
          and all(not row.rigidity.torsion for row in rows))
    check("E4 each rigidity kernel is exactly the represented row space",
          all(row.rigidity.kernel_equals_represented_rowspace
              and row.rigidity.verifies_for(row.spec, row.circuits)
              for row in rows))
    check("E5 cokernel free ranks vary through 2,1,7",
          tuple(row.rigidity.cokernel_free_rank for row in rows)
          == (2, 2, 1, 7, 7))
    check("E6 same abstract matroids retain ranks but change embedded kernel bases",
          rows[0].rigidity.kernel_basis != rows[1].rigidity.kernel_basis
          and rows[3].rigidity.kernel_basis != rows[4].rigidity.kernel_basis)

    attempt = panel.gap_attempt
    gap = build_associahedral_gap()
    profile = gap.cycles_to_minimal.smith.profile
    check("E7 Work-69's exact map profile is 8 -> 1 of rank zero",
          attempt.work69_map_profile
          == (profile.source_rank, profile.target_rank, profile.rank,
              profile.kernel_rank, profile.cokernel_free_rank)
          == (8, 1, 0, 8, 1))
    check("E8 scalar extension ZZ->QQ[a,b] exists but supplies no endpoint map",
          attempt.scalar_extension_available
          and not attempt.groundset_to_cycle_map_supplied
          and not attempt.representation_independent_endpoint_map_supplied)
    check("E9 kernel rank 2 and cokernel ranks 1,2,7 do not predict the fixed Koszul direction",
          not attempt.rank_prediction_succeeds
          and "2 versus 1" in attempt.exact_obstruction
          and "1, 2, and 7" in attempt.exact_obstruction)
    check("E10 the proposed bridge is rejected only at the declared endpoints",
          attempt.verifies(rows)
          and not attempt.constructed_natural_map
          and attempt.disposition == "rejected at the declared endpoints"
          and "no ground-set-to-flip-cycle chain map" in attempt.exact_obstruction)


def section_f(panel: MH.MatroidHodgePanel):
    section("F. Representation, coefficient, saturation, parallel, and rank controls")
    rows = panel.representations
    historical, alternate, parallel = rows[:3]
    check("F1 swapping in a same-matroid representation without recomputing data fails replay",
          not replace(historical, spec=alternate.spec).verifies())
    first = historical.circuits[0]
    forged_circuit = replace(first, coefficients=(1, 1, -1, 0))
    check("F2 changing one coefficient while retaining support/polynomial fails replay",
          not replace(historical,
                      circuits=(forged_circuit,) + historical.circuits[1:]).verifies())
    adversary = panel.saturation_adversary
    check("F3 the planted coordinate component is removed only by the full product",
          adversary.verifies_for(historical)
          and adversary.full_recovers_circuit_ideal
          and adversary.omitted_preserves_planted_component
          and adversary.full_exponent == 1
          and adversary.omitted_exponent == 0)
    check("F4 changing the stored saturation generator is detected",
          not replace(adversary,
                      omitted_generator_indices=adversary.full_generator_indices
                      ).verifies_for(historical))
    check("F5 forging the parallel class fails the representation certificate",
          not replace(parallel,
                      parallel_classes=((0,), (1,), (2,), (3,))).verifies())
    forged_rigidity = replace(historical.rigidity,
                               rank=historical.rigidity.rank + 1)
    check("F6 changing the rigidity rank fails exact replay",
          not forged_rigidity.verifies_for(historical.spec, historical.circuits)
          and not replace(historical, rigidity=forged_rigidity).verifies())
    check("F7 a forged Lefschetz matrix fails the Chow certificate",
          not replace(panel.chow_controls[0],
                      lefschetz_matrix=((0,),)).verifies_for(historical))
    check("F8 a forged natural-map claim fails the Work-69 attempt",
          not replace(panel.gap_attempt,
                      constructed_natural_map=True).verifies(rows))
    check("F9 inexact/Boolean representation data fail at construction",
          rejects(lambda: MH.RepresentationSpec(
              "bad", ((Fraction(1), 0.5), (Fraction(0), Fraction(1))),
              MH.RankTwoMatroidType.UNIFORM_2_4),
              TypeError, "exact rational")
          and rejects(lambda: MH.RepresentationSpec(
              "bad", ((Fraction(1), True), (Fraction(0), Fraction(1))),
              MH.RankTwoMatroidType.UNIFORM_2_4),
              TypeError, "exact rational"))
    check("F10 a loop, rank-one matrix, or sixth element violates the cap",
          rejects(lambda: MH.RepresentationSpec(
              "loop", ((Fraction(1), Fraction(0), Fraction(0)),
                       (Fraction(0), Fraction(1), Fraction(0))),
              MH.RankTwoMatroidType.UNIFORM_2_4),
                  ValueError, "loopless")
          and rejects(lambda: MH.RepresentationSpec(
              "rank1", ((Fraction(1), Fraction(2)),),
              MH.RankTwoMatroidType.UNIFORM_2_4),
                      ValueError, "rank two")
          and rejects(lambda: MH.RepresentationSpec(
              "six", ((Fraction(1),)*6, (Fraction(0), Fraction(1),
                       Fraction(2), Fraction(3), Fraction(4), Fraction(5))),
              MH.RankTwoMatroidType.UNIFORM_2_5),
              ValueError, "five elements"))

    ring, ideal = independent_ideal(historical)
    resolution = historical.minimal_resolution
    d2 = resolution.differentials[1]
    forged_rows = [list(row) for row in d2.matrix_rows]
    forged_rows[0][0] = str(ring(forged_rows[0][0]) + ring.gen(0))
    forged_d2 = replace(d2, matrix_rows=tuple(map(tuple, forged_rows)))
    forged_resolution = replace(
        resolution,
        differentials=(resolution.differentials[0], forged_d2),
    )
    forged_matrices = tuple(
        item.sage_matrix(ring) for item in forged_resolution.differentials
    )
    check("F11 a same-shape homogeneous minimal forged resolution map fails exact replay",
          forged_d2.shape == d2.shape
          and all(entry == 0 or entry.is_homogeneous()
                  for entry in forged_matrices[1].list())
          and forged_matrices[1].change_ring(ring.fraction_field()).rank()
          == d2.generic_rank
          and forged_matrices[0] * forged_matrices[1]
          != matrix(ring, forged_matrices[0].nrows(),
                    forged_matrices[1].ncols(), 0)
          and not forged_resolution.verifies_for(ideal)
          and not replace(historical,
                          minimal_resolution=forged_resolution).verifies())
    check("F12 relabelling a uniform realization as the parallel type is rejected",
          rejects(lambda: replace(
              historical.spec,
              expected_type=MH.RankTwoMatroidType.PARALLEL_01_2_4,
          ), ValueError, "rank signature")
          and rejects(lambda: MH.RepresentationSpec(
              "string-label", historical.spec.matrix_rows, "U(2,4)"
          ), TypeError, "RankTwoMatroidType"))


def section_g():
    section("G. Work-53 proportional regression")
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONPYCACHEPREFIX"] = "/tmp/apoly-exp92-regression-pycache"
    result = subprocess.run(
        [sys.executable, str(ROOT / "experiments" / "exp68_defect_resolution.py")],
        cwd=ROOT,
        env=environment,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    check("G1 Work-53 defect/reciprocal closure remains green",
          result.returncode == 0
          and "ALL 63 WORK-53 ASSERTIONS PASSED" in result.stdout,
          f"returncode={result.returncode}")


def main() -> None:
    print("Experiment 92 -- bounded matroid Hodge/rigidity screen")
    panel = MH.build_matroid_hodge_panel()
    section_a(panel)
    section_b(panel)
    section_c(panel)
    section_d(panel)
    section_e(panel)
    section_f(panel)
    section_g()
    section("H. Exact exit")
    check("H1 the bounded representation-independence classification is positive",
          all(abstract for _, _, abstract, _
              in panel.classification.same_matroid_checks))
    check("H2 coefficient/embedded data remain representation-sensitive",
          all(embedded for _, _, _, embedded
              in panel.classification.same_matroid_checks))
    check("H3 the rigidity-to-Koszul proposal has an exact negative typed exit",
          not panel.gap_attempt.constructed_natural_map
          and panel.gap_attempt.disposition == "rejected at the declared endpoints")
    check("H4 the Hodge rows remain finite imported instances only",
          all(control.finite_instance_only for control in panel.chow_controls)
          and not panel.general_theorem_claimed)
    print(f"\nExperiment 92 complete: {PASS} PASS, 0 FAIL (fail-fast).")


if __name__ == "__main__":
    main()
