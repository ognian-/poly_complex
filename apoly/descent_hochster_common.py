"""Finite exact helpers for the Stacky Descent--Hochster campaign.

The module begins with Coxeter systems represented by explicit right actions.
Later Works extend it with face-poset, bar, and Morse constructions.  Nothing
here imports the frozen evidence or the source paper's implementation.
"""
from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from fractions import Fraction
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


Face = frozenset[int]
FaceChain = tuple[Face, ...]
BarGenerator = tuple[Element, FaceChain]


@dataclass(frozen=True, slots=True)
class AbstractComplex:
    vertices: tuple[int, ...]
    faces: tuple[Face, ...]

    @classmethod
    def from_facets(cls, vertices: Iterable[int], facets: Iterable[Iterable[int]]):
        vertices = tuple(sorted(set(vertices)))
        face_set: set[Face] = {frozenset()}
        for facet_values in facets:
            facet = frozenset(facet_values)
            if not facet <= set(vertices):
                raise ValueError("facet outside declared ground set")
            values = tuple(sorted(facet))
            for mask in range(1 << len(values)):
                face_set.add(frozenset(values[i] for i in range(len(values)) if mask & (1 << i)))
        faces = tuple(sorted(face_set, key=lambda face: (len(face), tuple(sorted(face)))))
        return cls(vertices, faces)

    @classmethod
    def simplex(cls, rank: int):
        vertices = tuple(range(rank))
        return cls.from_facets(vertices, (vertices,))

    @classmethod
    def boundary_simplex(cls, rank: int):
        vertices = tuple(range(rank))
        return cls.from_facets(vertices, (tuple(v for v in vertices if v != missing)
                                          for missing in vertices))

    def contains(self, face: Iterable[int]) -> bool:
        return frozenset(face) in set(self.faces)

    def induced(self, subset: Iterable[int]):
        subset = frozenset(subset)
        facets = maximal_faces(tuple(face for face in self.faces if face <= subset))
        return AbstractComplex.from_facets(self.vertices, facets)

    def strict_chains(self, simplex_degree: int) -> tuple[FaceChain, ...]:
        if simplex_degree < 0:
            return ()
        target_length = simplex_degree + 1
        answer: list[FaceChain] = []

        def extend(chain: FaceChain):
            if len(chain) == target_length:
                answer.append(chain); return
            last = chain[-1]
            for face in self.faces:
                if len(face) > len(last) and last < face:
                    extend(chain + (face,))

        for face in self.faces:
            extend((face,))
        return tuple(answer)

    @property
    def max_chain_degree(self) -> int:
        return max((len(face) for face in self.faces), default=0)


def maximal_faces(faces: Iterable[Face]) -> tuple[Face, ...]:
    faces = tuple(set(faces))
    return tuple(sorted((face for face in faces if not any(face < other for other in faces)),
                        key=lambda face: (len(face), tuple(sorted(face)))))


def matrix_rank_q(matrix: tuple[tuple[int, ...], ...] | list[list[int]]) -> int:
    if not matrix:
        return 0
    columns = len(matrix[0])
    if columns == 0:
        return 0
    work = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [entry / scale for entry in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [a - scale * b for a, b in zip(work[row], work[rank])]
        rank += 1
        if rank == len(work):
            break
    return rank


def matrix_rank_mod(matrix, prime: int) -> int:
    if not matrix:
        return 0
    columns = len(matrix[0])
    work = [[int(value) % prime for value in row] for row in matrix]
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(entry * inverse) % prime for entry in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def all_abstract_complexes(rank: int) -> tuple[AbstractComplex, ...]:
    """All labelled downsets of 2^[rank], including ghost vertices."""
    vertices = tuple(range(rank))
    all_faces = tuple(frozenset(i for i in vertices if mask & (1 << i))
                      for mask in range(1 << rank))
    answer = []
    for selection in range(1 << len(all_faces)):
        chosen = {all_faces[i] for i in range(len(all_faces)) if selection & (1 << i)}
        if frozenset() not in chosen:
            continue
        if all(all(frozenset(subset) in chosen
                   for size_mask in range(1 << len(face))
                   for subset in [[value for j, value in enumerate(sorted(face)) if size_mask & (1 << j)]])
               for face in chosen):
            answer.append(AbstractComplex(vertices, tuple(sorted(chosen, key=lambda f: (len(f), tuple(sorted(f)))))))
    return tuple(answer)


def relative_simplicial_complex(large: AbstractComplex, small: AbstractComplex,
                                prime: int) -> tuple[int, ...]:
    """Homology dimensions of augmented C~(large)/C~(small) over F_prime."""
    if not set(small.faces) <= set(large.faces):
        raise ValueError("small is not a subcomplex")
    max_degree = max((len(face) - 1 for face in large.faces), default=-1)
    bases = tuple(tuple(face for face in large.faces if len(face) - 1 == degree and face not in set(small.faces))
                  for degree in range(max_degree + 1))
    boundaries = [zero_matrix(0, len(bases[0])) if bases else tuple()]
    for degree in range(1, len(bases)):
        target = {face: i for i, face in enumerate(bases[degree - 1])}
        matrix = [[0 for _ in bases[degree]] for _ in bases[degree - 1]]
        for column, face in enumerate(bases[degree]):
            ordered = tuple(sorted(face))
            for j, vertex in enumerate(ordered):
                boundary_face = frozenset(set(face) - {vertex})
                if boundary_face in target:
                    matrix[target[boundary_face]][column] += (-1) ** j
        boundaries.append(tuple(tuple(row) for row in matrix))
    ranks = tuple(matrix_rank_mod(boundary, prime) for boundary in boundaries)
    return tuple(len(bases[q]) - ranks[q] - (ranks[q + 1] if q + 1 < len(ranks) else 0)
                 for q in range(len(bases)))


def reduced_homology_mod(complex_: AbstractComplex, subset: Iterable[int],
                         prime: int) -> dict[int, int]:
    """Augmented reduced simplicial homology of the induced subcomplex."""
    allowed = frozenset(subset)
    faces = tuple(face for face in complex_.faces if face <= allowed)
    max_degree = max((len(face) - 1 for face in faces), default=-1)
    bases = {degree: tuple(face for face in faces if len(face) - 1 == degree)
             for degree in range(-1, max_degree + 1)}
    boundaries = {}
    for degree in range(0, max_degree + 1):
        target = {face: i for i, face in enumerate(bases[degree - 1])}
        matrix = [[0 for _ in bases[degree]] for _ in bases[degree - 1]]
        for column, face in enumerate(bases[degree]):
            for j, vertex in enumerate(sorted(face)):
                boundary_face = frozenset(set(face) - {vertex})
                matrix[target[boundary_face]][column] += (-1) ** j
        boundaries[degree] = tuple(tuple(row) for row in matrix)
    ranks = {degree: matrix_rank_mod(boundary, prime) for degree, boundary in boundaries.items()}
    answer = {}
    for degree in range(-1, max_degree + 1):
        outgoing = ranks.get(degree, 0)
        incoming = ranks.get(degree + 1, 0)
        answer[degree] = len(bases[degree]) - outgoing - incoming
    return answer


def bar_relative_homology(large: ParabolicBar, small: ParabolicBar,
                          prime: int) -> tuple[int, ...]:
    """Homology of the total-degree quotient large/small over F_prime."""
    system = large.diagram.system
    if system.name != small.diagram.system.name:
        raise ValueError("bar systems differ")
    small_generators = {generator for basis in small.basis_by_q for generator in basis}
    large_by_total: dict[int, list[BarGenerator]] = {}
    for q, basis in enumerate(large.basis_by_q):
        for generator in basis:
            if generator not in small_generators:
                total = 2 * system.lengths[generator[0]] + q
                large_by_total.setdefault(total, []).append(generator)
    max_degree = max(large_by_total, default=0)
    bases = tuple(tuple(large_by_total.get(degree, ())) for degree in range(max_degree + 1))
    lookup = tuple({generator: i for i, generator in enumerate(basis)} for basis in bases)
    large_lookup_q = tuple({generator: i for i, generator in enumerate(basis)} for basis in large.basis_by_q)
    boundaries = [zero_matrix(0, len(bases[0]))]
    for total in range(1, len(bases)):
        matrix = [[0 for _ in bases[total]] for _ in bases[total - 1]]
        for column, generator in enumerate(bases[total]):
            label, chain = generator; q = len(chain) - 1
            if q == 0:
                continue
            source_col = large_lookup_q[q][generator]
            for target_generator, row_in_q in large_lookup_q[q - 1].items():
                coefficient = large.boundaries[q][row_in_q][source_col]
                if coefficient and target_generator in lookup[total - 1]:
                    matrix[lookup[total - 1][target_generator]][column] += coefficient
        boundaries.append(tuple(tuple(row) for row in matrix))
    ranks = tuple(matrix_rank_mod(boundary, prime) for boundary in boundaries)
    return tuple(len(bases[q]) - ranks[q] - (ranks[q + 1] if q + 1 < len(ranks) else 0)
                 for q in range(len(bases)))


def zero_matrix(rows: int, columns: int) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(0 for _ in range(columns)) for _ in range(rows))


def matmul_int(left, right) -> tuple[tuple[int, ...], ...]:
    rows = len(left)
    inner = len(right)
    columns = len(right[0]) if right else 0
    if left and len(left[0]) != inner:
        raise ValueError("matrices do not compose")
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(inner))
                       for j in range(columns)) for i in range(rows))


@dataclass(frozen=True, slots=True)
class ParabolicCoefficientDiagram:
    system: FiniteCoxeter
    complex: AbstractComplex

    def stalk(self, face: Face) -> tuple[Element, ...]:
        return self.system.minimal_coset_representatives(face)

    def map_label(self, source: Face, target: Face, label: Element):
        if not source <= target:
            raise ValueError("face map requires inclusion")
        if label not in self.stalk(source):
            raise ValueError("label absent from source stalk")
        return label if label in self.stalk(target) else None

    def functorial(self) -> bool:
        for source in self.complex.faces:
            for middle in self.complex.faces:
                if not source <= middle:
                    continue
                for target in self.complex.faces:
                    if not middle <= target:
                        continue
                    for label in self.stalk(source):
                        first = self.map_label(source, middle, label)
                        composite = None if first is None else self.map_label(middle, target, first)
                        if composite != self.map_label(source, target, label):
                            return False
        return True


@dataclass(frozen=True, slots=True)
class ParabolicBar:
    diagram: ParabolicCoefficientDiagram
    basis_by_q: tuple[tuple[BarGenerator, ...], ...]
    boundaries: tuple[tuple[tuple[int, ...], ...], ...]

    @classmethod
    def build(cls, diagram: ParabolicCoefficientDiagram):
        complex_ = diagram.complex
        basis_by_q: list[tuple[BarGenerator, ...]] = []
        for q in range(complex_.max_chain_degree + 1):
            generators = []
            for chain in complex_.strict_chains(q):
                generators.extend((label, chain) for label in diagram.stalk(chain[0]))
            basis_by_q.append(tuple(generators))
        boundaries = [zero_matrix(0, len(basis_by_q[0]))]
        for q in range(1, len(basis_by_q)):
            targets = {generator: i for i, generator in enumerate(basis_by_q[q - 1])}
            matrix = [[0 for _ in basis_by_q[q]] for _ in basis_by_q[q - 1]]
            for column, (label, chain) in enumerate(basis_by_q[q]):
                first_label = diagram.map_label(chain[0], chain[1], label)
                if first_label is not None:
                    target = (first_label, chain[1:])
                    matrix[targets[target]][column] += 1
                for j in range(1, q + 1):
                    target_chain = chain[:j] + chain[j + 1:]
                    matrix[targets[(label, target_chain)]][column] += (-1) ** j
            boundaries.append(tuple(tuple(row) for row in matrix))
        return cls(diagram, tuple(basis_by_q), tuple(boundaries))

    def d_squared_zero(self) -> bool:
        return all(not any(any(value for value in row) for row in matmul_int(
            self.boundaries[q - 1], self.boundaries[q]))
            for q in range(2, len(self.boundaries)))

    def homology_dimensions_by_q(self) -> tuple[int, ...]:
        ranks = tuple(matrix_rank_q(matrix) for matrix in self.boundaries)
        return tuple(len(self.basis_by_q[q]) - ranks[q]
                     - (ranks[q + 1] if q + 1 < len(ranks) else 0)
                     for q in range(len(self.basis_by_q)))

    def block(self, label: Element):
        bases = tuple(tuple(generator for generator in basis if generator[0] == label)
                      for basis in self.basis_by_q)
        boundaries = [zero_matrix(0, len(bases[0]))]
        for q in range(1, len(bases)):
            source_indices = [i for i, generator in enumerate(self.basis_by_q[q]) if generator[0] == label]
            target_indices = [i for i, generator in enumerate(self.basis_by_q[q - 1]) if generator[0] == label]
            matrix = tuple(tuple(self.boundaries[q][i][j] for j in source_indices)
                           for i in target_indices)
            boundaries.append(matrix)
        return ParabolicBar(self.diagram, bases, tuple(boundaries))


@dataclass(frozen=True, slots=True)
class RelativeOrderPair:
    complex: AbstractComplex
    descent: tuple[int, ...]
    basis_by_q: tuple[tuple[FaceChain, ...], ...]
    boundaries: tuple[tuple[tuple[int, ...], ...], ...]

    @classmethod
    def build(cls, complex_: AbstractComplex, descent: Iterable[int]):
        descent = tuple(sorted(set(descent)))
        dset = set(descent)
        bases = tuple(tuple(chain for chain in complex_.strict_chains(q)
                            if not (set(chain[0]) & dset))
                      for q in range(complex_.max_chain_degree + 1))
        boundaries = [zero_matrix(0, len(bases[0]))]
        for q in range(1, len(bases)):
            targets = {chain: i for i, chain in enumerate(bases[q - 1])}
            matrix = [[0 for _ in bases[q]] for _ in bases[q - 1]]
            for column, chain in enumerate(bases[q]):
                for j in range(q + 1):
                    target = chain[:j] + chain[j + 1:]
                    if target in targets:
                        matrix[targets[target]][column] += (-1) ** j
            boundaries.append(tuple(tuple(row) for row in matrix))
        return cls(complex_, descent, bases, tuple(boundaries))

    def d_squared_zero(self) -> bool:
        return all(not any(any(value for value in row) for row in matmul_int(
            self.boundaries[q - 1], self.boundaries[q]))
            for q in range(2, len(self.boundaries)))

    def homology_dimensions_by_q(self) -> tuple[int, ...]:
        ranks = tuple(matrix_rank_q(matrix) for matrix in self.boundaries)
        return tuple(len(self.basis_by_q[q]) - ranks[q]
                     - (ranks[q + 1] if q + 1 < len(ranks) else 0)
                     for q in range(len(self.basis_by_q)))


def bar_block_equals_relative_pair(bar: ParabolicBar, label: Element) -> bool:
    block = bar.block(label)
    relative = RelativeOrderPair.build(bar.diagram.complex,
                                       bar.diagram.system.right_descents(label))
    stripped = tuple(tuple(chain for _, chain in basis) for basis in block.basis_by_q)
    return stripped == relative.basis_by_q and block.boundaries == relative.boundaries


__all__ = [
    "AbstractComplex", "FiniteCoxeter", "ParabolicBar",
    "ParabolicCoefficientDiagram", "RelativeOrderPair", "all_abstract_complexes",
    "all_subsets", "bar_block_equals_relative_pair", "bar_relative_homology", "dihedral",
    "expected_poincare", "left_descents_type_a", "matmul_int",
    "matrix_rank_mod", "matrix_rank_q", "maximal_faces", "permutation_compose",
    "permutation_inverse", "reduced_homology_mod", "relative_simplicial_complex",
    "type_a", "type_b", "zero_matrix",
]
