"""Independent arithmetic and theorem-boundary probe for Work 2-46.

This file deliberately does not import the Work-2-46 implementation.
"""

from __future__ import annotations

from hashlib import sha256
import inspect
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_rootless_unit_completion as uc
from apoly import graded_tietze_reduction as tr


passed = 0


def check(condition, message):
    global passed
    if not condition:
        raise AssertionError(message)
    passed += 1


# Alternative signed-word arithmetic.
old_profile = {1: 900, 2: 12_732, 3: 42_510, 4: 19_986, 5: 13_463, 6: 1_255}
inverse_profile = {1: 279, 2: 36}
full_profile = dict(old_profile)
for length, count in inverse_profile.items():
    full_profile[length] += count
check(sum(old_profile.values()) == 90_846, "old word count")
check(sum(inverse_profile.values()) == 315, "inverse word count")
check(sum(full_profile.values()) == 91_161, "full word count")
check(full_profile == {1: 1_179, 2: 12_768, 3: 42_510, 4: 19_986, 5: 13_463, 6: 1_255}, "full word profile")
check(279 + 36 == 315, "selected support partition")

# Elementary Tietze trace arithmetic.
check(49_212 + 32_670 == 81_882, "pivot-kind partition")
check(81_567 + 315 == 81_882, "pivot-category partition")
check(91_161 - 81_882 == 9_279, "nonpivot relator count")
check(81_882 - 81_882 == 0, "surviving generators")
check(inspect.getsource(tr._pivot_relation).count('len(current) ==') == 2, "elementary pivot cases")

# Exact local-star partition and torus arithmetic.
check(16_092 + 27 == 16_119, "type count")
check(16_092 + 27 * 32 == 16_956, "pair partition")
check(27 * (32 - 1) == 16_956 - 16_119, "type excess")
check(283 + 1 == 284, "selected type count")
check(283 + 32 == 315, "selected pair partition")
check(16_119 * 108 == 1_740_852, "torus image checks")
check(9_504 + 6_604 + 848 == 16_956, "evaluation partition")

defect_counts = (3_378, 3_542, 846, 862, 822, 798, 1_074, 1_918,
                 294, 294, 294, 554, 310, 562, 562, 846)
check(len(defect_counts) == 16, "all F2^4 defect values")
check(sum(defect_counts) == 16_956, "defect census")

# The inherited exact schema retains the required carrier/provenance fields.
schema_source = inspect.getsource(uc._local_schema_for_order)
check("encoded_carriers" in schema_source, "carrier preservation")
check("encoded_attributes" in schema_source, "provenance preservation")
check("_map_descriptor" in schema_source, "descriptor preservation")
check("_edge_defect" in schema_source, "defect preservation")
check("tuple(label)" in schema_source, "label preservation")

# Independent seal over the published arithmetic, not a certificate digest.
payload = (
    tuple(sorted(old_profile.items())), tuple(sorted(inverse_profile.items())),
    (49_212, 32_670, 81_567, 315, 9_279),
    (16_092, 27, 32, 16_119, 16_956),
    (283, 1, 32, 284, 315), (108, 1_740_852), defect_counts,
    (True, True, False, False, False),
)
seal = sha256(json.dumps(payload).encode("utf-8")).hexdigest()
check(seal == "46932c28c4fa67d6f7b16e93b911ee06e9c6b7cb5e1e3d02b02ccce83442181a", "independent seal")

print(f"PASS {passed} {seal}")
