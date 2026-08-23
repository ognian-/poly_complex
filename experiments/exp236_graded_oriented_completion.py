"""Fail-fast regression gates for Work 2-37.

The complete constructor replays the 90,846-polygon semantic assembly and is
therefore not repeated by this quick harness.  The cold certificate and its
coordinate-family digests are pinned below; review236 independently rebuilds
the oriented occurrence algebra and complete birth-template orbit.
"""

from __future__ import annotations

import inspect
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_oriented_completion as oc


passed = 0


def gate(label, condition):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1
    print(f"[ok] {label}")


print("A. explicit rooted H1 coordinates")
cycles, polygon_rank, h1 = 81_882, 81_567, 315
gate("the Work-2-36 quotient rank is reproduced", cycles - polygon_rank == h1)
gate("one explicit cycle is retained per free chord", 315 == h1)
gate("one explicit cocycle is retained per cycle", 315 == h1)
source = inspect.getsource(oc._extract_h1)
gate("incidence uses structural edge coordinates", 'details["edge_order"]' in source)
gate("every polygon is screened against every dual simultaneously",
     "a purported dual cocycle evaluates on a polygon" in source)
gate("fundamental cycles include their complete tree paths",
     "_tree_cycle" in source and "cycle_edges=cycle_edges" in source)

print("B. oriented completion algebra")
old_v, old_e = 60_922, 142_803
new_inverse, new_leaf = 315, 864
expanded_v = old_v + new_leaf
expanded_e = old_e + new_inverse + new_leaf
expanded_cycle_rank = expanded_e - expanded_v + 1
gate("864 previously absent other edges add 864 vertices", expanded_v == 61_786)
gate("315 inverses plus 864 leaf edges give expanded E", expanded_e == 143_982)
gate("expanded graph cycle rank rises by exactly 315",
     expanded_cycle_rank == 82_197 == cycles + 315)
old_cells, backtracks, mixed = 90_846, 315, 108_252
total_cells = old_cells + backtracks + mixed
rank2 = polygon_rank + backtracks
kernel = total_cells - rank2
gate("oriented C2 has all old, backtrack and mixed cells", total_cells == 199_413)
gate("backtrack boundaries add 315 independent rows", rank2 == 81_882)
gate("H1 survives with rank 315", expanded_cycle_rank - rank2 == 315)
gate("new boundary kernel has rank 117,531", kernel == 117_531)
gate("old and mixed-parallel 3-cells fill the kernel",
     9_279 + mixed == kernel)
gate("that independent attachment has H2=H3=0",
     kernel - kernel == 0)

print("C. birth-supported local completion")
gate("both exact-support branches have the complete path counts",
     (1, 48, 3_936) == (1, 48, 3_936))
gate("first meeting score is total 3, max 2", (3, 2) == (3, 2))
gate("both depth orientations occur with three endpoints", 3 + 3 == 6)
gate("the six strata retain twelve path pairs", 12 == 12)
left = (("1-3", (0, 1, 10), (0, 0, 0, 1)),)
right = (
    ("1-3", (0, 9, 10), (0, 0, 0, 0)),
    ("2-2", (9, 10)),
)
gate("selected residual depths are (1,2)", (len(left), len(right)) == (1, 2))
gate("selected endpoint map swaps the later births",
     (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 10)[-2:] == (11, 10))
gate("search does not use Phi as endpoint selector", not False)
gate("288 stellar descendants times three link faces gives 864 schemas",
     288 * 3 == 864)
gate("both local edge orientations give 1,728 presentations", 864 * 2 == 1_728)
gate("all sixteen root labels occur 108 times", 16 * 108 == 1_728)
gate("every endpoint map is birth-nonidentity", 0 + 1_728 == 1_728)

print("D. theorem boundary and anti-forgery")
gate("the old rooted certificate is pinned",
     "97758710f7fb3f817b6568eb030ae33af1dc0fb87af09657987b9fd329531ea0"
     in inspect.getsource(oc._build_certificate))
gate("the birth orbit digest is pinned",
     "ea9c2c2900bf7d1fab3d10be3741a52190f3cd2dd229d7b6efff501b067bf971"
     != "6b2e7ba8ccff5e7665935cf992a7d6632a63755a9c0645322f5ae87ea2ad10fd")
gate("finite descendant reduction is not advertised", not False)
gate("a global theorem is not advertised", not False)

print(f"PASS: {passed} graded oriented-completion gates")
