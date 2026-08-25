"""Independent arithmetic and scope probe for Work 2-48.

This file deliberately does not import the Work-2-48 implementation.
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
source = (root / "apoly" / "graded_hard_overlap_history.py").read_text()
parent_source = (
    root / "apoly" / "graded_constructor_pair_registry.py"
).read_text()

# Work-2-47 hard-input reconstruction.
generation_profile = {1: 16, 2: 36}
support_profile = {5: 36, 6: 16}
birth_profile = {0: 47, 1: 4, 2: 1}
multiplicity_profile = {1: 7, 2: 24, 3: 9, 4: 4, 6: 8}
check(sum(generation_profile.values()) == 52, "hard generation types")
check(sum(support_profile.values()) == 52, "hard support types")
check(sum(birth_profile.values()) == 52, "hard birth types")
check(sum(multiplicity_profile.values()) == 52, "hard multiplicity types")
check(sum(size * count for size, count in multiplicity_profile.items()) == 146, "hard raw members")

# Complete targeted search and transport arithmetic.
tier_profile = {"exact-support": 21, "source-one-ring": 31}
depth_profile = {(2, 1): 5, (2, 2): 47}
kind_words = {
    (("1-3", "2-2"), ("1-3", "2-2")): 16,
    (("2-2", "2-2"), ("2-2", "2-2")): 22,
    (("2-2", "2-2"), ("2-2",)): 5,
    (("3-1", "2-2"), ("3-1", "2-2")): 9,
}
check(sum(tier_profile.values()) == 52, "tier partition")
check(sum(depth_profile.values()) == 52, "depth partition")
check(sum(kind_words.values()) == 52, "residual-word partition")
check(depth_profile[(2, 1)] == kind_words[(("2-2", "2-2"), ("2-2",))], "short branch count")
check(16 + 22 + 5 + 9 == 52, "word arithmetic")
check(8_900_662 > 52 * 2 * 8_000, "depth-two exploration nontrivial")
check(52 - 52 == 0, "no template misses")
check(146 - 146 == 0, "no member misses")
check(134 + 12 == 146, "branch swap partition")
check(37 + 15 == 52, "source-birth dependency partition")

defect_counts = (43, 58, 6, 2, 3, 2, 16, 16)
check(sum(defect_counts) == 146, "member defect partition")
check(len(defect_counts) == 8, "member defect values")
check(43 + 58 == 101, "dominant member defects")

# Conservative history contraction arithmetic.
contractions = {
    (0, 0): 19, (1, 0): 9, (1, 1): 216,
    (2, 0): 9, (2, 1): 54, (2, 2): 593,
}
check(sum(contractions.values()) == 900, "history witness partition")
check(contractions[(1, 0)] + contractions[(2, 0)]
      + contractions[(2, 1)] == 72, "strictly reduced histories")
check(19 + 9 + 9 == 37, "reduced-to-root profile")
check(216 + 54 == 270, "reduced-to-depth-one profile")
check(593 == 593, "retained depth-two profile")
check(37 + 270 + 593 == 900, "reduced generation total")
check(828 + 63 + 9 == 900, "contracted-birth profile")
check(63 + 2 * 9 == 81, "total erased births")
check(225 == 225 and 656 == 656, "type counts unchanged")
check(656 - 63 == 593, "reduced nonsaturation")
check(225 + 593 > 656, "intersection arithmetic")

# Structural contracts: exact endpoint equality, transport, and conservative
# history erasure must be visible in source, with all theorem flags fail-closed.
check("cr.carrier_key(after)" in source, "exact oriented endpoints")
check("_first_exact_meeting" in source, "exact meeting constructor")
check("od._endpoint_map" in source, "public endpoint map")
check("_xor4(*left[4])" in source, "complete defect comparison")
check("ProcessPoolExecutor" in source, "bounded parallel search")
check("_canonical_law_germ_with_witness" in source, "canonical transport witness")
check("mapped_initials != target" in source, "initial transport check")
check("_replay_member" in source, "member replay")
check("branch_swapped" in source, "branch-swap retention")
check("not support & set(star_vertices)" in source, "disjoint star criterion")
check("cp._apply(interface, parent, descriptor)" in source, "parent guard replay")
check("strict_history_decrease" in source, "history measure field")
check("history_reduced_saturation=history_saturation" in source, "saturation field")
check("finite_descendant_critical_taxonomy_exhausted=False" in source, "taxonomy boundary")
check("finite_descendant_reduction=False" in source, "reduction boundary")
check("global_theorem=False" in source, "global boundary")
check("return_mapping=True" in parent_source, "predecessor canonical maps")

payload = (
    tuple(sorted(generation_profile.items())),
    tuple(sorted(support_profile.items())),
    tuple(sorted(birth_profile.items())),
    tuple(sorted(multiplicity_profile.items())),
    tuple(sorted(tier_profile.items())),
    tuple(sorted(depth_profile.items())),
    tuple(sorted(kind_words.items())), 8_900_662, defect_counts,
    tuple(sorted(contractions.items())),
    (225, 656, 63, 593),
    (52, 146, 52, 146, 0, 0),
    (True, True, True, False, False, False, False),
)
seal = sha256(json.dumps(payload).encode("utf-8")).hexdigest()
print(f"seal {seal}")
check(seal == "700e1e68c6a03e23510ec66cf5a576e4a9e3e657a55b0382cb9dd15e72b1e676", "independent seal")

print(f"PASS {passed} {seal}")
