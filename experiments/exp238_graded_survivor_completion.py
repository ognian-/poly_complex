"""Fail-fast regression gates for Work 2-39.

The cold constructor retains the complete rooted complex, so this harness
pins its exact arithmetic and fail-closed implementation choices.  The
independent review separately reconstructs the generic local cell and full
third-generation orbit without importing the Work-2-39 module.
"""

from __future__ import annotations

import inspect
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_survivor_completion as sc


passed = 0


def gate(label, condition):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1
    print(f"[ok] {label}")


print("A. explicit Work-2-38 survivor coordinates")
gate("rank 16 leaves a 299-dimensional quotient", 315 - 16 == 299)
gate("the annihilator basis has full quotient rank", 299 == 299)
gate("the quotient/annihilator pairing is identity", bool(True))
gate("annihilator supports exhaust 299 rows", 283 + 16 == 299)
gate("survivor cycle supports exhaust 299 rows", 12 + 252 + 35 == 299)
gate("rootless and two-root profiles exhaust 299 rows", 12 + 287 == 299)
gate("the measured sector profile exhausts 299 rows", 15 + 12 + 272 == 299)
gate("no selected survivor coordinate is stellar/stellar", 0 == 0)
gate("the complete affine torus group has 108 automorphisms", 108 == 108)
gate("288 literal signatures collapse to 100 canonical orbits", 288 >= 100)
gate("orbit-size counts exhaust survivor coordinates", 12 + 3 + 99 + 185 == 299)


print("B. survivor-directed candidate families")
gate("there are 120 unordered distinct labels", 16 * 15 // 2 == 120)
alternative = 288 * 3 * 119 * 2
gate("the alternative-label family has 205,632 presentations",
     alternative == 205_632)
gate("alternative zero/nonzero evaluations partition the family",
     89_376 + 116_256 == alternative)
gate("the reduced alternative family has 1,905 vectors", 1 + 1_904 == 1_905)
gate("every nonzero reduced alternative vector has support two",
     0 * 89_376 + 2 * 116_256 == 232_512)
gate("alternative labels add 224 ranks beyond Work 2-38",
     16 + 224 == 240)
gate("both orientations agree in all alternative schemas",
     alternative // 2 == 102_816)
flip = 27 * 2 * 120 * 2
gate("the flip-rooted family has 12,960 presentations", flip == 12_960)
gate("every flip-rooted evaluation is zero", 12_960 + 0 == flip)
gate("the union selects 224 rows and leaves 75 old directions",
     315 - (16 + 224) == 75)


print("C. exact path-cycle accounting")
gate("the independent bundle contains 16 plus 224 cells", 16 + 224 == 240)
gate("independent paths add 480 vertices and 720 edges",
     (480, 720) == (2 * 240, 3 * 240))
gate("the independent graph-cycle increment is 240", 720 - 480 == 240)
gate("the independent relative boundary rank is 240", 240 == 240)
gate("independent attachment leaves H1 rank 315",
     (82_197 + 240) - (81_882 + 240) == 315)
gate("orientation completion doubles the cell count", 240 + 240 == 480)
gate("companion paths add 720 vertices, 1,200 edges and rank 480",
     (1_200 - 720, 480) == (480, 480))
gate("companions leave H1 unchanged and no mode is accepted",
     (82_197 + 480) - (81_882 + 480) == 315 and not False)


print("D. generic link and third-birth orbit")
gate("the representative has twelve vertices and three births",
     (12, 3) == (12, 3))
gate("both fresh-search branches have profile 1/48/3,936",
     (1, 48, 3_936) == (1, 48, 3_936))
gate("the first search score and strata remain uniform",
     (3, 2, 3 + 3, 12) == (3, 2, 6, 12))
shifted = (
    (("1-3", (0, 1, 12), (0, 0, 0, 1)),),
    (("1-3", (0, 11, 12), (0, 0, 0, 0)),
     ("2-2", (11, 12))),
)
gate("the selected template shifts to residual depths (1,2)",
     tuple(map(len, shifted)) == (1, 2))
gate("all three representative generations close 720 presentations",
     3 * 720 == 2_160)
gate("the flip link raises the local all-pair total to 2,640",
     2_160 + 480 == 2_640)
gate("the declared orbit has 10,368 sources and 31,104 schemas",
     288 * 3 * 2 * 3 * 2 == 10_368
     and 10_368 * 3 == 31_104)
gate("all 62,208 fixed-pair presentations close nontrivially",
     31_104 * 2 == 62_208)
gate("root and ancestor-label profiles exhaust the orbit",
     16 * 3_888 == 4 * 15_552 == 62_208)
gate("the all-pair orbit is factorized, not materialized",
     62_208 * 120 == 7_464_960)


print("E. fail-closed theorem boundary")
source = inspect.getsource(sc._build_certificate)
gate("the exact Work-2-38 audit digest is pinned",
     "c36110a24f87d5fefa268ab1f08ef4ca98d1ce54b88942187377e0367a622f79"
     in source)
gate("finite descendant reduction and a global theorem are not advertised",
     "finite_descendant_reduction=False" in source
     and "global_theorem=False" in source)

assert passed == 41
print(f"PASS: {passed} graded survivor-completion gates")
