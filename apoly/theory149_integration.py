#!/usr/bin/env python3
"""Cumulative typed-complex and roadmap integration, Works 6698--6699."""
from __future__ import annotations

import argparse
import json

from theory149_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    6698: ("theory149-typed-complex-integration.md", "Theory 149 typed-complex integration", r"""
The cumulative typed-complex document now records lazy content-addressed
fibres, fifteen typed interactions, six higher rule relations,
residual-directed proof skeletons, the Fermat rank-216/rank-1,644 monodromy
split, the Gersten-exact mixed-support separator, and the exact
residue--period metric comparison.  All carrier and scope distinctions remain
visible.
"""),
    6699: ("theory149-roadmap-integration.md", "Theory 149 roadmap integration", r"""
The roadmap now targets a non-isotrivial variation, a non-global-symbol Cech
K2 cocycle, and a higher-dimensional residue--period metric cell.  Persistent
root refresh and integral Smith saturation are horizontal amplifiers.  The
atlas loop remains construction-led and external-checker governed.
"""),
}
SLUGS = {w: "Theory149-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory149-document-integration-panel.json"


def compute():
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    atlas = json.loads((ROOT / "theory149-atlas-integration-panel.json").read_text())["atlas"]
    typed_checks = {
        "status149": "cumulative integration map through Theory 149" in typed,
        "lazy_federation": "170,890 records" in typed and "semantic payloads remain" in typed,
        "interaction_calculus": "fifteen operations" in typed and "commutes-with" in typed,
        "proof_synthesis": "Reflection now works backward" in typed and "guard debt" in typed,
        "Fermat_split": "rank-1,644 complement" in typed and "degree-49 Kummer cover" in typed,
        "K2_separator": "Gersten-exact" in typed and "Čech (K_2)" in typed,
        "metric_cell": "algebraic residue and normalized" in typed and "Fubini--Study" in typed,
        "atlas_counts": all(value in typed for value in ("6,917", "8,136", "4,516", "149,224", "2,097")),
        "grammar6259": "6,259-production grammar" in typed,
        "Hodge_open": "classic Hodge" in typed and "remain open" in typed,
    }
    roadmap_checks = {
        "status149": "long-range project roadmap through Theory 149" in roadmap,
        "interaction_strategy": "organized by interactions" in roadmap,
        "nonisotrivial": "Cross the isotrivial boundary" in roadmap,
        "Cech_K2": "Escape global-symbol exactness" in roadmap,
        "residue_period": "Lift the residue--period cell" in roadmap,
        "root_refresh": "refresh the" in roadmap and "persistent multiscale root" in roadmap,
        "Smith": "Smith" in roadmap and "integral generation" in roadmap,
        "loop": "typed backward skeletons" in roadmap and "sharp separator" in roadmap,
        "not_autonomous": "does not make the atlas an autonomous" in roadmap,
        "Hodge_open": "classic Hodge reverse-cycle construction" in roadmap,
    }
    return {"typed": typed_checks, "roadmap": roadmap_checks,
            "atlas_counts": atlas["global_counts"], "grammar_count": 6259,
            "historical_work_replays": 0}


def checks(work, data):
    selected = data["typed"] if work == 6698 else data["roadmap"]
    return {**phase_common(work, ENTRIES[work][0]), **selected,
            "all_selected": all(selected.values()),
            "atlas_current": data["atlas_counts"]["nodes"] == 6917}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit({"work": work, "checks": result["checks"]})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(6698, 6699), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
