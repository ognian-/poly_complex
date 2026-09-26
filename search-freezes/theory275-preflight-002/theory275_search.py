"""Opt-in role/content coinput experiment; inherited V3 and native APIs unchanged."""
from __future__ import annotations

import argparse
from dataclasses import replace
import itertools
import json
from pathlib import Path
import subprocess
import time

from atlas_search_driver_v2 import words, digest
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory274_search import (build_case, mount, sha, write_new, annotate, controls)

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory275-search-design.json"
FREEZE = ROOT / "theory275-search-freeze-v2.json"


def positive(record, masked=False):
    """Positive-field evidence, not a global semantic negation classifier."""
    return record.feature_tokens | record.route_tokens | (set() if masked else record.label_tokens)


class RoleContentDriver(CoherentAdaptiveAtlasSearchDriver):
    """Caller-local switch; repair and authority/quantifier gates are inherited."""
    repaired = False
    roles = ()
    overlay_role = 0

    def _token_score(self, record, query, channel_tokens=()):
        if not self.repaired:
            return super()._token_score(record, query, channel_tokens)
        tokens = positive(record, query.mask_labels)
        return (7 * len(words(query.required_tokens) & tokens)
                + 2 * len(words(channel_tokens) & tokens)
                + len(words(query.optional_tokens) & tokens))

    def _candidate(self, rows, query, seeded=False):
        out = super()._candidate(rows, query, seeded)
        if not self.repaired:
            return out
        tokens = set().union(*(positive(row, query.mask_labels) for row in rows))
        guards = set().union(*(row.guard_tokens for row in rows))
        required = words(query.required_tokens)
        out["matched"] = sorted(required & tokens)
        out["missing"] = sorted(required - tokens)
        out["guard_only_matched"] = sorted((required & guards) - tokens)
        out["score"] = (7 * len(required & tokens) + 2 * (len(out["lineages"]) - 1)
                        - len(out["missing"]) - out["adapter_cost"])
        if required and not required & tokens:
            out["forbidden"].append({"reason": "no-positive-required-content",
                                     "guard_only": out["guard_only_matched"]})
            out["admissible"] = False
        out["content_authority"] = "positive metadata fields only; not source semantics or proof"
        return out

    def _rank_channels(self, universe, query):
        if not self.repaired:
            ranked = super()._rank_channels(universe, query)
            self.role_trace = {"channel_pools": ranked, "policy": "inherited-unmodified"}
            return ranked
        if len(self.roles) != len(query.channels):
            raise ValueError("one explicit ordered role is required for each channel")
        ranked, used_reserves, traces = [], set(), []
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
            reserve = next((rid for _, _, rid in rows
                            if rid not in self.overlay and rid not in used_reserves), None)
            chosen = [reserve] if reserve else []
            if reserve:
                used_reserves.add(reserve)
            chosen.extend(rid for _, _, rid in rows if rid not in chosen)
            chosen = chosen[:query.top_per_channel]
            ranked.append(chosen)
            traces.append({"position": index, "role": role, "reserve": reserve,
                           "eligible_count": len(rows), "exclusions": exclusions,
                           "pool": chosen, "ranked_prefix": rows[:8],
                           "unfilled_reserve": reserve is None})
        self.role_trace = {"policy": "ordered-positive-role-distinct-reserve-v1",
                           "roles": traces, "channel_pools": ranked}
        return ranked

    def _joins(self, channel_rank, query):
        if not self.repaired:
            rows = super()._joins(channel_rank, query)
            self.join_trace = rows
            return rows
        candidates, exclusions = [], []
        maximum = min(query.max_inputs, len(channel_rank))
        for arity in range(2, maximum + 1):
            for selected in itertools.combinations(range(len(channel_rank)), arity):
                for ids in itertools.product(*(channel_rank[i] for i in selected)):
                    if len(set(ids)) != len(ids):
                        exclusions.append({"ids": ids, "roles": selected, "reason": "same-occurrence"})
                        continue
                    row = self._candidate([self.record(rid) for rid in ids], query, True)
                    row["ordered_roles"] = [{"position": i, "role": self.roles[i]["name"], "id": rid}
                                            for i, rid in zip(selected, ids)]
                    row["all_non_overlay"] = all(rid not in self.overlay for rid in ids)
                    candidates.append(row)
        # Do not quotient (a,b) by (b,a): channel order carries the proposed role.
        candidates.sort(key=lambda x: (not x["admissible"], len(x["missing"]),
                                      x["adapter_cost"], -x["score"], x["ids"]))
        reserve = next((row for row in candidates if row["admissible"] and row["all_non_overlay"]), None)
        out = ([reserve] if reserve else []) + [row for row in candidates if row is not reserve]
        self.join_trace = {"attempted": candidates, "excluded": exclusions,
                           "non_overlay_reserved": reserve["ids"] if reserve else None,
                           "directional_pairs_quotiented": False}
        return out[:query.beam_width]

    def run(self, query):
        result = super().run(query)
        result["role_content_policy"] = "repaired-opt-in" if self.repaired else "inherited-v3"
        result["role_trace"] = self.role_trace
        result["join_trace"] = self.join_trace
        result["digest"] = digest(result)
        return result


def freeze():
    design = json.loads(DESIGN.read_text())
    paths = {"theory275-search-design.json", "theory275-search-design.md",
             "apoly/theory275_search.py", "apoly/test_theory275_search.py",
             "apoly/theory274_search.py", "apoly/atlas_search_driver_v2.py",
             "apoly/atlas_search_driver_v3.py", "apoly/federated_atlas.py",
             "apoly/persistent_federated_atlas.py", "search-current.json", "search-manual.md"}
    paths.update(design[key] for key in ("atlas", "grammar", "coordinates"))
    paths.update(p for q in design["questions"] for p in q["sources"])
    record = {"schema": "Theory275RoleContentFreeze-v1", "time_unix": time.time(),
              "baseline_commit": design["baseline_commit"], "observed_head": subprocess.check_output(
                  ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
              "created_before_tests_and_experiment": True, "automatic_promotions": 0,
              "files": {p: sha(ROOT / p) for p in sorted(paths)}}
    write_new(FREEZE, record)
    return {"freeze": str(FREEZE), "sha256": sha(FREEZE)}


def run():
    frozen = json.loads(FREEZE.read_text())
    for path, expected in frozen["files"].items():
        if sha(ROOT / path) != expected:
            raise ValueError(f"frozen dependency changed: {path}")
    design = json.loads(DESIGN.read_text())
    attempt = 1
    while (ROOT / f"theory275-search-attempt-{attempt:03d}.json").exists():
        attempt += 1
    path = ROOT / f"theory275-search-attempt-{attempt:03d}.json"
    events = path.with_suffix(".jsonl")
    started = time.time()
    state = {"schema": "Theory275RoleContentAttempt-v1", "status": "started",
             "freeze_sha256": sha(FREEZE), "started": started, "automatic_promotions": 0,
             "native_checker_calls": 0, "atlas_mutated": False, "outcomes": []}
    write_new(path, state)
    driver = None
    try:
        driver = RoleContentDriver(ROOT, design["atlas"])
        state["cache"] = driver.atlas.cache_report()
        # Inherited controls have no campaign outcomes and retain exact hard gates.
        state["inherited_controls"] = controls(driver)
        with events.open("x") as stream:
            for question in design["questions"]:
                request, overlay, adapters = build_case(question, design["budget"])
                request["external_checker"] = "Theory275-main-manual-adjudication-required"
                driver.roles = question["roles"]
                driver.overlay_role = question.get("overlay_role", 0)
                for with_overlay in (False, True):
                    for repaired in (False, True):
                        mount(driver, overlay if with_overlay else [], adapters)
                        driver.repaired = repaired
                        query = AtlasSearchQueryV3.from_dict(request)
                        before = time.perf_counter()
                        result = driver.run(query)
                        ids = [row["id"] for row in overlay] if with_overlay else []
                        annotations = annotate(driver, result, ids)
                        event = {"question": question, "repaired": repaired,
                                 "with_overlay": with_overlay, "request": request,
                                 "overlay": overlay if with_overlay else [], "adapters": adapters,
                                 "result": result, "annotations": annotations,
                                 "overlay_diagnostics": [driver._candidate([driver.record(rid)], query)
                                                         for rid in ids],
                                 "seconds": time.perf_counter() - before,
                                 "first_origin": question["origin"], "native_checker_calls": 0,
                                 "external_manual_budget_reserved": 1, "automatic_promotions": 0}
                        stream.write(json.dumps(event, sort_keys=True) + "\n")
                        stream.flush()
                        summary = {"question": question["id"], "repaired": repaired,
                                   "with_overlay": with_overlay, "seconds": event["seconds"],
                                   "non_overlay_join_ids": sorted({rid for row in result["multi_input"]
                                                                   for rid in row["ids"] if rid not in ids}),
                                   "all_non_overlay_joins": sum(not set(row["ids"]) & set(ids)
                                                                for row in result["multi_input"]),
                                   "full_token_joins": sum(not row["missing"] for row in result["multi_input"]),
                                   "sections": {k: len(result[k]) for k in
                                                ("strict", "adapter_relaxed", "multi_input", "rejected")},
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
        path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
    return {"attempt": str(path), "status": state["status"], "runs": len(state["outcomes"])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("freeze", "run"))
    args = parser.parse_args()
    print(json.dumps(freeze() if args.command == "freeze" else run(), sort_keys=True))
