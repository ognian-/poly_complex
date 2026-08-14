"""The terminating four-rule binary semiring presentation modulo AC.

This module is the deliberately small Work-51 rewrite object.  Its raw terms
have two nullary constants, variables, and *binary* ``ADD``/``MUL`` nodes.
The equations used modulo rewriting are exactly associativity and
commutativity for each binary constructor::

    (a + b) + c = a + (b + c)       a + b = b + a
    (a * b) * c = a * (b * c)       a * b = b * a

They are equations, not oriented rewrite rules.  The four oriented rules are
exactly::

    x + 0       -> x                 (add-zero)
    x * 1       -> x                 (mul-one)
    x * 0       -> 0                 (mul-zero)
    x * (y + z) -> x*y + x*z         (distribute)

All rules are closed under arbitrary binary contexts and are applied modulo
the displayed AC equations.  There is no negation, copying, constant folding,
factoring/collection, or associativity orientation here; in particular this
is strictly smaller than ``EnvLean.Termination.RewriteO``.

Termination uses the natural-number polynomial interpretation

``W(variable) = W(0) = W(1) = 2``
``W(a+b) = W(a) + W(b) + 1``
``W(a*b) = W(a) * W(b)``.

Both operations interpreting ``ADD`` and ``MUL`` are associative and
commutative, so ``W`` is invariant under the explicit AC congruence.  Every
term has weight at least two, both operations are strictly monotone in every
argument on that domain, and the four root drops are respectively

``3``, ``W(x)``, ``2*W(x)-2``, and ``W(x)-1``.

Thus every contextual step modulo AC strictly decreases ``W`` and the full
unrestricted four-rule relation is well-founded.  The companion Lean file
``EnvLean/ACRewrite.lean`` checks this argument.  The bounded enumeration and
cycle scan below are independent negative controls, not the termination proof.
Nothing in this module claims confluence, critical-pair completeness, coherent
completion, or finite derivation type; those are Work 52 obligations.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
from itertools import combinations
from typing import Iterable, Mapping, Sequence


class Term:
    """Base class for the finite-signature binary term syntax."""


@dataclass(frozen=True, slots=True)
class Var(Term):
    name: str

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name:
            raise ValueError("a variable name must be a nonempty string")


@dataclass(frozen=True, slots=True)
class Zero(Term):
    pass


@dataclass(frozen=True, slots=True)
class One(Term):
    pass


def _require_term(value: Term, field: str = "operand") -> None:
    if type(value) not in (Var, Zero, One, Add, Mul):
        raise TypeError(f"{field} must be a four-rule binary Term")


@dataclass(frozen=True, slots=True)
class Add(Term):
    left: Term
    right: Term

    def __post_init__(self) -> None:
        _require_term(self.left, "left ADD operand")
        _require_term(self.right, "right ADD operand")


@dataclass(frozen=True, slots=True)
class Mul(Term):
    left: Term
    right: Term

    def __post_init__(self) -> None:
        _require_term(self.left, "left MUL operand")
        _require_term(self.right, "right MUL operand")


ZERO = Zero()
ONE = One()


AC_EQUATIONS = (
    "add-assoc: (a+b)+c = a+(b+c)",
    "add-comm: a+b = b+a",
    "mul-assoc: (a*b)*c = a*(b*c)",
    "mul-comm: a*b = b*a",
)


class Rule(str, Enum):
    ADD_ZERO = "add-zero"
    MUL_ONE = "mul-one"
    MUL_ZERO = "mul-zero"
    DISTRIBUTE = "distribute"


FOUR_RULES = tuple(Rule)


def term_key(term: Term) -> tuple:
    """A serialization-stable total key on raw binary terms."""
    _require_term(term)
    if isinstance(term, Zero):
        return (0,)
    if isinstance(term, One):
        return (1,)
    if isinstance(term, Var):
        return (2, term.name)
    if isinstance(term, Add):
        return (3, term_key(term.left), term_key(term.right))
    return (4, term_key(term.left), term_key(term.right))


def _flatten_normalized(term: Term, constructor: type[Add] | type[Mul]) -> list[Term]:
    if isinstance(term, constructor):
        return (
            _flatten_normalized(term.left, constructor)
            + _flatten_normalized(term.right, constructor)
        )
    return [term]


def _right_associate(
    constructor: type[Add] | type[Mul], operands: Sequence[Term]
) -> Term:
    if not operands:
        raise ValueError("an AC semigroup node needs at least one operand")
    if len(operands) == 1:
        return operands[0]
    result = operands[-1]
    for operand in reversed(operands[:-1]):
        result = constructor(operand, result)
    return result


@lru_cache(maxsize=None)
def ac_normalize(term: Term) -> Term:
    """Return the unique flattened, sorted, right-associated AC representative.

    This canonicalizer implements only the four equations in
    :data:`AC_EQUATIONS`; it never fires a semiring rewrite rule.
    """
    _require_term(term)
    if isinstance(term, (Var, Zero, One)):
        return term
    constructor = Add if isinstance(term, Add) else Mul
    left = ac_normalize(term.left)
    right = ac_normalize(term.right)
    operands = _flatten_normalized(left, constructor)
    operands.extend(_flatten_normalized(right, constructor))
    operands.sort(key=term_key)
    return _right_associate(constructor, operands)


def ac_equivalent(left: Term, right: Term) -> bool:
    """Decide the congruence generated by the four explicit AC equations."""
    return ac_normalize(left) == ac_normalize(right)


def _compose(constructor: type[Add] | type[Mul], operands: Iterable[Term]) -> Term:
    values = tuple(operands)
    if not values:
        raise ValueError("cannot compose an empty AC operand family")
    for value in values:
        _require_term(value)
    if len(values) == 1:
        return ac_normalize(values[0])
    return ac_normalize(_right_associate(constructor, values))


def add(left: Term, right: Term) -> Term:
    """Build a binary ADD node and return its AC representative."""
    return ac_normalize(Add(left, right))


def mul(left: Term, right: Term) -> Term:
    """Build a binary MUL node and return its AC representative."""
    return ac_normalize(Mul(left, right))


def ac_operands(term: Term, constructor: type[Add] | type[Mul]) -> tuple[Term, ...]:
    """The operand multiset of one AC constructor in canonical order."""
    normalized = ac_normalize(term)
    if not isinstance(normalized, constructor):
        return (normalized,)
    return tuple(_flatten_normalized(normalized, constructor))


def pretty(term: Term) -> str:
    """Deterministic fully parenthesized rendering of a raw binary term."""
    _require_term(term)
    if isinstance(term, Zero):
        return "0"
    if isinstance(term, One):
        return "1"
    if isinstance(term, Var):
        return term.name
    symbol = "+" if isinstance(term, Add) else "*"
    return f"({pretty(term.left)}{symbol}{pretty(term.right)})"


@lru_cache(maxsize=None)
def termination_weight(term: Term) -> int:
    """The AC-invariant well-founded interpretation ``W : Term -> Nat``."""
    _require_term(term)
    if isinstance(term, (Var, Zero, One)):
        return 2
    left = termination_weight(term.left)
    right = termination_weight(term.right)
    if isinstance(term, Add):
        return left + right + 1
    return left * right


def root_rule_sides(
    rule: Rule, x: Term, y: Term | None = None, z: Term | None = None
) -> tuple[Term, Term]:
    """Instantiate one of the four binary root rules before AC normalization."""
    if not isinstance(rule, Rule):
        raise TypeError("rule must be a member of Rule")
    _require_term(x, "x")
    if rule is Rule.ADD_ZERO:
        return Add(x, ZERO), x
    if rule is Rule.MUL_ONE:
        return Mul(x, ONE), x
    if rule is Rule.MUL_ZERO:
        return Mul(x, ZERO), ZERO
    if y is None or z is None:
        raise ValueError("distribute requires x, y, and z")
    _require_term(y, "y")
    _require_term(z, "z")
    return Mul(x, Add(y, z)), Add(Mul(x, y), Mul(x, z))


def root_weight_drop(
    rule: Rule, x: Term, y: Term | None = None, z: Term | None = None
) -> int:
    """Return ``W(lhs)-W(rhs)`` for an instantiated root rule."""
    source, target = root_rule_sides(rule, x, y, z)
    return termination_weight(source) - termination_weight(target)


class Context:
    """Base type for arbitrary one-hole binary contexts."""


@dataclass(frozen=True, slots=True)
class Hole(Context):
    pass


@dataclass(frozen=True, slots=True)
class AddLeft(Context):
    inner: Context
    right: Term

    def __post_init__(self) -> None:
        _require_context(self.inner)
        _require_term(self.right)


@dataclass(frozen=True, slots=True)
class AddRight(Context):
    left: Term
    inner: Context

    def __post_init__(self) -> None:
        _require_term(self.left)
        _require_context(self.inner)


@dataclass(frozen=True, slots=True)
class MulLeft(Context):
    inner: Context
    right: Term

    def __post_init__(self) -> None:
        _require_context(self.inner)
        _require_term(self.right)


@dataclass(frozen=True, slots=True)
class MulRight(Context):
    left: Term
    inner: Context

    def __post_init__(self) -> None:
        _require_term(self.left)
        _require_context(self.inner)


HOLE = Hole()


def _require_context(context: Context) -> None:
    if type(context) not in (Hole, AddLeft, AddRight, MulLeft, MulRight):
        raise TypeError("expected a binary one-hole Context")


def fill(context: Context, term: Term) -> Term:
    """Fill an arbitrary raw binary context without quotient simplification."""
    _require_context(context)
    _require_term(term)
    if isinstance(context, Hole):
        return term
    if isinstance(context, AddLeft):
        return Add(fill(context.inner, term), context.right)
    if isinstance(context, AddRight):
        return Add(context.left, fill(context.inner, term))
    if isinstance(context, MulLeft):
        return Mul(fill(context.inner, term), context.right)
    return Mul(context.left, fill(context.inner, term))


def context_preserves_strict_drop(context: Context, source: Term, target: Term) -> bool:
    """Check the strict-monotonicity consequence used in the general proof."""
    if termination_weight(source) <= termination_weight(target):
        return False
    return termination_weight(fill(context, source)) > termination_weight(
        fill(context, target)
    )


@dataclass(frozen=True, slots=True)
class Reduction:
    """One contextual four-rule reduction between AC classes."""

    rule: Rule
    source: Term
    target: Term
    witness: str

    @property
    def weight_drop(self) -> int:
        return termination_weight(self.source) - termination_weight(self.target)


def _subsets(indices: tuple[int, ...]) -> Iterable[tuple[int, ...]]:
    for size in range(1, len(indices) + 1):
        yield from combinations(indices, size)


def _add_partitions(operands: tuple[Term, ...]) -> Iterable[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Unordered nonempty bipartitions, anchored at index zero."""
    if len(operands) < 2:
        return
    tail = tuple(range(1, len(operands)))
    for extra_size in range(0, len(tail)):
        for extra in combinations(tail, extra_size):
            left = (0,) + extra
            chosen = set(left)
            right = tuple(index for index in range(len(operands)) if index not in chosen)
            if right:
                yield left, right


def _wrap_product(outer: Sequence[Term], inner: Term) -> Term:
    return _compose(Mul, tuple(outer) + (inner,)) if outer else ac_normalize(inner)


def _reduction_key(reduction: Reduction) -> tuple:
    return (
        reduction.rule.value,
        term_key(reduction.target),
        reduction.witness,
    )


@lru_cache(maxsize=None)
def _one_step_canonical(source: Term) -> tuple[Reduction, ...]:
    reductions: set[Reduction] = set()
    if isinstance(source, (Var, Zero, One)):
        return ()

    constructor = Add if isinstance(source, Add) else Mul
    operands = ac_operands(source, constructor)

    # Rewriting strictly inside an AC-indecomposable operand gives all binary
    # contexts whose root differs from the redex root.  Same-root AC contexts
    # are enumerated by the explicit subset matches below.
    for slot, operand in enumerate(operands):
        for inner in _one_step_canonical(operand):
            replaced = list(operands)
            replaced[slot] = inner.target
            reductions.add(Reduction(
                inner.rule,
                source,
                _compose(constructor, replaced),
                f"{constructor.__name__.lower()}[{slot}]/{inner.witness}",
            ))

    if constructor is Add:
        for slot, operand in enumerate(operands):
            if operand == ZERO:
                remaining = operands[:slot] + operands[slot + 1:]
                # An ADD node has at least two operands, so one remains.
                reductions.add(Reduction(
                    Rule.ADD_ZERO,
                    source,
                    _compose(Add, remaining),
                    f"add-zero[{slot}]",
                ))
        return tuple(sorted(reductions, key=_reduction_key))

    factor_indices = tuple(range(len(operands)))
    for slot, operand in enumerate(operands):
        other_indices = tuple(index for index in factor_indices if index != slot)
        if operand == ONE:
            reductions.add(Reduction(
                Rule.MUL_ONE,
                source,
                _compose(Mul, tuple(operands[index] for index in other_indices)),
                f"mul-one[{slot}]",
            ))
        if operand == ZERO:
            # Modulo MUL-AC, x*0 may be isolated inside any nonempty selection
            # of the remaining factors; unselected factors form its context.
            for selected in _subsets(other_indices):
                chosen = set(selected)
                outer = tuple(
                    operands[index] for index in other_indices if index not in chosen
                )
                target = _wrap_product(outer, ZERO)
                reductions.add(Reduction(
                    Rule.MUL_ZERO,
                    source,
                    target,
                    f"mul-zero[{slot};x={selected}]",
                ))
        if isinstance(operand, Add):
            summands = ac_operands(operand, Add)
            for selected in _subsets(other_indices):
                chosen = set(selected)
                x_term = _compose(Mul, tuple(operands[index] for index in selected))
                outer = tuple(
                    operands[index] for index in other_indices if index not in chosen
                )
                for left_indices, right_indices in _add_partitions(summands):
                    y_term = _compose(Add, tuple(summands[index] for index in left_indices))
                    z_term = _compose(Add, tuple(summands[index] for index in right_indices))
                    distributed = add(mul(x_term, y_term), mul(x_term, z_term))
                    target = _wrap_product(outer, distributed)
                    reductions.add(Reduction(
                        Rule.DISTRIBUTE,
                        source,
                        target,
                        (
                            f"distribute[factor={slot};x={selected};"
                            f"split={left_indices}|{right_indices}]"
                        ),
                    ))
    return tuple(sorted(reductions, key=_reduction_key))


def one_step_reductions(term: Term) -> tuple[Reduction, ...]:
    """Enumerate contextual four-rule steps from one class modulo explicit AC.

    Same-constructor AC contexts are handled by finite operand-subset matches;
    reductions inside operands are handled recursively.  Parallel witnesses
    produced by this canonical matcher are retained even when they have the
    same endpoint.  The ``witness`` strings are deterministic matcher traces,
    not occurrence-complete proof identities for all raw binary/AC derivations;
    Work 52 must construct its critical occurrences independently.
    """
    return _one_step_canonical(ac_normalize(term))


@lru_cache(maxsize=None)
def bidegree(term: Term) -> tuple[int, int]:
    """Return ``(leaves, binary constructors)`` for the raw term."""
    _require_term(term)
    if isinstance(term, (Var, Zero, One)):
        return 1, 0
    left_leaves, left_nodes = bidegree(term.left)
    right_leaves, right_nodes = bidegree(term.right)
    return left_leaves + right_leaves, left_nodes + right_nodes + 1


def enumerate_ac_universe(
    max_leaves: int,
    max_constructors: int,
    variables: tuple[str, ...] = ("x",),
) -> tuple[Term, ...]:
    """Exhaustively enumerate AC classes by independent binary grafting DP.

    The enumeration is a bounded negative-control mechanism only.  It is not
    used by :func:`termination_weight` or by the well-foundedness proof.
    """
    if max_leaves < 1 or max_constructors < 0:
        return ()
    if any(not isinstance(name, str) or not name for name in variables):
        raise ValueError("variables must be nonempty strings")
    leaves: set[Term] = {ZERO, ONE, *(Var(name) for name in variables)}
    buckets: dict[tuple[int, int], set[Term]] = {(1, 0): leaves}

    for constructors in range(1, max_constructors + 1):
        for leaf_count in range(2, max_leaves + 1):
            made: set[Term] = set()
            for left_leaves in range(1, leaf_count):
                right_leaves = leaf_count - left_leaves
                for left_nodes in range(constructors):
                    right_nodes = constructors - 1 - left_nodes
                    for left in buckets.get((left_leaves, left_nodes), ()):
                        for right in buckets.get((right_leaves, right_nodes), ()):
                            made.add(add(left, right))
                            made.add(mul(left, right))
            buckets[(leaf_count, constructors)] = made

    return tuple(sorted(
        {
            term
            for (leaves_count, nodes_count), terms in buckets.items()
            if leaves_count <= max_leaves and nodes_count <= max_constructors
            for term in terms
        },
        key=term_key,
    ))


def has_directed_cycle(adjacency: Mapping[Term, Iterable[Term]]) -> bool:
    """Independent color-DFS countercycle search; it does not inspect weights."""
    color: dict[Term, int] = {}

    def visit(term: Term) -> bool:
        state = color.get(term, 0)
        if state == 1:
            return True
        if state == 2:
            return False
        color[term] = 1
        for target in adjacency.get(term, ()):
            if visit(target):
                return True
        color[term] = 2
        return False

    return any(visit(term) for term in adjacency if color.get(term, 0) == 0)


__all__ = [
    "Term", "Var", "Zero", "One", "Add", "Mul", "ZERO", "ONE",
    "AC_EQUATIONS", "Rule", "FOUR_RULES", "term_key", "ac_normalize",
    "ac_equivalent", "ac_operands", "add", "mul", "pretty",
    "termination_weight", "root_rule_sides", "root_weight_drop", "Context",
    "Hole", "AddLeft", "AddRight", "MulLeft", "MulRight", "HOLE", "fill",
    "context_preserves_strict_drop", "Reduction", "one_step_reductions",
    "bidegree", "enumerate_ac_universe", "has_directed_cycle",
]
