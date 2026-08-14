"""Exact Work-52 critical data for the four-rule presentation modulo AC.

This module deliberately separates two levels which are easy to conflate.

``strict_critical_schemes`` computes *rewrite/rewrite* critical schemes for the
fixed raw binary presentation of :mod:`apoly.ac_rewrite`.  It is symbolic and
finitary: it never enumerates a bounded universe of ground terms.  The
construction uses

* the one-layer AC extensions of Peterson--Stickel for every AC-rooted rule;
* every non-variable occurrence obtainable in a binary AC representative,
  represented by every nonempty operand submultiset; and
* a complete edge-cover construction for AC unification of the variable-
  disjoint linear terms which occur between the four left-hand sides.

For a flattened equation ``f(s_1,...,s_m) = f(t_1,...,t_n)`` with disjoint
linear variables, each atom of any common instance has one source argument on
each side.  Grouping atoms by that pair gives an edge of the complete bipartite
graph.  No argument may receive the empty AC product, so the used edges form an
edge cover.  Conversely every edge cover, with one fresh parameter per edge,
gives such a unifier.  Recursion below non-variable arguments supplies the
general first-order case needed here.  This is the coefficient-one special case
of Stickel's finite AC-unification construction, not an arity or term-depth
scan.

The strict schemes are not, by themselves, a coherent completion modulo the
*proofs* of the four AC equations.  Dupont--Malbos' coherent critical branching
lemma also requires rewrite/equation critical squares, and their coherent
completion theorem requires a convergent oriented modulo polygraph ``E`` and a
coherent extension ``S(E)``.  Work 51 supplies an undirected AC congruence, not
those data.  :func:`coherent_completion_obstruction` retains a size-minimal,
deterministically selected erased rewrite/equation peak (``x+0`` versus ADD
commutativity) and the literal two-cycle obtained by trying to orient schematic
commutativity.  Consequently this module does **not** claim convergence or
finite derivation type.

Primary sources used by Work 52:

* G. E. Peterson and M. E. Stickel, "Complete Sets of Reductions for Some
  Equational Theories", J. ACM 28(2), 233--264 (1981), Theorems 9.5 and 10.5,
  DOI 10.1145/322248.322251.
* M. E. Stickel, "A Complete Unification Algorithm for Associative-
  Commutative Functions", IJCAI 1975, pp. 71--76; and J. ACM 28(3), 423--434
  (1981), DOI 10.1145/322261.322262.
* B. Dupont and P. Malbos, "Coherent confluence modulo relations and double
  groupoids", J. Pure Appl. Algebra 226 (2022) 107037, Theorems 5.1.5, 5.2.3,
  6.2.2 and Corollary 6.2.4, DOI 10.1016/j.jpaa.2022.107037.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
from typing import Iterable, Iterator, Mapping, Sequence

from .ac_rewrite import (
    ONE,
    ZERO,
    Add,
    Mul,
    One,
    Reduction,
    Rule,
    Term,
    Var,
    Zero,
    ac_equivalent,
    ac_normalize,
    ac_operands,
    one_step_reductions,
    pretty,
    term_key,
    termination_weight,
)


ACConstructor = type[Add] | type[Mul]


def _require_term(term: Term, label: str = "term") -> None:
    if type(term) not in (Var, Zero, One, Add, Mul):
        raise TypeError(f"{label} must be a four-rule binary Term")


def _constructor(term: Term) -> ACConstructor | None:
    if isinstance(term, Add):
        return Add
    if isinstance(term, Mul):
        return Mul
    return None


def _compose(constructor: ACConstructor, operands: Iterable[Term]) -> Term:
    values = tuple(operands)
    if not values:
        raise ValueError("an AC semigroup has no empty operand family")
    if len(values) == 1:
        return ac_normalize(values[0])
    result = values[-1]
    for operand in reversed(values[:-1]):
        result = constructor(operand, result)
    return ac_normalize(result)


def variables(term: Term) -> frozenset[str]:
    """Return the variable names occurring in ``term``."""
    _require_term(term)
    if isinstance(term, Var):
        return frozenset((term.name,))
    if isinstance(term, (Zero, One)):
        return frozenset()
    return variables(term.left) | variables(term.right)


def variable_counts(term: Term) -> Counter[str]:
    """Return occurrence multiplicities of variables in ``term``."""
    _require_term(term)
    if isinstance(term, Var):
        return Counter((term.name,))
    if isinstance(term, (Zero, One)):
        return Counter()
    return variable_counts(term.left) + variable_counts(term.right)


def is_linear(term: Term) -> bool:
    """Whether every variable occurs at most once."""
    return all(count == 1 for count in variable_counts(term).values())


def _occurs(name: str, term: Term) -> bool:
    return name in variables(term)


def apply_substitution(term: Term, substitution: Mapping[str, Term]) -> Term:
    """Apply a simultaneous substitution recursively and AC-normalize.

    Substitution ranges may themselves mention domain variables.  They are
    chased transitively; cyclic mappings are rejected instead of being silently
    truncated.
    """
    _require_term(term)
    for name, value in substitution.items():
        if not isinstance(name, str) or not name:
            raise ValueError("substitution domains must be nonempty names")
        _require_term(value, f"substitution value for {name!r}")

    def visit(current: Term, active: frozenset[str]) -> Term:
        if isinstance(current, Var) and current.name in substitution:
            if current.name in active:
                raise ValueError("cyclic substitution")
            return visit(substitution[current.name], active | {current.name})
        if isinstance(current, (Var, Zero, One)):
            return current
        constructor = Add if isinstance(current, Add) else Mul
        return ac_normalize(constructor(
            visit(current.left, active), visit(current.right, active)
        ))

    return visit(term, frozenset())


def rename_variables(term: Term, renaming: Mapping[str, str]) -> Term:
    """Capture-free variable renaming on the raw binary syntax."""
    if isinstance(term, Var):
        return Var(renaming.get(term.name, term.name))
    if isinstance(term, (Zero, One)):
        return term
    constructor = Add if isinstance(term, Add) else Mul
    return ac_normalize(constructor(
        rename_variables(term.left, renaming),
        rename_variables(term.right, renaming),
    ))


@dataclass(frozen=True, slots=True)
class ACSubstitution:
    """A deterministic finite AC unifier on a fixed domain."""

    bindings: tuple[tuple[str, Term], ...]

    def __post_init__(self) -> None:
        if type(self.bindings) is not tuple:
            raise TypeError("substitution bindings must be a tuple")
        for binding in self.bindings:
            if type(binding) is not tuple or len(binding) != 2:
                raise TypeError("each substitution binding must be a name/term pair")
            name, value = binding
            if not isinstance(name, str) or not name:
                raise ValueError("substitution domains must be nonempty names")
            _require_term(value, f"binding for {name!r}")
        names = tuple(name for name, _ in self.bindings)
        if len(set(names)) != len(names):
            raise ValueError("substitution domains must be distinct")
        if tuple(sorted(names)) != names:
            raise ValueError("substitution bindings must be domain-sorted")
        mapping = dict(self.bindings)
        for name in names:
            # Reject direct and indirect cycles at the trust boundary rather
            # than waiting for a later call to ``apply`` to discover them.
            apply_substitution(Var(name), mapping)

    def as_dict(self) -> dict[str, Term]:
        return dict(self.bindings)

    def apply(self, term: Term) -> Term:
        return apply_substitution(term, self.as_dict())

    def pretty(self) -> str:
        return "{" + ", ".join(
            f"{name}:={pretty(value)}" for name, value in self.bindings
        ) + "}"


class LinearACUnificationError(ValueError):
    """The Work-52 solver was asked for an input outside its proved cut."""


def _edge_covers(left_size: int, right_size: int) -> Iterator[tuple[tuple[int, int], ...]]:
    """All simple bipartite edge covers, in deterministic cardinality order."""
    if left_size <= 0 or right_size <= 0:
        return
    edges = tuple(
        (left, right)
        for left in range(left_size)
        for right in range(right_size)
    )
    minimum = max(left_size, right_size)
    for size in range(minimum, len(edges) + 1):
        for selected in combinations(edges, size):
            if ({left for left, _ in selected} == set(range(left_size))
                    and {right for _, right in selected} == set(range(right_size))):
                yield selected


def _cancel_common(
    left: Sequence[Term], right: Sequence[Term]
) -> tuple[tuple[Term, ...], tuple[Term, ...]]:
    """Cancel literally common AC operands in the free AC semigroup."""
    remaining = list(right)
    kept: list[Term] = []
    for item in left:
        try:
            index = remaining.index(item)
        except ValueError:
            kept.append(item)
        else:
            remaining.pop(index)
    return tuple(kept), tuple(remaining)


def _subst_key(substitution: ACSubstitution) -> tuple:
    return tuple((name, term_key(value)) for name, value in substitution.bindings)


def _standardize_solution(
    domains: Sequence[str], substitution: Mapping[str, Term]
) -> ACSubstitution:
    """Resolve a solution and alpha-standardize its residual parameters."""
    resolved = {
        name: apply_substitution(Var(name), substitution)
        for name in domains
    }
    parameter_names: dict[str, str] = {}
    reserved_names = set(domains)
    next_parameter = 0

    def standardize(term: Term) -> Term:
        nonlocal next_parameter
        if isinstance(term, Var):
            if term.name not in parameter_names:
                while True:
                    candidate = f"_p{next_parameter}"
                    next_parameter += 1
                    if candidate not in reserved_names:
                        break
                parameter_names[term.name] = candidate
                reserved_names.add(candidate)
            return Var(parameter_names[term.name])
        if isinstance(term, (Zero, One)):
            return term
        constructor = Add if isinstance(term, Add) else Mul
        # AC-normalization after recursively assigning names makes the result
        # independent of the solver's fresh-variable spelling.
        return ac_normalize(constructor(
            standardize(term.left), standardize(term.right)
        ))

    return ACSubstitution(tuple(
        (name, standardize(resolved[name])) for name in sorted(domains)
    ))


def linear_ac_unifiers(left: Term, right: Term) -> tuple[ACSubstitution, ...]:
    """Return a finite complete set of AC unifiers for the Work-52 input cut.

    The two inputs must be linear and have disjoint variable sets.  Those are
    exactly the hypotheses obtained after renaming apart a rule left-hand side
    and a non-variable occurrence in another left-hand side.  Unsupported
    nonlinear or non-disjoint calls fail explicitly; they are never treated as
    having no unifier.
    """
    _require_term(left, "left unification input")
    _require_term(right, "right unification input")
    left = ac_normalize(left)
    right = ac_normalize(right)
    if not is_linear(left) or not is_linear(right):
        raise LinearACUnificationError("the complete solver requires linear inputs")
    if variables(left) & variables(right):
        raise LinearACUnificationError(
            "critical inputs must first be renamed to disjoint variables"
        )

    domains = tuple(sorted(variables(left) | variables(right)))
    used_names = set(domains)

    def fresh(counter: int) -> tuple[Var, int]:
        while True:
            name = f"__edge{counter}"
            counter += 1
            if name not in used_names:
                return Var(name), counter

    solutions: dict[tuple, ACSubstitution] = {}
    # A state is (pending equations, solved substitution, next fresh index).
    agenda: list[tuple[tuple[tuple[Term, Term], ...], dict[str, Term], int]] = [
        (((left, right),), {}, 0)
    ]
    seen: set[tuple] = set()

    while agenda:
        equations, substitution, counter = agenda.pop()
        normalized_equations: list[tuple[Term, Term]] = []
        failed = False
        for source, target in equations:
            try:
                source = apply_substitution(source, substitution)
                target = apply_substitution(target, substitution)
            except ValueError:
                failed = True
                break
            if source != target:
                normalized_equations.append((source, target))
        if failed:
            continue
        if not normalized_equations:
            solution = _standardize_solution(domains, substitution)
            if not ac_equivalent(solution.apply(left), solution.apply(right)):
                raise AssertionError("internal error: unsound AC unifier")
            solutions[_subst_key(solution)] = solution
            continue

        # Sorting makes the search independent of stack history and exposes
        # duplicate recursive states generated by symmetric edge covers.
        normalized_equations.sort(key=lambda pair: (term_key(pair[0]), term_key(pair[1])))
        state_key = (
            tuple((term_key(a), term_key(b)) for a, b in normalized_equations),
            tuple(sorted((name, term_key(apply_substitution(value, substitution)))
                         for name, value in substitution.items())),
        )
        if state_key in seen:
            continue
        seen.add(state_key)

        source, target = normalized_equations[0]
        rest = tuple(normalized_equations[1:])
        if isinstance(source, Var) or isinstance(target, Var):
            if not isinstance(source, Var):
                source, target = target, source
            if _occurs(source.name, target):
                continue
            extension = {source.name: target}
            next_substitution = {
                name: apply_substitution(value, extension)
                for name, value in substitution.items()
                if name != source.name
            }
            next_substitution[source.name] = target
            agenda.append((rest, next_substitution, counter))
            continue

        source_constructor = _constructor(source)
        target_constructor = _constructor(target)
        if source_constructor is None or source_constructor is not target_constructor:
            # Distinct constants, or distinct free heads, do not unify modulo AC.
            continue

        left_operands, right_operands = _cancel_common(
            ac_operands(source, source_constructor),
            ac_operands(target, target_constructor),
        )
        if not left_operands and not right_operands:
            agenda.append((rest, substitution, counter))
            continue
        if not left_operands or not right_operands:
            # There is no empty ADD/MUL term in the explicit AC semigroup.
            continue

        for cover in _edge_covers(len(left_operands), len(right_operands)):
            edge_parameters: list[Var] = []
            next_counter = counter
            for _ in cover:
                parameter, next_counter = fresh(next_counter)
                edge_parameters.append(parameter)
            new_equations = list(rest)
            for index, operand in enumerate(left_operands):
                incident = tuple(
                    edge_parameters[position]
                    for position, (left_index, _) in enumerate(cover)
                    if left_index == index
                )
                new_equations.append((
                    operand, _compose(source_constructor, incident)
                ))
            for index, operand in enumerate(right_operands):
                incident = tuple(
                    edge_parameters[position]
                    for position, (_, right_index) in enumerate(cover)
                    if right_index == index
                )
                new_equations.append((
                    operand, _compose(source_constructor, incident)
                ))
            agenda.append((tuple(new_equations), dict(substitution), next_counter))

    return tuple(sorted(solutions.values(), key=_subst_key))


@dataclass(frozen=True, slots=True)
class PatternRule:
    """One base rule or its single Peterson--Stickel AC extension."""

    name: str
    base_rule: Rule
    lhs: Term
    rhs: Term
    extended: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name:
            raise ValueError("a pattern rule needs a name")
        if not isinstance(self.base_rule, Rule):
            raise TypeError("a pattern rule needs one of the four base rules")
        if type(self.extended) is not bool:
            raise TypeError("the extension marker must be Boolean")
        _require_term(self.lhs, "rule left-hand side")
        _require_term(self.rhs, "rule right-hand side")
        if not is_linear(self.lhs):
            raise ValueError("the fixed critical left-hand sides must be linear")
        if not variables(self.rhs) <= variables(self.lhs):
            raise ValueError("a rule right-hand side introduced a new variable")


def _base_rules() -> tuple[PatternRule, ...]:
    x, y, z = Var("x"), Var("y"), Var("z")
    return (
        PatternRule("AZ", Rule.ADD_ZERO, Add(x, ZERO), x),
        PatternRule("MO", Rule.MUL_ONE, Mul(x, ONE), x),
        PatternRule("MZ", Rule.MUL_ZERO, Mul(x, ZERO), ZERO),
        PatternRule(
            "D", Rule.DISTRIBUTE,
            Mul(x, Add(y, z)), Add(Mul(x, y), Mul(x, z)),
        ),
    )


BASE_PATTERN_RULES = _base_rules()


def _extend_rule(rule: PatternRule) -> PatternRule:
    constructor = _constructor(rule.lhs)
    if constructor is None:
        raise ValueError("Peterson--Stickel extension needs an AC-rooted lhs")
    context = Var("ctx")
    return PatternRule(
        f"{rule.name}+{constructor.__name__.upper()}-CTX",
        rule.base_rule,
        constructor(rule.lhs, context),
        constructor(rule.rhs, context),
        True,
    )


EXTENDED_PATTERN_RULES = tuple(_extend_rule(rule) for rule in BASE_PATTERN_RULES)
CRITICAL_PATTERN_RULES = BASE_PATTERN_RULES + EXTENDED_PATTERN_RULES


def renamed_rule(rule: PatternRule, prefix: str) -> PatternRule:
    if not isinstance(prefix, str) or not prefix:
        raise ValueError("a nonempty renaming prefix is required")
    renaming = {name: f"{prefix}{name}" for name in variables(rule.lhs)}
    return PatternRule(
        rule.name, rule.base_rule,
        rename_variables(rule.lhs, renaming),
        rename_variables(rule.rhs, renaming),
        rule.extended,
    )


@dataclass(frozen=True, slots=True)
class ACFrame:
    constructor: ACConstructor
    siblings: tuple[Term, ...]

    def __post_init__(self) -> None:
        if self.constructor not in (Add, Mul):
            raise TypeError("an occurrence frame needs ADD or MUL")
        if type(self.siblings) is not tuple:
            raise TypeError("occurrence-frame siblings must be a tuple")
        if not self.siblings:
            raise ValueError("a nontrivial AC frame needs at least one sibling")
        for sibling in self.siblings:
            _require_term(sibling, "frame sibling")


@dataclass(frozen=True, slots=True)
class ACCriticalOccurrence:
    """A non-variable focus and its AC one-hole context."""

    focus: Term
    frames: tuple[ACFrame, ...]
    label: str

    def __post_init__(self) -> None:
        _require_term(self.focus, "occurrence focus")
        if type(self.frames) is not tuple or any(
            type(frame) is not ACFrame for frame in self.frames
        ):
            raise TypeError("occurrence frames must be a tuple of ACFrame values")
        if not isinstance(self.label, str) or not self.label:
            raise ValueError("an occurrence needs a nonempty label")

    def plug(self, term: Term) -> Term:
        _require_term(term, "plugged term")
        result = ac_normalize(term)
        for frame in self.frames:
            result = _compose(frame.constructor, (result,) + frame.siblings)
        return result


def _occurrence_key(occurrence: ACCriticalOccurrence) -> tuple:
    return (
        term_key(ac_normalize(occurrence.focus)),
        tuple(
            (frame.constructor.__name__, tuple(map(term_key, frame.siblings)))
            for frame in occurrence.frames
        ),
    )


def ac_critical_occurrences(term: Term) -> tuple[ACCriticalOccurrence, ...]:
    """Enumerate every non-variable binary occurrence modulo explicit AC.

    At an AC node, a binary representative can expose precisely an operand
    submultiset as one child.  All subsets of cardinality at least two are
    therefore included in addition to recursive singleton occurrences.  This
    is finite in the pattern size and covers nested AC nodes, alternative
    bracketings, and later substitutions which identify operands.
    """
    _require_term(term)
    term = ac_normalize(term)
    found: dict[tuple, ACCriticalOccurrence] = {}

    def visit(current: Term, frames: tuple[ACFrame, ...], label: str) -> None:
        current = ac_normalize(current)
        if isinstance(current, Var):
            return
        occurrence = ACCriticalOccurrence(current, frames, label)
        found.setdefault(_occurrence_key(occurrence), occurrence)
        constructor = _constructor(current)
        if constructor is None:
            return
        operands = ac_operands(current, constructor)
        indices = tuple(range(len(operands)))
        for size in range(2, len(operands)):
            for selected in combinations(indices, size):
                selected_set = set(selected)
                focus = _compose(constructor, (operands[i] for i in selected))
                siblings = tuple(
                    operands[i] for i in indices if i not in selected_set
                )
                subset_label = ",".join(map(str, selected))
                nested = ACCriticalOccurrence(
                    focus,
                    (ACFrame(constructor, siblings),) + frames,
                    f"{label}/{constructor.__name__.lower()}{{{subset_label}}}",
                )
                found.setdefault(_occurrence_key(nested), nested)
        for index, operand in enumerate(operands):
            siblings = tuple(
                operands[other] for other in indices if other != index
            )
            visit(
                operand,
                (ACFrame(constructor, siblings),) + frames,
                f"{label}/{constructor.__name__.lower()}[{index}]",
            )

    visit(term, (), "root")
    return tuple(sorted(found.values(), key=_occurrence_key))


@dataclass(frozen=True, slots=True)
class CriticalOrigin:
    """One ordered rule/occurrence/unifier origin before endpoint deduplication."""

    outer_rule: str
    inner_rule: str
    occurrence: str
    unifier: ACSubstitution

    def __post_init__(self) -> None:
        for value, label in (
            (self.outer_rule, "outer rule"),
            (self.inner_rule, "inner rule"),
            (self.occurrence, "occurrence"),
        ):
            if not isinstance(value, str) or not value:
                raise ValueError(f"critical-origin {label} must be nonempty")
        if type(self.unifier) is not ACSubstitution:
            raise TypeError("a critical origin needs an ACSubstitution")


@dataclass(frozen=True, slots=True)
class CriticalScheme:
    """One symbolic strict rewrite/rewrite critical branching modulo AC."""

    outer_rule: str
    inner_rule: str
    occurrence: str
    source: Term
    outer_target: Term
    inner_target: Term
    unifier: ACSubstitution
    origins: tuple[CriticalOrigin, ...] = ()

    def __post_init__(self) -> None:
        for value, label in (
            (self.outer_rule, "outer rule"),
            (self.inner_rule, "inner rule"),
            (self.occurrence, "occurrence"),
        ):
            if not isinstance(value, str) or not value:
                raise ValueError(f"critical-scheme {label} must be nonempty")
        if type(self.unifier) is not ACSubstitution:
            raise TypeError("a critical scheme needs an ACSubstitution")
        _require_term(self.source, "critical source")
        _require_term(self.outer_target, "outer critical target")
        _require_term(self.inner_target, "inner critical target")
        if type(self.origins) is not tuple or any(
            type(origin) is not CriticalOrigin for origin in self.origins
        ):
            raise TypeError("scheme origins must be a tuple of CriticalOrigin values")
        if not self.origins:
            object.__setattr__(self, "origins", (
                CriticalOrigin(
                    self.outer_rule, self.inner_rule, self.occurrence, self.unifier
                ),
            ))

    @property
    def provenance_count(self) -> int:
        return len(self.origins)

    @property
    def trivial(self) -> bool:
        return ac_equivalent(self.outer_target, self.inner_target)


def _shape(term: Term) -> tuple:
    if isinstance(term, Var):
        return ("v",)
    if isinstance(term, Zero):
        return ("0",)
    if isinstance(term, One):
        return ("1",)
    constructor = Add if isinstance(term, Add) else Mul
    children = sorted((_shape(child) for child in ac_operands(term, constructor)))
    return ("+" if constructor is Add else "*", tuple(children))


def _scheme_shape(scheme: CriticalScheme) -> tuple:
    endpoints = sorted((_shape(scheme.outer_target), _shape(scheme.inner_target)))
    return (_shape(scheme.source), tuple(endpoints))


def _match_alpha(
    left: Term,
    right: Term,
    forward: Mapping[str, str] | None = None,
    backward: Mapping[str, str] | None = None,
) -> Iterator[tuple[dict[str, str], dict[str, str]]]:
    """All variable bijections witnessing AC/alpha equality of two terms."""
    left = ac_normalize(left)
    right = ac_normalize(right)
    forward_dict = dict(forward or {})
    backward_dict = dict(backward or {})
    if isinstance(left, Var):
        if not isinstance(right, Var):
            return
        known = forward_dict.get(left.name)
        reverse = backward_dict.get(right.name)
        if (known is not None and known != right.name) or (
            reverse is not None and reverse != left.name
        ):
            return
        forward_dict[left.name] = right.name
        backward_dict[right.name] = left.name
        yield forward_dict, backward_dict
        return
    if isinstance(left, (Zero, One)):
        if type(left) is type(right):
            yield forward_dict, backward_dict
        return
    constructor = _constructor(left)
    if constructor is None or constructor is not _constructor(right):
        return
    left_operands = ac_operands(left, constructor)
    right_operands = ac_operands(right, constructor)
    if len(left_operands) != len(right_operands):
        return

    # Match rigid operands first; this prunes the AC permutation search before
    # unconstrained variables are considered.
    order = sorted(
        range(len(left_operands)),
        key=lambda i: (isinstance(left_operands[i], Var), _shape(left_operands[i])),
    )

    def assign(
        position: int,
        remaining: tuple[int, ...],
        current_forward: dict[str, str],
        current_backward: dict[str, str],
    ) -> Iterator[tuple[dict[str, str], dict[str, str]]]:
        if position == len(order):
            yield current_forward, current_backward
            return
        item = left_operands[order[position]]
        candidates = sorted(
            remaining,
            key=lambda j: (_shape(right_operands[j]), term_key(right_operands[j])),
        )
        for candidate in candidates:
            if _shape(item) != _shape(right_operands[candidate]):
                continue
            next_remaining = tuple(j for j in remaining if j != candidate)
            for next_forward, next_backward in _match_alpha(
                item, right_operands[candidate], current_forward, current_backward
            ):
                yield from assign(
                    position + 1, next_remaining, next_forward, next_backward
                )

    yield from assign(
        0, tuple(range(len(right_operands))), forward_dict, backward_dict
    )


def alpha_ac_equivalent_schemes(left: CriticalScheme, right: CriticalScheme) -> bool:
    """Exact scheme equality up to AC, variable renaming, and branch exchange."""
    if _scheme_shape(left) != _scheme_shape(right):
        return False
    for forward, backward in _match_alpha(left.source, right.source):
        for first, second in (
            (right.outer_target, right.inner_target),
            (right.inner_target, right.outer_target),
        ):
            for next_forward, next_backward in _match_alpha(
                left.outer_target, first, forward, backward
            ):
                if any(_match_alpha(
                    left.inner_target, second, next_forward, next_backward
                )):
                    return True
    return False


def strict_critical_origins() -> tuple[CriticalScheme, ...]:
    """Enumerate every ordered strict rule/occurrence/unifier origin."""
    origins: list[CriticalScheme] = []
    for outer_index, outer_generic in enumerate(CRITICAL_PATTERN_RULES):
        outer = renamed_rule(outer_generic, f"o{outer_index}_")
        for inner_index, inner_generic in enumerate(CRITICAL_PATTERN_RULES):
            inner = renamed_rule(inner_generic, f"i{inner_index}_")
            for occurrence in ac_critical_occurrences(outer.lhs):
                unifiers = linear_ac_unifiers(occurrence.focus, inner.lhs)
                for unifier in unifiers:
                    source = unifier.apply(outer.lhs)
                    outer_target = unifier.apply(outer.rhs)
                    inner_target = unifier.apply(occurrence.plug(inner.rhs))
                    if not ac_equivalent(source, unifier.apply(
                        occurrence.plug(inner.lhs)
                    )):
                        raise AssertionError("critical source does not close modulo AC")
                    origins.append(CriticalScheme(
                        outer_generic.name,
                        inner_generic.name,
                        occurrence.label,
                        source,
                        outer_target,
                        inner_target,
                        unifier,
                    ))
    return tuple(origins)


def replay_critical_origin(origin: CriticalOrigin) -> CriticalScheme:
    """Reconstruct and validate one retained ordered critical origin.

    The rule names, renamed-apart occurrence, and standardized unifier are all
    replayed from the fixed eight-pattern presentation.  Both branches must
    also occur as genuine endpoints of the Work-51 one-step relation.  This
    makes provenance retained during endpoint deduplication executable rather
    than merely descriptive.
    """
    if type(origin) is not CriticalOrigin:
        raise TypeError("expected a CriticalOrigin")
    indexed_rules = {
        rule.name: (index, rule)
        for index, rule in enumerate(CRITICAL_PATTERN_RULES)
    }
    try:
        outer_index, outer_generic = indexed_rules[origin.outer_rule]
        inner_index, inner_generic = indexed_rules[origin.inner_rule]
    except KeyError as error:
        raise ValueError("critical origin names an unknown pattern rule") from error

    outer = renamed_rule(outer_generic, f"o{outer_index}_")
    inner = renamed_rule(inner_generic, f"i{inner_index}_")
    occurrences = tuple(
        occurrence
        for occurrence in ac_critical_occurrences(outer.lhs)
        if occurrence.label == origin.occurrence
    )
    if len(occurrences) != 1:
        raise ValueError("critical origin names no unique occurrence")
    occurrence = occurrences[0]
    if origin.unifier not in linear_ac_unifiers(occurrence.focus, inner.lhs):
        raise ValueError("critical origin does not retain a unifier for its overlap")

    source = origin.unifier.apply(outer.lhs)
    overlap_source = origin.unifier.apply(occurrence.plug(inner.lhs))
    if not ac_equivalent(source, overlap_source):
        raise ValueError("critical origin source does not close modulo AC")
    outer_target = origin.unifier.apply(outer.rhs)
    inner_target = origin.unifier.apply(occurrence.plug(inner.rhs))
    reductions = one_step_reductions(source)
    if not any(
        step.rule is outer_generic.base_rule
        and ac_equivalent(step.target, outer_target)
        for step in reductions
    ):
        raise ValueError("critical origin outer branch is not a genuine one-step endpoint")
    if not any(
        step.rule is inner_generic.base_rule
        and ac_equivalent(step.target, inner_target)
        for step in reductions
    ):
        raise ValueError("critical origin inner branch is not a genuine one-step endpoint")
    return CriticalScheme(
        origin.outer_rule,
        origin.inner_rule,
        origin.occurrence,
        source,
        outer_target,
        inner_target,
        origin.unifier,
        (origin,),
    )


def strict_critical_schemes() -> tuple[CriticalScheme, ...]:
    """Compute and alpha/AC-deduplicate all strict endpoint schemes.

    The result includes trivial schemes: removing them would hide identical-
    operand and same-rule occurrences that are part of occurrence completeness.
    Every ordered rule/occurrence/unifier record remains available in
    ``origins``; deduplication only chooses one endpoint diagram for origins
    related by alpha-renaming, AC, and exchange of the two branches.
    """
    representatives: list[CriticalScheme] = []
    by_shape: dict[tuple, list[int]] = defaultdict(list)

    for candidate in strict_critical_origins():
        shape = _scheme_shape(candidate)
        duplicate: int | None = None
        for representative_index in by_shape[shape]:
            if alpha_ac_equivalent_schemes(
                candidate, representatives[representative_index]
            ):
                duplicate = representative_index
                break
        if duplicate is None:
            by_shape[shape].append(len(representatives))
            representatives.append(candidate)
        else:
            previous = representatives[duplicate]
            representatives[duplicate] = CriticalScheme(
                previous.outer_rule,
                previous.inner_rule,
                previous.occurrence,
                previous.source,
                previous.outer_target,
                previous.inner_target,
                previous.unifier,
                previous.origins + candidate.origins,
            )

    return tuple(representatives)


@dataclass(frozen=True, slots=True)
class JoinCertificate:
    scheme_index: int
    left_path: tuple[Reduction, ...]
    right_path: tuple[Reduction, ...]
    common_target: Term

    def __post_init__(self) -> None:
        if type(self.scheme_index) is not int or self.scheme_index < 0:
            raise ValueError("a join certificate needs a nonnegative scheme index")
        for path, label in ((self.left_path, "left"), (self.right_path, "right")):
            if type(path) is not tuple or any(type(step) is not Reduction for step in path):
                raise TypeError(f"the {label} join path must be a tuple of Reductions")
        _require_term(self.common_target, "join common target")


@dataclass(frozen=True, slots=True)
class UnjoinableCriticalScheme:
    scheme_index: int
    source: Term
    left_normal_form: Term
    right_normal_form: Term

    def __post_init__(self) -> None:
        if type(self.scheme_index) is not int or self.scheme_index < 0:
            raise ValueError("an obstruction needs a nonnegative scheme index")
        _require_term(self.source, "unjoinable source")
        _require_term(self.left_normal_form, "left normal form")
        _require_term(self.right_normal_form, "right normal form")


def deterministic_normalization(term: Term) -> tuple[tuple[Reduction, ...], Term]:
    """Follow a deterministic genuine four-rule path to an irreducible term.

    This loop has no numerical search bound.  Every chosen reduction is checked
    to decrease Work 51's global weight, so the loop terminates on all inputs.
    """
    current = ac_normalize(term)
    path: list[Reduction] = []
    while True:
        reductions = one_step_reductions(current)
        if not reductions:
            return tuple(path), current
        step = min(
            reductions,
            key=lambda reduction: (
                reduction.rule.value, reduction.witness, term_key(reduction.target)
            ),
        )
        if step.source != current:
            raise AssertionError("normalizer returned a step from the wrong source")
        if termination_weight(step.target) >= termination_weight(current):
            raise AssertionError("normalization step did not decrease Work-51 weight")
        path.append(step)
        current = step.target


def validate_join_certificate(
    scheme: CriticalScheme,
    certificate: JoinCertificate,
    expected_index: int | None = None,
) -> bool:
    """Replay a deterministic join certificate against the Work-51 relation.

    Validation is exact: every recorded reduction, including its matcher
    witness, must be emitted from the preceding source; both paths must end at
    the stored normalized irreducible target; and every step must strictly
    decrease the global termination weight.  Malformed certificates raise
    instead of being treated as evidence.
    """
    if type(scheme) is not CriticalScheme:
        raise TypeError("expected a CriticalScheme")
    if type(certificate) is not JoinCertificate:
        raise TypeError("expected a JoinCertificate")
    if expected_index is not None:
        if type(expected_index) is not int or expected_index < 0:
            raise ValueError("expected_index must be a nonnegative integer")
        if certificate.scheme_index != expected_index:
            raise ValueError("join certificate has the wrong scheme index")
    common_target = ac_normalize(certificate.common_target)
    if certificate.common_target != common_target:
        raise ValueError("join certificate common target is not AC-normalized")

    for start, path in (
        (ac_normalize(scheme.outer_target), certificate.left_path),
        (ac_normalize(scheme.inner_target), certificate.right_path),
    ):
        current = start
        for step in path:
            if step.source != current:
                raise ValueError("join path has a disconnected source")
            if step not in one_step_reductions(current):
                raise ValueError("join path contains a non-replayable reduction")
            if termination_weight(step.target) >= termination_weight(current):
                raise ValueError("join path contains a nondecreasing reduction")
            current = step.target
        if current != common_target:
            raise ValueError("join path does not end at the stored common target")
    if one_step_reductions(common_target):
        raise ValueError("join certificate common target is not irreducible")
    return True


def join_strict_schemes(
    schemes: Sequence[CriticalScheme] | None = None,
) -> tuple[tuple[JoinCertificate, ...], UnjoinableCriticalScheme | None]:
    """Join every strict scheme, or return the first deterministic obstruction."""
    selected = tuple(strict_critical_schemes() if schemes is None else schemes)
    certificates: list[JoinCertificate] = []
    for index, scheme in enumerate(selected):
        left_path, left_normal = deterministic_normalization(scheme.outer_target)
        right_path, right_normal = deterministic_normalization(scheme.inner_target)
        if not ac_equivalent(left_normal, right_normal):
            return tuple(certificates), UnjoinableCriticalScheme(
                index, scheme.source, left_normal, right_normal
            )
        certificate = JoinCertificate(
            index, left_path, right_path, ac_normalize(left_normal)
        )
        validate_join_certificate(scheme, certificate, index)
        certificates.append(certificate)
    return tuple(certificates), None


@dataclass(frozen=True, slots=True)
class ModuloCoherenceObstruction:
    """The exact missing bridge from AC-class joins to coherent completion."""

    source: Term
    rewrite_target: Term
    equation_target: Term
    equation_then_rewrite_target: Term
    commutativity_cycle: tuple[Term, Term, Term]
    failed_hypotheses: tuple[str, ...]
    theorem: str


def coherent_completion_obstruction() -> ModuloCoherenceObstruction:
    """Return a selected size-minimal modulo-AC obstruction retained by Work 52.

    ``x+0`` has a root ``AZ`` reduction and an ADD-commutativity equation edge.
    The AC-class critical inventory identifies the two sources, thereby erasing
    the square between those *paths*.  Corollary 6.2.4 cannot restore that data:
    its hypotheses already demand convergent ``E`` and its Squier extension
    explicitly includes a coherent extension ``S(E)``.  Neither exists in the
    Work-51 artifact.  The displayed two-cycle shows why merely declaring the
    schematic commutativity equation to be a directed rule does not fill the
    gap.
    """
    x, y = Var("x"), Var("y")
    source = Add(x, ZERO)
    equation_target = Add(ZERO, x)
    cycle_start = Add(x, y)
    cycle_middle = Add(y, x)
    return ModuloCoherenceObstruction(
        source=source,
        rewrite_target=x,
        equation_target=equation_target,
        equation_then_rewrite_target=x,
        commutativity_cycle=(cycle_start, cycle_middle, cycle_start),
        failed_hypotheses=(
            "The strict AC-class inventory has no proof-level (AZ, add-comm) square for x+0.",
            "Work 51's AC is a symmetric congruence, not the convergent oriented modulo polygraph E required by diconvergence.",
            "No coherent extension S(E) for the ADD/MUL associativity and commutativity proofs has been constructed.",
        ),
        theorem=(
            "Dupont--Malbos (2022), Corollary 6.2.4, together with "
            "Theorems 5.1.5, 5.2.3 and 6.2.2"
        ),
    )


__all__ = [
    "ACSubstitution", "LinearACUnificationError", "variables",
    "variable_counts", "is_linear", "apply_substitution", "rename_variables",
    "linear_ac_unifiers", "PatternRule", "BASE_PATTERN_RULES",
    "EXTENDED_PATTERN_RULES", "CRITICAL_PATTERN_RULES", "renamed_rule",
    "ACFrame", "ACCriticalOccurrence", "ac_critical_occurrences",
    "CriticalOrigin", "CriticalScheme", "alpha_ac_equivalent_schemes",
    "strict_critical_origins", "replay_critical_origin",
    "strict_critical_schemes", "JoinCertificate",
    "UnjoinableCriticalScheme",
    "deterministic_normalization", "validate_join_certificate",
    "join_strict_schemes",
    "ModuloCoherenceObstruction", "coherent_completion_obstruction",
]
