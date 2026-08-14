"""Experiment 63 -- unital polynomial Lawvere semantics (Work 48).

The experiment is deterministic and fail-fast.  It checks the separate typed
cartesian syntax, constructive reification of adversarial integer-polynomial
tuples, both evaluator/reifier identities, exact semantic-kernel equality, and
the deliberately nonconclusive finite-equation completeness probe.
"""

from __future__ import annotations

from dataclasses import replace
from itertools import permutations
from pathlib import Path
import sys

import sympy as sp


_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import apoly.lawvere as lv
from apoly.braid_groupoid import crossing as braid_crossing


_PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global _PASS
    if not condition:
        raise AssertionError(label + (f": {detail}" if detail else ""))
    _PASS += 1
    print(f"  [PASS] {label}" + (f"  -- {detail}" if detail else ""))


def rejects(label: str, exception_type, thunk) -> None:
    try:
        thunk()
    except exception_type:
        check(label, True)
        return
    except Exception as exc:  # pragma: no cover - diagnostic regression path
        raise AssertionError(
            f"{label}: raised {type(exc).__name__}, expected {exception_type.__name__}"
        ) from exc
    raise AssertionError(f"{label}: malformed input was accepted")


def diagram_kinds(diagram: lv.CartesianDiagram) -> set[str]:
    kinds = {diagram.kind}
    for child in diagram.children:
        kinds |= diagram_kinds(child)
    return kinds


def diagram_depth(diagram: lv.CartesianDiagram) -> int:
    if not diagram.children:
        return 1
    return 1 + max(diagram_depth(child) for child in diagram.children)


def diagram_size(diagram: lv.CartesianDiagram) -> int:
    return 1 + sum(diagram_size(child) for child in diagram.children)


def typed_cartesian_panel() -> None:
    section("A. Typed nullary constants and cartesian/braid separation")

    check("A1 zero is the nullary map 0->1 with value 0",
          lv.zero().type == (0, 1)
          and lv.cartesian_evaluate(lv.zero()) == (sp.Integer(0),))
    check("A2 one is the nullary map 0->1 with value 1",
          lv.one().type == (0, 1)
          and lv.cartesian_evaluate(lv.one()) == (sp.Integer(1),))
    check("A3 arity-zero tensor has the strict identity(0) unit",
          lv.tensor().type == (0, 0)
          and lv.tensor(lv.identity(0), lv.one()) == lv.one())
    check("A4 cartesian copy and deletion have their declared types",
          lv.copy_wire().type == (1, 2)
          and lv.delete_wire().type == (1, 0))
    check("A5 cartesian permutations act literally on coordinates",
          lv.cartesian_evaluate(lv.permutation((2, 0, 1)))
          == (sp.Symbol("x2"), sp.Symbol("x0"), sp.Symbol("x1")))
    check("A6 the identity permutation normalizes to identity syntax",
          lv.permutation((0, 1, 2)) == lv.identity(3))
    check("A7 the genuine Work-45 braid crossing is not cartesian syntax",
          not isinstance(braid_crossing(), lv.CartesianDiagram)
          and "crossing" not in lv.__all__)
    source = (_REPO_ROOT / "apoly/lawvere.py").read_text()
    check("A8 the cartesian implementation imports no braid module",
          "from .braid" not in source and "import apoly.braid" not in source)

    rejects("A9 raw crossing kinds cannot enter the cartesian syntax",
            ValueError,
            lambda: lv.CartesianDiagram("crossing", 2, 2))
    rejects("A10 a nullary zero with a false type is rejected",
            ValueError,
            lambda: lv.CartesianDiagram("zero", 1, 1))
    rejects("A11 a repeated permutation coordinate is rejected",
            ValueError,
            lambda: lv.permutation((0, 0)))
    rejects("A12 boolean permutation entries are not integer positions",
            TypeError,
            lambda: lv.permutation((False, True)))
    rejects("A13 ill-typed composition is rejected before evaluation",
            ValueError,
            lambda: lv.compose(lv.zero(), lv.addition()))
    rejects("A14 negative object arities are rejected",
            ValueError,
            lambda: lv.identity(-1))
    rejects("A15 boolean object arities are not silently coerced to integers",
            TypeError,
            lambda: lv.identity(True))
    check("A16 all cartesian permutations through arity five preserve order exactly",
          all(
              lv.cartesian_evaluate(lv.permutation(order))
              == tuple(lv.input_variables(n)[index] for index in order)
              for n in range(6)
              for order in permutations(range(n))
          ))
    rejects("A17 malformed raw tensor nodes cannot bypass normalized syntax",
            ValueError,
            lambda: lv.CartesianDiagram("tensor", 0, 0))


def reification_panel() -> tuple[lv.ReificationCertificate, ...]:
    section("B. Constructive reification and structural evaluator proofs")
    x0, x1, x2, x3 = lv.input_variables(4)
    maps = (
        lv.PolynomialMap(0, ()),
        lv.PolynomialMap(0, (sp.Integer(0), sp.Integer(1), sp.Integer(-2))),
        lv.PolynomialMap(4, ()),
        lv.PolynomialMap(3, (sp.Integer(0),)),
        lv.PolynomialMap(3, (x2, x0, x1)),
        lv.PolynomialMap(3, (-3*x0**2*x1 + 2, x0*x1 + x2, sp.Integer(0))),
        lv.PolynomialMap(1, (x0, x0, x0)),
        lv.PolynomialMap(4, (x0 + x3, sp.Integer(1))),
    )
    certificates = tuple(lv.certify_reification(item) for item in maps)

    check("B1 all eight adversarial polynomial maps reify constructively",
          len(certificates) == 8
          and all(cert.verify() for cert in certificates))
    check("B2 every reified diagram has the requested source and target arity",
          all(cert.diagram.type == cert.requested.type for cert in certificates))
    check("B3 evaluator after reifier is literally the polynomial-map identity",
          all(lv.polynomial_normal_form(cert.diagram) == cert.requested
              for cert in certificates))
    check("B4 structural derivations independently agree with recursive evaluation",
          all(cert.derivation.verify() for cert in certificates))
    check("B5 arity zero supports both no-output and integer-constant maps",
          certificates[0].diagram.type == (0, 0)
          and certificates[1].diagram.type == (0, 3)
          and lv.cartesian_evaluate(certificates[1].diagram) == (0, 1, -2))
    check("B6 deletion constructs the unique map from four inputs to zero outputs",
          certificates[2].diagram.type == (4, 0)
          and "delete" in diagram_kinds(certificates[2].diagram))
    check("B7 a literal zero output is retained rather than confused with no output",
          certificates[3].diagram.type == (3, 1)
          and lv.cartesian_evaluate(certificates[3].diagram) == (0,))
    check("B8 variable permutation is represented in the requested output order",
          lv.cartesian_evaluate(certificates[4].diagram) == (x2, x0, x1))
    check("B9 negative coefficients use exact antipode semantics",
          "neg" in diagram_kinds(certificates[5].diagram)
          and lv.cartesian_evaluate(certificates[5].diagram)[0]
          == -3*x0**2*x1 + 2)
    check("B10 repeated output variables force explicit cartesian copying",
          "copy" in diagram_kinds(certificates[6].diagram)
          and lv.cartesian_evaluate(certificates[6].diagram) == (x0, x0, x0))
    check("B11 unused middle inputs are deleted without changing the polynomial",
          "delete" in diagram_kinds(certificates[7].diagram)
          and lv.cartesian_evaluate(certificates[7].diagram) == (x0 + x3, 1))

    all_kinds = set().union(*(diagram_kinds(cert.diagram)
                              for cert in certificates))
    check("B12 the panel exercises every required arithmetic/cartesian generator",
          {"zero", "one", "add", "mul", "neg", "copy", "delete", "permute"}
          <= all_kinds)

    # These values would require astronomically large unary tuples.  The exact
    # certificate therefore guards the binary doubling/repeated-squaring path,
    # not just acceptance of a sparse SymPy normal form.
    huge_coefficient = 2**127 + 123
    huge_exponent = 1_000_003
    huge_requested = lv.PolynomialMap(
        1,
        (huge_coefficient*x0**huge_exponent - (huge_coefficient + 7),),
    )
    huge_certificate = lv.certify_reification(huge_requested)
    check("B13 huge sparse coefficients and exponents reify with an exact certificate",
          huge_certificate.verify()
          and huge_certificate.derivation.conclusion == huge_requested)

    rejects("B14 outputs outside the declared coordinate order are rejected",
            ValueError,
            lambda: lv.PolynomialMap(1, (sp.Symbol("y"),)))
    rejects("B15 rational coefficients are not silently promoted to integers",
            ValueError,
            lambda: lv.PolynomialMap(1, (sp.Rational(1, 2) * x0,)))
    rejects("B16 negative exponents are not integer polynomials",
            ValueError,
            lambda: lv.PolynomialMap(1, (x0 ** -1,)))
    rejects("B17 raw output lists do not bypass immutable normal forms",
            TypeError,
            lambda: lv.PolynomialMap(1, [x0]))
    rejects("B18 polynomial maps reject mismatched composition arities",
            ValueError,
            lambda: lv.PolynomialMap(1, (x0,)).then(
                lv.PolynomialMap(2, (x0 + x1,))
            ))
    check("B19 copy/delete/projection wiring is exact through arity four",
          all(
              lv.cartesian_evaluate(lv.copy_inputs(n, copies))
              == lv.input_variables(n) * copies
              for n in range(5)
              for copies in range(5)
          )
          and all(
              lv.cartesian_evaluate(lv.projection(n, index))
              == (lv.input_variables(n)[index],)
              for n in range(1, 5)
              for index in range(n)
          ))
    huge_nullary = lv.certify_reification(
        lv.PolynomialMap(0, (huge_coefficient, -huge_coefficient))
    )
    check("B20 huge positive and negative nullary constants reify exactly",
          huge_nullary.verify()
          and lv.cartesian_evaluate(huge_nullary.diagram)
          == (huge_coefficient, -huge_coefficient))
    check("B21 huge reifications have binary-bounded syntax depth and size",
          diagram_depth(huge_certificate.diagram) < 64
          and diagram_size(huge_certificate.diagram) < 4096
          and diagram_depth(huge_nullary.diagram) < 64
          and diagram_size(huge_nullary.diagram) < 4096)
    rejects("B22 Boolean polynomial outputs are rejected cleanly",
            TypeError,
            lambda: lv.PolynomialMap(1, (True,)))
    rejects("B23 null polynomial outputs are rejected cleanly",
            TypeError,
            lambda: lv.PolynomialMap(1, (None,)))

    tensor_left = lv.PolynomialMap(2, (x1 - x0, x0 + x1))
    tensor_right = lv.PolynomialMap(1, (x0**2,))
    check("B24 tensor shifts only the right input block",
          tensor_left.tensor(tensor_right)
          == lv.PolynomialMap(3, (x1 - x0, x0 + x1, x2**2)))
    substitution_source = lv.PolynomialMap(2, (x0 + x1, x0 - x1))
    substitution_target = lv.PolynomialMap(2, (x0*x1, x0 - x1))
    check("B25 composition performs simultaneous path-order substitution",
          substitution_source.then(substitution_target)
          == lv.PolynomialMap(2, (x0**2 - x1**2, 2*x1)))
    return certificates


def quotient_panel() -> None:
    section("C. Explicit semantic-kernel quotient and both normalization identities")
    identity_one = lv.identity(1)
    counit_spelling = lv.compose(
        lv.copy_wire(), lv.tensor(lv.delete_wire(), lv.identity(1))
    )
    check("C1 distinct diagrams for the same polynomial are not syntactically equal",
          counit_spelling != identity_one)
    check("C2 semantic-kernel equality identifies exactly those two diagrams",
          lv.semantic_kernel_equivalent(counit_spelling, identity_one))
    check("C3 quotient classes are hashable exact polynomial normal forms",
          len({lv.quotient_class(counit_spelling),
               lv.quotient_class(identity_one)}) == 1)
    check("C4 unequal polynomials remain distinct quotient classes",
          not lv.semantic_kernel_equivalent(lv.antipode(), identity_one))
    check("C5 differently typed diagrams are not kernel-equivalent",
          not lv.semantic_kernel_equivalent(lv.zero(), identity_one))

    zero_spelling = lv.compose(
        lv.copy_wire(),
        lv.tensor(lv.identity(1), lv.antipode()),
        lv.addition(),
    )
    normalization = lv.certify_normalization(zero_spelling)
    check("C6 reifier after evaluator returns the original quotient class",
          normalization.verify()
          and lv.semantic_kernel_equivalent(
              normalization.original, normalization.reified
          ))
    check("C7 normalization records the exact zero polynomial rather than syntax",
          normalization.normal_form == lv.PolynomialMap(1, (sp.Integer(0),))
          and normalization.original != normalization.reified)
    check("C8 both original and normalized diagrams have structural derivations",
          normalization.original_derivation.verify()
          and normalization.reified_derivation.verify())

    corrupted = replace(
        normalization.reified_derivation,
        conclusion=lv.PolynomialMap(1, (sp.Integer(1),)),
    )
    check("C9 a false structural conclusion is rejected by the derivation checker",
          not corrupted.verify())
    malformed_derivation = lv.EvaluationDerivation(
        identity_one,
        lv.PolynomialMap.identity(1),
        (object(),),
    )
    check("C10 malformed derivation premises fail closed",
          not malformed_derivation.verify())
    check("C11 malformed reification and normalization certificates fail closed",
          not lv.ReificationCertificate(object(), object(), object()).verify()
          and not lv.NormalizationCertificate(
              object(), object(), object(), object(), object()
          ).verify())
    rejects("C12 malformed semantic-kernel classes are rejected at construction",
            TypeError,
            lambda: lv.SemanticKernelClass(object()))
    rejects("C13 malformed displayed equations are rejected at construction",
            TypeError,
            lambda: lv.DisplayedEquation("malformed", object(), identity_one))


def finite_equation_panel() -> None:
    section("D. Sound finite equations with completeness explicitly withheld")
    equations = lv.displayed_equations()
    probe = lv.finite_equation_completeness_probe()
    check("D1 all 18 displayed equations are mechanically well typed",
          len(equations) == 18
          and all(equation.lhs.type == equation.rhs.type
                  for equation in equations))
    check("D2 every displayed equation is sound in polynomial semantics",
          all(equation.holds_semantically() for equation in equations))
    check("D3 the separate probe finds four additional semantic collisions",
          probe["extra_semantic_collisions"] == 4
          and probe["all_extra_semantically_equal"])
    check("D4 no extra collision is mistaken for a literally displayed row",
          probe["extra_pairs_literally_displayed"] == 0)
    check("D5 the finite-equation presentation verdict remains undetermined",
          probe["presentation_verdict"] == "undetermined"
          and not probe["congruence_completeness_proved"])

    scope = lv.theorem_scope()
    check("D6 theorem scope proves semantic normalization but withholds syntax completeness",
          "evaluator after reifier is the polynomial-map identity" in scope["proved"]
          and "completeness of the displayed equations for the semantic kernel"
          in scope["not_claimed"])
    check("D7 braid/Frobenius/ribbon/geometric word problems remain outside scope",
          "a word problem for braided, Frobenius, ribbon, or geometric PROPs"
          in scope["not_claimed"]
          and "identification of genuine braid crossings with cartesian permutations"
          in scope["not_claimed"])


def main() -> int:
    print("=" * 78)
    print("Experiment 63 -- unital polynomial Lawvere semantics (Work 48)")
    print("=" * 78)
    typed_cartesian_panel()
    reification_panel()
    quotient_panel()
    finite_equation_panel()
    print()
    print("=" * 78)
    print(f"Experiment 63 complete: {_PASS} PASS, 0 FAIL (fail-fast).")
    print("Semantic-kernel normalization is proved; finite-equation completeness is not.")
    print("=" * 78)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
