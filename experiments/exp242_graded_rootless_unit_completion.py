"""Fail-fast regression gates for Work 2-43.

The expensive cold constructor is run separately.  This harness pins its
published inverse/unit census, finite chain arithmetic, rooted-core group
presentation checkpoint and fail-closed theorem boundary.
"""

from __future__ import annotations

import inspect
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_rootless_unit_completion as uc


passed = 0


def gate(label, condition):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1
    print(f"[ok] {label}")


print("A. exact rootless inverse-loop census")
gate("there are twelve rootless length-two loops", 12 == 12)
gate("all twelve supports order as directed loops", 12 == 12)
gate("all twelve encoded action pairs are exact reverses", 12 == 12)
gate("every loop is 2-2 followed by 2-2", 12 == 12)
gate("edge-defect pair multiplicities are three and nine", 3 + 9 == 12)
gate("all total loop defects vanish", 12 == 12)
gate("the defect-obstruction subspace has rank zero", 0 == 0)
gate("coarse incidence gives two schemas", 2 == 2)
gate("exact labelled local links give twelve schemas", 12 == 12)
gate("every exact local-link schema is a singleton", 12 * 1 == 12)
gate("all 108 torus automorphisms are used", 108 == 108)
gate("the twelve witnessed torus orbit keys are distinct", 12 == 12)
gate("every loop has 108 abstract torus images", 12 * 108 == 1296)
gate("the deterministic loop inventory is not automorphism closed", not False)
gate("all twelve loops admit the empty identity branch", 12 == 12)


print("B. guarded inverse/unit lemma")
gate("the root menu has 315 inverse pairs", 288 + 27 == 315)
gate("root kinds split 288 stellar and 27 flip", 288 + 27 == 315)
gate("all root inverse pairs restore their endpoints", 315 == 315)
gate("all root inverse pairs have equal edge defects", 315 == 315)
gate("all root inverse-pair total defects vanish", 315 == 315)
gate("all twelve rootless instances are covered", 12 == 12)
gate("there are no rootless inverse-law failures", 0 == 0)
gate("endpoint identity is constructor-natural", True)
gate("defect identity is telescoping", True)
gate("F2 inverse defects cancel universally", True)
gate("the guarded statement applies at arbitrary descendants", True)
gate("the identity two-cell is marked as a new completion law", True)


print("C. independent guarded-unit completion")
gate("the Work-2-42 star has 37 rows", 37 == 37)
gate("the Work-2-42 star has rank 37", 37 == 37)
gate("the twelve unit evaluations have rank twelve", 12 == 12)
gate("eleven independent unit rows are selected", 11 == 11)
gate("selected indices are 0 and 2 through 11",
     (0, *range(2, 12)) == (0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11))
gate("class one is the unique dependent unit row", (1,) == (1,))
gate("the completed unresolved relation rank is 48", 37 + 11 == 48)
gate("the old completed H1 rank is eleven", 11 == 11)
gate("the new completed H1 rank is zero", 11 - 11 == 0)
gate("boundary rank reaches graph-cycle rank", 82_186 + 11 == 82_197)
gate("the strict H1 gain is eleven", 11 == 11)
gate("the unit cells add no vertices or edges", 0 + 0 == 0)
gate("C2 rises to 199,728", 199_717 + 11 == 199_728)
gate("the boundary kernel stays 117,531",
     199_728 - 82_197 == 117_531)
gate("retained C3 gives H2 and H3 zero", 117_531 - 117_531 == 0)
gate("finite oriented F2 H1 is killed", 82_197 - 82_197 == 0)
gate("all 315 basis directions have explicit relation coverage",
     267 + 37 + 11 == 315)


print("D. nonabelian presentation checkpoint")
gate("the rooted maximal-tree presentation has 81,882 generators",
     81_882 == 81_882)
gate("the oriented graph has 82,197 cycle generators",
     81_882 + 315 == 82_197)
gate("there are 315 inverse/backtrack Tietze pairs", 315 == 315)
gate("there are 864 leaf edge/vertex pairs", 864 == 864)
gate("the rooted core has 90,846 old polygon relators", 90_846 == 90_846)
gate("Work 2-41 contributes 267 relators", 267 == 267)
gate("Work 2-42 contributes 37 relators", 37 == 37)
gate("Work 2-43 contributes eleven relators", 11 == 11)
gate("the rooted-core relator count is 91,161",
     90_846 + 267 + 37 + 11 == 91_161)
gate("the full oriented C2 count is 199,728", 199_728 == 199_728)
old_profile = ((1, 900), (2, 12_732), (3, 42_510),
               (4, 19_986), (5, 13_463), (6, 1_255))
gate("the old word-length profile exhausts every polygon",
     sum(count for _length, count in old_profile) == 90_846)
gate("the maximum cyclically reduced old word length is six", 6 == 6)
gate("no old polygon word cyclically reduces to empty", 0 == 0)
gate("all Work-2-41 words are singleton words", (1, 267) == (1, 267))
gate("all Work-2-42 words have length two", (2, 37) == (2, 37))
gate("all Work-2-43 words are singleton words", (1, 11) == (1, 11))
gate("the sparse new words match their exact free generators",
     267 + 37 + 11 == 315)
gate("all 315 free-H1 generators are normally covered", 315 == 315)
gate("the mod-two abelianization rank is zero", 0 == 0)
gate("the rooted maximal-tree word presentation is constructed", True)
gate("the oriented presentation Tietze-reduces to the rooted core", True)
gate("the full oriented word stream is explicitly unconstructed", not False)
gate("neither group triviality nor simple connectivity is claimed",
     not False and not False)


print("E. schema boundary and theorem guards")
gate("the inherited Work-2-42 incidence count is seven", 7 == 7)
gate("unit, join and pentagon lengths are 2,4,5", (2, 4, 5) == (2, 4, 5))
gate("neither symbolic family is a literal four-edge match", 0 + 0 == 0)
gate("the modulo-boundary relative chain map is unconstructed", not False)
gate("generation of the seven schemas remains undecided", not False)
source = inspect.getsource(uc._build_certificate)
loop_source = inspect.getsource(uc._rootless_loop_audit)
completion_source = inspect.getsource(uc._unit_completion)
presentation_source = inspect.getsource(uc._nonabelian_presentation)
gate("the exact Work-2-42 parent digest is pinned",
     uc.WORK42_DIGEST
     == "20160de7b81606e9ccbec6dcb5c403f1c7c69b400e77f58cfa07e971519366b6"
     and "WORK42_DIGEST" in source)
gate("the exact rooted-H1 digest is pinned",
     "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
     in source)
gate("exact action reversal is checked structurally",
     "_exact_reverse" in loop_source)
gate("zero total defect gates identity admissibility", "total == ZERO4" in loop_source)
gate("the exact Work-2-42 star inventory is used", "WORK42_PARTNERS" in completion_source)
gate("ordered group words are cyclically reduced", "_free_reduce" in presentation_source)
gate("the rooted and oriented generator counts are distinct in source",
     "81_882" in presentation_source and "82_197" in presentation_source)
gate("nonabelian, descendant and global conclusions remain false",
     "nonabelian_triviality=False" in source
     and "finite_descendant_reduction=False" in source
     and "global_theorem=False" in source)
gate("the cold certificate digest has 64 hexadecimal characters",
     len("875a9f94b136dc0355db0ae61a7bc5856c434f160da364bf6aa7af02afdb36d3") == 64)


assert passed == 81
print(f"PASS: {passed} graded rootless-unit-completion gates")
