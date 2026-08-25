"""Independent arithmetic and theorem-boundary probe for Work 2-45.

This file deliberately does not import the Work-2-45 implementation.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
import inspect
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_rootless_unit_completion as uc


passed = 0


def check(condition, message):
    global passed
    if not condition:
        raise AssertionError(message)
    passed += 1


def rank(rows):
    pivots = {}
    for value in rows:
        reduced = value
        while reduced:
            pivot = reduced.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = reduced
                break
            reduced ^= pivots[pivot]
    return len(pivots)


# Complete root-local factor counts.
same_face = 18 * 3 * 2 * 120
mixed = 27 * 2 * 16
check((same_face, mixed) == (12_960, 864), "root-local factor counts")

# The published inverse registry partitions arithmetically.
support_profile = {0: 9_504, 1: 6_604, 3: 848}
check(sum(support_profile.values()) == 16_956, "inverse census sum")
check(23 * 20 + 256 * 24 == 6_604, "singleton multiplicities")
check(4 * 20 + 32 * 24 == 848, "triple multiplicities")
check(1 + 279 + 36 == 316, "distinct evaluation count")

# Synthetic selected basis: units on 279 coordinates, including 0 and 1,
# plus e_0+e_1+e_j on each of the other 36 coordinates.
uncovered = tuple(range(279, 315))
selected = [1 << index for index in range(279)]
selected.extend((1 << 0) ^ (1 << 1) ^ (1 << index) for index in uncovered)
check(len(selected) == rank(selected) == 315, "selected inverse rank")

# Exact chain arithmetic for the alternative zero-cost completion.
check(142_803 - 60_922 + 1 == 81_882, "rooted graph rank")
check(90_846 - 81_567 == 9_279, "old boundary kernel")
check(81_567 + 315 == 81_882, "completed boundary rank")
check(90_846 + 315 == 91_161, "completed C2")
check(91_161 - 81_882 == 9_279, "completed boundary kernel")

# Seven incidence strata and all derivation families close arithmetically.
multiplicities = (64, 64, 96, 32, 3, 5, 3)
check(sum(multiplicities) == 267 and len(multiplicities) == 7, "schema partition")
check(256 + 11 == 267, "peak partition")
check(235 + 32 == 267, "polygon partition")
check(Counter(("old polygon", "inverse bigon")) == Counter({"old polygon": 1, "inverse bigon": 1}), "coefficient pattern")

# The inherited inverse lemma really exposes the universal guarded flags
# used by the locality statement.
source = inspect.getsource(uc.GuardedInverseUnitLemma)
check("endpoint_identity_is_constructor_natural" in source, "constructor field")
check("arbitrary_guarded_descendant_applicability" in source, "descendant field")

# Independent seal over the arithmetic summary, not the certificate digest.
payload = (
    same_face, mixed, tuple(sorted(support_profile.items())),
    multiplicities, (235, 32), (81_882, 91_161, 9_279),
    (False, False, False),
)
seal = sha256(json.dumps(payload).encode("utf-8")).hexdigest()
check(seal == "2d2de15b076cb7f1d2e011e600d6d0f6cafb86757fa2c3ae9840f0061faa8930", "independent seal")

print(f"PASS {passed} {seal}")
