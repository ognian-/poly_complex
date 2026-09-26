"""Outcome-informed ordered matching repair, frozen after the greedy counterexample."""
import argparse
import copy
import json
import time

from atlas_search_driver_v2 import words
from atlas_search_driver_v3 import AtlasSearchQueryV3
from theory274_search import build_case, mount, sha, write_new, annotate
from theory275_search import ROOT, DESIGN, RoleContentDriver, positive

FREEZE = ROOT / "theory275-search-matching-freeze.json"


def ordered_matching(pools):
    """Maximum-cardinality bipartite matching; positions are never quotiented."""
    owners = {}

    def augment(role, visited):
        for rid in pools[role]:
            if rid in visited:
                continue
            visited.add(rid)
            if rid not in owners or augment(owners[rid], visited):
                owners[rid] = role
                return True
        return False

    for role in range(len(pools)):
        augment(role, set())
    result = [None] * len(pools)
    for rid, role in owners.items():
        result[role] = rid
    return result


class MatchedRoleContentDriver(RoleContentDriver):
    def _rank_channels(self, universe, query):
        if not self.repaired:
            return super()._rank_channels(universe, query)
        if len(self.roles) != len(query.channels):
            raise ValueError("one explicit ordered role is required per channel")
        rankings, traces = [], []
        for index, (channel, role) in enumerate(zip(query.channels, self.roles)):
            rows, exclusions = [], {"no-role-content": 0, "overlay-other-role": 0,
                                     "hard-or-adapter-rejection": 0}
            role_tokens = words(role["positive_tokens"])
            if not role_tokens:
                raise ValueError("empty semantic role is not allowed")
            for record in universe:
                if record.id in self.overlay and index != self.overlay_role:
                    exclusions["overlay-other-role"] += 1
                    continue
                if not role_tokens & positive(record, query.mask_labels):
                    exclusions["no-role-content"] += 1
                    continue
                repair = self._repair(record, query)
                if not repair["admissible"]:
                    exclusions["hard-or-adapter-rejection"] += 1
                    continue
                score = self._token_score(record, query, channel) + 20 * (record.id in channel)
                rows.append((repair["cost"], -score, record.id))
            rows.sort()
            rankings.append([rid for _, _, rid in rows])
            traces.append({"position": index, "role": role, "eligible_count": len(rows),
                           "exclusions": exclusions, "ranked_prefix": rows[:8]})
        reserves = ordered_matching([[rid for rid in pool if rid not in self.overlay]
                                     for pool in rankings])
        ranked = []
        for index, (pool, reserve) in enumerate(zip(rankings, reserves)):
            chosen = ([reserve] if reserve else []) + [rid for rid in pool if rid != reserve]
            ranked.append(chosen[:query.top_per_channel])
            traces[index].update({"reserve": reserve, "pool": ranked[-1],
                                  "unfilled_reserve": reserve is None})
        self.role_trace = {"policy": "ordered-positive-role-maximum-matching-v2",
                           "roles": traces, "channel_pools": ranked,
                           "distinct_reserve_cardinality": sum(rid is not None for rid in reserves),
                           "full_role_reservation": all(rid is not None for rid in reserves),
                           "directional_pairs_quotiented": False}
        return ranked


def freeze():
    paths = ["apoly/theory275_search_matched.py", "apoly/test_theory275_search_matched.py",
             "apoly/theory275_search.py", "apoly/test_theory275_search.py",
             "theory275-search-design.json", "theory275-search-design.md",
             "theory275-search-matching-design.md", "theory275-search-freeze-v3.json"]
    # Include every inherited frozen dependency, without changing the old receipt.
    inherited = json.loads((ROOT / "theory275-search-freeze-v3.json").read_text())
    paths = sorted(set(paths) | set(inherited["files"]))
    record = {"schema": "Theory275MatchingFreeze-v1", "time_unix": time.time(),
              "classification": "outcome-informed correction after greedy reservation failure",
              "first_attempt_outcomes_consulted": ["invisible-probes"],
              "files": {p: sha(ROOT / p) for p in paths}, "automatic_promotions": 0,
              "before_matching_tests_and_matching_runs": True}
    write_new(FREEZE, record)
    return {"freeze": str(FREEZE), "sha256": sha(FREEZE)}


def run():
    frozen = json.loads(FREEZE.read_text())
    for path, expected in frozen["files"].items():
        if sha(ROOT / path) != expected:
            raise ValueError(f"frozen dependency changed: {path}")
    first_path = ROOT / "theory275-search-attempt-001.json"
    first = json.loads(first_path.read_text())
    if first["status"] != "completed":
        raise ValueError("first full comparison must complete before correction")
    first_events = ROOT / "theory275-search-attempt-001.jsonl"
    old = [json.loads(line) for line in first_events.read_text().splitlines()]
    design = json.loads(DESIGN.read_text())
    path = ROOT / "theory275-search-matching-attempt-001.json"
    events_path = path.with_suffix(".jsonl")
    started = time.time()
    state = {"schema": "Theory275MatchingAttempt-v1", "status": "started",
             "freeze_sha256": sha(FREEZE), "baseline_attempt_sha256": sha(first_path),
             "baseline_events_sha256": sha(first_events), "automatic_promotions": 0,
             "native_checker_calls": 0, "inherited_arms_reused_not_reexecuted": True,
             "classification": "outcome-informed correction, not blind evaluation", "outcomes": []}
    write_new(path, state)
    driver = None
    try:
        driver = MatchedRoleContentDriver(ROOT, design["atlas"])
        driver.repaired = True
        state["cache"] = driver.atlas.cache_report()
        with events_path.open("x") as stream:
            for question in design["questions"]:
                request, overlay, adapters = build_case(question, design["budget"])
                request["external_checker"] = "Theory275-main-manual-adjudication-required"
                driver.roles = question["roles"]
                driver.overlay_role = question.get("overlay_role", 0)
                for supplied in (False, True):
                    inherited = next(row for row in old if row["question"]["id"] == question["id"]
                                     and row["with_overlay"] == supplied and not row["repaired"])
                    assert inherited["request"] == request and inherited["adapters"] == adapters
                    retained = copy.deepcopy(inherited)
                    retained["reused_receipt"] = {"path": first_events.name, "sha256": sha(first_events)}
                    stream.write(json.dumps(retained, sort_keys=True) + "\n")
                    mount(driver, overlay if supplied else [], adapters)
                    before = time.perf_counter()
                    query = AtlasSearchQueryV3.from_dict(request)
                    result = driver.run(query)
                    ids = [item["id"] for item in overlay] if supplied else []
                    event = {"question": question, "request": request, "adapters": adapters,
                             "overlay": overlay if supplied else [], "repaired": True,
                             "with_overlay": supplied, "result": result,
                             "annotations": annotate(driver, result, ids),
                             "overlay_diagnostics": [driver._candidate([driver.record(rid)], query) for rid in ids],
                             "seconds": time.perf_counter() - before, "native_checker_calls": 0,
                             "external_manual_budget_reserved": 1, "automatic_promotions": 0,
                             "first_origin": question["origin"], "policy_origin": "outcome-informed matching repair"}
                    stream.write(json.dumps(event, sort_keys=True) + "\n")
                    stream.flush()
                    summary = {"question": question["id"], "with_overlay": supplied,
                               "seconds": event["seconds"], "role_trace": result["role_trace"],
                               "all_non_overlay_joins": sum(not set(row["ids"]) & set(ids)
                                                            for row in result["multi_input"])}
                    state["outcomes"].append(summary)
                    print(json.dumps({k: v for k, v in summary.items() if k != "role_trace"}), flush=True)
        state["status"] = "completed"
        state["events_sha256"] = sha(events_path)
    except Exception as error:
        state["status"] = "failed-retained"
        state["error"] = repr(error)
        raise
    finally:
        if driver:
            driver.close()
        state["elapsed_seconds"] = time.time() - started
        path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
    return {"status": state["status"], "new_runs": len(state["outcomes"])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("freeze", "run"))
    args = parser.parse_args()
    print(json.dumps(freeze() if args.command == "freeze" else run(), sort_keys=True))
