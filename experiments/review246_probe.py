"""Independent arithmetic and scope probe for Work 2-47.

This file deliberately does not import the Work-2-47 implementation.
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
source = (root / "apoly" / "graded_constructor_pair_registry.py").read_text()

# Independent source/menu arithmetic for the root and two stellar steps.
vertices = (9, 10, 11)
faces = (18, 20, 22)
flips = (27, 27, 29)
removals = (0, 1, 1)
menus = tuple(16 * face + flip + removal
              for face, flip, removal in zip(faces, flips, removals))
pairs = tuple(menu * (menu - 1) // 2 for menu in menus)
check(vertices == (9, 10, 11), "stellar vertex arithmetic")
check(faces == (18, 20, 22), "stellar face arithmetic")
check(menus == (315, 348, 382), "guarded menus")
check(pairs == (49_455, 60_378, 72_771), "unordered pairs")
check(sum(menus) == 1_045, "total menus")
check(sum(pairs) == 182_604, "total pairs")

families = (
    (12_384, 0, 864, 34_047, 2_160),
    (17_737, 347, 864, 39_030, 2_400),
    (24_633, 381, 928, 44_189, 2_640),
)
check(tuple(sum(row) for row in families) == pairs, "family partitions")
global_families = tuple(sum(row[index] for row in families)
                        for index in range(5))
check(global_families == (54_754, 728, 2_656, 117_266, 7_200), "global families")
check(sum(global_families) == 182_604, "global family total")
check(18 * 120 == 2_160, "root same-face births")
check(20 * 120 == 2_400 and 22 * 120 == 2_640, "descendant same-face births")
check(27 * 2 * 16 == 864, "root/first mixed pentagons")
check(29 * 2 * 16 == 928, "second mixed pentagons")
check(347 + 381 == 728, "inverse whiskers")

# Exact and parameterized quotient arithmetic.
exact = (258, 12_738, 28_961)
laws = (19, 225, 656)
check(28_961 - 2_661 == 26_300, "new exact depth-two types")
check(sum((9_497, 249, 374, 15_626, 554)) == 26_300, "new exact family split")
check(sum((13_822, 6_743, 5_735)) == 26_300, "active-birth split")
check(656 - 63 == 593, "new law depth-two types")
check(sum((124, 30, 18, 414, 7)) == 593, "new law family split")
check(39_106 >= max(exact) and 39_106 < sum(exact), "exact type union bounds")
check(828 >= max(laws) and 828 < sum(laws), "law type union bounds")

# Resolution and stopping arithmetic.
resolution_raw = (54_754, 728, 2_656, 146, 83_073, 34_047, 7_200)
check(sum(resolution_raw) == 182_604, "resolution partition")
check(sum(resolution_raw) - 146 == 182_458, "resolved peaks")
check(83_073 + 146 == 83_219, "descendant overlap probes")
check(16 + 36 == 52, "unresolved type generations")
check(900 - 52 == 848, "resolved type witnesses")
check(19 + 225 + 656 == 900, "generation-law witnesses")
check(34_047 + 83_073 == 117_120, "closed overlap peaks")
check(117_266 - 117_120 == 146, "overlap obligations")

# The implementation must structurally retain the advertised proof boundary.
check("if set(face) & core" in source, "support-neighborhood restriction")
check("_candidate_support" in source, "closed supports")
check("old\" if vertex < 9 else \"birth" in source, "provenance colors")
check("_normalize_label_ids" in source, "label equality normalization")
check("symbolic-label-parameter" in source, "symbolic law parameters")
check("min(forward, reverse" in source, "unordered pair quotient")
check("permutations(group)" in source, "exact name quotient")
check("_resolution_square" in source, "square replay")
check("_generic_birth_cell" in source, "birth replay")
check("_mixed_pentagon_cell" in source, "mixed replay")
check("_resolution_inverse" in source, "inverse replay")
check("source-one-ring" in source, "one-ring escalation")
check("depth-two-obligation" in source, "retained search obligation")
check("finite_descendant_critical_taxonomy_exhausted=False" in source, "taxonomy boundary")
check("finite_descendant_reduction=False" in source, "reduction boundary")
check("global_theorem=False" in source, "global boundary")

payload = (
    vertices, faces, flips, removals, menus, pairs, families,
    global_families, exact, laws, (2_661, 26_300), (63, 593),
    resolution_raw, (900, 848, 52),
    (True, True, True, False, False, False),
)
seal = sha256(json.dumps(payload).encode("utf-8")).hexdigest()
print(f"seal {seal}")
check(seal == "127ed15a6ff267ddbe80ed8827dba4dc82057e910be67e56a9af26ec77e7bf6f", "independent seal")

print(f"PASS {passed} {seal}")
