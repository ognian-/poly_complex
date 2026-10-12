"""One adaptive exact-address pass prompted only by the frozen baseline outputs."""
from dataclasses import asdict
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT))
from run_sentinel import CONFIG, pin, save
from reviewed_frontier_qualified import QualifiedReviewedFrontier
from theory253_global_index import grammar_chain

IDS = ["t387-integral-test-25", "t387-integral-test-28", "t387-integral-test-37",
       "t387-integral-test-38", "t387-integral-test-51",
       "t387-analytic-26-full-galois-transition-compatibility-toward-analytic-completion",
       "t387-analytic-27-solid-witt-pro-system-completed-tensor-defect"]
config = json.loads((ROOT / CONFIG).read_text())
owner = QualifiedReviewedFrontier(config, root=ROOT)
refs = []
try:
    for ident in IDS:
        result = owner.query(ident, limit=1)
        assert result["matches"][0]["id"] == ident and result["matches"][0]["exact_address"]
        refs.append(save("exact-" + ident + "-v1.json", result))
finally:
    owner.close()
prior = json.loads((OUT / "exact-grammar-output-searches-v1.json").read_text())
input_sorts = sorted({s for g in prior["grammars"] for q in g["searches"]
                      for m in q["matches"] for s in m["declaration"]["input_sorts"]})
rows, handles = grammar_chain(ROOT, config["current_written_grammar"]["path"])
producers = []
for sort in input_sorts:
    matches = [dict(declaration=r, source=asdict(handles[r["id"]]))
               for r in rows if r.get("output_sort") == sort]
    producers.append(dict(output_sort=sort, matched_before_cap=len(matches),
                          limit=16, matches=matches[:16]))
refs.append(save("exact-upstream-declaration-producers-v1.json", dict(
    schema="BlindUpstreamProducerSearch-v1", row_count=len(rows), searches=producers,
    dependency_depth=1, construction_execution=False, native_checker_calls=0,
    authority="exact declaration lookup only; no path or native-binding claim", automatic_promotions=0)))
print(json.dumps(save("exact-followup-trace-v1.json", dict(
    schema="Theory388BlindIntegralExactFollowup-v1", automatic_promotions=0,
    trigger="literal IDs in current approved library and exact baseline grammar declarations",
    queries=len(IDS), result_limit=1, upstream_output_sorts=len(input_sorts), upstream_limit=16,
    pins=[pin(str(Path(__file__).relative_to(ROOT)))], evidence=refs)), indent=2))
