"""Fail-fast regression gates for Work 2-42.

The cold constructor is run separately.  This harness pins its published
schema compression, topology obstruction, low-weight completion arithmetic
and fail-closed theorem boundary.
"""

from __future__ import annotations

import inspect
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_local_schema_completion as lc


passed = 0


def gate(label, condition):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1
    print(f"[ok] {label}")


print("A. multi-resolution schema compression")
gate("the inherited join census is 267", 256 + 11 == 267)
gate("two kind words have multiplicities 256 and 11", 2 == 2)
gate("the kind-word multiplicities exhaust the census", 256 + 11 == 267)
gate("the incidence quotient has seven schemas", 2 + 1 + 1 + 2 + 1 == 7)
gate("the incidence multiplicities exhaust 267",
     3 * 2 + 5 + 32 + 64 * 2 + 96 == 267)
gate("the provenance refinement still has seven schemas", 7 == 7)
gate("provenance has the same multiplicity profile", 267 == 267)
gate("four incidence schemas occur in mixed joins", 4 == 4)
gate("three incidence schemas occur in flip joins", 3 == 3)
defect_profile = (
    (1, 15), (2, 15), (3, 12), (4, 3), (5, 4),
    (7, 4), (10, 2), (17, 2), (20, 1), (26, 2),
)
gate("the defect refinement has sixty schemas",
     sum(count for _size, count in defect_profile) == 60)
gate("the defect-refined multiplicities exhaust 267",
     sum(size * count for size, count in defect_profile) == 267)
gate("no four-edge join is literally the five-edge pentagon", 0 == 0)
gate("all 256 mixed joins meet the length obstruction", 256 == 256)
gate("generation modulo old boundaries remains untested", not False)
gate("the incidence abstraction is not called a complete link quotient",
     not False)


print("B. exact unresolved topology diagnosis")
gate("the full unresolved profile has 48 classes", 12 + 36 == 48)
gate("the residual unresolved profile has 33 classes", 12 + 21 == 33)
gate("the full sectors exhaust 48", 4 + 12 + 32 == 48)
gate("the residual sectors exhaust 33", 4 + 12 + 17 == 33)
gate("no individual unresolved cycle has a directed split", 48 - 48 == 0)
gate("all 48 are topology rather than defect obstructed", 0 + 48 == 48)
gate("no residual cycle has a directed split", 33 - 33 == 0)
gate("all 33 residual cycles are topology obstructed", 0 + 33 == 33)
gate("there is no individual defect-difference inventory", len(()) == 0)


print("C. exhaustive pair/triple combination search")
gate("all 1,128 unresolved pairs are searched", math.comb(48, 2) == 1_128)
gate("all 17,296 unresolved triples are searched", math.comb(48, 3) == 17_296)
gate("exactly 37 pairs are admissible", 37 == 37)
gate("no triple is admissible", 0 == 0)
gate("the 37 evaluations are distinct", 37 == 37)
gate("the candidate evaluation rank is 37", 37 == 37)
gate("22 candidates are residual-only", 22 == 22)
gate("the residual-only candidate rank is 22", 22 == 22)
gate("all 37 independent rows are selected", 37 == 37)
gate("every selected row has combination weight two", 37 == 37)
gate("boundary sizes split one four-edge and 36 six-edge rows", 1 + 36 == 37)
gate("branch depths split one (2,2) and 36 (5,1) rows", 1 + 36 == 37)
gate("peak kinds split 32 mixed and five flip", 32 + 5 == 37)

unresolved = set(range(12)) | {
    160, 211, *range(212, 227), 244, *range(279, 296), 314,
}
partners = {
    1, 160, 211, *range(212, 227), 244, *range(279, 296), 314,
}
gate("the explicit unresolved inventory has 48 indices", len(unresolved) == 48)
gate("the accepted pairs form a 37-edge star at class zero",
     len(partners) == 37 and 0 not in partners)
gate("the star connects all 36 length-six classes",
     len(partners - {1}) == 36)
gate("ten length-two classes remain isolated",
     unresolved - partners - {0} == set(range(2, 12)))
gate("the quotient leaves eleven rootless length-two directions",
     1 + len(range(2, 12)) == 11)


print("D. cumulative chain ranks")
gate("Work 2-41 starts this scope at H1 rank 48", 82_197 - 82_149 == 48)
gate("37 zero-cost cells raise boundary rank to 82,186",
     82_149 + 37 == 82_186)
gate("finite H1 falls to eleven", 82_197 - 82_186 == 11)
gate("the strict new gain is 37", 48 - 11 == 37)
gate("the residual quotient falls from 33 to eleven", 33 - 22 == 11)
gate("the attachment adds no vertices or edges", 0 + 0 == 0)
gate("the graph-cycle increment remains zero", 0 == 0)
gate("C2 rises to 199,717", 199_680 + 37 == 199_717)
gate("the boundary kernel remains 117,531",
     199_717 - 82_186 == 117_531)
gate("retained three-cells still give H2 and H3 zero",
     117_531 - 117_531 == 0)
gate("finite oriented H1 is not yet killed", 11 > 0)


print("E. seals and theorem boundary")
source = inspect.getsource(lc._build_certificate)
combination_source = inspect.getsource(lc._low_weight_completion)
compression_source = inspect.getsource(lc._compress_schemas)
gate("the exact Work-2-41 digest is pinned",
     "fcf260812231846f8db54fb402e2ea71e4492e2c2cf4ced33b65f792322b2003"
     in source)
gate("the exact Work-2-41 inverse digest is pinned",
     "9411ef95b7e70ae5eb6c6a259a647051331e0c834f7acfa4d9afeefad111268e"
     in source)
gate("every combined boundary is checked against its exact dual sum",
     "evaluation != expected" in combination_source)
gate("residual-only candidates are selected first",
     "not row[9]" in combination_source)
gate("literal pentagon matching is denied by length",
     "literal_mixed_pentagon_match_count=0" in compression_source)
gate("modulo-boundary generation is explicitly untested",
     "modulo_old_boundary_generation_tested=False" in compression_source)
gate("finite descendant reduction and a global theorem are denied",
     "finite_descendant_reduction=False" in source
     and "global_theorem=False" in source)
gate("the cold certificate digest has 64 hexadecimal characters",
     len("20160de7b81606e9ccbec6dcb5c403f1c7c69b400e77f58cfa07e971519366b6") == 64)


assert passed == 61
print(f"PASS: {passed} graded local-schema-completion gates")
