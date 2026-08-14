"""Unital cartesian polynomial diagrams and their semantic-kernel quotient.

This module is the Work-48 scalar target.  It is intentionally separate from
``apoly.braid_groupoid``: its symmetry is the unique cartesian permutation of
wires, not a positive or negative braid crossing.  Objects are natural-number
arities and the primitive arithmetic/comonoid generators are

``zero, one : 0 -> 1``
``addition, multiplication : 2 -> 1``
``antipode : 1 -> 1``
``copy_wire : 1 -> 2``
``delete_wire : 1 -> 0``.

Together with strict tensor, composition, and finite cartesian permutations,
these generators constructively reify every finite tuple of integer
polynomials.  The explicit semantic-kernel quotient identifies two diagrams
of the same type exactly when their polynomial tuples agree.

The finite equation panel at the end is only a sound displayed panel.  Its
``finite_equation_completeness_probe`` deliberately returns an undetermined
presentation verdict: semantic normalization decides the explicitly defined
kernel quotient, but no syntactic congruence-completeness theorem is inferred.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

import sympy as sp


__all__ = [
    "CartesianDiagram",
    "PolynomialMap",
    "SemanticKernelClass",
    "EvaluationDerivation",
    "ReificationCertificate",
    "NormalizationCertificate",
    "DisplayedEquation",
    "input_variables",
    "identity",
    "zero",
    "one",
    "addition",
    "multiplication",
    "antipode",
    "copy_wire",
    "delete_wire",
    "permutation",
    "tensor",
    "compose",
    "delete_inputs",
    "copy_inputs",
    "projection",
    "cartesian_evaluate",
    "polynomial_normal_form",
    "derive_evaluation",
    "reify_polynomial_map",
    "reify_tuple",
    "certify_reification",
    "certify_normalization",
    "semantic_kernel_equivalent",
    "quotient_class",
    "displayed_equations",
    "finite_equation_completeness_probe",
    "theorem_scope",
]


# ---------------------------------------------------------------------------
# Exact integer-polynomial normal forms
# ---------------------------------------------------------------------------


def _require_arity(value: int, role: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{role} must be an exact integer")
    if value < 0:
        raise ValueError(f"{role} must be nonnegative")
    return value


def input_variables(arity: int) -> tuple[sp.Symbol, ...]:
    """The fixed coordinate order ``x0,...,x_(arity-1)``."""

    n = _require_arity(arity, "input arity")
    return tuple(sp.Symbol(f"x{index}") for index in range(n))


def _sparse_terms(expr: sp.Expr, arity: int
                  ) -> tuple[tuple[int, tuple[int, ...]], ...]:
    """Canonical sparse ``(coefficient, exponent-vector)`` representation.

    SymPy's dense ``Poly`` representation is intentionally avoided: a sparse
    polynomial with a large exponent must not allocate every intervening
    degree.  Coefficients are required to lie literally in ``ZZ``.
    """

    variables = input_variables(arity)
    try:
        converted = sp.sympify(expr)
        if not isinstance(converted, sp.Expr):
            raise TypeError("polynomial output is not a scalar SymPy expression")
        expanded = sp.expand(sp.cancel(converted))
    except (TypeError, ValueError, sp.SympifyError) as exc:
        raise TypeError("polynomial output is not an exact SymPy expression") from exc
    extras = expanded.free_symbols - set(variables)
    if extras:
        names = ", ".join(sorted(str(symbol) for symbol in extras))
        raise ValueError(f"polynomial uses variables outside its input arity: {names}")
    if variables and expanded.is_polynomial(*variables) is not True:
        raise ValueError("output is not a polynomial in the declared inputs")
    if expanded == 0:
        return ()

    combined: dict[tuple[int, ...], int] = {}
    for term in sp.Add.make_args(expanded):
        powers = term.as_powers_dict()
        exponents: list[int] = []
        monomial: sp.Expr = sp.Integer(1)
        for variable in variables:
            exponent = powers.get(variable, sp.Integer(0))
            if exponent.is_integer is not True or exponent < 0:
                raise ValueError(
                    f"nonnegative integral exponent required, got {exponent!r}"
                )
            integer_exponent = int(exponent)
            exponents.append(integer_exponent)
            monomial *= variable ** integer_exponent
        coefficient = sp.cancel(term / monomial)
        if coefficient.is_Integer is not True:
            raise ValueError(
                f"integer polynomial coefficient required, got {coefficient!r}"
            )
        key = tuple(exponents)
        combined[key] = combined.get(key, 0) + int(coefficient)

    return tuple(
        (coefficient, exponents)
        for exponents, coefficient in sorted(combined.items())
        if coefficient != 0
    )


def _terms_expression(terms: Iterable[tuple[int, tuple[int, ...]]],
                      arity: int) -> sp.Expr:
    variables = input_variables(arity)
    summands: list[sp.Expr] = []
    for coefficient, exponents in terms:
        monomial: sp.Expr = sp.Integer(coefficient)
        for variable, exponent in zip(variables, exponents):
            monomial *= variable ** exponent
        summands.append(monomial)
    return sp.expand(sp.Add(*summands)) if summands else sp.Integer(0)


def _normalize_polynomial(expr: sp.Expr, arity: int) -> sp.Expr:
    return _terms_expression(_sparse_terms(expr, arity), arity)


@dataclass(frozen=True)
class PolynomialMap:
    """An exact morphism ``n -> m`` represented by ``m`` polynomials in ``n`` inputs."""

    dom: int
    outputs: tuple[sp.Expr, ...]

    def __post_init__(self) -> None:
        n = _require_arity(self.dom, "polynomial-map domain")
        if not isinstance(self.outputs, tuple):
            raise TypeError("polynomial-map outputs must be a tuple")
        object.__setattr__(self, "dom", n)
        object.__setattr__(
            self,
            "outputs",
            tuple(_normalize_polynomial(output, n) for output in self.outputs),
        )

    @classmethod
    def from_outputs(cls, dom: int,
                     outputs: Sequence[sp.Expr]) -> "PolynomialMap":
        return cls(dom, tuple(outputs))

    @property
    def cod(self) -> int:
        return len(self.outputs)

    @property
    def type(self) -> tuple[int, int]:
        return (self.dom, self.cod)

    @classmethod
    def identity(cls, arity: int) -> "PolynomialMap":
        return cls(arity, input_variables(arity))

    def then(self, other: "PolynomialMap") -> "PolynomialMap":
        """Path-order composition: first ``self``, then ``other``."""

        if not isinstance(other, PolynomialMap):
            raise TypeError("polynomial maps compose only with polynomial maps")
        if self.cod != other.dom:
            raise ValueError(
                f"polynomial-map mismatch {self.dom}->{self.cod} then "
                f"{other.dom}->{other.cod}"
            )
        substitutions = {
            variable: value
            for variable, value in zip(input_variables(other.dom), self.outputs)
        }
        return PolynomialMap(
            self.dom,
            tuple(output.xreplace(substitutions) for output in other.outputs),
        )

    def tensor(self, other: "PolynomialMap") -> "PolynomialMap":
        if not isinstance(other, PolynomialMap):
            raise TypeError("polynomial maps tensor only with polynomial maps")
        total_dom = self.dom + other.dom
        total_variables = input_variables(total_dom)
        right_substitutions = {
            variable: total_variables[self.dom + index]
            for index, variable in enumerate(input_variables(other.dom))
        }
        right_outputs = tuple(
            output.xreplace(right_substitutions) for output in other.outputs
        )
        return PolynomialMap(total_dom, self.outputs + right_outputs)


# ---------------------------------------------------------------------------
# Typed cartesian syntax (deliberately no braid generators)
# ---------------------------------------------------------------------------


_GENERATOR_TYPES: dict[str, tuple[int, int]] = {
    "zero": (0, 1),
    "one": (0, 1),
    "add": (2, 1),
    "mul": (2, 1),
    "neg": (1, 1),
    "copy": (1, 2),
    "delete": (1, 0),
}


@dataclass(frozen=True)
class CartesianDiagram:
    """Typed strict-cartesian syntax on natural-number wire arities."""

    kind: str
    dom: int
    cod: int
    children: tuple["CartesianDiagram", ...] = ()
    data: tuple[object, ...] = ()

    def __post_init__(self) -> None:
        dom = _require_arity(self.dom, "diagram domain")
        cod = _require_arity(self.cod, "diagram codomain")
        if not isinstance(self.children, tuple) or not isinstance(self.data, tuple):
            raise TypeError("diagram children and data must be tuples")
        if any(not isinstance(child, CartesianDiagram) for child in self.children):
            raise TypeError("every diagram child must be a CartesianDiagram")
        allowed = {"id", "tensor", "compose", "permute"} | set(_GENERATOR_TYPES)
        if self.kind not in allowed:
            raise ValueError(f"unknown cartesian diagram kind {self.kind!r}")
        object.__setattr__(self, "dom", dom)
        object.__setattr__(self, "cod", cod)

        if self.kind == "id":
            if dom != cod or self.children or self.data:
                raise ValueError("identity must be n->n with no children or data")
            return
        if self.kind in _GENERATOR_TYPES:
            if (dom, cod) != _GENERATOR_TYPES[self.kind]:
                raise ValueError(
                    f"bad type for {self.kind}: expected {_GENERATOR_TYPES[self.kind]}"
                )
            if self.children or self.data:
                raise ValueError(f"generator {self.kind} has no children or data")
            return
        if self.kind == "permute":
            if dom != cod or self.children:
                raise ValueError("a permutation is n->n and has no children")
            if len(self.data) != 1 or not isinstance(self.data[0], tuple):
                raise TypeError("permutation data must be one order tuple")
            order = self.data[0]
            if any(type(index) is not int for index in order):
                raise TypeError("permutation entries must be exact integers")
            if sorted(order) != list(range(dom)):
                raise ValueError("permutation order must contain range(n) exactly")
            if order == tuple(range(dom)):
                raise ValueError("normalized identity permutation must use identity(n)")
            return
        if self.data:
            raise ValueError(f"{self.kind} has no auxiliary data")
        if self.kind == "tensor":
            if len(self.children) < 2:
                raise ValueError("normalized tensor needs at least two children")
            if any(child.kind == "tensor" for child in self.children):
                raise ValueError("normalized tensor children must be flattened")
            if any(child.kind == "id" and child.dom == 0
                   for child in self.children):
                raise ValueError("normalized tensor cannot retain identity(0)")
            if any(left.kind == right.kind == "id"
                   for left, right in zip(self.children, self.children[1:])):
                raise ValueError("normalized tensor merges adjacent identities")
            expected = (
                sum(child.dom for child in self.children),
                sum(child.cod for child in self.children),
            )
            if (dom, cod) != expected:
                raise ValueError(f"tensor boundary {(dom, cod)} != {expected}")
            return
        if self.kind == "compose":
            if len(self.children) < 2:
                raise ValueError("normalized composition needs at least two children")
            if any(child.kind == "compose" for child in self.children):
                raise ValueError("normalized composition children must be flattened")
            if any(child.kind == "id" for child in self.children):
                raise ValueError("normalized composition cannot retain identities")
            for left, right in zip(self.children, self.children[1:]):
                if left.cod != right.dom:
                    raise ValueError(
                        f"composition mismatch {left.dom}->{left.cod} then "
                        f"{right.dom}->{right.cod}"
                    )
            expected = (self.children[0].dom, self.children[-1].cod)
            if (dom, cod) != expected:
                raise ValueError(f"composition boundary {(dom, cod)} != {expected}")

    @property
    def type(self) -> tuple[int, int]:
        return (self.dom, self.cod)

    def then(self, other: "CartesianDiagram") -> "CartesianDiagram":
        return compose(self, other)

    def tensor(self, other: "CartesianDiagram") -> "CartesianDiagram":
        return tensor(self, other)


def identity(arity: int) -> CartesianDiagram:
    n = _require_arity(arity, "identity arity")
    return CartesianDiagram("id", n, n)


def _generator(kind: str) -> CartesianDiagram:
    dom, cod = _GENERATOR_TYPES[kind]
    return CartesianDiagram(kind, dom, cod)


def zero() -> CartesianDiagram:
    return _generator("zero")


def one() -> CartesianDiagram:
    return _generator("one")


def addition() -> CartesianDiagram:
    return _generator("add")


def multiplication() -> CartesianDiagram:
    return _generator("mul")


def antipode() -> CartesianDiagram:
    return _generator("neg")


def copy_wire() -> CartesianDiagram:
    return _generator("copy")


def delete_wire() -> CartesianDiagram:
    return _generator("delete")


def permutation(order: Sequence[int]) -> CartesianDiagram:
    if not isinstance(order, (tuple, list)):
        raise TypeError("permutation order must be a finite tuple or list")
    canonical = tuple(order)
    if any(type(index) is not int for index in canonical):
        raise TypeError("permutation entries must be exact integers")
    if sorted(canonical) != list(range(len(canonical))):
        raise ValueError("permutation order must contain range(n) exactly")
    if canonical == tuple(range(len(canonical))):
        return identity(len(canonical))
    return CartesianDiagram("permute", len(canonical), len(canonical), (),
                            (canonical,))


def tensor(*diagrams: CartesianDiagram) -> CartesianDiagram:
    flat: list[CartesianDiagram] = []
    for diagram in diagrams:
        if not isinstance(diagram, CartesianDiagram):
            raise TypeError("tensor arguments must be CartesianDiagram values")
        if diagram.kind == "tensor":
            flat.extend(diagram.children)
        elif diagram.kind == "id" and diagram.dom == 0:
            continue
        else:
            flat.append(diagram)
    if not flat:
        return identity(0)
    compressed: list[CartesianDiagram] = []
    for diagram in flat:
        if compressed and compressed[-1].kind == diagram.kind == "id":
            compressed[-1] = identity(compressed[-1].dom + diagram.dom)
        else:
            compressed.append(diagram)
    if len(compressed) == 1:
        return compressed[0]
    return CartesianDiagram(
        "tensor",
        sum(diagram.dom for diagram in compressed),
        sum(diagram.cod for diagram in compressed),
        tuple(compressed),
    )


def compose(*diagrams: CartesianDiagram) -> CartesianDiagram:
    if not diagrams:
        raise ValueError("compose needs at least one diagram")
    flat: list[CartesianDiagram] = []
    for diagram in diagrams:
        if not isinstance(diagram, CartesianDiagram):
            raise TypeError("compose arguments must be CartesianDiagram values")
        if diagram.kind == "compose":
            flat.extend(diagram.children)
        else:
            flat.append(diagram)
    for left, right in zip(flat, flat[1:]):
        if left.cod != right.dom:
            raise ValueError(
                f"cannot compose {left.dom}->{left.cod} then "
                f"{right.dom}->{right.cod}"
            )
    dom, cod = flat[0].dom, flat[-1].cod
    nonidentity = [diagram for diagram in flat if diagram.kind != "id"]
    if not nonidentity:
        if dom != cod:
            raise AssertionError("identity removal changed composition type")
        return identity(dom)
    if len(nonidentity) == 1:
        only = nonidentity[0]
        if only.type != (dom, cod):
            raise AssertionError("identity removal changed diagram boundary")
        return only
    return CartesianDiagram("compose", dom, cod, tuple(nonidentity))


# ---------------------------------------------------------------------------
# Cartesian wiring and constructive polynomial reification
# ---------------------------------------------------------------------------


def delete_inputs(arity: int) -> CartesianDiagram:
    """The unique cartesian deletion map ``arity -> 0``."""

    n = _require_arity(arity, "deletion arity")
    return tensor(*(delete_wire() for _ in range(n)))


def _copy_one_wire(copies: int) -> CartesianDiagram:
    k = _require_arity(copies, "copy multiplicity")
    if k == 0:
        return delete_wire()
    if k == 1:
        return identity(1)
    # A balanced copy tree keeps the syntax/evaluator recursion depth
    # logarithmic.  A linear recursive tree would impose Python's recursion
    # limit as a spurious degree bound on otherwise finite polynomials.
    left = k // 2
    right = k - left
    return compose(
        copy_wire(),
        tensor(_copy_one_wire(left), _copy_one_wire(right)),
    )


def copy_inputs(arity: int, copies: int) -> CartesianDiagram:
    """Copy an input tuple into ``copies`` consecutive input-order blocks."""

    n = _require_arity(arity, "copied input arity")
    k = _require_arity(copies, "copy multiplicity")
    if k == 0:
        return delete_inputs(n)
    if k == 1 or n == 0:
        return identity(n)
    wire_major = tensor(*(_copy_one_wire(k) for _ in range(n)))
    block_order = tuple(i * k + block for block in range(k) for i in range(n))
    return compose(wire_major, permutation(block_order))


def projection(arity: int, index: int) -> CartesianDiagram:
    """The cartesian projection ``arity -> 1`` selecting input ``index``."""

    n = _require_arity(arity, "projection arity")
    if type(index) is not int:
        raise TypeError("projection index must be an exact integer")
    if not 0 <= index < n:
        raise ValueError("projection index is outside its input arity")
    return tensor(
        *(delete_wire() for _ in range(index)),
        identity(1),
        *(delete_wire() for _ in range(n - index - 1)),
    )


def _parallel(arity: int,
              diagrams: Sequence[CartesianDiagram]) -> CartesianDiagram:
    n = _require_arity(arity, "parallel input arity")
    items = tuple(diagrams)
    if any(diagram.dom != n for diagram in items):
        raise ValueError("parallel diagrams must have the same declared domain")
    if not items:
        return delete_inputs(n)
    if len(items) == 1:
        return items[0]
    return compose(copy_inputs(n, len(items)), tensor(*items))


def _fold(operation: str, arity: int) -> CartesianDiagram:
    n = _require_arity(arity, "fold arity")
    if operation not in {"add", "mul"}:
        raise ValueError("fold operation must be 'add' or 'mul'")
    if n == 0:
        return zero() if operation == "add" else one()
    if n == 1:
        return identity(1)
    generator = addition if operation == "add" else multiplication
    left = n // 2
    right = n - left
    return compose(
        tensor(_fold(operation, left), _fold(operation, right)),
        generator(),
    )


def _scale_wire(multiplier: int) -> CartesianDiagram:
    """The map ``x |-> multiplier*x`` with binary-size syntax."""

    k = _require_arity(multiplier, "nonnegative scalar multiplier")
    if k == 0:
        return tensor(delete_wire(), zero())
    if k == 1:
        return identity(1)

    # Maintain the two-wire state (accumulator, original input), beginning at
    # (x, x).  Reading the remaining binary digits left-to-right applies
    # acc <- 2*acc + bit*x.  This avoids treating a binary-encoded integer as
    # a unary tuple of summands.
    steps: list[CartesianDiagram] = [copy_wire()]
    for bit in bin(k)[3:]:
        steps.extend((
            tensor(copy_wire(), identity(1)),
            tensor(addition(), identity(1)),
        ))
        if bit == "1":
            steps.extend((
                tensor(identity(1), copy_wire()),
                tensor(addition(), identity(1)),
            ))
    steps.append(tensor(identity(1), delete_wire()))
    return compose(*steps)


def _power_wire(exponent: int) -> CartesianDiagram:
    """The map ``x |-> x**exponent`` with binary-size syntax."""

    e = _require_arity(exponent, "monomial exponent")
    if e == 0:
        return tensor(delete_wire(), one())
    if e == 1:
        return identity(1)

    # The same two-wire Horner state as _scale_wire, now using multiplication:
    # acc <- acc**2 * x**bit.  The retained x is deleted at the end.
    steps: list[CartesianDiagram] = [copy_wire()]
    for bit in bin(e)[3:]:
        steps.extend((
            tensor(copy_wire(), identity(1)),
            tensor(multiplication(), identity(1)),
        ))
        if bit == "1":
            steps.extend((
                tensor(identity(1), copy_wire()),
                tensor(multiplication(), identity(1)),
            ))
    steps.append(tensor(identity(1), delete_wire()))
    return compose(*steps)


def _constant_map(arity: int, value: int) -> CartesianDiagram:
    n = _require_arity(arity, "constant-map arity")
    if type(value) is not int:
        raise TypeError("integer constant must be an exact Python integer")
    if value == 0:
        return tensor(delete_inputs(n), zero())
    unit = tensor(delete_inputs(n), one())
    result = compose(unit, _scale_wire(abs(value)))
    return compose(result, antipode()) if value < 0 else result


def _unit_monomial(arity: int,
                   exponents: tuple[int, ...]) -> CartesianDiagram:
    n = _require_arity(arity, "monomial arity")
    if len(exponents) != n:
        raise ValueError("exponent vector length must equal the input arity")
    if any(type(exponent) is not int for exponent in exponents):
        raise TypeError("monomial exponents must be exact integers")
    if any(exponent < 0 for exponent in exponents):
        raise ValueError("monomial exponents must be nonnegative")
    factors = tuple(
        compose(projection(n, index), _power_wire(exponent))
        for index, exponent in enumerate(exponents)
        if exponent != 0
    )
    if not factors:
        return _constant_map(n, 1)
    return compose(_parallel(n, factors), _fold("mul", len(factors)))


def _term_diagram(arity: int, coefficient: int,
                  exponents: tuple[int, ...]) -> CartesianDiagram:
    if coefficient == 0:
        raise ValueError("zero coefficients are omitted from sparse terms")
    base = _unit_monomial(arity, exponents)
    result = compose(base, _scale_wire(abs(coefficient)))
    return compose(result, antipode()) if coefficient < 0 else result


def _reify_scalar(arity: int, polynomial: sp.Expr) -> CartesianDiagram:
    terms = _sparse_terms(polynomial, arity)
    if not terms:
        return _constant_map(arity, 0)
    term_diagrams = tuple(
        _term_diagram(arity, coefficient, exponents)
        for coefficient, exponents in terms
    )
    return compose(_parallel(arity, term_diagrams), _fold("add", len(terms)))


def reify_polynomial_map(polynomial_map: PolynomialMap) -> CartesianDiagram:
    """Construct a typed diagram for every finite integer-polynomial tuple."""

    if not isinstance(polynomial_map, PolynomialMap):
        raise TypeError("reification requires a PolynomialMap")
    scalar_diagrams = tuple(
        _reify_scalar(polynomial_map.dom, output)
        for output in polynomial_map.outputs
    )
    diagram = _parallel(polynomial_map.dom, scalar_diagrams)
    if diagram.type != polynomial_map.type:
        raise AssertionError("internal reifier produced the wrong diagram type")
    return diagram


def reify_tuple(arity: int,
                outputs: Sequence[sp.Expr]) -> CartesianDiagram:
    return reify_polynomial_map(PolynomialMap.from_outputs(arity, outputs))


# ---------------------------------------------------------------------------
# Evaluator, structural derivations, and the explicit semantic quotient
# ---------------------------------------------------------------------------


def _evaluate_at(diagram: CartesianDiagram,
                 inputs: tuple[sp.Expr, ...]) -> tuple[sp.Expr, ...]:
    if len(inputs) != diagram.dom:
        raise ValueError("wrong input tuple length for diagram")
    kind = diagram.kind
    if kind == "id":
        return inputs
    if kind == "zero":
        return (sp.Integer(0),)
    if kind == "one":
        return (sp.Integer(1),)
    if kind == "add":
        return (sp.expand(inputs[0] + inputs[1]),)
    if kind == "mul":
        return (sp.expand(inputs[0] * inputs[1]),)
    if kind == "neg":
        return (sp.expand(-inputs[0]),)
    if kind == "copy":
        return (inputs[0], inputs[0])
    if kind == "delete":
        return ()
    if kind == "permute":
        order = diagram.data[0]
        return tuple(inputs[index] for index in order)
    if kind == "tensor":
        outputs: list[sp.Expr] = []
        offset = 0
        for child in diagram.children:
            outputs.extend(_evaluate_at(
                child, inputs[offset:offset + child.dom]
            ))
            offset += child.dom
        return tuple(outputs)
    if kind == "compose":
        state = inputs
        for child in diagram.children:
            state = _evaluate_at(child, state)
        return state
    raise AssertionError(f"validated diagram has unknown kind {kind!r}")


def cartesian_evaluate(diagram: CartesianDiagram) -> tuple[sp.Expr, ...]:
    """Evaluate to the exact tuple in ``ZZ[x0,...,x_(n-1)]^m``."""

    if not isinstance(diagram, CartesianDiagram):
        raise TypeError("cartesian evaluation requires a CartesianDiagram")
    outputs = _evaluate_at(diagram, input_variables(diagram.dom))
    return PolynomialMap(diagram.dom, outputs).outputs


def polynomial_normal_form(diagram: CartesianDiagram) -> PolynomialMap:
    if not isinstance(diagram, CartesianDiagram):
        raise TypeError("polynomial normalization requires a CartesianDiagram")
    return PolynomialMap(diagram.dom, cartesian_evaluate(diagram))


def _primitive_map(diagram: CartesianDiagram) -> PolynomialMap:
    kind = diagram.kind
    if kind == "id":
        return PolynomialMap.identity(diagram.dom)
    if kind == "zero":
        return PolynomialMap(0, (sp.Integer(0),))
    if kind == "one":
        return PolynomialMap(0, (sp.Integer(1),))
    x0, x1 = input_variables(2)
    if kind == "add":
        return PolynomialMap(2, (x0 + x1,))
    if kind == "mul":
        return PolynomialMap(2, (x0 * x1,))
    if kind == "neg":
        return PolynomialMap(1, (-input_variables(1)[0],))
    if kind == "copy":
        variable = input_variables(1)[0]
        return PolynomialMap(1, (variable, variable))
    if kind == "delete":
        return PolynomialMap(1, ())
    if kind == "permute":
        variables = input_variables(diagram.dom)
        return PolynomialMap(
            diagram.dom,
            tuple(variables[index] for index in diagram.data[0]),
        )
    raise ValueError(f"{kind!r} is not a primitive diagram")


@dataclass(frozen=True)
class EvaluationDerivation:
    """A finite structural derivation of a diagram's polynomial-map image."""

    diagram: CartesianDiagram
    conclusion: PolynomialMap
    premises: tuple["EvaluationDerivation", ...]

    def _verify_tree(self) -> bool:
        if not isinstance(self.diagram, CartesianDiagram):
            return False
        if not isinstance(self.conclusion, PolynomialMap):
            return False
        if not isinstance(self.premises, tuple):
            return False
        if any(not isinstance(premise, EvaluationDerivation)
               or not premise._verify_tree()
               for premise in self.premises):
            return False
        if self.diagram.kind in {"tensor", "compose"}:
            if tuple(premise.diagram for premise in self.premises) \
                    != self.diagram.children:
                return False
            maps = tuple(premise.conclusion for premise in self.premises)
            expected = maps[0]
            for next_map in maps[1:]:
                expected = (expected.tensor(next_map)
                            if self.diagram.kind == "tensor"
                            else expected.then(next_map))
        else:
            if self.premises:
                return False
            expected = _primitive_map(self.diagram)
        return expected == self.conclusion and self.conclusion.type == self.diagram.type

    def verify(self) -> bool:
        """Check every inference once, then compare the root to the evaluator.

        Keeping the evaluator comparison at the root is important: repeating a
        full subtree evaluation at every inference node would turn this finite
        structural proof check quadratic (or worse) in the reified diagram.
        """

        return (
            self._verify_tree()
            and self.conclusion.outputs == cartesian_evaluate(self.diagram)
        )


def _derive_evaluation(diagram: CartesianDiagram) -> EvaluationDerivation:
    if diagram.kind in {"tensor", "compose"}:
        premises = tuple(_derive_evaluation(child) for child in diagram.children)
        conclusion = premises[0].conclusion
        for premise in premises[1:]:
            conclusion = (
                conclusion.tensor(premise.conclusion)
                if diagram.kind == "tensor"
                else conclusion.then(premise.conclusion)
            )
    else:
        premises = ()
        conclusion = _primitive_map(diagram)
    return EvaluationDerivation(diagram, conclusion, premises)


def derive_evaluation(diagram: CartesianDiagram) -> EvaluationDerivation:
    """Build and independently check the evaluator proof by syntax induction."""

    if not isinstance(diagram, CartesianDiagram):
        raise TypeError("evaluation derivation requires a CartesianDiagram")
    derivation = _derive_evaluation(diagram)
    if not derivation.verify():
        raise AssertionError("internal structural evaluation derivation failed")
    return derivation


@dataclass(frozen=True)
class SemanticKernelClass:
    """One class of the evaluator's kernel quotient in a fixed hom-set."""

    normal_form: PolynomialMap

    def __post_init__(self) -> None:
        if not isinstance(self.normal_form, PolynomialMap):
            raise TypeError("a semantic-kernel class requires a PolynomialMap")

    @classmethod
    def from_diagram(cls, diagram: CartesianDiagram) -> "SemanticKernelClass":
        return cls(polynomial_normal_form(diagram))

    @property
    def type(self) -> tuple[int, int]:
        return self.normal_form.type


def quotient_class(diagram: CartesianDiagram) -> SemanticKernelClass:
    return SemanticKernelClass.from_diagram(diagram)


def semantic_kernel_equivalent(left: CartesianDiagram,
                               right: CartesianDiagram) -> bool:
    """Equality in the explicit kernel quotient, never syntactic equality."""

    if not isinstance(left, CartesianDiagram) or not isinstance(right, CartesianDiagram):
        raise TypeError("semantic-kernel equality requires two cartesian diagrams")
    if left.type != right.type:
        return False
    return quotient_class(left) == quotient_class(right)


@dataclass(frozen=True)
class ReificationCertificate:
    requested: PolynomialMap
    diagram: CartesianDiagram
    derivation: EvaluationDerivation

    def verify(self) -> bool:
        if not isinstance(self.requested, PolynomialMap):
            return False
        if not isinstance(self.diagram, CartesianDiagram):
            return False
        if not isinstance(self.derivation, EvaluationDerivation):
            return False
        return (
            self.diagram.type == self.requested.type
            and self.derivation.diagram == self.diagram
            and self.derivation.verify()
            and self.derivation.conclusion == self.requested
            and polynomial_normal_form(self.diagram) == self.requested
        )


def certify_reification(polynomial_map: PolynomialMap) -> ReificationCertificate:
    diagram = reify_polynomial_map(polynomial_map)
    certificate = ReificationCertificate(
        polynomial_map, diagram, derive_evaluation(diagram)
    )
    if not certificate.verify():
        raise AssertionError("evaluator-after-reifier identity failed")
    return certificate


@dataclass(frozen=True)
class NormalizationCertificate:
    original: CartesianDiagram
    normal_form: PolynomialMap
    reified: CartesianDiagram
    original_derivation: EvaluationDerivation
    reified_derivation: EvaluationDerivation

    def verify(self) -> bool:
        if not isinstance(self.original, CartesianDiagram):
            return False
        if not isinstance(self.normal_form, PolynomialMap):
            return False
        if not isinstance(self.reified, CartesianDiagram):
            return False
        if not isinstance(self.original_derivation, EvaluationDerivation):
            return False
        if not isinstance(self.reified_derivation, EvaluationDerivation):
            return False
        return (
            self.original_derivation.diagram == self.original
            and self.reified_derivation.diagram == self.reified
            and self.original_derivation.verify()
            and self.reified_derivation.verify()
            and self.original_derivation.conclusion == self.normal_form
            and self.reified_derivation.conclusion == self.normal_form
            and semantic_kernel_equivalent(self.original, self.reified)
        )


def certify_normalization(diagram: CartesianDiagram) -> NormalizationCertificate:
    original_derivation = derive_evaluation(diagram)
    normal_form = original_derivation.conclusion
    reified = reify_polynomial_map(normal_form)
    certificate = NormalizationCertificate(
        diagram,
        normal_form,
        reified,
        original_derivation,
        derive_evaluation(reified),
    )
    if not certificate.verify():
        raise AssertionError("reifier-after-evaluator quotient identity failed")
    return certificate


# ---------------------------------------------------------------------------
# Displayed equations and an explicitly nonconclusive completeness probe
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DisplayedEquation:
    name: str
    lhs: CartesianDiagram
    rhs: CartesianDiagram

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name:
            raise ValueError("displayed equation needs a nonempty name")
        if not isinstance(self.lhs, CartesianDiagram) \
                or not isinstance(self.rhs, CartesianDiagram):
            raise TypeError("displayed equation sides must be CartesianDiagram values")
        if self.lhs.type != self.rhs.type:
            raise ValueError(f"displayed equation {self.name!r} is ill-typed")

    @property
    def type(self) -> tuple[int, int]:
        return self.lhs.type

    def holds_semantically(self) -> bool:
        return semantic_kernel_equivalent(self.lhs, self.rhs)


def _constant_zero_on_one_input() -> CartesianDiagram:
    return tensor(delete_wire(), zero())


def displayed_equations() -> tuple[DisplayedEquation, ...]:
    """A sound finite panel, not an asserted complete presentation."""

    swap = permutation((1, 0))
    add_assoc_left = compose(tensor(addition(), identity(1)), addition())
    add_assoc_right = compose(tensor(identity(1), addition()), addition())
    mul_assoc_left = compose(tensor(multiplication(), identity(1)), multiplication())
    mul_assoc_right = compose(tensor(identity(1), multiplication()), multiplication())
    copied_pair = tensor(copy_wire(), copy_wire())
    interleave = permutation((0, 2, 1, 3))
    return (
        DisplayedEquation("addition associativity", add_assoc_left, add_assoc_right),
        DisplayedEquation("addition commutativity", addition(),
                          compose(swap, addition())),
        DisplayedEquation("left additive unit",
                          compose(tensor(zero(), identity(1)), addition()),
                          identity(1)),
        DisplayedEquation(
            "additive inverse",
            compose(copy_wire(), tensor(identity(1), antipode()), addition()),
            _constant_zero_on_one_input(),
        ),
        DisplayedEquation("multiplication associativity", mul_assoc_left,
                          mul_assoc_right),
        DisplayedEquation("multiplication commutativity", multiplication(),
                          compose(swap, multiplication())),
        DisplayedEquation("left multiplicative unit",
                          compose(tensor(one(), identity(1)), multiplication()),
                          identity(1)),
        DisplayedEquation(
            "distributivity",
            compose(tensor(identity(1), addition()), multiplication()),
            compose(
                tensor(copy_wire(), identity(2)),
                permutation((0, 2, 1, 3)),
                tensor(multiplication(), multiplication()),
                addition(),
            ),
        ),
        DisplayedEquation("copy coassociativity",
                          compose(copy_wire(), tensor(copy_wire(), identity(1))),
                          compose(copy_wire(), tensor(identity(1), copy_wire()))),
        DisplayedEquation("copy cocommutativity", compose(copy_wire(), swap),
                          copy_wire()),
        DisplayedEquation("left deletion counit",
                          compose(copy_wire(), tensor(delete_wire(), identity(1))),
                          identity(1)),
        DisplayedEquation("right deletion counit",
                          compose(copy_wire(), tensor(identity(1), delete_wire())),
                          identity(1)),
        DisplayedEquation(
            "addition preserves copy",
            compose(addition(), copy_wire()),
            compose(copied_pair, interleave, tensor(addition(), addition())),
        ),
        DisplayedEquation(
            "multiplication preserves copy",
            compose(multiplication(), copy_wire()),
            compose(copied_pair, interleave,
                    tensor(multiplication(), multiplication())),
        ),
        DisplayedEquation("addition preserves deletion",
                          compose(addition(), delete_wire()),
                          tensor(delete_wire(), delete_wire())),
        DisplayedEquation("multiplication preserves deletion",
                          compose(multiplication(), delete_wire()),
                          tensor(delete_wire(), delete_wire())),
        DisplayedEquation("zero preserves copy", compose(zero(), copy_wire()),
                          tensor(zero(), zero())),
        DisplayedEquation("one preserves copy", compose(one(), copy_wire()),
                          tensor(one(), one())),
    )


def finite_equation_completeness_probe() -> dict[str, object]:
    """Test soundness and expose why no presentation completeness is claimed.

    The additional pairs are semantic-kernel equal but are not literally rows
    of the displayed panel.  They may be derivable from that panel; deciding
    that requires a congruence/normalization proof which this stage does not
    implement.  Thus they are a guard against mistaking a sound list for a
    complete presentation, not counterexamples to derivability.
    """

    equations = displayed_equations()
    direct_pairs = {
        (equation.lhs, equation.rhs) for equation in equations
    } | {
        (equation.rhs, equation.lhs) for equation in equations
    }
    extra_pairs = (
        (
            compose(tensor(identity(1), zero()), addition()),
            identity(1),
        ),
        (
            compose(tensor(identity(1), one()), multiplication()),
            identity(1),
        ),
        (
            compose(antipode(), antipode()),
            identity(1),
        ),
        (
            compose(tensor(identity(1), zero()), multiplication()),
            _constant_zero_on_one_input(),
        ),
    )
    return {
        "displayed_equations": len(equations),
        "all_typed": all(equation.lhs.type == equation.rhs.type
                         for equation in equations),
        "all_sound": all(equation.holds_semantically()
                         for equation in equations),
        "extra_semantic_collisions": len(extra_pairs),
        "all_extra_semantically_equal": all(
            semantic_kernel_equivalent(left, right)
            for left, right in extra_pairs
        ),
        "extra_pairs_literally_displayed": sum(
            (left, right) in direct_pairs for left, right in extra_pairs
        ),
        "congruence_completeness_proved": False,
        "presentation_verdict": "undetermined",
    }


def theorem_scope() -> dict[str, tuple[str, ...]]:
    return {
        "proved": (
            "typed nullary zero and one in the separate cartesian syntax",
            "constructive reification of every accepted finite integer-polynomial tuple",
            "evaluator after reifier is the polynomial-map identity",
            "reifier after evaluator is identity in the explicit semantic-kernel quotient",
            "kernel-quotient equality is decided by exact polynomial normal form",
        ),
        "computed": (
            "soundness of the displayed finite equation panel",
            "finite adversarial reification and quotient controls",
        ),
        "not_claimed": (
            "completeness of the displayed equations for the semantic kernel",
            "a word problem for braided, Frobenius, ribbon, or geometric PROPs",
            "identification of genuine braid crossings with cartesian permutations",
            "categorical completeness beyond the declared semantic quotient",
        ),
    }
