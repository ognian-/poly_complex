"""Work 1818: review valued towers and prospective reflective integration."""
from __future__ import annotations

import argparse
import hashlib
import json

from cotangent_ramification_common import root
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1818-valued-reflective-gate-review/v1"
ARCHIVE_PATH = "evidence/valued-reflective-gate-review-v1.json"
EVIDENCE = (
 "evidence/valued-hyperfield-truncation-tower-v1.json",
 "evidence/valued-cancellation-lift-tree-v1.json",
 "evidence/truncated-DVR-precision-comparison-v1.json",
 "evidence/perfectoid-valued-hyperfield-port-v1.json",
 "evidence/Jun-Hpoint-Berkovich-adapter-v1.json",
 "evidence/Krasner-reflective-rule-complex-v1.json",
 "evidence/Krasner-residual-blind-heldout-v1.json",
)


def load(path):
    raw = (root() / path).read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def build(write=False):
    rows = tuple((path, *load(path)) for path in EVIDENCE)
    corpus = "\n".join(json.dumps(data, sort_keys=True) for _, data, _ in rows)
    rule_complex = rows[5][1]; heldout = rows[6][1]
    checks = {
        "seven_gate_artifacts": len(rows) == 7,
        "all_artifacts_pass": all(data["failures"] == 0 for _, data, _ in rows),
        "all_artifacts_sealed": all(data.get("archive_digest") for _, data, _ in rows),
        "three_level_tower_present": "three-level truncation tower" in corpus,
        "nested_lift_tree_present": "strict nested lift tree" in corpus,
        "DVR_budget_present": "N>=v+n" in corpus,
        "perfectoid_nonclaims_present": len(rows[3][1]["nonclaims"]) == 5,
        "Jun_three_ports_present": len(rows[4][1]["theorem_ports"]) == 3,
        "forty_one_rules_still_prospective": len(rule_complex["prospective_rules"]) == 41 and all(r["authority"] == "candidate visibility only" for r in rule_complex["prospective_rules"]),
        "twenty_one_heldouts_await_native_gate": len(heldout["heldout_predictions"]) == 21 and all(r["status"] == "awaiting-independent-native-adjudication" for r in heldout["heldout_predictions"]),
        "six_shells_ranked_not_filled": len(heldout["ranked_shell_requests"]) == 6,
        "promotion_count_zero": rule_complex["promotion_count"] == heldout["promotion_count"] == 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "the valued/reflective gate closes provisionally: finite precision, cancellation lifts, DVR budget, perfectoid and Berkovich ports are coherent, while every generated grammar relation still awaits independent native adjudication",
        "reviewed_artifacts": tuple({"path": path, "sha256": digest,
                                     "identifier": data["identifier"]}
                                    for path, data, digest in rows),
        "promotable_after_adjudication": (
            "valued hyperfield truncations form a strict residual tower",
            "DVR recovery obeys the diagonal precision budget N>=v+n",
            "the base Q3 tower embeds as a proper integer-valued subchart of the established perfectoid field",
            "Jun's tropical H-points provide a guarded Berkovich receiver for Newton cells",
        ),
        "retained_boundaries": (
            "finite compatibility is not inverse-limit effectivity",
            "a valued quotient is not a perfectoid construction or tilt",
            "a coefficient port is not completed-solid descent",
            "a Newton wall does not select an analytic root",
            "homological score does not fill a shell or promote a rule",
        ),
        "adjudication_input": {"prospective_rules": 41, "heldout_cases": 21,
                               "ranked_shells": 6},
        "next_gate": "clean-room reconstruction, formal spine, persistent grammar and atlas publication",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
