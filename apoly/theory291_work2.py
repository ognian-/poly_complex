"""Native q=3 Work2 incidence, basepoint and integral detector companion."""
from __future__ import annotations

from itertools import product
from pathlib import Path
import json
import sys

import sympy as sp

# The retained Theory158 module predates package-relative imports.
APOLY = str(Path(__file__).resolve().parent)
if APOLY not in sys.path:
    sys.path.insert(0, APOLY)
from theory158_work2_chow import oriented_tower
from theory290_hodge import king_stable, representation


def blowdown_coordinates(A, B):
    if len(A) != 3 or len(B) != 3:
        raise ValueError("this receiver is the actual q=3 cell only")
    return tuple(A[j] * sp.prod(B[k] for k in range(3) if k != j) for j in range(3))


def stable_basepoint_audit():
    stable = []
    for bits in product((0, 1), repeat=6):
        A, B = bits[:3], bits[3:]
        if not king_stable(A, B):
            continue
        coords = blowdown_coordinates(A, B)
        assert any(coords)
        assert sum(A) >= 2 and sum(B) >= 2
        assert all(a or b for a, b in zip(A, B))
        stable.append((A, B))
    # The apparent basepoint (infinity,infinity,zero) is not stable.
    hostile_A, hostile_B = (1, 1, 0), (0, 0, 1)
    assert blowdown_coordinates(hostile_A, hostile_B) == (0, 0, 0)
    assert not king_stable(hostile_A, hostile_B)
    return {"all_supports_enumerated": 64, "stable_supports": len(stable),
            "basepoints_on_stable_locus": 0,
            "infinity_infinity_zero": {"basepoint": True, "stable": False,
                                       "source2_sink2_theta": 1}}


def inherited_cell_audit():
    words, cells, boundaries = oriented_tower(3)
    assert [len(level) for level in cells] == [6, 6, 1]
    boundary = boundaries[2][0]
    vertex_boundary = [0] * 6
    t = sp.Symbol("t", nonzero=True)
    rows = []
    for e, sign in sorted(boundary.items()):
        low, high = sorted(cells[1][e])
        for v, coefficient in boundaries[1][e].items():
            vertex_boundary[v] += sign * coefficient
        A, B = representation(words[low], words[high], t, 1)
        coords = blowdown_coordinates(A, B)
        common = [j for j in range(3) if words[low][j] == words[high][j]]
        assert len(common) == 1
        fixed = common[0]
        collapsed = words[low][fixed] == -1
        if collapsed:
            assert all(coords[j] == 0 for j in range(3) if j != fixed)
            assert coords[fixed] != 0
        else:
            assert coords[fixed] == 0
        rows.append({"edge": e, "vertices": [low, high], "incidence": sign,
                     "word_low": list(words[low]), "word_high": list(words[high]),
                     "projective_coordinates": list(map(str, coords)),
                     "collapsed": collapsed, "fixed_sink": fixed})
    assert vertex_boundary == [0] * 6
    assert [r["edge"] for r in rows if not r["collapsed"]] == [1, 2, 4]
    return {"q": 3, "cell_counts": [6, 6, 1], "words": words,
            "unique_two_cell": sorted(cells[2][0]), "edge_rows": rows,
            "vertex_double_boundary": vertex_boundary,
            "formal_cancellation_used_as_filler": False}


def generic_line_detector(edge_multiplicity=1, orientation=1):
    if not isinstance(edge_multiplicity, int) or edge_multiplicity < 1:
        raise ValueError("positive integral edge multiplicity required")
    if orientation not in (-1, 1):
        raise ValueError("orientation must be +1 or -1")
    a, b, c = sp.symbols("a b c", nonzero=True)
    # In inherited edge order: e1 (line y=0, sign -), e2 (z=0,+), e4 (x=0,+).
    values = {1: -a / c, 2: -a / b, 4: -b / c}
    signs = {1: -1, 2: 1, 4: 1}
    output = sp.cancel(sp.prod(values[e] ** (signs[e] * edge_multiplicity * orientation) for e in values))
    assert output == (-1) ** edge_multiplicity
    return {"generic_field": "k(a,b,c)", "line": "a*x+b*y+c*z=0",
            "edge_values": {str(k): str(v) for k, v in values.items()},
            "signed_product": str(output), "orientation": orientation,
            "edge_multiplicity": edge_multiplicity,
            "characteristic_guard": "char(k)!=2",
            "detector_nontrivial": output != 1,
            "exact_class_order_computed": False,
            "neutral_detector_implies_filler": False}


def evidence():
    return {"schema": "theory291-work2-integral-obstruction-v1",
            "automatic_promotions": 0,
            "basepoint_audit": stable_basepoint_audit(),
            "inherited_cell": inherited_cell_audit(),
            "integral_detector": generic_line_detector(),
            "reverse_orientation": generic_line_detector(orientation=-1),
            "squared_character_hostile": generic_line_detector(edge_multiplicity=2),
            "native_integral_filler": "obstructed by -1 detector",
            "rational_filler_or_exact_torsion_order_claimed": False,
            "higher_q_or_157_seams_claimed": False}


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2, sort_keys=True))
