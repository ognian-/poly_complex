"""Finite exact helpers for the Stacky Descent--Hochster campaign.

The module begins with Coxeter systems represented by explicit right actions.
Later Works extend it with face-poset, bar, and Morse constructions.  Nothing
here imports the frozen evidence or the source paper's implementation.
"""
from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from itertools import permutations, product
from typing import Callable, Hashable, Iterable


Element = Hashable
RightAction = Callable[[Element, int], Element]


@dataclass(frozen=True, slots=True)
class FiniteCoxeter:
    name: str
    generators: tuple[str, ...]
    identity: Element
    elements: tuple[Element, ...]
    lengths: dict[Element, int]
    right_action: RightAction

    @property
    def rank(self) -> int:
        return len(self.generators)

    def right_multiply(self, element: Element, generator: int) -> Element:
        return self.right_action(element, generator)

    def right_descents(self, element: Element) -> tuple[int, ...]:
        length = self.lengths[element]
        return tuple(i for i in range(self.rank)
                     if self.lengths[self.right_multiply(element, i)] < length)

    def minimal_coset_representatives(self, subset: Iterable[int]) -> tuple[Element, ...]:
        subset = tuple(sorted(set(subset)))
        return tuple(element for element in self.elements
                     if all(self.lengths[self.right_multiply(element, i)]
                            > self.lengths[element] for i in subset))

    def parabolic_elements(self, subset: Iterable[int]) -> tuple[Element, ...]:
        subset = tuple(sorted(set(subset)))
        seen = {self.identity}; queue = deque((self.identity,))
        while queue:
            element = queue.popleft()
            for generator in subset:
                target = self.right_multiply(element, generator)
                if target not in seen:
                    seen.add(target); queue.append(target)
        return tuple(sorted(seen, key=lambda x: (self.lengths[x], repr(x))))

    def parabolic_longest(self, subset: Iterable[int]) -> Element:
        elements = self.parabolic_elements(subset)
        return max(elements, key=lambda x: (self.lengths[x], repr(x)))

    def length_distribution(self) -> tuple[int, ...]:
        counts = Counter(self.lengths.values())
        return tuple(counts[i] for i in range(max(counts, default=-1) + 1))

    def descent_fibres(self) -> dict[tuple[int, ...], tuple[Element, ...]]:
        fibres: dict[tuple[int, ...], list[Element]] = {}
        for element in self.elements:
            fibres.setdefault(self.right_descents(element), []).append(element)
        return {descent: tuple(sorted(values, key=lambda x: (self.lengths[x], repr(x))))
                for descent, values in sorted(fibres.items())}


def _enumerate_group(name: str, generators: tuple[str, ...], identity: Element,
                     right_action: RightAction) -> FiniteCoxeter:
    lengths = {identity: 0}; queue = deque((identity,))
    while queue:
        element = queue.popleft()
        for generator in range(len(generators)):
            target = right_action(element, generator)
            if target not in lengths:
                lengths[target] = lengths[element] + 1
                queue.append(target)
    elements = tuple(sorted(lengths, key=lambda x: (lengths[x], repr(x))))
    return FiniteCoxeter(name, generators, identity, elements, lengths, right_action)


def type_a(rank: int) -> FiniteCoxeter:
    """The Coxeter system A_rank as permutations of rank+1 positions."""
    if rank < 1:
        raise ValueError("rank must be positive")
    identity = tuple(range(rank + 1))

    def action(element: Element, generator: int) -> Element:
        values = list(element)
        values[generator], values[generator + 1] = values[generator + 1], values[generator]
        return tuple(values)

    return _enumerate_group(f"A{rank}", tuple(f"s{i + 1}" for i in range(rank)),
                            identity, action)


def type_b(rank: int) -> FiniteCoxeter:
    """The signed-permutation Coxeter system B_rank."""
    if rank < 2:
        raise ValueError("this campaign uses B_rank for rank at least two")
    identity = tuple(range(1, rank + 1))

    def action(element: Element, generator: int) -> Element:
        values = list(element)
        if generator == 0:
            values[0] = -values[0]
        else:
            values[generator - 1], values[generator] = values[generator], values[generator - 1]
        return tuple(values)

    return _enumerate_group(f"B{rank}", tuple(["s0"] + [f"s{i}" for i in range(1, rank)]),
                            identity, action)


def dihedral(m: int) -> FiniteCoxeter:
    """The Coxeter system I2(m), as two reflections of an m-gon."""
    if m < 3:
        raise ValueError("m must be at least three")
    identity = tuple(range(m))
    reflections = (
        tuple((-i) % m for i in range(m)),
        tuple((1 - i) % m for i in range(m)),
    )

    def action(element: Element, generator: int) -> Element:
        right = reflections[generator]
        return tuple(element[right[i]] for i in range(m))

    return _enumerate_group(f"I2({m})", ("s", "t"), identity, action)


def all_subsets(rank: int) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(i for i in range(rank) if mask & (1 << i))
                 for mask in range(1 << rank))


def permutation_compose(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(left[right[i]] for i in range(len(left)))


def permutation_inverse(element: tuple[int, ...]) -> tuple[int, ...]:
    answer = [0] * len(element)
    for index, value in enumerate(element):
        answer[value] = index
    return tuple(answer)


def left_descents_type_a(system: FiniteCoxeter, element: tuple[int, ...]) -> tuple[int, ...]:
    if not system.name.startswith("A"):
        raise ValueError("left_descents_type_a is a type-A helper")
    return system.right_descents(permutation_inverse(element))


def expected_poincare(system_name: str) -> tuple[int, ...]:
    known = {
        "A2": (1, 2, 2, 1),
        "A3": (1, 3, 5, 6, 5, 3, 1),
        "B2": (1, 2, 2, 2, 1),
        "B3": (1, 3, 5, 7, 8, 8, 7, 5, 3, 1),
        "I2(5)": (1, 2, 2, 2, 2, 1),
    }
    return known[system_name]


__all__ = [
    "FiniteCoxeter", "all_subsets", "dihedral", "expected_poincare",
    "left_descents_type_a", "permutation_compose", "permutation_inverse",
    "type_a", "type_b",
]
