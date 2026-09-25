"""Prospective Theory267 raw-word panel: deliberately imports no solver."""
from __future__ import annotations

import hashlib
import itertools
import json


BASELINE = "adbdfe6c2d8649c8313ca526bf6851d23c9f1c9c"


def build_freeze():
    alphabet = (1, -1, 2, -2)
    words = [w for n in (4, 5) for w in itertools.product(alphabet, repeat=n)
             if all(a != -b for a, b in zip(w, w[1:]))]
    def exponent(w, g):
        return sum(1 if a > 0 else -1 for a in w if abs(a) == g)
    reservoir = []
    for r in words:
        for q in words:
            det = exponent(r, 1) * exponent(q, 2) - exponent(r, 2) * exponent(q, 1)
            if abs(det) == 1:
                raw = json.dumps((r, q), separators=(",", ":"))
                key = hashlib.sha256(("theory267-ac-fresh-v1:" + raw).encode()).hexdigest()
                reservoir.append((key, (r, q)))
    reservoir.sort()
    return {
        "schema": "theory267-ac-prospective-inputs-v1", "baseline": BASELINE,
        "automatic_promotions": 0, "reservoir_population": len(reservoir),
        "selection": "Twelve least SHA256(salt + compact raw ordered pair), salt=theory267-ac-fresh-v1:, from freely reduced length 4/5 rank-two words with determinant +/-1. No unique-occurrence or solver-success filter; no generated native paths.",
        "cases": [{"id": f"fresh-{i:02d}", "selection_hash": key, "source": source}
                  for i, (key, source) in enumerate(reservoir[:12])],
        "controls": [
            {"id": "nonunimodular", "source": ((1, 1), (2, 2))},
            {"id": "unimodular-finite-image", "source": ((1, 1, -2, -2, -2), (1, 1) + (2, -1) * 5)}],
        "native_probe_budget": 4096, "named_charge_budget": 16384,
        "limits": {"max_path_length": 300, "max_total_relator_length": 180, "max_work": 20000},
        "exposure_max_prefix_depth": 3, "exposure_max_states": 64,
        "acquisition": {"max_row_generator_scans": 4, "max_occurrence_rewrites": 40,
                        "max_intermediate_word_length": 160},
        "ordering": "native table order, total length priority, FIFO ties",
        "comparison": "All arms receive bare literal tuples, identical native/path/word/work and named-charge caps. One charge per attempted native apply; mask charges its state-validation letter visits, support-count letter visits and 14/257 row predicates; acquisition charges named scans/letter visits/reductions/equality checks; compiler independent witness checks charge input letter counts and one factor/equality unit. These are disclosed heterogeneous operations, not CPU equivalence. Final exact replay and independent audits are separately charged outside proposal quotas. Raw native apply internals and ordinary object/arithmetic costs are not unit-counted; no all-in speed claim.",
        "graph": {"receiver": "ac-r2-v1", "all_ordered_states_total_word_length_at_most": 3,
                  "simple_undirected": True, "loops_removed": True,
                  "fold": "literal row-swap orbits, only as a graph observation; never a free native move"},
        "nonclaims": ["general AC", "nonreachability from a cap", "mask equals pruning",
                      "free row permutation", "spectral reachability", "Ricci flow", "learned-policy advantage"],
        "holdouts": "Fresh deterministic salted panel, but same raw-word lineage as Theory266; neither temporal nor whole-lineage holdout. No training."
    }


if __name__ == "__main__":
    print(json.dumps(build_freeze(), sort_keys=True, indent=2))
