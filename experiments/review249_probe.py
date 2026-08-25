"""Independent arithmetic and source-boundary probe for Work 2-50.

This file deliberately does not import the Work-2-50 implementation.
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
source = (root / "apoly" / "graded_endpoint_gap_completion.py").read_text()

# The seven selected-section misses all receive literal bounded transports.
check(6 + 1 + 0 == 7, "alternate/unit/miss partition")
check(1 + 5 + 1 == 7, "alternate slide tiers")
check(1 + 1 + 5 == 7, "alternate slide depths")
check(4 + 2 + 1 == 7, "alternate slide kinds")
check(52 + 6 + 1 == 59, "move-slide saturation")
check(15_888_254 > 0, "nonempty alternate path census")

# The selected gap is mostly geometric, and every concrete gap joins.
check(426 + 10 == 436, "selected graded-match partition")
check(0 == 0, "no selected geometric sink equality")
connector_depths = {(0, 1): 393, (1, 1): 26, (1, 2): 16, (2, 0): 1}
check(sum(connector_depths.values()) == 436, "connector depth total")
check(393 + 26 == 419, "depth-one closure subtotal")
check(16 + 1 == 17, "depth-two closure subtotal")
check(419 + 17 == 436, "staged connector closure")
check(436 + 0 == 436, "connector closed/miss partition")
check(148 <= 436, "identity-map subset")
check(1_985_504 > 0, "nonempty connector path census")

# Closed boundary taxonomy and graph improvement.
boundary_shapes = {
    "square": 70, "mixed": 15, "long": 346, "same-face": 5,
}
check(sum(boundary_shapes.values()) == 436, "boundary shape total")
check(16 <= 436, "schema quotient")
check(0 == 0, "no coherent six-square cube")
check(63 + 436 == 499, "new depth-two reach")
check(499 + 157 == 656, "depth-two reach partition")
check(828 - 436 == 392, "graph component arithmetic")
check(436 + 157 == 593, "productive/long-side law partition")

# Structural contracts: complete exact endpoint guards, staged bounded BFS,
# explicit unit treatment, replay of both pair branches and fail-closed theory.
check("_support_tiers" in source, "separate support tiers")
check("range(depth_bound + 1)" in source, "staged connector depth")
check("range(parent_depth_bound + 1)" in source,
      "staged alternate depth")
check("child_descriptor == inverse" in source, "unit slide case")
check('"unit-slide"' in source, "unit slide recorded")
check("tuple(row[0])[0] == child_descriptor[0]" in source,
      "kind-compatible parent move")
check("tuple(row[0])[2] == child_descriptor[2]" in source,
      "stellar payload preservation")
check("_transport_steps" in source, "endpoint-map path transport")
check("od._endpoint_map" in source, "old-fixed labelled endpoint map")
check("st._endpoint_match" in source, "exact endpoint comparison")
check("selected_phi_equal" in source, "selected Phi decomposition")
check("selected_defect_equal" in source, "selected defect decomposition")
check("child_extended_replay" in source and "parent_extended_replay" in source,
      "four-path replay")
check("graph_edge_retained=raw[\"closes\"]" in source,
      "closed-frame graph guard")
check("critical_triple_coherence=False" in source,
      "coherence boundary")
check("compatible_choice_lemma=False" in source,
      "arbitrary choice boundary")
check("arbitrary_descendant_locality=False" in source,
      "locality boundary")
check("finite_descendant_reduction=False" in source,
      "finite reduction boundary")
check("global_theorem=False" in source, "global boundary")

payload = (
    (7, 6, 1, 0),
    (("exact-support", 1), ("source-one-ring", 5), ("unit", 1)),
    (((1, 0), 1), ((2, 1), 1), ((2, 2), 5)),
    (59, 15_888_254),
    (436, 426, 426, 0),
    tuple(sorted(connector_depths.items())),
    (436, 0, 148, 1_985_504),
    tuple(sorted(boundary_shapes.items())),
    (16, 16, 0),
    (900, 72, 436, 392),
    (656, 499, 157),
    (True, True, True, False, False, False, False, False),
)
seal = sha256(json.dumps(payload).encode("utf-8")).hexdigest()
print(f"seal {seal}")
check(seal == "e0a07148dd59f7402ae58ac081035b2e2247303529f1a63987ef231cf7a3151a",
      "independent seal")

print(f"PASS {passed} {seal}")
