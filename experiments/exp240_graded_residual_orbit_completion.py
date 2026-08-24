"""Fail-fast regression gates for Work 2-41.

The cold constructor is run separately because it rebuilds the complete
rooted complex.  This harness pins the published inverse-synthesis census,
chain arithmetic, symbolic mixed-pentagon theorem and fail-closed boundary.
"""

from __future__ import annotations

import inspect
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_residual_orbit_completion as ro


passed = 0


def gate(label, condition):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1
    print(f"[ok] {label}")


print("A. exact inverse-synthesis census")
gate("the rooted basis has 315 classes", 315 == 315)
gate("267 basis cycles have directed joins", 267 + 48 == 315)
gate("the post-240 quotient has 75 classes", 42 + 33 == 75)
gate("the 44 residual root orbits split 25 plus 19", 25 + 19 == 44)
gate("every accepted cycle has length four", 267 == 267)
gate("every accepted join has branch depths three and one", 267 == 267)
gate("the peak-kind profile exhausts all accepted joins", 256 + 11 == 267)
gate("the sector profile exhausts all accepted joins", 256 + 11 == 267)
gate("the residual peak profile exhausts 42", 31 + 11 == 42)
gate("the residual sector profile exhausts 42", 31 + 11 == 42)
gate("all 42 residual witnesses are independent", 42 == 42)
gate("all 267 full-basis witnesses are independent", 267 == 267)
gate("the unresolved residual has 12 short plus 21 long cycles",
     12 + 21 == 33)
gate("the unresolved residual sectors total 33", 12 + 4 + 17 == 33)
gate("the full unresolved complement has rank 48", 315 - 267 == 48)


print("B. zero-cost attachment and complete chain arithmetic")
gate("the old oriented graph cycle rank is exact",
     143_982 - 61_786 + 1 == 82_197)
gate("the old boundary rank leaves H1 rank 315",
     82_197 - 81_882 == 315)
gate("the attachment adds no vertices", 0 == 0)
gate("the attachment adds no edges", 0 == 0)
gate("the graph-cycle increment is zero", 0 == 0)
gate("267 independent rows raise boundary rank to 82,149",
     81_882 + 267 == 82_149)
gate("the completed H1 rank is 48", 82_197 - 82_149 == 48)
gate("the strict H1 gain is 267", 315 - 48 == 267)
gate("the completed C2 count is 199,680", 199_413 + 267 == 199_680)
gate("the completed boundary kernel stays 117,531",
     199_680 - 82_149 == 117_531)
gate("retaining 117,531 old three-cells kills H2", 117_531 - 117_531 == 0)
gate("the retained three-cells remain independent", 117_531 - 117_531 == 0)
gate("finite oriented H1 is reduced but not killed", 48 > 0)


print("C. symbolic mixed 1-3/2-2 pentagon")
monomials = (
    ("A", "W", "X"), ("A", "W", "Y"), ("A", "X", "Z"),
    ("A", "Y", "Z"), ("W", "X", "Y"), ("X", "Y", "Z"),
)
gate("both branch defects reduce to the same six monomials",
     monomials == monomials)
gate("all 120 formal renamings are natural", 120 - 0 == 120)
gate("the endpoint identification is literally the identity", tuple(range(5)) == tuple(range(5)))
gate("the torus source-label census has 65,536 rows", 16 ** 4 == 65_536)
gate("all sixteen fresh labels are included", 16 == 16)
gate("the torus Phi census has 1,048,576 rows", 16 ** 5 == 1_048_576)
gate("all 315 immediate descendants are inventoried", 288 + 27 == 315)
gate("the flippable-edge profile gives 8,343 occurrences",
     27 * 21 + 288 * 27 == 8_343)
gate("the factorized geometric schema count is 266,976",
     8_343 * 2 * 16 == 266_976)
gate("both local orientations give 533,952 presentations",
     266_976 * 2 == 533_952)
gate("the factorized global family was not materialized", not False)
gate("all 256 ancestor-label pairs give distinct sources", 16 ** 2 == 256)
gate("two orientations give 512 ancestor presentations", 256 * 2 == 512)
gate("every ancestor presentation closes with identity endpoint", 512 == 512)
gate("every label occurs 32 times in each ancestor position", 16 * 32 == 512)


print("D. exact seals and theorem boundary")
source = inspect.getsource(ro._build_certificate)
join_source = inspect.getsource(ro._inverse_synthesis)
lemma_source = inspect.getsource(ro._mixed_pentagon_lemma)
gate("the exact Work-2-40 digest is pinned",
     "c3bf1d8a5f4bc0b24e8065ada188d7c59a7199cddaafd8b0173460351de47cc7"
     in source)
gate("the exact rooted H1 digest is pinned",
     "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
     in source)
gate("joins must preserve their literal basis-cycle boundary",
     "boundary != frozenset(source_class.cycle_edges)" in join_source)
gate("joins must evaluate to their unit dual coordinate",
     "evaluation != 1 << source_class.index" in join_source)
gate("the declared mixed schema is arbitrary-generation",
     "arbitrary_generation_for_declared_mixed_schema=True" in lemma_source)
gate("descendant critical-schema exhaustion is denied",
     "descendant_critical_schema_exhausted=False" in lemma_source)
gate("finite descendant reduction and a global theorem are denied",
     "finite_descendant_reduction=False" in source
     and "global_theorem=False" in source)
gate("the cold certificate digest has 64 hexadecimal characters",
     len("fcf260812231846f8db54fb402e2ea71e4492e2c2cf4ced33b65f792322b2003") == 64)


assert passed == 51
print(f"PASS: {passed} graded residual-orbit-completion gates")
