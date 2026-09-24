#!/usr/bin/env python3
"""Independent finite enumeration for Theory 256's graph-cohomology tower.

This checks finite quotients only.  It does not numerically certify a
derived-limit or condensed-category theorem.
"""

from __future__ import annotations

import itertools
import json


GRAPHS = {
    "tree": (4, ((0, 1), (1, 2), (2, 3))),
    "cycle": (4, ((0, 1), (1, 2), (2, 3), (3, 0))),
    "theta": (2, ((0, 1), (0, 1), (0, 1))),
}
MODULI = (2, 3, 4, 8, 9)


def components(vertices: int, edges: tuple[tuple[int, int], ...]) -> int:
    neighbors = [set() for _ in range(vertices)]
    for u, v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    unseen = set(range(vertices))
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            for neighbor in neighbors[stack.pop()] & unseen:
                unseen.remove(neighbor)
                stack.append(neighbor)
    return count


def one_case(
    name: str, vertices: int, edges: tuple[tuple[int, int], ...], modulus: int
) -> dict[str, int | str]:
    # Enumerate all 0-cochains; the image set is computed independently of
    # the spanning-forest/SNF formula used in the theorem.
    image = {
        tuple((labels[v] - labels[u]) % modulus for u, v in edges)
        for labels in itertools.product(range(modulus), repeat=vertices)
    }
    image_size = len(image)
    h0_size = modulus**vertices // image_size
    h1_size = modulus ** len(edges) // image_size
    c = components(vertices, edges)
    b1 = len(edges) - vertices + c
    assert h0_size == modulus**c
    assert h1_size == modulus**b1
    return {
        "graph": name,
        "modulus": modulus,
        "vertices": vertices,
        "edges": len(edges),
        "components": c,
        "cycle_rank": b1,
        "image_size": image_size,
        "h0_size": h0_size,
        "h1_size": h1_size,
    }


def compute() -> dict:
    cases = [
        one_case(name, vertices, edges, modulus)
        for name, (vertices, edges) in GRAPHS.items()
        for modulus in MODULI
    ]
    return {"schema": "Theory256-finite-graph-enumeration-v1", "cases": cases}


def main() -> None:
    print(json.dumps(compute(), sort_keys=True))


if __name__ == "__main__":
    main()
