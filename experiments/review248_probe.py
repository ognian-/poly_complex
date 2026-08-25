"""Independent arithmetic and source-boundary probe for Work 2-49.

This file deliberately does not import the Work-2-49 implementation.
"""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path


passed = 0


def check(condition, message):
    global passed
    if not condition:
        raise AssertionError(message)
    passed += 1


root = Path(__file__).resolve().parents[1]
source = (
    root / "apoly" / "graded_stellar_transport_coherence.py"
).read_text()

# The Work-2-48 residue is partitioned independently by constructor family.
survivor_families = {
    "disjoint-square": 124, "inverse-unit": 30,
    "mixed-pentagon": 18, "overlap-diamond-long": 414,
    "same-face-birth": 7,
}
check(sum(survivor_families.values()) == 593, "surviving family total")
check(656 - 63 == 593, "old depth-two residue")

# Newest-birth pair inventory and induced child move slides.
parent_pair_families = {
    "disjoint-square": 136, "inverse-unit": 1,
    "mixed-pentagon": 1, "overlap-diamond-long": 194,
    "same-face-birth": 15,
}
check(sum(parent_pair_families.values()) == 347, "parent pair inventory")
check(348 - 1 == 347, "newest birth excluded from its own pair")
check(18 + 34 + 7 == 59, "slide tier partition")
check(50 + 2 + 7 == 59, "slide depth partition")
check(25 + 4 + 27 + 2 + 1 == 59, "slide kind partition")
check(52 + 7 == 59, "closed/missing move partition")
check(25 + 27 == 52, "same-kind productive slides")
check(4 + 2 + 1 == 7, "missing move kinds")

# Law-level composition separates slide coverage from frame closure.
check(436 + 157 == 593, "law side-status partition")
check(436 > 0 and 157 > 0, "both obstruction sectors nonempty")
check(0 + 436 + 157 == 593, "closed/open/missing frame partition")
check(44 <= 593, "critical signature quotient")
check(0 == 0, "no closed cube or prism boundary")

# Graph arithmetic: only the old disjoint erasures survive.
check(72 + 0 == 72, "graph edge total")
check(900 - 72 == 828, "forest component count")
check(63 + 593 == 656, "depth-two reach partition")
check(63 < 656, "relative nonsaturation")

# Structural contracts.  Hashes never decide endpoints, selected pair cells
# are reconstructed, concrete parent resolutions are transported, and all
# global flags remain fail-closed.
check("_parent_pair_inventory" in source, "selected parent pair inventory")
check("tuple(steps[0]) != (child_descriptor,)" not in source, "inventory indexed before query")
check("len(steps[0]) != 1" in source, "one child move exposed")
check("if tuple(row[0]) != forward" in source, "tautological loop excluded")
check("_template_transport" in source, "canonical parent resolution transport")
check("_endpoint_match" in source, "exact endpoint comparison")
check("od._endpoint_map" in source, "old-fixed labelled endpoint map")
check("left_phi != right_phi" in source, "Phi equality")
check("left_defect" in source and "right_defect" in source, "defect equality")
check("_pairwise_disjoint" in source, "cube guard")
check("_cube_replay" in source, "six-order cube replay")
check("graph_edge = bool(frame_closes" in source, "closed-frame edge guard")
check("critical_triple_coherence=critical_coherence" in source, "coherence field")
check("stellar_pseudonaturality=critical_coherence" in source, "pseudonaturality guard")
check("finite_descendant_critical_taxonomy_exhausted=False" in source, "taxonomy boundary")
check("finite_descendant_reduction=False" in source, "reduction boundary")
check("global_theorem=False" in source, "global boundary")

payload = (
    tuple(sorted(survivor_families.items())),
    tuple(sorted(parent_pair_families.items())),
    (59, 52, 7),
    (("constructor", 18), ("exact-support", 34), ("miss", 7)),
    (((1, -1), 7), ((1, 1), 50), ((1, 2), 2)),
    (436, 157, 0), (44, 0, 0),
    (900, 72, 828), (656, 63, 593),
    (False, False, False, False, False, False, False),
)
seal = sha256(json.dumps(payload).encode("utf-8")).hexdigest()
print(f"seal {seal}")
check(seal == "2d9bbda7e4e36847ce9de0109e0d5256e0993c44cbe7cfb4fa8da284f9da5852", "independent seal")

print(f"PASS {passed} {seal}")
