"""Root-qualified guard for the frozen advisory graph constructor.

This emits symbolic cycle formulas, not a native search port or equality proof.
"""
import importlib.util
from pathlib import Path

_source = Path(__file__).parents[1] / 'geometry/graph_chow_v1.py'
_spec = importlib.util.spec_from_file_location('t364_frozen_graph', _source)
_frozen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_frozen)


def tensor_cycle(pairs, coefficients):
    if not isinstance(pairs, (tuple, list)) or not isinstance(coefficients, (tuple, list)):
        raise ValueError('literal pair and coefficient sequences required')
    if not pairs or len(pairs) != len(coefficients):
        raise ValueError('positive number of actual pairs and matching coefficients required')
    if any(not isinstance(p, (tuple, list)) or len(p) != 2 for p in pairs):
        raise ValueError('every correspondence uses exactly two slots')
    slots = [v for p in pairs for v in p]
    if any(type(v) is not int for v in slots):
        raise ValueError('exact integer tensor slots required; booleans excluded')
    if sorted(slots) != list(range(len(slots))):
        raise ValueError('every tensor slot exactly once required')
    for c in coefficients:
        if not isinstance(c, (tuple, list)) or len(c) != 2:
            raise ValueError('two rational five by five matrices per pair required')
        for a in c:
            if not isinstance(a, (tuple, list)) or len(a) != 5:
                raise ValueError('five by five matrices required')
            if any(not isinstance(r, (tuple, list)) or len(r) != 5 for r in a):
                raise ValueError('five by five matrices required')
            for r in a:
                for v in r:
                    if isinstance(v, (bool, float, complex)):
                        raise ValueError('exact rational coefficients required')
                    _frozen.Q(v)
    result = _frozen.tensor_cycle(pairs, coefficients)
    inversions = sum(slots[i] > slots[j] for i in range(len(slots)) for j in range(i + 1, len(slots)))
    result['graded_middle_tensor_comparison_sign'] = (-1) ** inversions
    result['contract'] = 'root-qualified disjoint ordered pairs; actual Chow product; target coefficients supplied'
    return result


if __name__ == '__main__':
    import json
    z = [[0 for _ in range(5)] for _ in range(5)]
    c = (z, z)
    valid = tensor_cycle([(0, 2), (1, 3)], [c, c])
    assert valid['codimension'] == 6 and valid['graded_middle_tensor_comparison_sign'] == -1
    bad = [([(0, 1, 2, 3)], [c]), ([(False, 1)], [c]), ([(0.0, 1)], [c]), ([(0, 0)], [c]), ([(0, 2)], [c]), ([], [])]
    rejected = []
    for pairs, coefficients in bad:
        try:
            tensor_cycle(pairs, coefficients)
        except ValueError as e:
            rejected.append(str(e))
        else:
            raise AssertionError('hostile accepted')
    print(json.dumps(dict(status='PASS',valid_crossing_sign=-1,hostile_rejections=rejected,search_native=False,automatic_promotions=0)))
