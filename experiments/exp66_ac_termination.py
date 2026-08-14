"""Experiment 66 -- exact termination gate for the four-rule AC fragment.

The proof is the unrestricted polynomial interpretation formalized in
``EnvLean/ACRewrite.lean``.  This experiment provides deterministic executable
contract checks and an independent bounded search for a reduction cycle.  The
search is a negative control only: acyclicity of finitely many induced graphs
is never reported as the reason the unrestricted relation terminates.
"""

from __future__ import annotations

from collections import Counter, deque
from functools import lru_cache
from itertools import product
from pathlib import Path
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import polygraph
from apoly.ac_rewrite import (
    AC_EQUATIONS,
    FOUR_RULES,
    HOLE,
    ONE,
    ZERO,
    Add,
    AddLeft,
    AddRight,
    Mul,
    MulLeft,
    MulRight,
    One,
    Rule,
    Term,
    Var,
    Zero,
    ac_equivalent,
    ac_normalize,
    ac_operands,
    add,
    bidegree,
    context_preserves_strict_drop,
    enumerate_ac_universe,
    fill,
    mul,
    one_step_reductions,
    pretty,
    root_rule_sides,
    root_weight_drop,
    term_key,
    termination_weight,
)


_PASS = 0
_REPO_ROOT = Path(__file__).resolve().parents[1]


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global _PASS
    if not condition:
        suffix = f" -- {detail}" if detail else ""
        raise AssertionError(f"[FAIL] {label}{suffix}")
    _PASS += 1
    suffix = f" -- {detail}" if detail else ""
    print(f"  [PASS] {label}{suffix}")


def rejects(label: str, exception: type[BaseException], action) -> None:
    try:
        action()
    except exception:
        check(label, True)
        return
    check(label, False, f"expected {exception.__name__}")


def independent_quotient_key(term: Term):
    """Translate to Work-44's separately implemented variadic AC quotient."""
    term = ac_normalize(term)
    if isinstance(term, Zero):
        return polygraph.ZERO
    if isinstance(term, One):
        return polygraph.ONE
    if isinstance(term, Var):
        return polygraph.var(term.name)
    constructor = Add if isinstance(term, Add) else Mul
    op = "add" if constructor is Add else "mul"
    return polygraph.ac(
        op,
        (independent_quotient_key(child) for child in ac_operands(term, constructor)),
    )


@lru_cache(maxsize=None)
def evaluate_at(term: Term, x_value: int) -> int:
    """Independent integer evaluator for the bounded soundness controls."""
    if isinstance(term, Zero):
        return 0
    if isinstance(term, One):
        return 1
    if isinstance(term, Var):
        if term.name != "x":
            raise ValueError("the bounded control evaluator is preregistered for x")
        return x_value
    if isinstance(term, Add):
        return evaluate_at(term.left, x_value) + evaluate_at(term.right, x_value)
    return evaluate_at(term.left, x_value) * evaluate_at(term.right, x_value)


def kahn_has_cycle(universe: tuple[Term, ...], adjacency: dict[Term, set[Term]]) -> bool:
    """Countercycle scan independent of the termination weight and DFS code."""
    indegree = {term: 0 for term in universe}
    for targets in adjacency.values():
        for target in targets:
            indegree[target] += 1
    queue = deque(sorted(
        (term for term, degree in indegree.items() if degree == 0),
        key=term_key,
    ))
    visited = 0
    while queue:
        source = queue.popleft()
        visited += 1
        for target in sorted(adjacency[source], key=term_key):
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    return visited != len(universe)


@lru_cache(maxsize=None)
def independent_raw_binary_terms(constructor_count: int) -> frozenset[Term]:
    """All *raw* binary terms with exactly ``constructor_count`` nodes.

    This deliberately does not use :func:`ac_normalize`, ``add``, ``mul``, or
    the bounded-universe generator while grafting.  Grouping the resulting
    terms by their AC normal form therefore gives a matcher-independent
    recount of all binary representatives at the selected bound.
    """
    if constructor_count < 0:
        return frozenset()
    if constructor_count == 0:
        return frozenset((ZERO, ONE, Var("x")))
    terms: set[Term] = set()
    for left_count in range(constructor_count):
        right_count = constructor_count - 1 - left_count
        for left in independent_raw_binary_terms(left_count):
            for right in independent_raw_binary_terms(right_count):
                terms.add(Add(left, right))
                terms.add(Mul(left, right))
    return frozenset(terms)


def independent_raw_steps(term: Term) -> tuple[tuple[Rule, Term], ...]:
    """Direct syntactic ``Step`` instances, before quotienting by AC.

    Only the displayed right-facing root schemes are matched.  Mirrored and
    reassociated modulo-AC steps arise independently because the caller visits
    every raw binary representative of each AC class.
    """
    steps: list[tuple[Rule, Term]] = []
    if isinstance(term, Add):
        if isinstance(term.right, Zero):
            steps.append((Rule.ADD_ZERO, term.left))
        steps.extend(
            (rule, Add(target, term.right))
            for rule, target in independent_raw_steps(term.left)
        )
        steps.extend(
            (rule, Add(term.left, target))
            for rule, target in independent_raw_steps(term.right)
        )
    elif isinstance(term, Mul):
        if isinstance(term.right, One):
            steps.append((Rule.MUL_ONE, term.left))
        if isinstance(term.right, Zero):
            steps.append((Rule.MUL_ZERO, ZERO))
        if isinstance(term.right, Add):
            steps.append((
                Rule.DISTRIBUTE,
                Add(
                    Mul(term.left, term.right.left),
                    Mul(term.left, term.right.right),
                ),
            ))
        steps.extend(
            (rule, Mul(target, term.right))
            for rule, target in independent_raw_steps(term.left)
        )
        steps.extend(
            (rule, Mul(term.left, target))
            for rule, target in independent_raw_steps(term.right)
        )
    return tuple(steps)


def independent_endpoint_relation(
    max_constructors: int,
) -> tuple[int, dict[Term, set[tuple[Rule, Term]]]]:
    """Recount the labeled modulo-AC endpoint relation from raw syntax."""
    relation: dict[Term, set[tuple[Rule, Term]]] = {}
    raw_count = 0
    for constructor_count in range(max_constructors + 1):
        for source in independent_raw_binary_terms(constructor_count):
            raw_count += 1
            source_class = ac_normalize(source)
            endpoints = relation.setdefault(source_class, set())
            endpoints.update(
                (rule, ac_normalize(target))
                for rule, target in independent_raw_steps(source)
            )
    return raw_count, relation


def rename_variables(term: Term, names: dict[str, str]) -> Term:
    """Raw recursive renaming used to perturb canonical operand order."""
    if isinstance(term, Var):
        return Var(names.get(term.name, term.name))
    if isinstance(term, (Zero, One)):
        return term
    constructor = Add if isinstance(term, Add) else Mul
    return constructor(
        rename_variables(term.left, names),
        rename_variables(term.right, names),
    )


# Frozen before running the gate: complete AC-class universes over {x,0,1},
# all canonical-matcher traces, and induced-versus-exit counts.
PREREGISTERED_SCANS = {
    (4, 3): {
        "classes": 383,
        "witnesses": 1334,
        "internal": 986,
        "exits": 348,
        "rules": {
            "add-zero": 240,
            "mul-one": 240,
            "mul-zero": 488,
            "distribute": 366,
        },
    },
    (5, 4): {
        "classes": 2279,
        "witnesses": 12446,
        "internal": 8036,
        "exits": 4410,
        "rules": {
            "add-zero": 1820,
            "mul-one": 1820,
            "mul-zero": 4108,
            "distribute": 4698,
        },
    },
    (6, 5): {
        "classes": 14691,
        "witnesses": 112238,
        "internal": 65336,
        "exits": 46902,
        "rules": {
            "add-zero": 14232,
            "mul-one": 14232,
            "mul-zero": 33644,
            "distribute": 50130,
        },
    },
}


def presentation_contracts() -> None:
    section("§A  binary presentation and explicit AC quotient")
    x, y, z = Var("x"), Var("y"), Var("z")

    check("A1 the oriented presentation contains exactly four named rules",
          tuple(rule.value for rule in FOUR_RULES)
          == ("add-zero", "mul-one", "mul-zero", "distribute"))
    check("A2 the equational theory contains exactly ADD/MUL associativity and commutativity",
          AC_EQUATIONS == (
              "add-assoc: (a+b)+c = a+(b+c)",
              "add-comm: a+b = b+a",
              "mul-assoc: (a*b)*c = a*(b*c)",
              "mul-comm: a*b = b*a",
          ))
    raw_left = Add(Add(x, y), z)
    raw_right = Add(z, Add(y, x))
    check("A3 raw syntax is genuinely binary before quotienting",
          raw_left != raw_right
          and isinstance(raw_left.left, Add)
          and isinstance(raw_right.right, Add))
    check("A4 reassociation and permutation are equal only through explicit AC",
          ac_equivalent(raw_left, raw_right)
          and ac_normalize(raw_left) == ac_normalize(raw_right))
    check("A5 AC alone does not silently apply zero, one, or distributivity",
          not ac_equivalent(Add(x, ZERO), x)
          and not ac_equivalent(Mul(x, ONE), x)
          and not ac_equivalent(
              Mul(x, Add(y, z)), Add(Mul(x, y), Mul(x, z))))
    check("A6 the weight is literally invariant on alternative AC representatives",
          termination_weight(raw_left) == termination_weight(raw_right)
          and termination_weight(Mul(Mul(x, y), z))
          == termination_weight(Mul(z, Mul(y, x))))
    rejects("A7 malformed binary operands are rejected", TypeError,
            lambda: Add(x, object()))


def order_contracts() -> None:
    section("§B  global natural-number order and all binary contexts")
    x = Var("x")
    probes = (
        x,
        ZERO,
        ONE,
        add(x, ONE),
        mul(add(x, ZERO), add(ONE, x)),
    )

    check("B1 every probe term has weight at least two",
          min(map(termination_weight, probes)) >= 2)
    expected_drop = {
        Rule.ADD_ZERO: lambda wx: 3,
        Rule.MUL_ONE: lambda wx: wx,
        Rule.MUL_ZERO: lambda wx: 2 * wx - 2,
        Rule.DISTRIBUTE: lambda wx: wx - 1,
    }
    all_root_instances = []
    for rule in FOUR_RULES:
        for left in probes:
            if rule is Rule.DISTRIBUTE:
                for middle, right in product(probes, repeat=2):
                    source, target = root_rule_sides(rule, left, middle, right)
                    all_root_instances.append((rule, source, target, left))
            else:
                source, target = root_rule_sides(rule, left)
                all_root_instances.append((rule, source, target, left))
    check("B2 every instantiated oriented root rule strictly decreases",
          all(termination_weight(source) > termination_weight(target)
              for _, source, target, _ in all_root_instances),
          f"instances={len(all_root_instances)}")
    check("B3 all four root drops match their exact closed formulas",
          all(
              termination_weight(source) - termination_weight(target)
              == expected_drop[rule](termination_weight(left))
              for rule, source, target, left in all_root_instances
          ))

    fixed = add(x, ONE)
    context_builders = (
        lambda inner: AddLeft(inner, fixed),
        lambda inner: AddRight(fixed, inner),
        lambda inner: MulLeft(inner, fixed),
        lambda inner: MulRight(fixed, inner),
    )
    one_level_contexts = tuple(builder(HOLE) for builder in context_builders)
    nested_contexts = tuple(
        outer(inner(HOLE))
        for outer, inner in product(context_builders, repeat=2)
    )
    contexts = (HOLE,) + one_level_contexts + nested_contexts
    check("B4 every one-hole binary context constructor preserves every root drop",
          all(
              context_preserves_strict_drop(context, source, target)
              for context in contexts
              for _, source, target, _ in all_root_instances
          ),
          f"contexts={len(contexts)}, checks={len(contexts)*len(all_root_instances)}")
    check("B5 context filling is raw binary construction, not hidden rewriting",
          fill(AddLeft(HOLE, ZERO), x) == Add(x, ZERO))

    alternative_source = Mul(Mul(x, Var("a")), Add(Var("b"), Var("c")))
    permuted_source = Mul(Add(Var("c"), Var("b")), Mul(Var("a"), x))
    reductions_left = {
        (step.rule, ac_normalize(step.target))
        for step in one_step_reductions(alternative_source)
    }
    reductions_right = {
        (step.rule, ac_normalize(step.target))
        for step in one_step_reductions(permuted_source)
    }
    check("B6 alternative binary representatives induce the same modulo-AC reducts",
          reductions_left == reductions_right and reductions_left)
    factored = mul(x, add(Var("a"), Var("b")))
    expanded = add(mul(x, Var("a")), mul(x, Var("b")))
    check("B7 factoring is absent, so the historical inverse two-cycle is unavailable",
          all(step.target != ac_normalize(factored)
              for step in one_step_reductions(expanded)))


def scan_universe(max_leaves: int, max_constructors: int) -> dict:
    universe = enumerate_ac_universe(max_leaves, max_constructors)
    universe_set = set(universe)
    independent = polygraph.enumerate_universe(
        max_leaves=max_leaves,
        max_constructors=max_constructors,
        variables=("x",),
        constants=(0, 1),
    )
    translated = {independent_quotient_key(term) for term in universe}
    if translated != set(independent):
        raise AssertionError("binary and independent variadic AC enumerations differ")

    counts: Counter[str] = Counter()
    internal = 0
    exits = 0
    min_drop: int | None = None
    adjacency = {term: set() for term in universe}
    semantic_ok = True
    for source in universe:
        for step in one_step_reductions(source):
            drop = step.weight_drop
            if drop <= 0:
                raise AssertionError(
                    f"nondecreasing {step.rule.value}: {pretty(source)} -> "
                    f"{pretty(step.target)} (drop {drop})"
                )
            min_drop = drop if min_drop is None else min(min_drop, drop)
            counts[step.rule.value] += 1
            semantic_ok = semantic_ok and all(
                evaluate_at(source, value) == evaluate_at(step.target, value)
                for value in (-2, 3)
            )
            if step.target in universe_set:
                internal += 1
                adjacency[source].add(step.target)
            else:
                exits += 1

    return {
        "classes": len(universe),
        "witnesses": sum(counts.values()),
        "internal": internal,
        "exits": exits,
        "rules": dict(counts),
        "min_drop": min_drop,
        "semantic_ok": semantic_ok,
        "cycle": kahn_has_cycle(universe, adjacency),
    }


def bounded_negative_controls() -> None:
    section("§C  preregistered bounded countercycle searches (not the proof)")
    for bounds, expected in PREREGISTERED_SCANS.items():
        observed = scan_universe(*bounds)
        core = {key: observed[key] for key in expected}
        label = f"U_({bounds[0]},{bounds[1]})"
        check(f"C {label} binary AC classes agree with an independent enumerator",
              observed["classes"] == expected["classes"],
              f"classes={observed['classes']}")
        check(f"C {label} canonical matcher trace census matches preregistration",
              core == expected,
              f"witnesses={observed['witnesses']}, internal={observed['internal']}, exits={observed['exits']}")
        check(f"C {label} every scanned rule step is sound and has positive weight drop",
              observed["semantic_ok"] and observed["min_drop"] == 1)
        check(f"C {label} independent induced-graph search finds no countercycle",
              not observed["cycle"])

    raw_count, independent_relation = independent_endpoint_relation(3)
    matcher_relation = {
        source: {
            (step.rule, ac_normalize(step.target))
            for step in one_step_reductions(source)
        }
        for source in independent_relation
    }
    check(
        "C raw binary representatives independently recover the full labeled endpoint relation in U_(4,3)",
        raw_count == 3477
        and len(independent_relation) == 383
        and sum(map(len, independent_relation.values())) == 951
        and matcher_relation == independent_relation,
        (
            f"raw={raw_count}, classes={len(independent_relation)}, "
            f"labeled endpoints={sum(map(len, independent_relation.values()))}"
        ),
    )

    rename = {"a": "z", "z": "a"}
    order_panel = enumerate_ac_universe(
        max_leaves=4,
        max_constructors=3,
        variables=("a", "z"),
    )
    order_equivariant = True
    for source in order_panel:
        renamed_source = ac_normalize(rename_variables(source, rename))
        expected = {
            (step.rule, ac_normalize(rename_variables(step.target, rename)))
            for step in one_step_reductions(source)
        }
        observed = {
            (step.rule, ac_normalize(step.target))
            for step in one_step_reductions(renamed_source)
        }
        if expected != observed:
            order_equivariant = False
            break
    check(
        "C swapping variable names and canonical sort order preserves the labeled endpoint relation",
        order_equivariant,
        f"classes={len(order_panel)}",
    )


def formal_surface_contracts() -> None:
    section("§D  proportional formal trust surface")
    lean_path = _REPO_ROOT / "env-lean/EnvLean/ACRewrite.lean"
    lean = lean_path.read_text()
    required = (
        "inductive AC",
        "inductive Root",
        "inductive Step",
        "inductive StepAC",
        "theorem weight_eq",
        "theorem decreases",
        "theorem wellFounded",
    )
    check("D1 the focused Lean file exposes syntax, AC, context closure, decrease, and well-foundedness",
          all(fragment in lean for fragment in required))
    check("D2 the formal scope explicitly excludes confluence and FDT claims",
          "No confluence" in lean and "finite-derivation-type theorem is stated here" in lean)
    check("D3 the legacy broad RewriteO relation is not imported into the scoped proof",
          "import EnvLean.Termination" not in lean
          and "inductive RewriteO" not in lean)


def main() -> int:
    print("=" * 78)
    print("exp66 -- four-rule binary semiring termination modulo explicit AC")
    print("=" * 78)
    presentation_contracts()
    order_contracts()
    bounded_negative_controls()
    formal_surface_contracts()
    print()
    print("=" * 78)
    print(f"exp66 summary: {_PASS} PASS, 0 FAIL ({_PASS} checks, fail-fast)")
    print("Termination is proved by the global weight; bounded scans are controls only.")
    print("Confluence, critical completion, coherence, and FDT remain Work 52.")
    print("=" * 78)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
