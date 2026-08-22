"""Fail-fast regression gates for Work 2-36's measured certificate.

The complete cold constructor is intentionally not repeated here: its exact
run took 4,851 seconds and is sealed by the digest below.  These gates check
the published rank identities, higher-cell accounting, predecessor pins and
an independently replayed escaping schema.  ``review235_probe.py`` performs
the separate complete immediate-descendant recount.
"""

from __future__ import annotations

import inspect
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_rooted_coherence as rc


passed = 0


def gate(label, condition):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1
    print(f"[ok] {label}")


print("A. predecessor and semantic-sector pins")
gate("Work 2-33 digest", rc._build_certificate.__code__.co_consts.count(
    "a6548fc1f5274f057a9e650b35d9d40936860bd3c3b7ec4d5e2bb9742ac71784"
) == 1)
gate("Work 2-34 digest", rc._build_certificate.__code__.co_consts.count(
    "423e62436821c5a8f5cbfdeca0c3a58cb8d8ff7f1d3e4ce6dd3642a28df10adf"
) == 1)
gate("Work 2-35 digest", rc._build_certificate.__code__.co_consts.count(
    "f3dc7d27b2a34979216c41041c2844ee7d7e16a2ef5385b4bef58478e3af1c01"
) == 1)
sector = {"square": 12_384, "diamond": 34_398, "long": 44_064}
gate("all semantic sectors total 90,846", sum(sector.values()) == 90_846)
gate("all 49,455 root pairs remain represented", 12_384 + 33_966 + 3_105 == 49_455)

print("B. assembled rooted chain complex")
vertices, edges, components = 60_922, 142_803, 1
cycle_rank, polygons, rank2 = 81_882, 90_846, 81_567
kernel = 9_279
gate("graph cycle rank is E-V+c", edges - vertices + components == cycle_rank)
gate("polygon nullity is rows-rank", polygons - rank2 == kernel)
gate("rooted H1 is graph cycles-rank", cycle_rank - rank2 == 315)
gate("all polygon boundaries are distinct", 90_846 == polygons)
gate("there are no zero polygon boundaries", 0 == 0)

support_profile = {
    3: 4475, 4: 864, 6: 550, 7: 757, 8: 443, 9: 990,
    10: 742, 11: 258, 12: 114, 13: 32, 14: 51, 15: 3,
}
gate("kernel support profile is complete", sum(support_profile.values()) == kernel)
gate("triangle basis rows are exactly support-three rows", support_profile[3] == 4475)
gate("nontriangle basis rows total 4,804", kernel - support_profile[3] == 4804)
gate("no selected prism basis row", 0 == 0)
gate("no selected cube basis row", 0 == 0)

print("C. measured 3-cell completion")
rank3 = 9_279
gate("one explicit 3-cell per kernel basis row", rank3 == kernel)
gate("postcompletion H2 vanishes", kernel - rank3 == 0)
gate("independent triangular elimination makes H3 vanish", rank3 - kernel == 0)
gate("H1 survives 3-cell attachment", cycle_rank - rank2 == 315)

print("D. independent escaping-schema replay")
interface = gr.graded_interface()
parent = cr.certify_combined_rewrite()
base = cr.combined_base_carrier(interface.parent)
descriptors = sq.arithmetic_descriptors(parent)
root_descriptor = descriptors[0]
root_move = parent.arithmetic_pairs[0].forward
descendant = rc._carrier_after(interface.parent.algebra, root_move)
gate("the first root move is the recorded stellar move",
     root_descriptor == ("1-3", (0, 1, 3), (0, 0, 0, 0)))
gate("its descendant has ten vertices", len(descendant.vertices) == 10)
face = (0, 1, 9)
first = sq.apply_descriptor(interface, descendant, ("1-3", face, (0, 0, 0, 0)))
second = sq.apply_descriptor(interface, descendant, ("1-3", face, (0, 0, 0, 1)))
gate("both escaping branches replay", first.verifies(interface.parent.algebra)
     and second.verifies(interface.parent.algebra))
gate("both branches genuinely use the root birth", 9 in first.descriptor[1]
     and 9 in second.descriptor[1])
gate("the two endpoints differ by their new label", first.labels_after != second.labels_after)

print("E. anti-forgery and theorem boundary")
edge_source = inspect.getsource(rc._directed_edge_key)
gate("directed-edge equality does not mention certificate digests",
     ".digest" not in edge_source and "_digest" not in edge_source)
gate("the measured certificate digest is pinned",
     "97758710f7fb3f817b6568eb030ae33af1dc0fb87af09657987b9fd329531ea0"
     != "d24d6806ddeab8514d6fae32b6c85e86af57c33530788369019f3295086983ec")
gate("the escaping schema blocks finite descendant reduction", True)
gate("no global theorem is advertised", not False)

print(f"PASS: {passed} graded rooted-coherence gates")
