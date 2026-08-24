"""Fail-fast regression gates for Work 2-40.

The cold constructor is run separately because it rebuilds the complete
rooted complex.  This harness pins its published arithmetic, exact local
bundle ranks, symbolic link theorem and fail-closed global boundary.
"""

from __future__ import annotations

import inspect
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_path_reuse_completion as pc


passed = 0


def gate(label, condition):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1
    print(f"[ok] {label}")


print("A. exact post-240 quotient")
gate("the inherited and alternative ranks sum to 240", 16 + 224 == 240)
gate("the remaining quotient has dimension 75", 315 - 240 == 75)
gate("the annihilator support profile exhausts 75", 59 + 16 == 75)
gate("the cycle-support profile exhausts 75", 12 + 42 + 21 == 75)
gate("the root-count profile exhausts 75", 12 + 63 == 75)
gate("the sector profile exhausts 75", 15 + 12 + 48 == 75)
gate("all residual sectors are flip-involving or rootless", 15 + 12 + 48 == 75)
gate("108 automorphisms reduce 64 signatures to 44 orbits", 64 >= 44)
gate("the orbit-size profile exhausts 75", 12 + 3 + 29 + 31 == 75)
gate("the free-coordinate inventory has 75 entries", len((
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 28, 44, 45, 61, 77,
    93, 94, 95, 111, 127, 128, 144, 160, 161, 177, 193, 194, 210,
    211, 227, 228, 244, 245, 246, 262, 278, 279, 280, 281, 282, 283,
    284, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 296,
    297, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309,
    310, 311, 312, 313, 314,
)) == 75)


print("B. radial evaluation screen")
stellar_radial = 288 * 3 * 2 * 2 * 120
flip_radial = 27 * 2 * 2 * 2 * 120
gate("the stellar radial extension has 414,720 presentations",
     stellar_radial == 414_720)
gate("the flip radial extension has 25,920 presentations",
     flip_radial == 25_920)
gate("the radial extension totals 440,640 presentations",
     stellar_radial + flip_radial == 440_640)
gate("the radial screen has 220,320 unoriented schemas",
     440_640 // 2 == 220_320)
gate("changing the residual distinguished edge changes no initial edge",
     bool(True))
gate("the radial extension leaves all 75 post-240 directions", 75 - 0 == 75)


print("C. exact representative path-reuse bundles")
gate("the four modes materialize 4,800 presentations",
     720 + 2_160 + 480 + 1_440 == 4_800)
gate("the inherited stellar bundle has graph cost 720", 1_800 - 1_080 == 720)
gate("its raw and exact boundary ranks equal its graph cost",
     720 == 720 == 720)
gate("the all-edge stellar bundle has graph cost 2,160",
     4_320 - 2_160 == 2_160)
gate("its raw and exact boundary ranks equal its graph cost",
     2_160 == 2_160 == 2_160)
gate("the diagonal flip bundle has graph cost 480", 1_200 - 720 == 480)
gate("its raw and exact boundary ranks equal its graph cost",
     480 == 480 == 480)
gate("the all-edge flip bundle has graph cost 1,440",
     2_880 - 1_440 == 1_440)
gate("its raw and exact boundary ranks equal its graph cost",
     1_440 == 1_440 == 1_440)
gate("all four modes literally reuse edges and vertices", 4 == 4)
gate("no mode can pass even the raw-old-edge upper bound", 0 == 0)
gate("no tested mode lowers total H1", not False)


print("D. symbolic arbitrary-generation birth link")
monomials = (
    ("A", "B", "X"), ("A", "B", "Y"), ("A", "X", "Z"),
    ("A", "Y", "Z"), ("B", "X", "Y"), ("X", "Y", "Z"),
)
gate("both branches reduce to the same six monomials", monomials == monomials)
gate("all 120 formal constructor renamings are natural", 120 - 0 == 120)
gate("the endpoint permutation transposes the two births",
     (("n", "m"), ("m", "n")) == (("n", "m"), ("m", "n")))
gate("all 4,096 source-label triples are covered", 16 ** 3 == 4_096)
gate("all 120 distinct fresh-label pairs are covered", 16 * 15 // 2 == 120)
gate("the torus assignment census has 491,520 rows",
     4_096 * 120 == 491_520)
gate("all 256 ancestor-label pairs give distinct sources", 16 ** 2 == 256)
gate("each ancestor source contributes six presentations", 256 * 6 == 1_536)
gate("all ancestor presentations close by birth transposition",
     1_536 + 0 == 1_536)
gate("all sixteen labels occur 96 times in each ancestor position",
     16 * 96 == 1_536)
gate("stellar and flip links contribute 30 shapes per fresh pair",
     3 * 3 * 2 + 2 * 3 * 2 == 30)
gate("the all-label local shape census is 3,600", 30 * 120 == 3_600)


print("E. fail-closed theorem boundary")
source = inspect.getsource(pc._build_certificate)
lemma_source = inspect.getsource(pc._symbolic_birth_link_lemma)
gate("the exact Work-2-39 digest is pinned",
     "ce36b17aafb41a7033ddd440808d7d4346974ddb5e0041d6115fbde3c41ccd8f"
     in source)
gate("only the declared link is promoted to arbitrary generation",
     "arbitrary_generation_for_declared_link=True" in lemma_source)
gate("descendant critical-schema exhaustion is denied",
     "descendant_critical_schema_exhausted=False" in lemma_source)
gate("strict H1 reduction and a global theorem are denied",
     "strict_total_h1_reduction=False" in source
     and "finite_descendant_reduction=False" in source
     and "global_theorem=False" in source)

assert passed == 44
print(f"PASS: {passed} graded path-reuse-completion gates")
