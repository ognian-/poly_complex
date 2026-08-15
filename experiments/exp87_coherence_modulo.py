"""Experiment 87 -- bounded modulo-AC proof-path coherence.

Run in Environment A::

    python experiments/exp87_coherence_modulo.py

The gate replays Work 52's 814 strict critical origins, restores the erased
``x+0``/ADD-commutativity proof loop, computes its integral homology and
fundamental-group presentation, and checks the effect of adjoining exactly the
missing rewrite/equation cell.  Its finite ground repair is never promoted to
unrestricted AC convergence or finite derivation type.
"""

from __future__ import annotations

from dataclasses import replace
import os
from pathlib import Path
import subprocess
import sys

import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import ac_completion as AC
from apoly.ac_rewrite import Add, Var, ZERO, ac_equivalent, one_step_reductions
from apoly.coherence_modulo import (
    CellKind,
    EdgeKind,
    IntegralHomology,
    ProofCell,
    ProofComplex,
    boundary_matrices,
    build_coherence_modulo_data,
    candidate_fixture,
    equation_edge_separator,
    fundamental_group_presentation,
    ground_repair_certificate,
    integral_homology,
    strict_inventory_certificate,
)


ROOT = Path(__file__).resolve().parents[1]
PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global PASS
    condition = bool(condition)
    print(f"  [{'PASS' if condition else 'FAIL'}] {label}"
          + (f" -- {detail}" if detail else ""))
    if not condition:
        raise AssertionError(label)
    PASS += 1


def rejects(label: str, error: type[BaseException], thunk) -> None:
    try:
        thunk()
    except error:
        check(label, True)
    else:
        check(label, False, f"expected {error.__name__}")


def run_checked(label: str, command: list[str], cwd: Path, needle: str = "") -> None:
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONPYCACHEPREFIX"] = "/tmp/apoly-exp87-subprocess-pycache"
    result = subprocess.run(
        command, cwd=cwd, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    check(label, result.returncode == 0 and (not needle or needle in result.stdout),
          f"returncode={result.returncode}")


def section_a() -> object:
    section("A. Frozen strict inventory and the proof-level omission")
    inventory = strict_inventory_certificate()
    obstruction = AC.coherent_completion_obstruction()
    check("A1 the object is exactly the four Work-51 primary rules modulo four AC equations",
          inventory.primary_rules == ("AZ", "MO", "MZ", "D")
          and len(inventory.equations) == 4
          and sum("comm" in equation for equation in inventory.equations) == 2
          and sum("assoc" in equation for equation in inventory.equations) == 2)
    check("A2 all 814 occurrence-complete strict critical origins are retained",
          inventory.ordered_origins == 814)
    check("A3 all 190 alpha/AC strict schemes have endpoint join certificates",
          inventory.strict_schemes == inventory.joined_schemes
          == inventory.strict_join_certificates == 190)
    check("A4 Work 52 constructs no raw attaching cells from those class-level joins",
          inventory.constructed_raw_strict_cells == 0
          and inventory.constructed_equation_aware_cells == 0
          and "not attaching boundaries" in inventory.raw_lift_status)
    check("A5 the complete strict endpoint payload has the frozen independent digest",
          inventory.endpoint_digest
          == "2d1c60c9092e8f2ee8c65aa421cf4d6e467b576c1f05b62ed79a1f081386d2c0")
    check("A6 the selected raw peak agrees literally with Work 52",
          obstruction.source == Add(Var("x"), ZERO)
          and obstruction.rewrite_target == Var("x")
          and obstruction.equation_target == Add(ZERO, Var("x"))
          and obstruction.equation_then_rewrite_target == Var("x"))
    check("A7 both raw representatives have genuine modulo-AC reductions to x",
          any(step.target == Var("x")
              for step in one_step_reductions(obstruction.source))
          and any(step.target == Var("x")
                  for step in one_step_reductions(obstruction.equation_target)))
    check("A8 the two sources are AC-equivalent but remain distinct raw proof vertices",
          ac_equivalent(obstruction.source, obstruction.equation_target)
          and obstruction.source != obstruction.equation_target)
    check("A9 all three Work-52 theorem-input failures remain explicit",
          len(obstruction.failed_hypotheses) == 3
          and "square" in obstruction.failed_hypotheses[0]
          and "convergent oriented" in obstruction.failed_hypotheses[1]
          and "S(E)" in obstruction.failed_hypotheses[2])
    return inventory


def section_b(data) -> None:
    section("B. Current bounded proof complex: primitive H1 and pi1")
    current = data.current_fixture
    d1, d2 = boundary_matrices(current)
    check("B1 the smallest raw fixture has three vertices and three typed edges",
          len(current.vertices) == 3 and len(current.edges) == 3
          and tuple(edge.kind for edge in current.edges)
          == (EdgeKind.REWRITE, EdgeKind.EQUATION, EdgeKind.REWRITE))
    check("B2 the exact incidence matrix is oriented source-to-target",
          d1 == sp.Matrix([[-1, -1, 0], [1, 0, 1], [0, 1, -1]]))
    check("B3 the currently supplied fixture has no equation-aware 2-column",
          d2 == sp.zeros(3, 0) and len(current.cells) == 0)
    cycle = sp.Matrix(current.cycle_basis[0])
    check("B4 the displayed loop is an integral cellular cycle",
          cycle == sp.Matrix([1, -1, -1]) and d1 * cycle == sp.zeros(3, 1))
    check("B5 the cycle is primitive and spans the saturated cycle lattice",
          sp.gcd_list([abs(int(value)) for value in cycle]) == 1
          and int(d1.rank()) == 2)
    check("B6 current integral homology is H0=Z, H1=Z, H2=0",
          data.current_homology == IntegralHomology(1, 1, (), 0))
    check("B7 contracting the declared tree gives the presentation <g | >",
          data.current_pi1.generators == ("g",)
          and data.current_pi1.relators == ()
          and data.current_pi1.simplified_group == "infinite cyclic group Z")
    check("B8 pi1 abelianizes to the independently computed H1",
          data.current_pi1.abelianization == data.current_homology)
    check("B9 the equation-edge cochain pairs primitively with the loop",
          data.separator.edge_order
          == ("az-source", "add-comm", "az-after-comm")
          and data.separator.coefficients == (0, 1, 0)
          and data.separator.candidate_pairing == -1)
    check("B10 the selected fixture has no 2-boundaries, so the separator is nonvacuously paired only with z",
          data.separator.supplied_cell_pairings == ())
    check("B11 the class is nonzero in the selected fixture's abelianization and pi1",
          "primitive nonzero H1" in data.classification
          and "nontrivial pi1" in data.classification)


def section_c(data) -> None:
    section("C. Adjoining the missing rewrite/equation confluence")
    repaired = data.repaired_fixture
    d1, d2 = boundary_matrices(repaired)
    check("C1 exactly one typed rewrite/equation cell is attached",
          len(repaired.cells) == 1
          and repaired.cells[0].kind is CellKind.REWRITE_EQUATION
          and repaired.cells[0].identifier == "gamma-az-addcomm")
    check("C2 its boundary is the primitive selected loop",
          d2 == sp.Matrix([1, -1, -1])
          and d1 * d2 == sp.zeros(3, 1))
    check("C3 the cell kills H1 without creating torsion or H2",
          data.repaired_homology == IntegralHomology(1, 0, (), 0))
    check("C4 the contracted presentation gains the primitive relator g^-1",
          data.repaired_pi1.relators == ((("g", -1),),)
          and data.repaired_pi1.simplified_group == "trivial group")
    check("C5 the repaired pi1 abelianization agrees with cellular homology",
          data.repaired_pi1.abelianization == data.repaired_homology)
    check("C6 the comparison is literal cell attachment, not a rank-only inference",
          data.current_fixture.vertices == data.repaired_fixture.vertices
          and data.current_fixture.edges == data.repaired_fixture.edges
          and data.current_fixture.cells == ()
          and len(data.repaired_fixture.cells) == 1)


def section_d(data) -> None:
    section("D. Honest finite ground repair and its exact boundary")
    repair = data.ground_repair
    check("D1 the ground ADD equation is explicitly oriented x+0 -> 0+x",
          repair.equation_orientation == ("x-plus-zero", "zero-plus-x"))
    check("D2 that single ground equation strictly drops the raw term-key order",
          repair.strict_term_order_drop and repair.equation_terminating)
    check("D3 every named ground term has the common normal form x",
          repair.normal_forms
          == (("x-plus-zero", "x"), ("zero-plus-x", "x"), ("x", "x")))
    check("D4 Gamma contains exactly the added generating confluence",
          repair.gamma_cells == ("gamma-az-addcomm",))
    check("D5 this one-edge ground E has no internal critical cycle, so S(E) is empty",
          repair.equation_coherence_cells == ())
    check("D6 the finite repair is contractible at pi1 and integral-homology levels",
          repair.repaired_homology == IntegralHomology(1, 0, (), 0)
          and repair.repaired_pi1.simplified_group == "trivial group")
    check("D7 the certificate explicitly refuses unrestricted scope",
          repair.unrestricted is False)
    cycle = AC.coherent_completion_obstruction().commutativity_cycle
    check("D8 the schematic commutativity orientation still has Work 52's two-cycle",
          cycle[0] == cycle[2] and cycle[0] != cycle[1])
    check("D9 all five global nonclaims remain machine-readable",
          len(data.retained_nonclaims) == 5
          and any("190 Work-52 endpoint joins" in claim
                  for claim in data.retained_nonclaims)
          and any("S(E)" in claim for claim in data.retained_nonclaims)
          and any("finite derivation type remain open" in claim
                  for claim in data.retained_nonclaims))


def section_e(data) -> None:
    section("E. Adversarial incidence, orientation, and scope controls")
    current = data.current_fixture
    repaired = data.repaired_fixture
    wrong_cell = replace(
        repaired.cells[0],
        boundary=(("az-source", 1), ("add-comm", 1),
                  ("az-after-comm", 1)),
    )
    rejects("E1 a non-cycle cell boundary fails closed", ValueError,
            lambda: replace(repaired, cells=(wrong_cell,)))
    rejects("E2 a false cycle basis fails closed", ValueError,
            lambda: replace(current, cycle_basis=((1, 1, 1),)))
    rejects("E3 a duplicate edge identifier fails closed", ValueError,
            lambda: replace(current, edges=(current.edges[0], current.edges[0],
                                            current.edges[2])))
    rejects("E4 a zero sparse-cell incidence fails at construction", ValueError,
            lambda: ProofCell("bad", CellKind.REWRITE_EQUATION,
                              (("az-source", 0),), "bad"))
    rejects("E5 an unknown boundary edge fails closed", ValueError,
            lambda: replace(repaired, cells=(replace(
                repaired.cells[0], boundary=(("invented", 1),)),)))
    rejects("E6 a disconnected declared tree fails closed", ValueError,
            lambda: replace(current, spanning_tree_edges=("az-source",)))
    doubled = replace(
        repaired,
        cells=(replace(repaired.cells[0], boundary=(
            ("az-source", 2), ("add-comm", -2),
            ("az-after-comm", -2))),),
    )
    check("E7 a doubled fake filler leaves the detectable torsion class Z/2",
          integral_homology(doubled) == IntegralHomology(1, 0, (2,), 0))
    rejects("E8 the unfilled fixture cannot masquerade as the coherent ground repair",
            ArithmeticError, lambda: ground_repair_certificate(current))
    all_rewrite = replace(current, edges=tuple(
        replace(edge, kind=EdgeKind.REWRITE) for edge in current.edges))
    rejects("E9 erasing the equation type destroys the separating cochain",
            ArithmeticError, lambda: equation_edge_separator(all_rewrite))
    forged_strict = ProofCell(
        "forged-strict", CellKind.STRICT_CONFLUENCE,
        (("az-source", 1), ("add-comm", -1),
         ("az-after-comm", -1)), "wrongly typed equation-aware cell",
    )
    rejects("E10 a so-called strict cell using the equation edge is detected",
            ArithmeticError,
            lambda: equation_edge_separator(current, (forged_strict,)))

    reversed_edges = tuple(replace(edge, source=edge.target, target=edge.source)
                           for edge in current.edges)
    reversed_complex = replace(
        current,
        edges=reversed_edges,
        cycle_basis=tuple(tuple(-value for value in cycle)
                          for cycle in current.cycle_basis),
    )
    check("E11 simultaneous orientation reversal preserves the exact homology",
          integral_homology(reversed_complex) == data.current_homology)
    rejects("E12 pi1 helper rejects an undeclared tree convention", ValueError,
            lambda: fundamental_group_presentation(
                replace(current, spanning_tree_edges=("az-source", "az-after-comm"))))


def section_f() -> None:
    section("F. Regression and formal trust boundary")
    lean_source = (ROOT / "env-lean/EnvLean/ACCompletion.lean").read_text()
    check("F1 the formal artifact still proves the literal E two-cycle",
          "theorem eGen_not_wellFounded" in lean_source
          and "theorem addZero_sources_AC" in lean_source)
    check("F2 the formal artifact still denies convergence, coherence, and FDT",
          "No local-confluence" in lean_source
          and "finite-derivation-type theorem is asserted" in lean_source)
    run_checked("F3 predecessor exp67 passes unchanged",
                [sys.executable, "-u", "experiments/exp67_ac_completion.py"],
                ROOT, "46 PASS, 0 FAIL")
    run_checked("F4 focused ACCompletion Lean certificate still compiles",
                ["lake", "env", "lean", "EnvLean/ACCompletion.lean"],
                ROOT / "env-lean")


def main() -> int:
    print("=" * 78)
    print("exp87 -- bounded proof-path coherence modulo AC")
    print("=" * 78)
    section_a()
    data = build_coherence_modulo_data()
    section_b(data)
    section_c(data)
    section_d(data)
    section_e(data)
    section_f()
    print()
    print(f"All {PASS} Work-72 coherence-modulo checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
