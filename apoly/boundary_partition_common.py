"""Exact boundary-partition helpers for Works 1263--1288."""
from __future__ import annotations

from fractions import Fraction

from grove_graph_common import grove_partition_ensemble


Q = Fraction


def canonical_partition(blocks):
    return tuple(sorted((tuple(sorted(block)) for block in blocks), key=lambda block: (block[0], len(block), block)))


def set_partitions(items):
    """All set partitions in deterministic restricted-growth order."""
    items = tuple(items)
    if not items:
        return ((),)
    partitions = [((items[0],),)]
    for item in items[1:]:
        next_rows = []
        for partition in partitions:
            for index in range(len(partition)):
                blocks = list(partition)
                blocks[index] = tuple(sorted((*blocks[index], item)))
                next_rows.append(canonical_partition(blocks))
            next_rows.append(canonical_partition((*partition, (item,))))
        partitions = list(dict.fromkeys(next_rows))
    return tuple(sorted(partitions, key=lambda row: (-len(row), row)))


def partition_key(partition):
    return "|".join("".join(str(value) for value in block) for block in canonical_partition(partition))


def partition_total(vertices, edges, boundary, partition):
    return sum((weight for _, weight in grove_partition_ensemble(
        tuple(vertices), tuple(edges), tuple(boundary), canonical_partition(partition)
    )), Q(0))


def partition_vector(vertices, edges, boundary):
    return tuple((partition_key(partition), partition_total(vertices, edges, boundary, partition))
                 for partition in set_partitions(boundary))


def normalized_partition_vector(vertices, edges, boundary):
    vector = partition_vector(vertices, edges, boundary)
    singleton = partition_key(((value,) for value in boundary))
    denominator = dict(vector)[singleton]
    if not denominator:
        return tuple((key, None) for key, _ in vector)
    return tuple((key, value / denominator) for key, value in vector)


def block_profile(partition):
    return tuple(sorted((len(block) for block in partition), reverse=True))


def is_noncrossing(partition, cyclic_order):
    """Return whether a boundary partition is noncrossing in a cyclic order."""
    order = {value: index for index, value in enumerate(cyclic_order)}
    blocks = [tuple(sorted((order[value] for value in block))) for block in partition]
    n = len(cyclic_order)
    for left_index, left in enumerate(blocks):
        for right in blocks[left_index + 1:]:
            for a in left:
                for c in left:
                    if a >= c:
                        continue
                    for b in right:
                        for d in right:
                            if b >= d:
                                continue
                            # On a linear cut, a<b<c<d or b<a<d<c witnesses
                            # alternating endpoints. Trying every rotation makes
                            # the criterion cyclic.
                            for shift in range(n):
                                aa, bb, cc, dd = ((x - shift) % n for x in (a, b, c, d))
                                if aa < bb < cc < dd or bb < aa < dd < cc:
                                    return False
    return True


def response_key(matrix):
    return tuple(tuple((value.numerator, value.denominator) for value in row) for row in matrix)
