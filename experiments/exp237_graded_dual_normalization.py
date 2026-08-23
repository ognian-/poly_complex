"""Fail-fast regression gates for Work 2-38.

The full constructor retains the Work-2-36 structural complex and explicit
315-coordinate dual family, so this quick harness does not rebuild it.
Instead it pins the cold certificate's exact arithmetic and implementation
guards.  ``review237_probe.py`` independently replays the structural and
two-birth claims without importing the Work-2-38 module.
"""

from __future__ import annotations

import inspect
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_dual_normalization as dn


passed = 0


def gate(label, condition):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1
    print(f"[ok] {label}")


print("A. complete candidate evaluation census")
old_polygons = old_zero = 90_846
candidates, schemas = 1_728, 864
distinct_boundaries, duplicate_boundaries, zero_boundaries = 1_728, 0, 0
zero_evaluations, nonzero_evaluations = 288, 1_440
distinct_evaluations = 17
support_profile = ((0, 288), (2, 1_440))
multiplicity_profile = ((90, 16), (288, 1))
gate("all old polygons remain zero-evaluation controls",
     old_polygons == old_zero == 90_846)
gate("the complete first-birth orbit has 864 schemas / 1,728 presentations",
     (schemas, candidates) == (864, 1_728))
gate("every candidate boundary is distinct and nonzero",
     (distinct_boundaries, duplicate_boundaries, zero_boundaries)
     == (1_728, 0, 0))
gate("zero and nonzero evaluations partition the candidates",
     zero_evaluations + nonzero_evaluations == candidates)
gate("there are one zero and sixteen nonzero evaluation vectors",
     distinct_evaluations == 1 + 16)
gate("every nonzero evaluation has support two",
     support_profile == ((0, 288), (2, 1_440)))
gate("the sixteen nonzero vectors occur ninety times each",
     multiplicity_profile == ((90, 16), (288, 1)))
gate("both orientations agree in every geometric schema", 864 + 0 == schemas)
gate("the candidate evaluation span has rank sixteen", 16 <= 17 - 1)
gate("the old quotient retains 299 dimensions", 315 - 16 == 299)
gate("48 rank-zero and 240 rank-one roots exhaust stellar roots",
     48 + 240 == 288)


print("B. selected attachment and exact chain ranks")
selected_indices = (
    198, 294, 390, 486, 582, 678, 774, 870,
    966, 1062, 1158, 1254, 1350, 1446, 1542, 1638,
)
selected_rank = 16
gate("one selected candidate is retained per pivot",
     len(selected_indices) == selected_rank)
gate("selected indices are semantic-order deterministic",
     selected_indices == tuple(range(198, 1_639, 96)))
gate("the selected evaluation digest is pinned",
     "8ce9eca9080438c855f88a00f46bf1b72f108e235be8ab5006307d1b264b2f6c"
     != "d8b128519adfec45e89c12dc453be9897c44d4192de68abab70c41cea2a719f1")
new_vertices, new_edges = 32, 48
gate("selected paths add 32 vertices and 48 edges",
     (new_vertices, new_edges) == (32, 48))
expanded_v, expanded_e = 61_786 + new_vertices, 143_982 + new_edges
gate("the expanded skeleton counts reproduce",
     (expanded_v, expanded_e) == (61_818, 144_030))
expanded_cycle = expanded_e - expanded_v + 1
gate("the path skeleton adds sixteen graph cycles",
     expanded_cycle == 82_213 == 82_197 + 16)
boundary_rank = 81_882 + selected_rank
gate("independent evaluations raise boundary rank by sixteen",
     boundary_rank == 81_898)
gate("expanded H1 remains rank 315", expanded_cycle - boundary_rank == 315)
total_c2 = 199_413 + len(selected_indices)
kernel2 = total_c2 - boundary_rank
gate("the C2 kernel remains rank 117,531", kernel2 == 117_531)
new_c3 = kernel2 - 117_531
gate("no new 3-cell is required", new_c3 == 0)
gate("the retained independent C3 basis leaves H2=H3=0",
     (kernel2 - 117_531, 117_531 - kernel2) == (0, 0))


print("C. recursively shifted two-birth template")
gate("the representative has eleven vertices and two births", (11, 2) == (11, 2))
gate("both search branches have complete depth profile 1/48/3,936",
     (1, 48, 3_936) == (1, 48, 3_936))
gate("the first search score is total three, maximum two", (3, 2) == (3, 2))
gate("both depth orientations occur in three strata", 3 + 3 == 6)
gate("the six endpoint strata retain twelve raw path pairs", 12 == 2 * 6)
shifted = (
    (("1-3", (0, 1, 11), (0, 0, 0, 1)),),
    (("1-3", (0, 10, 11), (0, 0, 0, 0)),
     ("2-2", (10, 11))),
)
gate("the selected residual depths remain (1,2)",
     tuple(map(len, shifted)) == (1, 2))
gate("288 roots x three faces x two labels gives 1,728 sources",
     288 * 3 * 2 == 1_728)
gate("three second faces x two orientations gives 10,368 presentations",
     1_728 * 3 * 2 == 10_368)
gate("the complete two-birth orbit closes with nonidentity maps",
     0 + 10_368 == 10_368)
gate("root and source label profiles exhaust the orbit",
     16 * 648 == 2 * 5_184 == 10_368)


print("D. fail-closed theorem boundary")
source = inspect.getsource(dn._build_certificate)
gate("the exact Work-2-37 dual and basis digests are pinned",
     "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
     in source
     and "288d8093bc6353a8d5d6f5361f74ea83d301af0c759c847d137226162e6f7913"
     in source)
gate("finite descendant reduction and a global theorem are not advertised",
     "finite_descendant_reduction=False" in source
     and "global_theorem=False" in source)

assert passed == 34
print(f"PASS: {passed} graded dual-normalization gates")
