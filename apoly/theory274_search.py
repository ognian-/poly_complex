"""Frozen matched V3 proposal experiment, never a native theorem service."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import subprocess
import time

from atlas_search_driver_v2 import words
from atlas_search_driver_v3 import (
    AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver, CoherentAdapterRegistry,
)

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory274-search-design.json"
FREEZE = ROOT / "theory274-search-freeze.json"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_new(path, data):
    with Path(path).open("x") as stream:
        json.dump(data, stream, indent=2, sort_keys=True)
        stream.write("\n")


def freeze():
    design = json.loads(DESIGN.read_text())
    paths = {"theory274-search-design.json", "theory274-search-design.md",
             "apoly/theory274_search.py", "apoly/atlas_search_driver_v2.py",
             "apoly/atlas_search_driver_v3.py", "apoly/federated_atlas.py",
             "apoly/persistent_federated_atlas.py", "apoly/theory253_global_index.py"}
    for key in ("atlas", "grammar", "coordinates"):
        path = design[key]
        if sha(ROOT / path) != design[key + "_sha256"]:
            raise ValueError(f"changed design endpoint: {key}")
        paths.add(path)
    paths.update(p for q in design["questions"] for p in q["sources"])
    record = {"schema": "Theory274SearchFreeze-v1", "time_unix": time.time(),
              "baseline_commit": design["baseline_commit"],
              "observed_head": subprocess.check_output(
                  ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
              "created_before_experiment": True, "automatic_promotions": 0,
              "files": {p: sha(ROOT / p) for p in sorted(paths)}}
    write_new(FREEZE, record)
    return {"freeze": str(FREEZE), "sha256": sha(FREEZE), "files": len(paths)}


def mount(driver, overlay, adapters=()):
    """Reuse one read-only global index; replace only the caller-owned proposal view."""
    driver.overlay = {row["id"]: driver._overlay_record(row) for row in overlay}
    driver._overlay_neighbors = driver._build_overlay_neighbors()
    driver._record_cache = {}
    driver.registry = CoherentAdapterRegistry(adapters)
    driver._coarse_selection = {}
    driver._active_query = None


def build_case(question, budget):
    receiver = question["receiver"]
    query = {"name": question["id"], "channels": question["channels"],
             "required_tokens": question["required_tokens"], "optional_tokens": [],
             "adaptive_axes": [], "axes": {"receiver": receiver} if receiver else {},
             "relaxable_axes": ["receiver"], "seek_horns": True,
             "seek_residuals": True, "horn_first": True, "mask_labels": False,
             "external_checker": "Theory274-main-manual-adjudication-required"}
    query.update({key: value for key, value in budget.items()
                  if key not in {"manual_portfolio_cap", "checker_budget_per_question"}})
    overlay = [{"id": "t274-proposal-" + question["id"], "collection": "nodes",
                "name": "Quarantined construction question", "lineage": "t274-search-proposal",
                "features": question["overlay_features"],
                "guards": question.get("overlay_guards", [question["missing_input"]]),
                "fiber": {"receiver": receiver or "unspecified",
                          "authority": "search-hypothesis", "quantifier": "research-question"},
                "status": "search-hypothesis", "residual": question["missing_input"]}]
    adapters = []
    if question["adapter_source"]:
        adapters.append({"name": "t274-reading-" + question["id"], "axis": "receiver",
                         "source": question["adapter_source"], "target": receiver,
                         "cost": 1, "authority": "research-recipe-not-native-map",
                         "guard": "Source comparison only; retain original receiver and all native guards.",
                         "residual": question["missing_input"]})
    return query, overlay, adapters


def provenance(driver, ids, required):
    wanted = words(required)
    rows = []
    for rid in ids:
        record = driver.record(rid)
        content = record.label_tokens | record.feature_tokens | record.route_tokens
        guard = record.guard_tokens
        rows.append({"id": rid, "overlay": rid in driver.overlay,
                     "positive_content_matched": sorted(wanted & content),
                     "guard_only_matched": sorted((wanted & guard) - content),
                     "axes": record.axes, "status": record.status,
                     "pointer": record.pointer})
    return rows


def annotate(driver, result, overlay_ids):
    output = []
    for section in ("strict", "adapter_relaxed", "multi_input", "rejected"):
        for row in result[section]:
            output.append({"section": section, "ids": row["ids"],
                           "overlay_ids": sorted(set(row["ids"]) & set(overlay_ids)),
                           "missing_tokens": row["missing"], "forbidden": row["forbidden"],
                           "adapter_witnesses": row["adapter_witnesses"],
                           "token_provenance": provenance(driver, row["ids"],
                                                          result["query"]["required_tokens"]),
                           "authority": "proposal-only; not mathematical interface validation"})
    return output


def control_rows():
    return [
        {"id": "t274-fixture-alpha", "name": "t274alphaonly", "features": ["t274alphaonly"],
         "fiber": {"receiver": "fixture-source", "authority": "proposal", "quantifier": "finite"}},
        {"id": "t274-fixture-beta", "name": "t274betaonly", "features": ["t274betaonly"],
         "fiber": {"receiver": "fixture-target", "authority": "proposal", "quantifier": "finite"}},
    ]


def control_query():
    return AtlasSearchQueryV3.from_dict({
        "name": "two-input-directed-adapter-control",
        "channels": [["t274-fixture-alpha"], ["t274-fixture-beta"]],
        "required_tokens": ["t274alphaonly", "t274betaonly"],
        "axes": {"receiver": "fixture-target", "authority": "proposal", "quantifier": "finite"},
        "relaxable_axes": ["receiver"], "max_adapter_cost": 2, "max_adapter_hops": 1,
        "beam_width": 4, "top_per_channel": 2, "max_inputs": 2,
        "adaptive_axes": [], "seek_horns": False, "seek_residuals": False,
        "external_checker": "fixture-only-not-native-mathematics"})


def controls(driver):
    adapter = {"name": "t274-fixture-directed", "axis": "receiver",
               "source": "fixture-source", "target": "fixture-target", "cost": 1,
               "guard": "synthetic finite positive control", "residual": "not a mathematical map",
               "authority": "fixture"}
    mount(driver, control_rows(), [adapter])
    query = control_query()
    positive = driver.run(query)
    both = {"t274-fixture-alpha", "t274-fixture-beta"}
    joined = [r for r in positive["multi_input"] if set(r["ids"]) == both]
    assert joined and any(r["adapter_witnesses"] for r in joined)
    results = {"positive_two_input_join": joined, "hostiles": []}
    for axis, wrong in (("authority", "proved"), ("quantifier", "universal")):
        rows = control_rows()
        rows[0]["fiber"][axis] = wrong
        mount(driver, rows, [adapter])
        candidate = driver._candidate([driver.record(rows[0]["id"])], query)
        assert not candidate["admissible"]
        results["hostiles"].append({"axis": axis, "candidate": candidate})
    mount(driver, control_rows(), [])
    candidate = driver._candidate([driver.record("t274-fixture-alpha")], query)
    assert not candidate["admissible"]
    results["hostiles"].append({"axis": "missing-directed-adapter", "candidate": candidate})
    for axis in ("authority", "quantifier"):
        bad = {**adapter, "axis": axis}
        try:
            CoherentAdapterRegistry([bad])
        except ValueError as error:
            results["hostiles"].append({"axis": axis + "-adapter", "rejection": str(error)})
        else:
            raise AssertionError("hard-axis adapter was admitted")
    return results


def exact_declarations(design):
    from theory253_global_index import coordinate_chain, grammar_chain
    coordinates, ch = coordinate_chain(ROOT, design["coordinates"])
    grammar, gh = grammar_chain(ROOT, design["grammar"])
    wanted = {"coord-t246-fermat-hodge", "coord-t246-two-join"}
    selected = [{"record": r, "source": asdict(ch[r["id"]])}
                for r in coordinates if r["id"] in wanted]
    assert {x["record"]["id"] for x in selected} == wanted
    assert all(5882 in x["record"]["values"] for x in selected)
    parent = [{"record": r, "source": asdict(gh[r["id"]])} for r in grammar
              if gh[r["id"]].source.startswith("atlas-deltas/theory273/")]
    return {"coordinate_total": len(coordinates), "grammar_total": len(grammar),
            "existing_5882_coordinates": selected, "parent_grammar": parent,
            "execution_binding": False, "absence_certification": False}


def run():
    frozen = json.loads(FREEZE.read_text())
    for path, expected in frozen["files"].items():
        if sha(ROOT / path) != expected:
            raise ValueError(f"frozen dependency changed: {path}")
    design = json.loads(DESIGN.read_text())
    attempt = 1
    while (ROOT / f"theory274-search-attempt-{attempt:03d}.json").exists():
        attempt += 1
    attempt_path = ROOT / f"theory274-search-attempt-{attempt:03d}.json"
    events_path = ROOT / f"theory274-search-attempt-{attempt:03d}.jsonl"
    started = time.time()
    state = {"schema": "Theory274MatchedSearchAttempt-v1", "status": "started",
             "freeze_sha256": sha(FREEZE), "started": started,
             "automatic_promotions": 0, "atlas_mutated": False,
             "events": events_path.name, "outcomes": []}
    write_new(attempt_path, state)
    driver = None
    try:
        driver = CoherentAdaptiveAtlasSearchDriver(ROOT, design["atlas"])
        state["cache"] = driver.atlas.cache_report()
        state["controls"] = controls(driver)
        state["exact_declarations"] = exact_declarations(design)
        with events_path.open("x") as stream:
            for question in design["questions"]:
                request, overlay, adapters = build_case(question, design["budget"])
                for arm, supplied in (("same-query-no-overlay", []),
                                      ("same-query-with-overlay", overlay)):
                    mount(driver, supplied, adapters)
                    query = AtlasSearchQueryV3.from_dict(request)
                    before = time.perf_counter()
                    result = driver.run(query)
                    annotations = annotate(driver, result, [r["id"] for r in supplied])
                    # Full direct diagnostics prevent top-k rejected display from hiding a supplied row.
                    overlay_diagnostics = [driver._candidate([driver.record(r["id"])],
                                                            driver._active_query) for r in supplied]
                    event = {"question": question, "arm": arm, "request": request,
                             "adapters": adapters, "overlay": supplied, "result": result,
                             "annotations": annotations, "overlay_diagnostics": overlay_diagnostics,
                             "seconds": time.perf_counter() - before,
                             "automatic_promotions": 0, "native_checker_calls": 0,
                             "external_manual_budget_reserved": 1}
                    stream.write(json.dumps(event, sort_keys=True) + "\n")
                    stream.flush()
                    summary = {"question": question["id"], "arm": arm,
                               "sections": {k: len(result[k]) for k in
                                            ("strict", "adapter_relaxed", "multi_input", "rejected", "horns")},
                               "overlay_returned": sum(bool(a["overlay_ids"]) for a in annotations
                                                       if a["section"] != "rejected"),
                               "truncated_slices": result["stages"]["coarse_selection"]["truncated_slices"],
                               "seconds": event["seconds"]}
                    state["outcomes"].append(summary)
                    print(json.dumps(summary), flush=True)
        state["status"] = "completed"
        state["events_sha256"] = sha(events_path)
    except Exception as error:
        state["status"] = "failed-retained"
        state["error"] = repr(error)
        raise
    finally:
        if driver is not None:
            driver.close()
        state["elapsed_seconds"] = time.time() - started
        # An attempt envelope is a lifecycle record; failed attempts are never reused.
        attempt_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
    return {"attempt": str(attempt_path), "status": state["status"],
            "pairs": len(state["outcomes"]) // 2}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("freeze", "run"))
    args = parser.parse_args()
    print(json.dumps(freeze() if args.command == "freeze" else run(), sort_keys=True))
