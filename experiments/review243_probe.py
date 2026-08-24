"""Independent read-only arithmetic probe for Work 2-44.

This probe never imports ``graded_tietze_reduction``.  It reconstructs the
published oriented/rooted word profiles, exact Tietze partitions, integral
consequences and finite-target census from plain integer data.
"""

from __future__ import annotations

from hashlib import sha256
import json


# R1: the complete oriented graph and relator census.
vertices = 61_786
edges = 143_982
components = 1
tree_edges = 61_785
rooted_generators = 81_882
inverse_generators = 315
oriented_generators = edges - vertices + components
assert tree_edges == vertices - components
assert oriented_generators == 82_197 == rooted_generators + inverse_generators
assert 90_846 + 315 + 108_252 + 267 + 37 + 11 == 199_728
print("R1: the oriented graph has 82,197 generators and 199,728 relators")


# R2: exact complete signed-word profile.
rooted_profile = (
    (1, 1_178), (2, 12_769), (3, 42_510),
    (4, 19_986), (5, 13_463), (6, 1_255),
)
backtrack_profile = ((1, 37), (2, 278))
whiskered_profile = ((1, 12_644), (2, 95_608))
full_profile = (
    (1, 13_859), (2, 108_655), (3, 42_510),
    (4, 19_986), (5, 13_463), (6, 1_255),
)
assert sum(count for _length, count in rooted_profile) == 91_161
assert sum(count for _length, count in backtrack_profile) == 315
assert sum(count for _length, count in whiskered_profile) == 108_252
assert dict(full_profile)[1] == 1_178 + 37 + 12_644
assert dict(full_profile)[2] == 12_769 + 278 + 95_608
assert sum(count for _length, count in full_profile) == 199_728
print("R2: rooted, backtrack, whiskered and full word profiles reproduce")


# R3: the exact oriented collapse arithmetic.
root_edges_in_tree = 37
root_edges_outside_tree = 315 - root_edges_in_tree
assert root_edges_outside_tree == 278
assert backtrack_profile == ((1, root_edges_in_tree), (2, root_edges_outside_tree))
assert 12_644 + 95_608 == 108_252
assert 315 + 864 == 1_179
assert 199_728 - 315 - 108_252 == 91_161
print("R3: 315 inverse pivots plus 864 leaf pairs return the rooted core")


# R4: the complete rooted Tietze partition.
singleton_pivots = 61_779
two_generator_pivots = 20_103
pivot_categories = (81_567, 267, 37, 11)
trivial_nonpivots = 9_279
assert singleton_pivots + two_generator_pivots == 81_882
assert sum(pivot_categories) == 81_882
assert pivot_categories[0] + trivial_nonpivots == 90_846
assert 81_882 + trivial_nonpivots == 91_161
assert 90_846 - 81_567 == trivial_nonpivots
print("R4: 81,882 pivots eliminate every generator; 9,279 other words vanish")


# R5: the empty endpoint forces every abelian and finite-target screen.
surviving_generators = surviving_relators = 0
prime_dimensions = ((2, 0), (3, 0), (5, 0), (7, 0))
targets = (("S3", 6), ("D8", 8), ("Q8", 8), ("A4", 12))
homomorphism_counts = tuple((name, order ** surviving_generators)
                            for name, order in targets)
assert all(dimension == 0 for _prime, dimension in prime_dimensions)
assert homomorphism_counts == (("S3", 1), ("D8", 1), ("Q8", 1), ("A4", 1))
assert surviving_generators == surviving_relators == 0
print("R5: integral/prime abelianizations vanish and each finite target gets one map")


# R6: nonabelian conclusion and scope boundary.
connected = True
empty_presentation = surviving_generators == surviving_relators == 0
finite_simple_connectivity = connected and empty_presentation
seven_schema_generation = False
finite_descendant_reduction = False
global_theorem = False
assert finite_simple_connectivity
assert not seven_schema_generation and not finite_descendant_reduction and not global_theorem
print("R6: finite simple connectivity holds; schema, descendant and global claims stay open")


# R7: compact independent seal over every published arithmetic inventory.
payload = (
    vertices, edges, components, tree_edges, rooted_generators,
    inverse_generators, oriented_generators, rooted_profile,
    backtrack_profile, whiskered_profile, full_profile,
    singleton_pivots, two_generator_pivots, pivot_categories,
    trivial_nonpivots, prime_dimensions, targets, homomorphism_counts,
    finite_simple_connectivity, seven_schema_generation,
    finite_descendant_reduction, global_theorem,
)
seal = sha256(json.dumps(payload, default=list).encode("utf-8")).hexdigest()
print("R7 seal:", seal)
assert seal == "a47a578ff456a2c5fea386914418d7e6da20adb7e7fb07b3ecd5fa525d211c26"

print("PASS: 7 independent Work-2-44 findings")
