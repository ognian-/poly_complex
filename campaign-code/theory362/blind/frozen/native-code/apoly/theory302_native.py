"""Exact bounded Q-word jets in the actual completed native free subalgebra.

The native embedding and inverse-limit theorem are written in
theory302-native.md. This module computes finite noncommutative word jets;
it does not construct a filtered K section, whole native algebra or solid
completion. Geometric inverses mean inverses in the ordinary I-adic limit.
"""
from dataclasses import dataclass
from fractions import Fraction
import re


MAX_PRECISION = 9                 # retains degrees 0,...,8
MAX_GENERATOR = 16
MAX_TERMS = 10000
MAX_PAIR_PRODUCTS = 200000
MAX_NODES = 96
MAX_DEPTH = 16
MAX_INPUT_COEFFICIENT = 10**6


def _precision(value):
    if type(value) is not int or not 1 <= value <= MAX_PRECISION:
        raise ValueError("precision must be an exact integer from 1 through 9")
    return value


def _index(value):
    if type(value) is not int or not 0 <= value <= MAX_GENERATOR:
        raise ValueError("generator index must be an exact integer from 0 through 16")
    return value


def _scalar(value):
    if type(value) is int:
        answer = Fraction(value)
    elif type(value) is str and re.fullmatch(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?", value):
        answer = Fraction(value)
    else:
        raise ValueError("coefficients must be exact integers or rational strings")
    if max(abs(answer.numerator), answer.denominator) > MAX_INPUT_COEFFICIENT:
        raise ValueError("input coefficient exceeds the bounded service cap")
    return answer


@dataclass(frozen=True)
class WordJet:
    """Finite-support element of Q< x_0,...,x_16 >/J^precision.

    The tuple representation is immutable, combines repeated words and never
    sorts the letters of a word. Precision is a quotient cutoff, not the
    claim that omitted higher coefficients of the actual series vanish.
    """
    precision: int
    terms: tuple = ()

    def __post_init__(self):
        _precision(self.precision)
        if type(self.terms) is not tuple or len(self.terms) > MAX_TERMS:
            raise ValueError("a bounded finite tuple of word terms is required")
        combined = {}
        for item in self.terms:
            if type(item) is not tuple or len(item) != 2:
                raise ValueError("each term is a (word tuple, exact Fraction) pair")
            word, coefficient = item
            if type(word) is not tuple or len(word) >= self.precision:
                raise ValueError("words must be finite tuples shorter than precision")
            for index in word:
                _index(index)
            if type(coefficient) is not Fraction:
                raise ValueError("internal word coefficients must be Fractions")
            if max(coefficient.numerator.bit_length(), coefficient.denominator.bit_length()) > 4096:
                raise ValueError("bounded coefficient budget exhausted")
            combined[word] = combined.get(word, Fraction(0)) + coefficient
        normalized = tuple(sorted(((w, c) for w, c in combined.items() if c),
                                  key=lambda item: (len(item[0]), item[0])))
        for _, coefficient in normalized:
            if max(coefficient.numerator.bit_length(), coefficient.denominator.bit_length()) > 4096:
                raise ValueError("bounded combined coefficient budget exhausted")
        object.__setattr__(self, "terms", normalized)

    @classmethod
    def scalar(cls, precision, coefficient):
        if type(coefficient) not in (int, Fraction):
            raise ValueError("internal scalar construction needs an exact integer or Fraction")
        return cls(precision, (((), Fraction(coefficient)),))

    @classmethod
    def generator(cls, precision, index):
        _precision(precision); _index(index)
        return cls(precision, (((index,), Fraction(1)),) if precision > 1 else ())

    def _same(self, other):
        if not isinstance(other, WordJet) or self.precision != other.precision:
            raise ValueError("word operations require the same typed precision")

    def add(self, other):
        self._same(other)
        if len(self.terms) + len(other.terms) > MAX_TERMS:
            raise ValueError("bounded term budget exhausted")
        return WordJet(self.precision, self.terms + other.terms)

    def neg(self):
        return WordJet(self.precision, tuple((w, -c) for w, c in self.terms))

    def mul(self, other):
        self._same(other)
        if len(self.terms) * len(other.terms) > MAX_PAIR_PRODUCTS:
            raise ValueError("bounded multiplication budget exhausted")
        result = {}
        for left, a in self.terms:
            for right, b in other.terms:
                if len(left) + len(right) < self.precision:
                    word = left + right
                    result[word] = result.get(word, Fraction(0)) + a*b
        return WordJet(self.precision, tuple(result.items()))

    def truncate(self, precision):
        _precision(precision)
        if precision > self.precision:
            raise ValueError("truncation cannot invent higher precision")
        return WordJet(precision, tuple((w, c) for w, c in self.terms if len(w) < precision))

    def inverse_one_minus(self):
        if dict(self.terms).get((), Fraction(0)):
            raise ValueError("geometric inverse requires exactly zero augmentation")
        unit = WordJet.scalar(self.precision, 1)
        result, power = unit, unit
        for _ in range(1, self.precision):
            power = power.mul(self)
            result = result.add(power)
        # Both sides matter in the noncommutative receiver.
        one_minus = unit.add(self.neg())
        if one_minus.mul(result) != unit or result.mul(one_minus) != unit:
            raise AssertionError("geometric inverse failed in the exact quotient")
        return result

    def rows(self):
        return [{"word": list(word), "coefficient": str(coefficient)}
                for word, coefficient in self.terms]


def compile_expression(expression, precision):
    """Evaluate the strict finite grammar at a chosen quotient precision."""
    _precision(precision)
    budget = [0]

    def walk(node, depth):
        budget[0] += 1
        if depth > MAX_DEPTH or budget[0] > MAX_NODES:
            raise ValueError("bounded expression budget exhausted")
        if type(node) is not dict or type(node.get("op")) is not str:
            raise ValueError("a literal typed grammar object is required")
        op = node["op"]
        expected = {"const": {"op", "value"}, "generator": {"op", "index"},
                    "add": {"op", "args"}, "mul": {"op", "args"},
                    "neg": {"op", "arg"}, "inverse_one_minus": {"op", "arg"}}
        if op not in expected or set(node) != expected[op]:
            raise ValueError("unknown operation or undeclared grammar fields")
        if op == "const":
            return WordJet.scalar(precision, _scalar(node["value"]))
        if op == "generator":
            return WordJet.generator(precision, _index(node["index"]))
        if op in ("add", "mul"):
            args = node["args"]
            if type(args) is not list or not 1 <= len(args) <= 16:
                raise ValueError("operations require a bounded nonempty argument list")
            result = WordJet.scalar(precision, 0 if op == "add" else 1)
            for arg in args:
                next_value = walk(arg, depth+1)
                result = result.add(next_value) if op == "add" else result.mul(next_value)
            return result
        value = walk(node["arg"], depth+1)
        return value.neg() if op == "neg" else value.inverse_one_minus()

    return walk(expression, 0)


def construct(packet):
    """Literal service: a certified finite native representative modulo I^p.

    The packet cannot request a different coefficient field, commuting cast,
    infinite homogeneous sum or ambient/solid completion. Bounds are service
    budgets, not mathematical bounds on the written all-degree theorem.
    """
    if type(packet) is not dict or set(packet) != {"precision", "expression"}:
        raise ValueError("packet needs exactly precision and expression")
    jet = compile_expression(packet["expression"], packet["precision"])
    return {"schema": "Theory302NativeWordJet-v1", "automatic_promotions": 0,
            "precision": jet.precision, "retained_degrees": [0, jet.precision-1],
            "terms": jet.rows(), "coefficient_field": "Q embedded in actual F",
            "native_letter": "index i denotes x_i=e B^i in actual A",
            "receiver": "B/J^precision injects into A/I^precision",
            "inverse_scope": "ordinary I-adic completed free F-word subalgebra only",
            "native_filtered_K_section": False, "solid_realization": False,
            "infinite_homogeneous_support_allowed": False}


def checks():
    x = {"op": "generator", "index": 0}
    y = {"op": "generator", "index": 1}
    q = {"op": "add", "args": [x, {"op": "mul", "args": [y, x]}]}
    expression = {"op": "inverse_one_minus", "arg": q}
    highest = compile_expression(expression, 9)
    compatibility = 0
    for precision in range(1, 10):
        assert highest.truncate(precision) == compile_expression(expression, precision)
        compatibility += 1
    commutator = compile_expression({"op": "add", "args": [
        {"op": "mul", "args": [x, y]},
        {"op": "neg", "arg": {"op": "mul", "args": [y, x]}}]}, 4)
    assert commutator.terms == (((0, 1), Fraction(1)), ((1, 0), Fraction(-1)))
    return {"schema": "Theory302NativeChecks-v1", "automatic_promotions": 0,
            "precision_compatibility_checks": compatibility,
            "highest_jet_term_count": len(highest.terms),
            "noncommutative_order_witness": commutator.rows(),
            "completion_authority": "written strict-filtration/inverse-limit proof",
            "inverse_series": "(1-x_0-x_1*x_0)^-1",
            "native_filtered_K_section": False, "analytic_or_solid_completion": False}


if __name__ == "__main__":
    import json
    print(json.dumps(checks(), indent=2))
