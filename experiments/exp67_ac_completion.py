"""Experiment 67 -- strict AC critical completion and exact obstruction.

The symbolic inventory in :mod:`apoly.ac_completion` is not a bounded term
scan.  This gate checks its finite edge-cover unification, all Peterson--Stickel
extensions and AC occurrences, every exact strict join, and the retained
rewrite/equation coherence obstruction.  A complete finite universe is used
only as an adversarial control.

The exit is intentionally negative for the two scoped ledger records.  The
strict rewrite/rewrite schemes all join, but Work 51 did not provide the
convergent/coherent modulo polygraph ``E`` required by Dupont--Malbos
Corollary 6.2.4.  In particular, the AC-class inventory erases a size-minimal,
deterministically selected ``AZ``/ADD-commutativity square at ``x+0``.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import os
import subprocess
import sys


_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from apoly import polygraph
import apoly.ac_completion as completion
from apoly.ac_completion import (
    ACCriticalOccurrence,
    ACFrame,
    ACSubstitution,
    BASE_PATTERN_RULES,
    CRITICAL_PATTERN_RULES,
    EXTENDED_PATTERN_RULES,
    LinearACUnificationError,
    PatternRule,
    ac_critical_occurrences,
    alpha_ac_equivalent_schemes,
    apply_substitution,
    coherent_completion_obstruction,
    deterministic_normalization,
    is_linear,
    join_strict_schemes,
    linear_ac_unifiers,
    renamed_rule,
    replay_critical_origin,
    strict_critical_origins,
    strict_critical_schemes,
    validate_join_certificate,
    variable_counts,
)
from apoly.ac_rewrite import (
    ONE,
    ZERO,
    Add,
    Mul,
    One,
    Rule,
    Term,
    Var,
    Zero,
    ac_equivalent,
    ac_normalize,
    ac_operands,
    add,
    enumerate_ac_universe,
    mul,
    one_step_reductions,
    pretty,
    term_key,
    termination_weight,
)


_PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global _PASS
    if not condition:
        raise AssertionError(label + (f" -- {detail}" if detail else ""))
    _PASS += 1
    print(f"  [PASS] {label}" + (f" -- {detail}" if detail else ""), flush=True)


def rejects(label: str, exception: type[BaseException], action) -> None:
    try:
        action()
    except exception:
        check(label, True)
        return
    except Exception as error:  # pragma: no cover - diagnostic failure path
        raise AssertionError(
            f"{label}: raised {type(error).__name__}, expected {exception.__name__}"
        ) from error
    raise AssertionError(f"{label}: malformed input was accepted")


def has_identical_ac_operands(term: Term) -> bool:
    term = ac_normalize(term)
    if isinstance(term, (Var, Zero, One)):
        return False
    constructor = Add if isinstance(term, Add) else Mul
    operands = ac_operands(term, constructor)
    return (
        len(set(operands)) < len(operands)
        or any(has_identical_ac_operands(operand) for operand in operands)
    )


def independent_polynomial(term: Term) -> Counter[tuple[str, ...]]:
    """A direct commutative-semiring evaluator, independent of rewriting."""
    if isinstance(term, Zero):
        return Counter()
    if isinstance(term, One):
        return Counter({(): 1})
    if isinstance(term, Var):
        return Counter({(term.name,): 1})
    if isinstance(term, Add):
        return independent_polynomial(term.left) + independent_polynomial(term.right)
    left = independent_polynomial(term.left)
    right = independent_polynomial(term.right)
    result: Counter[tuple[str, ...]] = Counter()
    for left_monomial, left_coefficient in left.items():
        for right_monomial, right_coefficient in right.items():
            monomial = tuple(sorted(left_monomial + right_monomial))
            result[monomial] += left_coefficient * right_coefficient
    return +result


def independent_quotient_key(term: Term):
    """Translate binary syntax to Work 44's separate variadic AC object."""
    term = ac_normalize(term)
    if isinstance(term, Zero):
        return polygraph.ZERO
    if isinstance(term, One):
        return polygraph.ONE
    if isinstance(term, Var):
        return polygraph.var(term.name)
    constructor = Add if isinstance(term, Add) else Mul
    return polygraph.ac(
        "add" if constructor is Add else "mul",
        (independent_quotient_key(child)
         for child in ac_operands(term, constructor)),
    )


def compose_nonempty(constructor: type[Add] | type[Mul], terms) -> Term:
    """Independent small helper for the review oracles below."""
    values = tuple(terms)
    if not values:
        raise ValueError("the review oracle has no empty AC product")
    result = values[-1]
    for value in reversed(values[:-1]):
        result = constructor(value, result)
    return ac_normalize(result)


def unifier_edge_parameters(
    unifier: ACSubstitution,
    left_names: tuple[str, ...],
    right_names: tuple[str, ...],
) -> dict[tuple[int, int], str]:
    """Recover the independently observable bipartite support of an MGU."""
    bindings = unifier.as_dict()
    domains = set(left_names) | set(right_names)
    if set(bindings) != domains:
        raise AssertionError("edge-cover unifier has the wrong domain")
    parameter_left: dict[str, list[int]] = {}
    parameter_right: dict[str, list[int]] = {}
    for index, name in enumerate(left_names):
        counts = variable_counts(bindings[name])
        if set(counts) & domains or any(count != 1 for count in counts.values()):
            raise AssertionError("left binding is not a simple residual edge family")
        for parameter in counts:
            parameter_left.setdefault(parameter, []).append(index)
    for index, name in enumerate(right_names):
        counts = variable_counts(bindings[name])
        if set(counts) & domains or any(count != 1 for count in counts.values()):
            raise AssertionError("right binding is not a simple residual edge family")
        for parameter in counts:
            parameter_right.setdefault(parameter, []).append(index)
    if set(parameter_left) != set(parameter_right):
        raise AssertionError("residual parameter occurs on only one equation side")
    result: dict[tuple[int, int], str] = {}
    for parameter in parameter_left:
        if len(parameter_left[parameter]) != 1 or len(parameter_right[parameter]) != 1:
            raise AssertionError("residual parameter does not encode one edge")
        edge = (parameter_left[parameter][0], parameter_right[parameter][0])
        if edge in result:
            raise AssertionError("two residual parameters encode the same simple edge")
        result[edge] = parameter
    return result


def independent_edge_cover_control(
    left_names: tuple[str, ...],
    right_names: tuple[str, ...],
    unifiers: tuple[ACSubstitution, ...],
) -> tuple[int, int, bool]:
    """Check supports and all multiplicity-0/1/2 factorizations independently."""
    edges = tuple(
        (left, right)
        for left in range(len(left_names))
        for right in range(len(right_names))
    )
    matrices = tuple(
        coefficients
        for coefficients in product(range(3), repeat=len(edges))
        if all(
            any(coefficients[position] for position, edge in enumerate(edges)
                if edge[0] == left)
            for left in range(len(left_names))
        )
        and all(
            any(coefficients[position] for position, edge in enumerate(edges)
                if edge[1] == right)
            for right in range(len(right_names))
        )
    )
    expected_supports = {
        frozenset(edge for edge, coefficient in zip(edges, coefficients) if coefficient)
        for coefficients in matrices
    }
    by_support: dict[frozenset[tuple[int, int]], tuple[ACSubstitution, dict]] = {}
    for unifier in unifiers:
        edge_parameters = unifier_edge_parameters(unifier, left_names, right_names)
        support = frozenset(edge_parameters)
        if support in by_support:
            raise AssertionError("duplicate edge-cover MGU")
        by_support[support] = (unifier, edge_parameters)

    left = compose_nonempty(Add, (Var(name) for name in left_names))
    right = compose_nonempty(Add, (Var(name) for name in right_names))
    factors = True
    for coefficients in matrices:
        support = frozenset(
            edge for edge, coefficient in zip(edges, coefficients) if coefficient
        )
        if support not in by_support:
            factors = False
            break
        unifier, edge_parameters = by_support[support]
        residual = {
            edge_parameters[edge]: compose_nonempty(
                Add,
                (Var(f"atom_{edge[0]}_{edge[1]}") for _ in range(coefficient)),
            )
            for edge, coefficient in zip(edges, coefficients)
            if coefficient
        }
        if not ac_equivalent(
            apply_substitution(unifier.apply(left), residual),
            apply_substitution(unifier.apply(right), residual),
        ):
            factors = False
            break
    return len(expected_supports), len(matrices), factors and set(by_support) == expected_supports


@lru_cache(maxsize=None)
def raw_binary_bracketings(
    constructor: type[Add] | type[Mul], operands: tuple[Term, ...]
) -> tuple[Term, ...]:
    if len(operands) == 1:
        return operands
    results: set[Term] = set()
    for split in range(1, len(operands)):
        for left in raw_binary_bracketings(constructor, operands[:split]):
            for right in raw_binary_bracketings(constructor, operands[split:]):
                results.add(constructor(left, right))
    return tuple(sorted(results, key=term_key))


@lru_cache(maxsize=None)
def independent_raw_ac_representatives(term: Term) -> tuple[Term, ...]:
    """Enumerate raw permutation/bracketing representatives without frames."""
    term = ac_normalize(term)
    if isinstance(term, (Var, Zero, One)):
        return (term,)
    constructor = Add if isinstance(term, Add) else Mul
    operands = ac_operands(term, constructor)
    results: set[Term] = set()
    for chosen in product(*(independent_raw_ac_representatives(item) for item in operands)):
        for ordering in permutations(range(len(chosen))):
            permuted = tuple(chosen[index] for index in ordering)
            results.update(raw_binary_bracketings(constructor, permuted))
    return tuple(sorted(results, key=term_key))


def independent_occurrence_keys(term: Term) -> set[tuple]:
    """Collect nonvariable raw occurrences using a literal one-hole sentinel."""
    hole = Var("__exp67_independent_hole__")

    def syntactic_occurrences(current: Term) -> list[tuple[Term, Term]]:
        found = [] if isinstance(current, Var) else [(current, hole)]
        if isinstance(current, (Add, Mul)):
            constructor = Add if isinstance(current, Add) else Mul
            found.extend(
                (focus, constructor(context, current.right))
                for focus, context in syntactic_occurrences(current.left)
            )
            found.extend(
                (focus, constructor(current.left, context))
                for focus, context in syntactic_occurrences(current.right)
            )
        return found

    return {
        (term_key(ac_normalize(focus)), term_key(ac_normalize(context)))
        for representative in independent_raw_ac_representatives(term)
        for focus, context in syntactic_occurrences(representative)
    }


@lru_cache(maxsize=None)
def bounded_normal_form(term: Term) -> Term:
    """One genuine reduction normal form for the finite-universe control."""
    reductions = one_step_reductions(term)
    if not reductions:
        return ac_normalize(term)
    step = min(
        reductions,
        key=lambda reduction: (
            reduction.rule.value, reduction.witness, term_key(reduction.target)
        ),
    )
    if termination_weight(step.target) >= termination_weight(step.source):
        raise AssertionError("bounded normalizer encountered a nondecreasing step")
    return bounded_normal_form(step.target)


def run_checked(label: str, command: list[str], cwd: Path, needle: str = "") -> None:
    environment = os.environ.copy()
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONPYCACHEPREFIX"] = "/tmp/apoly-exp67-pycache"
    result = subprocess.run(
        command,
        cwd=cwd,
        env=environment,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=180,
        check=False,
    )
    check(
        label,
        result.returncode == 0 and (not needle or needle in result.stdout),
        f"returncode={result.returncode}",
    )


def presentation_and_unification_contracts() -> None:
    section("A. Fixed binary rules, AC extensions, and finitary unification")

    def extension_is_one_layer_fixpoint(base, extension) -> bool:
        constructor = type(base.lhs)
        first_context = Var("first_context")
        extra_context = Var("extra_context")
        renamed_extension = renamed_rule(extension, "fixed_")
        renamed_context = "fixed_ctx"
        instantiated_context = constructor(first_context, extra_context)
        twice_lhs = constructor(
            constructor(
                renamed_rule(base, "fixed_").lhs, first_context
            ),
            extra_context,
        )
        twice_rhs = constructor(
            constructor(
                renamed_rule(base, "fixed_").rhs, first_context
            ),
            extra_context,
        )
        return (
            ac_equivalent(
                apply_substitution(
                    renamed_extension.lhs,
                    {renamed_context: instantiated_context},
                ),
                twice_lhs,
            )
            and ac_equivalent(
                apply_substitution(
                    renamed_extension.rhs,
                    {renamed_context: instantiated_context},
                ),
                twice_rhs,
            )
        )

    check(
        "A1 the strict presentation is four base rules plus exactly one AC extension each",
        len(BASE_PATTERN_RULES) == 4
        and len(EXTENDED_PATTERN_RULES) == 4
        and len(CRITICAL_PATTERN_RULES) == 8
        and tuple(rule.name for rule in BASE_PATTERN_RULES) == ("AZ", "MO", "MZ", "D")
        and all(rule.extended for rule in EXTENDED_PATTERN_RULES),
    )
    check(
        "A2 every extension preserves its base rule and adds one fresh same-root context operand",
        all(
            extension.base_rule is base.base_rule
            and type(extension.lhs) is type(base.lhs)
            and "ctx" in variable_counts(extension.lhs)
            and variable_counts(extension.lhs)["ctx"] == 1
            and extension_is_one_layer_fixpoint(base, extension)
            for base, extension in zip(BASE_PATTERN_RULES, EXTENDED_PATTERN_RULES)
        ),
    )
    check(
        "A3 all renamed-apart critical left-hand sides satisfy the proved linear/disjoint cut",
        all(
            is_linear(renamed_rule(left, "left_").lhs)
            and is_linear(renamed_rule(right, "right_").lhs)
            and not (
                set(variable_counts(renamed_rule(left, "left_").lhs))
                & set(variable_counts(renamed_rule(right, "right_").lhs))
            )
            for left in CRITICAL_PATTERN_RULES
            for right in CRITICAL_PATTERN_RULES
        ),
    )

    x, y, u, v, w = map(Var, ("x", "y", "u", "v", "w"))
    two_by_two = linear_ac_unifiers(Add(x, y), Add(u, v))
    two_by_three = linear_ac_unifiers(Add(x, y), Add(u, Add(v, w)))
    two_by_two_control = independent_edge_cover_control(
        ("x", "y"), ("u", "v"), two_by_two
    )
    two_by_three_control = independent_edge_cover_control(
        ("x", "y"), ("u", "v", "w"), two_by_three
    )
    check(
        "A4 every 2x2 edge cover and all 56 bounded positive-multiplicity solutions factor",
        len(two_by_two) == 7
        and two_by_two_control == (7, 56, True)
        and all(ac_equivalent(unifier.apply(Add(x, y)), unifier.apply(Add(u, v)))
                for unifier in two_by_two),
        f"unifiers/supports/matrices={len(two_by_two)}/{two_by_two_control[:2]}",
    )
    check(
        "A5 every 2x3 edge cover and all 496 bounded multiplicity solutions factor",
        len(two_by_three) == 25
        and two_by_three_control == (25, 496, True)
        and all(ac_equivalent(unifier.apply(Add(x, y)),
                              unifier.apply(Add(u, Add(v, w))))
                for unifier in two_by_three),
        f"unifiers/supports/matrices={len(two_by_three)}/{two_by_three_control[:2]}",
    )
    zero_panel = linear_ac_unifiers(Add(x, ZERO), Add(u, ZERO))
    check(
        "A6 rigid constants are recursively reconciled and redundant split branches disappear",
        len(zero_panel) == 1
        and ac_equivalent(zero_panel[0].apply(Add(x, ZERO)),
                          zero_panel[0].apply(Add(u, ZERO))),
    )
    nested_panel = linear_ac_unifiers(
        Mul(x, Add(y, Var("z"))), Mul(u, Add(v, w))
    )
    check(
        "A7 simultaneous MUL/ADD AC unification recurses through nested unlike operators",
        len(nested_panel) == 9
        and all(ac_equivalent(
            unifier.apply(Mul(x, Add(y, Var("z")))),
            unifier.apply(Mul(u, Add(v, w))),
        ) for unifier in nested_panel),
        f"unifiers={len(nested_panel)}",
    )

    collision_panel = linear_ac_unifiers(Add(Var("_p0"), x), Add(u, v))
    collision_domains = {"_p0", "x", "u", "v"}
    check(
        "A8 standardized residual parameters avoid collisions with arbitrary input names",
        len(collision_panel) == 7
        and all(
            not any(
                set(variable_counts(value)) & collision_domains
                for _, value in unifier.bindings
            )
            and ac_equivalent(
                unifier.apply(Add(Var("_p0"), x)),
                unifier.apply(Add(u, v)),
            )
            for unifier in collision_panel
        ),
    )

    rejects(
        "A9 nonlinear input is rejected rather than reported as finitely complete",
        LinearACUnificationError,
        lambda: linear_ac_unifiers(Add(x, x), Add(u, v)),
    )
    rejects(
        "A10 variables shared across inputs require explicit renaming apart",
        LinearACUnificationError,
        lambda: linear_ac_unifiers(Add(x, y), Add(x, u)),
    )
    rejects(
        "A11 cyclic substitutions are rejected",
        ValueError,
        lambda: apply_substitution(x, {"x": Add(x, ZERO)}),
    )
    rejects(
        "A12 malformed pattern rules cannot introduce fresh right-hand variables",
        ValueError,
        lambda: PatternRule("bad", Rule.ADD_ZERO, Add(x, ZERO), u),
    )
    rejects(
        "A13 an AC occurrence frame cannot hide an empty semigroup context",
        ValueError,
        lambda: ACFrame(Add, ()),
    )
    rejects(
        "A14 cyclic ACSubstitution artifacts fail at construction time",
        ValueError,
        lambda: ACSubstitution((("x", Var("y")), ("y", Var("x")))),
    )


def occurrence_and_join_contracts() -> tuple:
    section("B. Occurrence-complete strict critical schemes and exact joins")
    occurrence_counts = tuple(
        len(ac_critical_occurrences(rule.lhs)) for rule in CRITICAL_PATTERN_RULES
    )
    check(
        "B1 every base and extended lhs has the frozen complete AC-occurrence count",
        occurrence_counts == (2, 2, 2, 2, 5, 5, 5, 5),
        str(occurrence_counts),
    )
    extended_d_occurrences = ac_critical_occurrences(EXTENDED_PATTERN_RULES[-1].lhs)
    check(
        "B2 the extended distributivity lhs includes all three root submultisets and its nested ADD",
        len(extended_d_occurrences) == 5
        and sum("mul{" in occurrence.label for occurrence in extended_d_occurrences) == 3
        and any(isinstance(occurrence.focus, Add)
                for occurrence in extended_d_occurrences),
    )

    hole = Var("__exp67_independent_hole__")
    occurrence_oracle_panel = tuple(
        (
            len(independent_raw_ac_representatives(rule.lhs)),
            len(independent_occurrence_keys(rule.lhs)),
            len({
                (
                    term_key(ac_normalize(occurrence.focus)),
                    term_key(ac_normalize(occurrence.plug(hole))),
                )
                for occurrence in ac_critical_occurrences(rule.lhs)
            }),
            independent_occurrence_keys(rule.lhs) == {
                (
                    term_key(ac_normalize(occurrence.focus)),
                    term_key(ac_normalize(occurrence.plug(hole))),
                )
                for occurrence in ac_critical_occurrences(rule.lhs)
            },
        )
        for rule in CRITICAL_PATTERN_RULES
    )
    check(
        "B3 an independent raw permutation/bracketing oracle finds exactly every AC occurrence",
        occurrence_oracle_panel == (
            (2, 2, 2, True),
            (2, 2, 2, True),
            (2, 2, 2, True),
            (4, 2, 2, True),
            (12, 5, 5, True),
            (12, 5, 5, True),
            (12, 5, 5, True),
            (24, 5, 5, True),
        ),
        str(occurrence_oracle_panel),
    )

    a, b, c = Var("a"), Var("b"), Var("c")
    alternative_left = Add(Add(a, b), c)
    alternative_right = Add(c, Add(b, a))
    left_occurrences = ac_critical_occurrences(alternative_left)
    right_occurrences = ac_critical_occurrences(alternative_right)
    check(
        "B4 alternative raw binary representatives expose the same AC occurrences",
        tuple((item.focus, item.frames) for item in left_occurrences)
        == tuple((item.focus, item.frames) for item in right_occurrences),
    )

    schemes = strict_critical_schemes()
    origins = strict_critical_origins()
    check(
        "B5 all ordered origins deduplicate to the frozen alpha/AC scheme inventory",
        len(origins) == 814
        and len(schemes) == 190
        and sum(scheme.provenance_count for scheme in schemes) == len(origins)
        and len({
            (origin.outer_rule, origin.inner_rule, origin.occurrence,
             origin.unifier.bindings)
            for scheme in schemes for origin in scheme.origins
        }) == 814,
        f"schemes={len(schemes)}, origins={sum(s.provenance_count for s in schemes)}",
    )
    retained_pairs = tuple(
        (representative, origin)
        for representative in schemes
        for origin in representative.origins
    )
    origin_key = lambda origin: (
        origin.outer_rule,
        origin.inner_rule,
        origin.occurrence,
        origin.unifier.bindings,
    )
    canonical_origins = {
        origin_key(scheme.origins[0]): scheme for scheme in origins
    }
    replayed_origins = tuple(
        replay_critical_origin(origin) for _, origin in retained_pairs
    )
    check(
        "B6 every retained provenance record exactly replays its overlap and genuine branches",
        len(canonical_origins) == 814
        and all(
            replayed == canonical_origins[origin_key(origin)]
            and alpha_ac_equivalent_schemes(replayed, representative)
            for (representative, origin), replayed
            in zip(retained_pairs, replayed_origins)
        ),
    )
    rejects(
        "B7 a provenance record with an invented occurrence label is rejected",
        ValueError,
        lambda: replay_critical_origin(replace(
            retained_pairs[0][1], occurrence="invented-occurrence"
        )),
    )
    check(
        "B8 the retained inventory contains no second alpha/AC-equivalent representative",
        all(
            not alpha_ac_equivalent_schemes(schemes[left], schemes[right])
            for left in range(len(schemes))
            for right in range(left)
        ),
    )
    check(
        "B9 trivial schemes remain visible instead of being mistaken for missing occurrences",
        sum(scheme.trivial for scheme in schemes) == 25,
        "trivial=25",
    )
    check(
        "B10 identified operands occur in actual schemes and survive occurrence deduplication",
        sum(has_identical_ac_operands(scheme.source) for scheme in schemes) == 26,
        "identical-operand sources=26",
    )
    check(
        "B11 Peterson--Stickel extensions materially contribute strict schemes",
        sum(
            scheme.outer_rule.endswith("CTX") or scheme.inner_rule.endswith("CTX")
            for scheme in schemes
        ) == 174,
        "extension-bearing schemes=174",
    )
    check(
        "B12 all strict sources and both branches preserve the independent polynomial",
        all(
            independent_polynomial(scheme.source)
            == independent_polynomial(scheme.outer_target)
            == independent_polynomial(scheme.inner_target)
            for scheme in schemes
        ),
    )

    certificates, unjoinable = join_strict_schemes(schemes)
    origin_certificates, origin_unjoinable = join_strict_schemes(origins)
    check(
        "B13 all 814 exact origins and 190 deduplicated schemes have genuine four-rule joins",
        unjoinable is None
        and origin_unjoinable is None
        and len(certificates) == len(schemes)
        and len(origin_certificates) == len(origins),
        f"origin certificates={len(origin_certificates)}, compressed={len(certificates)}",
    )
    check(
        "B14 every stored join replays exactly, including matcher witnesses and normal target",
        sum(len(cert.left_path) + len(cert.right_path) for cert in certificates) == 1016
        and all(
            validate_join_certificate(scheme, certificate, index)
            for index, (scheme, certificate) in enumerate(zip(schemes, certificates))
        )
        and all(
            validate_join_certificate(scheme, certificate, index)
            for index, (scheme, certificate)
            in enumerate(zip(origins, origin_certificates))
        )
        and all(
            all(
                step.source == (start if position == 0 else path[position - 1].target)
                and step.weight_drop > 0
                for position, step in enumerate(path)
            )
            and (path[-1].target if path else start) == certificate.common_target
            for scheme, certificate in zip(schemes, certificates)
            for start, path in (
                (scheme.outer_target, certificate.left_path),
                (scheme.inner_target, certificate.right_path),
            )
        ),
        "steps=1016",
    )
    certificate_with_step = next(
        certificate for certificate in certificates if certificate.left_path
    )
    malformed_step = replace(
        certificate_with_step.left_path[0], witness="invented-matcher-witness"
    )
    malformed_certificate = replace(
        certificate_with_step,
        left_path=(malformed_step,) + certificate_with_step.left_path[1:],
    )
    rejects(
        "B15 a certificate with an invented matcher witness fails exact replay",
        ValueError,
        lambda: validate_join_certificate(
            schemes[certificate_with_step.scheme_index],
            malformed_certificate,
            certificate_with_step.scheme_index,
        ),
    )
    check(
        "B16 the longest retained join is finite and frozen without a normalization depth cap",
        max(len(cert.left_path) + len(cert.right_path)
            for cert in origin_certificates) == 16
        and sum(len(cert.left_path) + len(cert.right_path)
                for cert in origin_certificates) == 4046,
        "origin steps=4,046; maximum combined length=16",
    )
    return schemes


def adversarial_bounded_controls() -> None:
    section("C. Independent larger universe and historical inverse controls")
    universe = enumerate_ac_universe(5, 4)
    independent = polygraph.enumerate_universe(
        max_leaves=5,
        max_constructors=4,
        variables=("x",),
        constants=(0, 1),
    )
    check(
        "C1 two independently implemented generators agree on all U_(5,4) AC classes",
        len(universe) == 2279
        and {independent_quotient_key(term) for term in universe} == set(independent),
        "classes=2,279",
    )

    edge_count = 0
    peak_sources = 0
    all_peaks_join = True
    all_steps_semantic = True
    for source in universe:
        reductions = one_step_reductions(source)
        edge_count += len(reductions)
        all_steps_semantic &= all(
            independent_polynomial(source) == independent_polynomial(step.target)
            for step in reductions
        )
        if len(reductions) > 1:
            peak_sources += 1
            if len({bounded_normal_form(step.target) for step in reductions}) != 1:
                all_peaks_join = False
                break
    check(
        "C2 the larger universe freezes every matcher trace and every branching source",
        edge_count == 12446 and peak_sources == 2140,
        f"traces={edge_count}, branching sources={peak_sources}",
    )
    check(
        "C3 every one-step peak in U_(5,4) reaches one common genuine normal form",
        all_peaks_join and bounded_normal_form.cache_info().currsize == 5358,
        f"cached targets={bounded_normal_form.cache_info().currsize}",
    )
    check(
        "C4 the independent commutative-polynomial evaluator is preserved by all 12,446 traces",
        all_steps_semantic,
    )

    x, a, b = Var("x"), Var("a"), Var("b")
    factored = mul(x, add(a, b))
    expanded = add(mul(x, a), mul(x, b))
    check(
        "C5 the historical inverse factoring edge and its distribution cycle remain absent",
        all(step.target != factored for step in one_step_reductions(expanded))
        and deterministic_normalization(factored)[1]
        == deterministic_normalization(expanded)[1],
    )

    a, b, c, d = map(Var, ("a", "b", "c", "d"))
    representatives_list: list[Term] = []
    for additive_factor in (Add(c, d), Add(d, c)):
        for factors in permutations((a, b, additive_factor)):
            representatives_list.append(Mul(Mul(factors[0], factors[1]), factors[2]))
            representatives_list.append(Mul(factors[0], Mul(factors[1], factors[2])))
    representatives = tuple(representatives_list)
    endpoint_panels = tuple(
        {
            (step.rule, ac_normalize(step.target))
            for step in one_step_reductions(representative)
        }
        for representative in representatives
    )
    check(
        "C6 a 24-representative permutation/bracketing panel is canonical-order equivariant",
        len(representatives) == 24
        and all(panel for panel in endpoint_panels)
        and len({ac_normalize(representative) for representative in representatives}) == 1
        and all(panel == endpoint_panels[0] for panel in endpoint_panels)
        and all(
            independent_polynomial(representative)
            == independent_polynomial(step.target)
            for representative in representatives
            for step in one_step_reductions(representative)
        ),
    )


def obstruction_and_formal_contracts() -> None:
    section("D. Exact modulo-coherence obstruction and formal trust surface")
    obstruction = coherent_completion_obstruction()
    check(
        "D1 the selected size-minimal erased peak is x+0 versus ADD commutativity",
        obstruction.source == Add(Var("x"), ZERO)
        and obstruction.rewrite_target == Var("x")
        and obstruction.equation_target == Add(ZERO, Var("x"))
        and obstruction.equation_then_rewrite_target == Var("x")
        and ac_equivalent(obstruction.source, obstruction.equation_target),
    )
    check(
        "D2 both representatives genuinely reduce to x while the proof-level equation edge is distinct",
        any(step.target == Var("x") for step in one_step_reductions(obstruction.source))
        and any(step.target == Var("x")
                for step in one_step_reductions(obstruction.equation_target))
        and obstruction.source != obstruction.equation_target,
    )
    first, middle, last = obstruction.commutativity_cycle
    check(
        "D3 literal schematic commutativity has the frozen two-edge swapped-instantiation cycle",
        first == last
        and first == Add(Var("x"), Var("y"))
        and middle == Add(Var("y"), Var("x"))
        and first != middle,
    )
    check(
        "D4 all three unmet coherent-theorem hypotheses are explicit and no finite basis is emitted",
        len(obstruction.failed_hypotheses) == 3
        and "square" in obstruction.failed_hypotheses[0]
        and "convergent oriented modulo polygraph" in obstruction.failed_hypotheses[1]
        and "S(E)" in obstruction.failed_hypotheses[2]
        and "Corollary 6.2.4" in obstruction.theorem
        and not hasattr(completion, "FINITE_SQUIER_BASIS")
        and not hasattr(completion, "squier_basis"),
    )

    python_source = (_REPO_ROOT / "apoly/ac_completion.py").read_text()
    lean_source = (_REPO_ROOT / "env-lean/EnvLean/ACCompletion.lean").read_text()
    work51_source = (_REPO_ROOT / "work-51.md").read_text()
    check(
        "D5 primary theorem numbers, journal DOI, and every mapped hypothesis are recorded in source",
        "Theorems 5.1.5, 5.2.3" in python_source
        and "Corollary 6.2.4" in python_source
        and "10.1016/j.jpaa.2022.107037" in python_source
        and "convergent oriented modulo polygraph" in python_source
        and "coherent extension" in python_source,
    )
    check(
        "D6 Lean states only the equation cycle and selected minimal peak, not convergence/FDT",
        "theorem eGen_not_wellFounded" in lean_source
        and "theorem addZero_primary_stepAC" in lean_source
        and "theorem addZero_after_equation_stepAC" in lean_source
        and "No local-confluence" in lean_source
        and "finite-derivation-type theorem is asserted" in lean_source,
    )
    check(
        "D7 the predecessor artifact still labels critical unification as a Work-52 obligation",
        "Work 52 may not treat them as occurrence-complete critical" in work51_source
        and "Confluence and FDT for this same small presentation remain Work 52" in work51_source,
    )

    run_checked(
        "D8 predecessor exp66 passes unchanged",
        [sys.executable, "-u", "experiments/exp66_ac_termination.py"],
        _REPO_ROOT,
        "31 PASS, 0 FAIL",
    )
    run_checked(
        "D9 focused ACCompletion Lean file compiles with no sorry",
        ["lake", "env", "lean", "EnvLean/ACCompletion.lean"],
        _REPO_ROOT / "env-lean",
    )
    run_checked(
        "D10 the full relevant Lean library build succeeds",
        ["lake", "build"],
        _REPO_ROOT / "env-lean",
        "Build completed successfully",
    )


def main() -> int:
    print("=" * 78)
    print("exp67 -- exact strict AC critical schemes and coherent-theorem obstruction")
    print("=" * 78)
    presentation_and_unification_contracts()
    occurrence_and_join_contracts()
    adversarial_bounded_controls()
    obstruction_and_formal_contracts()
    print()
    print("=" * 78)
    print(f"exp67 summary: {_PASS} PASS, 0 FAIL ({_PASS} checks, fail-fast)")
    print("All strict rewrite/rewrite schemes join; this is not the missing AC coherence data.")
    print("Scoped convergence and FDT stay OPEN at the exact x+0 rewrite/equation bridge.")
    print("=" * 78)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
