"""Bounded source-instance checks, not whole-paper or atlas theorem promotion."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement


P1 = ["00000", "10000", "01000", "10100", "01100", "10010", "01010",
      "11110", "00001", "10001", "01001", "00101", "00011"]
PSTAR = ["0000", "0001", "1100", "1010", "1001", "0110", "0101", "0011", "1111"]
HEIGHT_ROWS = [("01100", "10001", "10100", "01001"),
               ("10100", "00011", "10010", "00101"),
               ("01010", "00101", "01100", "00011"),
               ("10010", "01001", "01010", "10001")]


def check_02778():
    vectors = [tuple(map(int, vertex)) for vertex in P1]
    target = (1, 1, 1, 1, 2)
    fiber = [c for c in combinations_with_replacement(range(len(vectors)), 3)
             if tuple(sum(vectors[i][j] for i in c) for j in range(5)) == target]
    counts = [tuple(c.count(i) for i in range(len(vectors))) for c in fiber]
    # At fixed multidegree the positive difference has the same degree as the
    # negative difference. A common monomial factor leaves a degree<=2 move.
    edges = [(i, j) for i, j in combinations(range(len(fiber)), 2)
             if sum(max(0, a - b) for a, b in zip(counts[i], counts[j])) <= 2]
    remaining = set(range(len(fiber)))
    components = []
    while remaining:
        todo, component = [min(remaining)], set()
        while todo:
            current = todo.pop()
            if current in component:
                continue
            component.add(current)
            todo.extend(b if a == current else a for a, b in edges
                        if a == current or b == current)
        remaining -= component
        components.append(sorted(component))
    star_vectors = [tuple(map(int, vertex)) for vertex in PSTAR]
    hole = (1, 1, 1, 0)
    decompositions = [(a, b) for a, b in combinations_with_replacement(range(9), 2)
                      if tuple(star_vectors[a][j] + star_vectors[b][j]
                               for j in range(4)) == hole]
    cone_vertices = ["0000", "1100", "1010", "0110"]
    cone_sum = tuple(sum(Fraction(int(vertex[j]), 2) for vertex in cone_vertices)
                     for j in range(4))
    height_sum = dict.fromkeys(P1, 0)
    for a, b, c, d in HEIGHT_ROWS:
        height_sum[a] += 1
        height_sum[b] += 1
        height_sum[c] -= 1
        height_sum[d] -= 1
    assert len(fiber) == 5 and sorted(map(len, components)) == [1, 4]
    assert not decompositions and cone_sum == hole
    assert all(value == 0 for value in height_sum.values())
    return {"fiber_monomials": [[P1[i] for i in c] for c in fiber],
            "quadratic_edges": edges, "components": components,
            "Pstar_decompositions": decompositions, "height_sum": height_sum,
            "scope": "exact displayed instances only; no census or atlas binding",
            "automatic_promotions": 0}


if __name__ == "__main__":
    import json
    print(json.dumps(check_02778(), sort_keys=True, indent=2))
