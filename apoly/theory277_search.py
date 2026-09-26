"""Opt-in unary occurrence normalization; frozen reading comparison, never promotion."""
from __future__ import annotations

import argparse
import ast
import copy
import itertools
import json
from pathlib import Path
import shutil
import subprocess
import time

from atlas_search_driver_v2 import digest
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory274_search import mount, provenance, sha, write_new
from theory276_search import MixedArityDriver, candidate_key, rank, portfolio

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory277-search-design.json"
FREEZE = ROOT / "theory277-search-freeze-001.json"
ARM_POLICIES = {"current-v3": "current-v3", "t276-mixed": "mixed-arity",
                "canonical-unary": "mixed-arity"}


def occurrence_key(row):
    """Only a unary's role representation is quotiented; multi-input order is data."""
    if row["arity"] == 1:
        return (tuple(row["ids"]), ())
    return candidate_key(row)


def canonical_portfolio(rows, width):
    unique = {}
    for row in rows:
        if not row["admissible"]:
            continue
        key = occurrence_key(row)
        if key not in unique:
            unique[key] = copy.deepcopy(row)
        if row["arity"] == 1:
            variants = unique[key].setdefault("unary_binding_alternatives", [])
            for binding in row.get("unary_binding_alternatives", []) + [row.get("ordered_roles", [])]:
                if binding not in variants:
                    variants.append(copy.deepcopy(binding))
    ranked = sorted(unique.values(), key=rank)
    reserved = []
    for arity in (1, 2, 3):
        found = next((row for row in ranked if row["arity"] == arity), None)
        if found is not None:
            reserved.append(found)
    return (reserved + [row for row in ranked if row not in reserved])[:width]


class UnaryCanonicalDriver(MixedArityDriver):
    """Set canonicalize_unary=True explicitly; otherwise inherited behavior is intact."""
    canonicalize_unary = False

    def _joins(self, pools, query):
        if not self.canonicalize_unary or self.policy != "mixed-arity":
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
        out = canonical_portfolio(candidates, query.beam_width)
        self.join_trace = {"policy": "unary-canonical-ordered-multi-v1", "attempted": candidates,
                           "excluded": exclusions, "directional_pairs_quotiented": False,
                           "selected_arities": [row["arity"] for row in out]}
        return out

    def run(self, query):
        if not self.canonicalize_unary:
            return super().run(query)
        if self.policy != "mixed-arity":
            raise ValueError("unary canonicalization requires explicit mixed-arity policy")
        self.repaired = True
        result = CoherentAdaptiveAtlasSearchDriver.run(self, query)
        proposed = result["multi_input"]
        result["mixed_candidates"] = proposed
        result["multi_input"] = [row for row in proposed if row["arity"] > 1]
        result["portfolio"] = canonical_portfolio(result["strict"] + result["adapter_relaxed"] + proposed,
                                                   query.beam_width)
        result.update(policy="canonical-unary", role_trace=self.role_trace, join_trace=self.join_trace,
                      authority="guarded reading only; source review and native input remain separate")
        result["digest"] = digest(result)
        return result


def request(question, budget):
    return {"name": question["id"], "channels": question["channels"],
            "required_tokens": question["required_tokens"], "optional_tokens": [],
            "axes": {}, "adaptive_axes": [], "relaxable_axes": ["receiver"],
            "seek_horns": True, "seek_residuals": True, "horn_first": True,
            "mask_labels": False, "external_checker": "T277-receiver-source-review-not-a-native-binding",
            **budget}


def receiver_debt(question, origins):
    return {"target_receiver": question["receiver"], "coefficient": question["coefficient"],
            "source_receivers": [{"id": o["id"], "receiver": o["axes"].get("receiver"),
                                  "all_axes": o["axes"]} for o in origins],
            "ordered_required_roles": question["roles"],
            "receiver_match": "unverified: metadata equality/absence is not a comparison",
            "producer_status": "native inputs not supplied by retrieval",
            "semantic_polarity": "unreviewed; positive-field denial remains possible",
            "residual": question["residual"], "execution_authority": False}


def annotations(driver, result, question):
    rows = []
    for section in ("strict", "adapter_relaxed", "multi_input", "rejected", "portfolio"):
        for candidate in result[section]:
            origins = provenance(driver, candidate["ids"], question["required_tokens"])
            rows.append({"section": section, "candidate": candidate, "origins": origins,
                         "first_origin": "pre-T277 atlas source; source novelty not inferred",
                         "receiver_debt": receiver_debt(question, origins), "authority": "proposal-only"})
    return rows


def code_closure(paths):
    """Pin statically imported local implementation files as well as native runtime pins."""
    pending = list(paths)
    seen = set()
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        seen.add(path)
        if not path.endswith(".py"):
            continue
        for node in ast.walk(ast.parse((ROOT / path).read_text())):
            modules = ([node.module] if isinstance(node, ast.ImportFrom) and node.module else
                       [x.name for x in node.names] if isinstance(node, ast.Import) else [])
            for module in modules:
                local = "apoly/" + module.split(".")[0] + ".py"
                if (ROOT / local).is_file() and local not in seen:
                    pending.append(local)
    return seen


def freeze():
    from theory276_live_search_current import AtlasObjectBoundSearch, CURRENT
    from federated_atlas import manifest_chain
    design = json.loads(DESIGN.read_text())
    blind = ROOT / "theory277-blind-halo.json"
    if not blind.is_file():
        raise ValueError("blind halo must be frozen before prospective search")
    if sha(blind) != "75c716f10afdd733890e4ac7e6202dbeea726e936997191af22b6a8b40a5103e":
        raise ValueError("blind halo pin changed")
    paths = {"theory277-search-design.json", "theory277-search-design.md",
             "theory277-search-probe-inputs.json", "theory277-blind-halo.json", "theory277-plan.md",
             "apoly/theory277_search.py", "apoly/test_theory277_search.py",
             "apoly/theory277_search_audit.py", "apoly/theory277_search_probe.py",
             "theory276-search-review.md", "theory276-search-adjudication.md",
             "theory276-search-attempt-002.json", "theory276-search-attempt-002.jsonl"}
    paths.update(design[k] for k in ("atlas", "grammar", "coordinates"))
    paths.update(p for q in design["questions"] for p in q["sources"])
    chain, base = manifest_chain(ROOT, design["atlas"])
    paths.add(str(base.relative_to(ROOT)) if isinstance(base, Path) and base.is_absolute() else str(base))
    for item in chain:
        paths.add(item["path"])
        paths.update(delta["path"] for delta in item["data"]["deltas"].values())
    live = AtlasObjectBoundSearch(given=[], use_catalogue=False, config=CURRENT)
    try:
        paths.update(live._pins)
        assert not live.source_materialized
    finally:
        live.close()
    paths = code_closure(paths)
    folder = ROOT / "search-freezes/theory277-preflight-001"
    folder.mkdir(parents=True, exist_ok=False)
    snapshots = ["apoly/theory277_search.py", "apoly/test_theory277_search.py",
                 "apoly/theory277_search_audit.py", "apoly/theory277_search_probe.py",
                 "theory277-search-design.json", "theory277-search-design.md",
                 "theory277-search-probe-inputs.json", "search-manual.md", "search-current.json"]
    for path in snapshots:
        target = folder / Path(path).name
        shutil.copyfile(ROOT / path, target)
        paths.add(str(target.relative_to(ROOT)))
    receipt = {"schema": "Theory277ProspectiveSearchFreeze-v1", "time_unix": time.time(),
               "baseline_commit": design["baseline_commit"],
               "observed_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
               "before_tests_retrieval_and_probes": True, "new_question_outcomes_consulted": [],
               "native_initialization": "dependency discovery only; source index and checkers not requested",
               "files": {p: sha(ROOT / p) for p in sorted(paths)}, "automatic_promotions": 0}
    write_new(FREEZE, receipt)
    return {"freeze": FREEZE.name, "sha256": sha(FREEZE), "files": len(paths)}


def verify_freeze():
    frozen = json.loads(FREEZE.read_text())
    for path, expected in frozen["files"].items():
        if sha(ROOT / path) != expected:
            raise ValueError("frozen dependency changed: " + path)
    return frozen


def run():
    verify_freeze()
    design = json.loads(DESIGN.read_text())
    number = 1
    while (ROOT / f"theory277-search-attempt-{number:03d}.json").exists():
        number += 1
    path = ROOT / f"theory277-search-attempt-{number:03d}.json"
    events = path.with_suffix(".jsonl")
    started = time.time()
    state = {"schema": "Theory277SearchAttempt-v1", "status": "started", "started": started,
             "freeze_sha256": sha(FREEZE), "events": events.name, "automatic_promotions": 0,
             "native_checker_calls": 0, "atlas_mutated": False, "outcomes": []}
    write_new(path, state)
    driver = None
    try:
        driver = UnaryCanonicalDriver(ROOT, design["atlas"])
        state["cache"] = driver.atlas.cache_report()
        with events.open("x") as stream:
            for question in design["questions"]:
                req = request(question, design["budget"])
                query = AtlasSearchQueryV3.from_dict(req)
                driver.roles, driver.overlay_role = question["roles"], 0
                for arm in design["arms"]:
                    mount(driver, [], [])
                    driver.policy = ARM_POLICIES[arm]
                    driver.canonicalize_unary = arm == "canonical-unary"
                    before = time.perf_counter()
                    result = driver.run(query)
                    event = {"question": question, "arm": arm, "request": req, "adapters": [],
                             "overlay": [], "result": result, "annotations": annotations(driver, result, question),
                             "seconds": time.perf_counter() - before, "automatic_promotions": 0,
                             "native_checker_calls": 0, "manual_source_card_budget": 1,
                             "manual_selection": result["portfolio"][:1], "request_sha256": digest(req),
                             "freeze_sha256": sha(FREEZE)}
                    event["event_sha256"] = digest(event)
                    stream.write(json.dumps(event, sort_keys=True) + "\n")
                    stream.flush()
                    summary = {"question": question["id"], "arm": arm, "seconds": event["seconds"],
                               "portfolio_ids": [r["ids"] for r in result["portfolio"]],
                               "portfolio_arities": [r["arity"] for r in result["portfolio"]],
                               "truncated_slices": result["stages"]["coarse_selection"]["truncated_slices"]}
                    state["outcomes"].append(summary)
                    print(json.dumps(summary), flush=True)
        state.update(status="completed", events_sha256=sha(events))
    except Exception as error:
        state.update(status="failed-retained", error=repr(error))
        raise
    finally:
        if driver is not None:
            driver.close()
        state["elapsed_seconds"] = time.time() - started
        # Finalize the lifecycle envelope; immutable per-result event lines are never revised.
        path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
    return {"status": state["status"], "runs": len(state["outcomes"]), "attempt": path.name}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("freeze", "run"))
    args = parser.parse_args()
    print(json.dumps(freeze() if args.command == "freeze" else run(), sort_keys=True))
