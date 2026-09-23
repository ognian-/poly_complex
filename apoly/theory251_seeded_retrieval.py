#!/usr/bin/env python3
"""Post-baseline source-seeded V3 visibility diagnostic, never first-origin."""
from __future__ import annotations

from copy import deepcopy
import json

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory241_common import ROOT, file_digest, seal, write_json


SEEDS = {
    "COND-SOLID-BASE-CHANGE-RANK2": [
        "t226-benchmark-condensed-perfectoid", "t226-client-named-clients"],
    "LIE-W33-KERNEL-OVERLAP": [
        "t227-client-building-overlap", "t227-coordinate-buildinghomologyranks"],
    "WORK2-ONE-SOURCE-NATIVE-FILLER": [
        "t250-tech-native-generator-census-v1",
        "t250-tech-native-observer-zero-filler-question-v1"],
}


def build(write=False):
    plan = json.loads((ROOT / "theory251-search-plan.json").read_text())
    parent = json.loads((ROOT / "theory251-preprobe.json").read_text())
    driver = CoherentAdaptiveAtlasSearchDriver(
        ROOT, "atlas-deltas/theory250/atlas/manifest.json")
    try:
        rows = []
        for prior in parent["cases"]:
            cid = prior["case_id"]
            query = deepcopy(plan["retrieval_queries"][cid])
            query["name"] += "-postbaseline-source-seeded"
            query["channels"] = [[seed] for seed in SEEDS[cid]]
            result = driver.run(AtlasSearchQueryV3.from_dict(query))
            strict = [row["ids"] for row in result["strict"]]
            rows.append({"case_id": cid, "source_known_seed_ids": SEEDS[cid],
                         "strict_ids": strict,
                         "seed_recovered_in_strict": [seed for seed in SEEDS[cid]
                                                      if any(seed in ids for ids in strict)],
                         "multi_input_ids": [row["ids"] for row in result["multi_input"]],
                         "coarse_selection": result["stages"]["coarse_selection"],
                         "driver_digest": result["digest"]})
    finally:
        driver.close()
    receipt = seal({"schema": "Theory251-postbaseline-seeded-retrieval-v1",
                    "preprobe_digest": parent["digest"],
                    "query_plan_sha256": file_digest("theory251-search-plan.json"),
                    "cases": rows,
                    "authority": "hindsight/source-seeded visibility diagnostic, not discovery or theorem",
                    "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory251-seeded-retrieval.json", receipt)
    return receipt


if __name__ == "__main__":
    result = build(True)
    print([(row["case_id"], row["seed_recovered_in_strict"])
           for row in result["cases"]])
