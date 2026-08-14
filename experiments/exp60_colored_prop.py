"""Experiment 60 -- Work 45: colored braid groupoids and a typed PROP.

All braid equality and Alexander checks are exact.  Sage supplies fixed-arity
Garside normal forms and reduced Burau matrices; no braid is ever shortened by
deleting or merging a strand.  The typed-diagram evaluator lands in the
cartesian polynomial-map Lawvere theory; because the syntax has no nullary
constants, its semantic image is only the generated nonunital fragment, not a
claimed full Lawvere theory or universal braided-Frobenius presentation.
"""

from __future__ import annotations

import os
import sys

import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import braid_groupoid as bg
from apoly.braid import braid_nf_key


N_CHECKS = 0


def check(label: str, condition: bool, detail: str = "") -> None:
    global N_CHECKS
    N_CHECKS += 1
    if not condition:
        raise AssertionError(f"{label}: {detail}")
    suffix = f" -- {detail}" if detail else ""
    print(f"  [PASS] {label}{suffix}")


def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def rejected(thunk, text: str) -> bool:
    try:
        thunk()
    except (TypeError, ValueError) as error:
        return text in str(error)
    return False


def groupoid_panel() -> dict[str, object]:
    section("A. The transitive colored braid action groupoid O_alpha // B_n")

    content = bg.ColorContent.from_mapping({"x": 2, "y": 1, "z": 1})
    orbit = content.orbit()
    check("the mixed content has base word x,x,y,z and arity four",
          content.base_word == ("x", "x", "y", "z")
          and content.arity == 4)
    check("the orbit has multinomial size 4!/2! = 12",
          content.orbit_size == 12 and len(orbit) == 12)
    check("every enumerated object has exactly content alpha",
          all(bg.ColorContent.from_word(word) == content for word in orbit))

    transitivity = bg.verify_action_groupoid_transitivity(content)
    check("constructive bubble transports prove transitivity on every pair",
          transitivity == {"objects": 12, "arrows_checked": 144,
                           "transitive": True},
          "144/144 source-target pairs")

    source, middle, target = orbit[0], orbit[5], orbit[-1]
    first = bg.transport_braid(source, middle)
    second = bg.transport_braid(middle, target)
    composite = first.then(second)
    check("groupoid composition preserves the checked intermediate object",
          composite.source == source and composite.target == target)
    inverse_composite = composite.then(composite.inverse())
    check("the reversed signed word is a genuine groupoid inverse",
          inverse_composite.target == source
          and inverse_composite == bg.ColoredBraidMorphism.identity(source)
          and hash(inverse_composite)
          == hash(bg.ColoredBraidMorphism.identity(source)))
    check("a false declared target is rejected",
          rejected(lambda: bg.ColoredBraidMorphism(
              ("a", "b"), ("a", "b"), ((0, 1),)), "not braid target"))
    check("a braid generator outside its fixed arity is rejected",
          rejected(lambda: bg.ColoredBraidMorphism.from_word(
              ("a", "b"), ((1, 1),)), "bad Artin index"))

    yb_left = ((0, 1), (1, 1), (0, 1))
    yb_right = ((1, 1), (0, 1), (1, 1))
    yb_source = ("a", "b", "c")
    left_arrow = bg.ColoredBraidMorphism.from_word(yb_source, yb_left)
    right_arrow = bg.ColoredBraidMorphism.from_word(yb_source, yb_right)
    check("Yang-Baxter representatives are equal and hash-equal morphisms",
          left_arrow == right_arrow and hash(left_arrow) == hash(right_arrow)
          and left_arrow.word != right_arrow.word
          and len({left_arrow, right_arrow}) == 1)
    rii_arrow = bg.ColoredBraidMorphism.from_word(
        ("a", "b"), ((0, 1), (0, -1)))
    check("R-II representatives equal the identity morphism, not just its key",
          rii_arrow == bg.ColoredBraidMorphism.identity(("a", "b")))
    double_cross = bg.ColoredBraidMorphism.from_word(
        ("a", "b"), ((0, 1), (0, 1)))
    check("the genuine braid quotient does not impose sigma_i^2 = 1",
          double_cross.target == ("a", "b")
          and double_cross.garside_key
          != bg.ColoredBraidMorphism.identity(("a", "b")).garside_key)

    exhaustive = bg.exhaustive_young_checks(6)
    check("all multiplicity vectors through arity six pass finite preimage checks",
          exhaustive == {"vectors": 63, "permutations": 25181,
                         "all_pass": True},
          "63 vectors, 25,181 permutations/lifts")

    mixed = bg.stabilizer_exact_sequence_certificate(content)
    check("mixed stabilizer quotient is S2 of order two",
          mixed.young_order == 2 and mixed.orbit_order == 12
          and mixed.young_order * mixed.orbit_order == mixed.symmetric_order)
    check("the preimage and Young-lift checks certify restricted exactness",
          mixed.all_preimage_checks and mixed.all_young_lifts_checked
          and mixed.kernel_is_pure_by_definition)

    monochromatic = bg.stabilizer_exact_sequence_certificate(
        bg.ColorContent.from_mapping({"x": 4}))
    check("monochromatic isotropy is all B4",
          monochromatic.young_order == 24 and monochromatic.orbit_order == 1
          and monochromatic.special_case == "monochromatic: B_alpha = B_n")
    distinct = bg.stabilizer_exact_sequence_certificate(
        bg.ColorContent.from_mapping({"a": 1, "b": 1, "c": 1, "d": 1}))
    check("all-distinct isotropy is P4",
          distinct.young_order == 1 and distinct.orbit_order == 24
          and distinct.special_case == "all distinct: B_alpha = P_n")

    base = content.base_word
    within_equal_block = bg.ColoredBraidMorphism.from_word(base, ((0, 1),))
    across_blocks = bg.ColoredBraidMorphism.from_word(base, ((1, 1),))
    check("stabilizer membership is exactly preservation of the color word",
          within_equal_block.is_isotropy and not across_blocks.is_isotropy)
    check("the pure braid kernel lies in every colored stabilizer",
          bg.is_pure_braid(4, ((1, 1), (1, 1)))
          and bg.ColoredBraidMorphism.from_word(
              base, ((1, 1), (1, 1))).is_isotropy)

    return {"content": content, "transitivity": transitivity,
            "exhaustive": exhaustive, "mixed": mixed}


def refinement_panel() -> dict[str, object]:
    section("B. Groupoid-algebra augmentation and an equal-Phi separator")

    fixture = bg.equal_phi_linking_fixture()
    x, y = sp.symbols("x y")
    check("both decorated one-face presentations augment to x^2*y",
          fixture["equal_scalar"] and fixture["scalar"] == x ** 2 * y)
    check("their groupoid-algebra keys remain distinct",
          fixture["distinct_refinement"])
    check("pure-braid linking separates identity from sigma_0^2",
          fixture["left_linking"] == (0, 0, 0)
          and fixture["right_linking"] == (1, 0, 0),
          "oriented closure linking vectors 0 and (1,0,0)")

    source = ("x", "x", "y")
    identity = bg.ColoredBraidMorphism.identity(source)
    linked = bg.ColoredBraidMorphism.from_word(source, ((0, 1), (0, 1)))
    cancellation = bg.refined_phi((
        bg.DecoratedFace("two", 2, identity),
        bg.DecoratedFace("minus", -1, identity),
    ))
    check("equal arrows combine coefficientwise in the groupoid algebra",
          len(cancellation.terms) == 1
          and cancellation.augmentation_expression() == x ** 2 * y)

    swap = bg.ColoredBraidMorphism.from_word(("a", "b"), ((0, 1),))
    swap_back = bg.ColoredBraidMorphism.from_word(("b", "a"), ((0, 1),))
    left_unit = bg.GroupoidAlgebraElement(
        ((1, bg.ColoredBraidMorphism.identity(("a", "b"))),))
    right_unit = bg.GroupoidAlgebraElement(
        ((1, bg.ColoredBraidMorphism.identity(("b", "a"))),))
    arrow = bg.GroupoidAlgebraElement(((1, swap),))
    check("left and right object identities multiply as groupoid units",
          (left_unit * arrow).key == arrow.key
          and (arrow * right_unit).key == arrow.key)
    square = arrow * bg.GroupoidAlgebraElement(((1, swap_back),))
    check("composable groupoid basis arrows multiply by path composition",
          len(square.terms) == 1
          and bg.pure_linking_vector(2, square.terms[0][1].word) == (1,))
    check("noncomposable groupoid basis products are zero",
          (arrow * left_unit).terms == ())

    x_arrow = bg.GroupoidAlgebraElement(((2,
        bg.ColoredBraidMorphism.identity(("x",))),))
    y_arrow = bg.GroupoidAlgebraElement(((-3,
        bg.ColoredBraidMorphism.identity(("y",))),))
    external = x_arrow.tensor(y_arrow)
    check("external block tensor makes scalar forgetting multiplicative",
          external.augmentation_expression()
          == x_arrow.augmentation_expression() * y_arrow.augmentation_expression()
          == -6 * x * y)
    check("internal composition is explicitly not polynomial multiplication",
          square.augmentation_expression() == sp.Symbol("a") * sp.Symbol("b")
          and square.augmentation_expression()
          != arrow.augmentation_expression() ** 2)

    yb_left = ((0, 1), (1, 1), (0, 1))
    yb_right = ((1, 1), (0, 1), (1, 1))
    check("pairwise linking is invariant across a pure Yang-Baxter equality",
          bg.pure_linking_vector(3, yb_left + yb_left)
          == bg.pure_linking_vector(3, yb_right + yb_right)
          == (1, 1, 1))
    check("pairwise linking kills a Reidemeister-II word exactly",
          bg.pure_linking_vector(3, ((0, 1), (0, -1))) == (0, 0, 0))

    beta = ((0, 1), (0, 1), (1, -1), (1, -1))
    gamma = ((1, 1), (0, -1))
    conjugate = bg.conjugate_word(3, beta, gamma)
    check("writhe is a fixed-arity braid-conjugacy invariant",
          bg.braid_writhe(beta) == bg.braid_writhe(conjugate))
    check("the equal-Phi separator is explicitly based-pure/linking, not writhe",
          bg.is_pure_braid(3, linked.word)
          and bg.braid_writhe(linked.word) == 2)

    return fixture


def typed_prop_panel() -> dict[str, object]:
    section("C. Typed strict braided-PROP syntax and its cartesian quotient")

    generators = {
        "mu+": bg.mu_plus(), "mu*": bg.mu_times(), "Delta": bg.delta(),
        "epsilon": bg.epsilon(), "S": bg.antipode(), "c": bg.crossing(),
        "theta": bg.theta(),
    }
    expected_types = {
        "mu+": (2, 1), "mu*": (2, 1), "Delta": (1, 2),
        "epsilon": (1, 0), "S": (1, 1), "c": (2, 2),
        "theta": (1, 1),
    }
    check("all seven required generators have their declared object arities",
          {name: (d.dom, d.cod) for name, d in generators.items()}
          == expected_types)

    a, b, c = bg.delta(), bg.crossing(), bg.theta()
    check("tensor association is strict in the syntax",
          bg.tensor(bg.tensor(a, b), c) == bg.tensor(a, bg.tensor(b, c)))
    check("composition association is strict in the syntax",
          bg.compose(bg.compose(bg.crossing(), bg.crossing()), bg.crossing())
          == bg.compose(bg.crossing(), bg.compose(bg.crossing(), bg.crossing())))
    check("the tensor unit and identity tensor law are strict",
          bg.tensor(bg.identity(0), bg.delta()) == bg.delta()
          and bg.tensor(bg.identity(1), bg.identity(2)) == bg.identity(3))
    check("composition rejects mismatched intermediate arities",
          rejected(lambda: bg.compose(bg.crossing(), bg.delta()),
                   "cannot compose"))
    check("equation construction rejects unequal source/target types",
          rejected(lambda: bg.TypedEquation(
              "bad", bg.identity(1), bg.epsilon(), "negative control"),
              "ill-typed equation"))
    check("the public Diagram constructor rejects unknown node kinds",
          rejected(lambda: bg.Diagram("mystery", 1, 1),
                   "unknown diagram kind"))
    check("the public Diagram constructor requires exact integer arities",
          rejected(lambda: bg.Diagram("id", 1.5, 1.5), "exact integers")
          and rejected(lambda: bg.Diagram("id", True, True), "exact integers"))
    check("identity and crossing helpers do not silently coerce bad scalar types",
          rejected(lambda: bg.identity(1.5), "exact integers")
          and rejected(lambda: bg.identity("2"), "exact integers")
          and rejected(lambda: bg.crossing(1.9), "sign must be +/-1")
          and rejected(lambda: bg.crossing(True), "sign must be +/-1"))
    check("the public Diagram constructor validates composition children",
          rejected(lambda: bg.Diagram(
              "compose", 2, 2, (bg.mu_plus(),)),
              "at least two children")
          and rejected(lambda: bg.Diagram(
              "compose", 2, 2, (bg.crossing(), bg.delta())),
              "child mismatch"))
    check("the public Diagram constructor validates tensor boundaries",
          rejected(lambda: bg.Diagram(
              "tensor", 99, 99, (bg.delta(), bg.epsilon())),
              "child sum")
          and rejected(lambda: bg.Diagram(
              "tensor", 1, 1, (bg.identity(0), bg.identity(1))),
              "arity-zero unit")
          and rejected(lambda: bg.Diagram(
              "tensor", 2, 2, (bg.identity(1), bg.identity(1))),
              "merge adjacent identities"))
    check("the public Diagram constructor rejects unnormalized identities in compose",
          rejected(lambda: bg.Diagram(
              "compose", 1, 1, (bg.identity(1), bg.theta())),
              "cannot retain identities"))

    equations = bg.typed_equations()
    check("the declared equation panel contains twelve typed equations",
          len(equations) == 12)
    check("every displayed equation has mechanically identical side types",
          all((equation.lhs.dom, equation.lhs.cod)
              == (equation.rhs.dom, equation.rhs.cod)
              for equation in equations))
    check("all twelve equations hold in the declared cartesian quotient",
          all(equation.holds_in_cartesian_quotient()
              for equation in equations))

    distributivity = next(e for e in equations if e.name == "distributivity")
    check("typed distributivity keeps the full 3->4->4->2->1 path",
          distributivity.type == (3, 1)
          and [(d.dom, d.cod) for d in distributivity.rhs.children]
          == [(3, 4), (4, 4), (4, 2), (2, 1)])
    x0, x1, x2 = sp.symbols("x0 x1 x2")
    check("the polynomial quotient evaluates distributivity to x0*(x1+x2)",
          bg.cartesian_evaluate(distributivity.lhs)
          == bg.cartesian_evaluate(distributivity.rhs)
          == (x0 * x1 + x0 * x2,))

    yb_left = ((0, 1), (1, 1), (0, 1))
    yb_right = ((1, 1), (0, 1), (1, 1))
    check("the typed braid words remain 3->3 while Garside imposes Yang-Baxter",
          bg.fixed_braid_diagram(3, yb_left).dom == 3
          and bg.fixed_braid_diagram(3, yb_left).cod == 3
          and braid_nf_key(3, yb_left) == braid_nf_key(3, yb_right))
    rii = ((0, 1), (0, -1))
    check("the typed inverse crossing remains 2->2 and Garside imposes R-II",
          bg.fixed_braid_diagram(2, rii).dom == 2
          and braid_nf_key(2, rii) == braid_nf_key(2, ()))
    check("positive and negative crossings have the same cartesian swap image",
          bg.cartesian_evaluate(bg.crossing())
          == bg.cartesian_evaluate(bg.crossing(-1))
          == (sp.Symbol("x1"), sp.Symbol("x0")))
    check("theta is represented but forgotten by the cartesian evaluator",
          bg.cartesian_evaluate(bg.theta()) == (sp.Symbol("x0"),))
    check("S is represented as additive negation in the polynomial quotient",
          bg.cartesian_evaluate(bg.antipode()) == (-sp.Symbol("x0"),))

    pure = ((0, 1), (0, 1))
    scalar_diagram = bg.compose(bg.fixed_braid_diagram(3, pure),
                                bg.fold_multiplication(3))
    plain_diagram = bg.fold_multiplication(3)
    check("forgetting a pure decoration before mu_times recovers Phi exactly",
          bg.evaluate_colored(scalar_diagram, ("x", "x", "y"))
          == bg.evaluate_colored(plain_diagram, ("x", "x", "y"))
          == (sp.Symbol("x") ** 2 * sp.Symbol("y"),))

    negative = bg.historical_arity_counterexample()
    check("the old generatorwise arity deletion remains a failing control",
          negative["input_equal"] and not negative["output_equal"]
          and negative["lhs_image"] == ((0, 1),)
          and negative["rhs_image"] == ((0, 1), (0, 1)))

    policy = bg.equation_policy()
    check("the theorem boundary withholds Frobenius/ribbon/universality claims",
          "special Frobenius laws" in policy["represented_not_imposed"]
          and "ribbon balancing and twist naturality"
          in policy["represented_not_imposed"]
          and "categorical universality" in policy["represented_not_imposed"])

    return {"equations": equations, "negative": negative}


def alexander_panel() -> dict[str, object]:
    section("D. Exact reduced-Burau Alexander specialization and Markov moves")

    unknot_b2 = bg.alexander_closure(2, ((0, 1),))
    trefoil = bg.alexander_closure(2, ((0, 1), (0, 1), (0, 1)))
    unknot_b3_left = bg.alexander_closure(3, ((0, 1), (1, 1)))
    unknot_b3_right = bg.alexander_closure(3, ((1, 1), (0, 1)))
    check("B2 closure of sigma_1 has Alexander polynomial 1",
          unknot_b2 == 1)
    check("B2 closure of sigma_1^3 has t^2-t+1 up to a Laurent unit",
          bg.alexander_unit_key(trefoil)
          == ((0, 1), (1, -1), (2, 1)))
    check("B3 closure of sigma_1 sigma_2 has Alexander polynomial 1",
          unknot_b3_left == 1)
    check("B3 closure of sigma_2 sigma_1 has Alexander polynomial 1",
          unknot_b3_right == 1)

    negative_unknot = bg.alexander_closure(2, ((0, -1),))
    check("negative stabilization of the one-strand unknot differs only by t^-1",
          negative_unknot != 1
          and bg.laurent_unit_equivalent(negative_unknot, unknot_b2))
    check("the split identity closure is honestly retained as Alexander zero",
          bg.alexander_closure(2, ()) == 0
          and bg.alexander_closure(3, ()) == 0)

    yb_left = ((0, 1), (1, 1), (0, 1))
    yb_right = ((1, 1), (0, 1), (1, 1))
    check("Alexander specialization respects the Yang-Baxter relation exactly",
          bg.alexander_closure(3, yb_left)
          == bg.alexander_closure(3, yb_right))
    context = ((0, 1), (1, 1))
    check("Alexander specialization respects R-II cancellation in context",
          bg.alexander_closure(3, ((0, 1), (0, -1)) + context)
          == bg.alexander_closure(3, context))
    far_left = ((0, 1), (2, -1), (0, -1), (1, 1), (2, 1))
    far_right = ((2, -1), (0, 1), (0, -1), (1, 1), (2, 1))
    check("Alexander specialization respects far commutation in B4",
          braid_nf_key(4, far_left) == braid_nf_key(4, far_right)
          and bg.alexander_closure(4, far_left)
          == bg.alexander_closure(4, far_right))

    beta = ((0, 1), (0, 1), (0, 1), (1, 1))
    gamma = ((1, -1), (0, 1), (1, 1))
    conjugate = bg.conjugate_word(3, beta, gamma)
    check("Alexander closure is invariant under fixed-arity conjugation",
          bg.laurent_unit_equivalent(bg.alexander_closure(3, beta),
                                     bg.alexander_closure(3, conjugate)))

    samples = (
        (1, ()),
        (2, ((0, 1),)),
        (2, ((0, 1), (0, 1), (0, 1))),
        (3, ((0, 1), (1, 1))),
        (3, ((0, 1), (1, -1), (0, 1))),
    )
    positive_ok = True
    negative_ok = True
    for n, word in samples:
        original = bg.alexander_closure(n, word)
        np, wp = bg.markov_stabilize(n, word, 1)
        nn, wn = bg.markov_stabilize(n, word, -1)
        positive_ok &= bg.laurent_unit_equivalent(
            original, bg.alexander_closure(np, wp))
        negative_ok &= bg.laurent_unit_equivalent(
            original, bg.alexander_closure(nn, wn))
    check("five nonvacuous examples pass positive Markov stabilization up to units",
          positive_ok)
    check("five nonvacuous examples pass negative Markov stabilization up to units",
          negative_ok)

    nplus, plus = bg.markov_stabilize(2, ((0, 1),), 1)
    nminus, minus = bg.markov_stabilize(2, ((0, 1),), -1)
    check("writhe changes under both signs of unframed Markov stabilization",
          nplus == nminus == 3
          and bg.braid_writhe(plus) == 2
          and bg.braid_writhe(minus) == 0
          and bg.braid_writhe(((0, 1),)) == 1)

    ring = trefoil.parent()
    t = ring.gen()
    check("unit normalization identifies exactly +/- t^k multiples",
          bg.laurent_unit_equivalent(trefoil, -t ** 7 * trefoil)
          and not bg.laurent_unit_equivalent(trefoil, (1 + t) * trefoil))
    check("the one-strand removable formula case is the unknot polynomial 1",
          bg.alexander_closure(1, ()) == 1)
    check("zero-strand and invalid stabilization inputs are rejected",
          rejected(lambda: bg.alexander_closure(0, ()), "at least one strand")
          and rejected(lambda: bg.markov_stabilize(2, (), 0), "sign +/-1"))

    return {"unknot": unknot_b2, "trefoil": trefoil,
            "negative_unknot": negative_unknot,
            "markov_samples": len(samples)}


def main() -> None:
    print("Experiment 60 -- colored braid groupoid + typed PROP certification")
    groupoid = groupoid_panel()
    refinement = refinement_panel()
    typed = typed_prop_panel()
    alexander = alexander_panel()

    section("E. Certified scope")
    check("all four panels returned their exact witnesses",
          groupoid["transitivity"]["transitive"]
          and refinement["distinct_refinement"]
          and len(typed["equations"]) == 12
          and alexander["markov_samples"] == 5)
    print("\n  The proved algebraic statements are the action-groupoid stabilizer")
    print("  theorem, fixed-arity braid equality, pure linking descent, exact")
    print("  augmentation, type safety, and the displayed polynomial semantics.")
    print("  The Alexander panel is an exact reduced-Burau computation up to")
    print("  +/-t^k.  Writhe is only a braid/framed-closure invariant.  No full")
    print("  braided-Frobenius or ribbon presentation, universality theorem, or")
    print("  classification of arbitrary colored links is claimed.")
    print(f"\nExperiment 60 complete: {N_CHECKS}/{N_CHECKS} checks PASS.")


if __name__ == "__main__":
    main()
