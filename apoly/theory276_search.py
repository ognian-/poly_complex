"""Prospective mixed-arity reading proposals; no native execution or promotion."""
from __future__ import annotations

import argparse
import copy
from dataclasses import asdict
import itertools
import json
from pathlib import Path
import shutil
import subprocess
import time

from atlas_search_driver_v2 import digest, words
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory274_search import mount, sha, write_new, provenance
from theory275_search import positive
from theory275_search_matched import MatchedRoleContentDriver

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory276-search-design.json"
FREEZE = ROOT / "theory276-search-freeze-002.json"


def rank(row):
    return (not row["admissible"], len(row["missing"]), row["adapter_cost"],
            -row["score"], row["ids"],
            tuple(x["position"] for x in row.get("ordered_roles", [])))


def candidate_key(row):
    return (tuple(row["ids"]), tuple(x["position"] for x in row.get("ordered_roles", [])))


def portfolio(rows, width, mixed=False):
    unique = {}
    for row in rows:
        if row["admissible"]:
            unique.setdefault(candidate_key(row), row)
    ranked = sorted(unique.values(), key=rank)
    reserved = []
    if mixed:
        for arity in (1, 2, 3):
            found = next((row for row in ranked if row["arity"] == arity), None)
            if found is not None:
                reserved.append(found)
    return (reserved + [row for row in ranked if row not in reserved])[:width]


class MixedArityDriver(MatchedRoleContentDriver):
    """Callable opt-in driver: policy is current-v3, t275-matched, or mixed-arity."""
    policy = "mixed-arity"
    repaired = True

    def _token_score(self, record, query, channel_tokens=()):
        if self.policy == "current-v3":
            return CoherentAdaptiveAtlasSearchDriver._token_score(record, query, channel_tokens)
        return super()._token_score(record, query, channel_tokens)

    def _candidate(self, rows, query, seeded=False):
        if self.policy == "current-v3":
            out = CoherentAdaptiveAtlasSearchDriver._candidate(self, rows, query, seeded)
        else:
            out = super()._candidate(rows, query, seeded)
        if self.policy == "mixed-arity" and out["adapter_cost"] > query.max_adapter_cost:
            out["forbidden"].append({"reason": "aggregate-adapter-cost",
                                     "cost": out["adapter_cost"], "limit": query.max_adapter_cost})
            out["admissible"] = False
        tokens = set().union(*(positive(row, query.mask_labels) for row in rows))
        covered = [i for i, role in enumerate(self.roles)
                   if words(role["positive_tokens"]) & tokens]
        out["role_content"] = {"covered_positions": covered,
                               "missing_positions": [i for i in range(len(self.roles)) if i not in covered],
                               "tier": "role-complete" if len(covered) == len(self.roles) else "role-partial",
                               "semantics": "positive-field token evidence, not proof or a native type"}
        out["native_execution_authority"] = False
        return out

    def _rank_channels(self, universe, query):
        if self.policy == "current-v3":
            pools = CoherentAdaptiveAtlasSearchDriver._rank_channels(self, universe, query)
            self.role_trace = {"policy": "current-v3", "channel_pools": pools}
            return pools
        return super()._rank_channels(universe, query)

    def _joins(self, pools, query):
        if self.policy == "current-v3":
            out = CoherentAdaptiveAtlasSearchDriver._joins(self, pools, query)
            self.join_trace = {"policy": "current-v3", "returned": out,
                               "full_prebeam_trace_available": False}
            return out
        if self.policy == "t275-matched":
            return super()._joins(pools, query)
        candidates, exclusions = [], []
        for arity in range(1, min(query.max_inputs, len(pools)) + 1):
            for positions in itertools.combinations(range(len(pools)), arity):
                for ids in itertools.product(*(pools[i] for i in positions)):
                    if len(set(ids)) != arity:
                        exclusions.append({"ids": list(ids), "roles": list(positions),
                                           "reason": "same-occurrence"})
                        continue
                    row = self._candidate([self.record(rid) for rid in ids], query, True)
                    row["ordered_roles"] = [{"position": i, "role": self.roles[i]["name"], "id": rid}
                                            for i, rid in zip(positions, ids)]
                    row["all_non_overlay"] = all(rid not in self.overlay for rid in ids)
                    candidates.append(row)
        candidates.sort(key=rank)
        out = portfolio(candidates, query.beam_width, mixed=True)
        self.join_trace = {"policy": "ordered-mixed-arity-aggregate-cap-v1", "attempted": candidates,
                           "excluded": exclusions, "directional_pairs_quotiented": False,
                           "selected_arities": [row["arity"] for row in out]}
        return out

    def run(self, query):
        self.repaired = self.policy != "current-v3"
        result = CoherentAdaptiveAtlasSearchDriver.run(self, query)
        proposed = result["multi_input"]
        result["mixed_candidates"] = proposed if self.policy == "mixed-arity" else []
        result["multi_input"] = [row for row in proposed if row["arity"] > 1]
        result["portfolio"] = portfolio(result["strict"] + result["adapter_relaxed"] + proposed,
                                        query.beam_width, self.policy == "mixed-arity")
        result["policy"] = self.policy
        result["role_trace"] = self.role_trace
        result["join_trace"] = self.join_trace
        result["authority"] = "guarded reading proposals; receiver-local source adjudication required"
        result["digest"] = digest(result)
        return result


def request(question, budget):
    return {"name": question["id"], "channels": question["channels"],
            "required_tokens": question["required_tokens"], "optional_tokens": [],
            "axes": {}, "adaptive_axes": [], "relaxable_axes": ["receiver"],
            "seek_horns": True, "seek_residuals": True, "horn_first": True,
            "mask_labels": False, "external_checker": "T276-source-review-only-zero-native-calls",
            **budget}


def freeze():
    design = json.loads(DESIGN.read_text())
    paths = {"apoly/theory276_search.py", "apoly/test_theory276_search.py",
             "theory276-search-design.json", "theory276-search-design.md",
             "apoly/theory275_search.py", "apoly/theory275_search_matched.py",
             "apoly/theory274_search.py", "apoly/atlas_search_driver_v2.py",
             "apoly/atlas_search_driver_v3.py", "apoly/federated_atlas.py",
             "apoly/persistent_federated_atlas.py", "apoly/theory253_global_index.py",
             "theory275-search-review.md", "theory275-publication.json"}
    paths.update(design[k] for k in ("atlas", "grammar", "coordinates"))
    paths.update(p for q in design["questions"] for p in q["sources"])
    paths.add("theory276-search-preflight-correction.md")
    folder = ROOT / "search-freezes/theory276-preflight-002"
    folder.mkdir(parents=True, exist_ok=False)
    for path in ("apoly/theory276_search.py", "apoly/test_theory276_search.py",
                 "theory276-search-design.json", "theory276-search-design.md",
                 "search-current.json", "search-manual.md"):
        target = folder / Path(path).name
        shutil.copyfile(ROOT / path, target)
        paths.add(str(target.relative_to(ROOT)))
    record = {"schema": "Theory276ProspectiveSearchFreeze-v1", "time_unix": time.time(),
              "baseline_commit": design["baseline_commit"],
              "observed_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
              "before_fixture_tests_and_actual_retrieval": True,
              "question_outcomes_consulted": [], "automatic_promotions": 0,
              "supersedes": {"path": "theory276-search-freeze-001.json", "sha256": sha(ROOT / "theory276-search-freeze-001.json"),
                             "reason": "static-method dispatch failure before any result; no question, budget or policy changes"},
              "files": {p: sha(ROOT / p) for p in sorted(paths)}}
    write_new(FREEZE, record)
    return {"freeze": str(FREEZE), "sha256": sha(FREEZE), "files": len(paths)}


def annotations(driver, result, question):
    rows = []
    for section in ("strict", "adapter_relaxed", "multi_input", "rejected", "portfolio"):
        for candidate in result[section]:
            rows.append({"section": section, "candidate": candidate,
                         "origins": provenance(driver, candidate["ids"], question["required_tokens"]),
                         "first_origin": "atlas-record before T276; source novelty unadjudicated",
                         "question_origin": "fresh question" if question["fresh"] else "historical calibration",
                         "residual": question["residual"],
                         "authority": "proposal-only"})
    return rows


def run():
    frozen = json.loads(FREEZE.read_text())
    for path, expected in frozen["files"].items():
        if sha(ROOT / path) != expected:
            raise ValueError("frozen dependency changed: " + path)
    design = json.loads(DESIGN.read_text())
    number = 1
    while (ROOT / f"theory276-search-attempt-{number:03d}.json").exists():
        number += 1
    path = ROOT / f"theory276-search-attempt-{number:03d}.json"
    events = path.with_suffix(".jsonl")
    started = time.time()
    state = {"schema": "Theory276SearchAttempt-v1", "status": "started",
             "started": started, "freeze_sha256": sha(FREEZE), "events": events.name,
             "automatic_promotions": 0, "native_checker_calls": 0, "atlas_mutated": False,
             "outcomes": []}
    write_new(path, state)
    driver = None
    try:
        driver = MixedArityDriver(ROOT, design["atlas"])
        state["cache"] = driver.atlas.cache_report()
        with events.open("x") as stream:
            for question in design["questions"]:
                req = request(question, design["budget"])
                query = AtlasSearchQueryV3.from_dict(req)
                driver.roles = question["roles"]
                driver.overlay_role = 0
                for policy in design["arms"]:
                    mount(driver, [], [])
                    driver.policy = policy
                    before = time.perf_counter()
                    result = driver.run(query)
                    event = {"question": question, "arm": policy, "request": req, "adapters": [],
                             "overlay": [], "result": result, "annotations": annotations(driver, result, question),
                             "seconds": time.perf_counter() - before, "automatic_promotions": 0,
                             "native_checker_calls": 0, "manual_source_card_budget": 1,
                             "manual_selection": result["portfolio"][:1],
                             "request_sha256": digest(req), "freeze_sha256": sha(FREEZE)}
                    event["event_sha256"] = digest(event)
                    stream.write(json.dumps(event, sort_keys=True) + "\n")
                    stream.flush()
                    summary = {"question": question["id"], "arm": policy, "seconds": event["seconds"],
                               "portfolio_ids": [r["ids"] for r in result["portfolio"]],
                               "portfolio_arities": [r["arity"] for r in result["portfolio"]],
                               "role_complete": sum(r["role_content"]["tier"] == "role-complete" for r in result["portfolio"]),
                               "truncated_slices": result["stages"]["coarse_selection"]["truncated_slices"]}
                    state["outcomes"].append(summary)
                    print(json.dumps(summary), flush=True)
        state["status"] = "completed"
        state["events_sha256"] = sha(events)
    except Exception as error:
        state["status"] = "failed-retained"
        state["error"] = repr(error)
        raise
    finally:
        if driver is not None:
            driver.close()
        state["elapsed_seconds"] = time.time() - started
        # A single lifecycle envelope is finalized once; immutable event lines remain append-only.
        path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
    return {"status": state["status"], "runs": len(state["outcomes"]), "attempt": path.name}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("freeze", "run"))
    args = parser.parse_args()
    print(json.dumps(freeze() if args.command == "freeze" else run(), sort_keys=True))
