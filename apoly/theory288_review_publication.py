"""Read-only independent publication/native-boundary audit, not a publisher."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

from atlas_delta_adapter import digest_value
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from theory288_native import engine, path, contour
from theory269_live_search import catalogue
from theory258_constructors import GuardError

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / name).read_text())


def sha(name):
    return sha256((ROOT / name).read_bytes()).hexdigest()


def check_pin(pin):
    assert sha(pin["path"]) == pin["sha256"], pin["path"]


def audit():
    spec, publication = read("theory288-publication-spec.json"), read("theory288-publication.json")
    current, frozen = read("search-current.json"), read("theory288-current-config.json")
    assert current == frozen and current["backend"] == "theory288_live_search_current"
    assert current["data"] == publication["current"]
    assert (ROOT / "search-manual.md").read_bytes() == (ROOT / "theory288-search-manual-snapshot.md").read_bytes()
    for pin in publication["parent"].values():
        check_pin(pin)
    am = read(current["data"]["atlas"])
    old = fast_materialize(publication["parent"]["atlas"]["path"])
    atlas = fast_materialize(current["data"]["atlas"])
    assert digest_value(atlas) == am["target_semantic_digest"]
    cols = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
    all_new = {}
    for c in cols:
        delta = am["deltas"][c]
        assert sha(delta["path"]) == delta["file_sha256"]
        rows = [json.loads(line) for line in (ROOT / delta["path"]).read_text().splitlines()]
        assert len(rows) == delta["record_count"] == publication["new_counts"][c]
        assert [r["ordinal"] for r in rows] == list(range(len(old[c]), len(old[c]) + len(rows)))
        assert all(r["collection"] == c for r in rows)
        assert atlas[c][:len(old[c])] == old[c]
        assert atlas[c][len(old[c]):] == [r["payload"] for r in rows]
        assert len(atlas[c]) == publication["global_counts"][c]
        assert len({r["id"] for r in atlas[c]}) == len(atlas[c])
        all_new[c] = [r["payload"] for r in rows]
    assert publication["new_counts"] == {"nodes": 19, "edges": 28, "higher_cells": 4, "proof_routes": 11, "residual_signatures": 11}
    node_ids = {r["id"] for r in atlas["nodes"]}
    assert all(e["source"] in node_ids and e["target"] in node_ids for e in all_new["edges"])
    edge_ids = {r["id"] for r in atlas["edges"]}
    assert all(set(c["incidence"]) <= edge_ids for c in all_new["higher_cells"])
    gm = read(current["data"]["grammar"])
    old_grammar = reconstruct_grammar(publication["parent"]["grammar"]["path"])
    grammar = reconstruct_grammar(current["data"]["grammar"])
    assert grammar[:len(old_grammar)] == old_grammar
    added = grammar[len(old_grammar):]
    assert len(added) == publication["grammar_added"] == len(spec["schemas"]) == 14
    assert len(grammar) == gm["target_length"] and digest_value(grammar) == gm["target_digest"]
    executable = [r for r in added if r["semantic_executable"]]
    assert {r["executor"] for r in executable} == {"shifted-gamma-contour-exact", "dual-path-defect-exact"}
    ac_schema = next(r for r in added if "PaidComposedEscape" in r["name"])
    assert ac_schema["semantic_executable"] is False and ac_schema["executor"] is None
    assert "only after successful full original-source replay" in (ROOT / "theory288-publication-clarifications.md").read_text()
    cm = read(current["data"]["coordinates"])
    parent_cm = read(publication["parent"]["coordinates"]["path"])
    assert cm["parent_count"] == parent_cm["target_count"]
    assert cm["new_count"] == publication["coordinates_added"] == 7
    assert cm["target_count"] == cm["parent_count"] + 7
    assert sha(cm["jsonl"]) == cm["jsonl_sha256"]
    coords = [json.loads(line) for line in (ROOT / cm["jsonl"]).read_text().splitlines()]
    assert coords == cm["records"]
    for c in coords:
        assert c["shape"] == [len(c["values"])]
        assert len(c["axes"][0]["labels"]) == len(c["values"])
        assert c["raw_value_hash"] == digest_value(c["values"])
        assert c["shape_hash"] == digest_value(c["shape"])
        base = {k: v for k, v in c.items() if k != "semantic_hash"}
        assert c["semantic_hash"] == digest_value(base)
    works = am["top_level_overlay"]["phase_grouped_work_records"]
    assert (works["first"], works["last"], works["count"]) == (39396, 39427, 32)
    assert len(spec["works"]) == publication["work_addresses"] == 32
    for n, row in enumerate(works["records"], 39396):
        assert row["work"] == n and row["path"] == f"work-{n}.md"
        check_pin(row)
        check_pin(row["evidence"])
        evidence = read(row["evidence"]["path"])
        check_pin(evidence["source"])
        check_pin(evidence["main_adjudication"])
        assert evidence["authority"] == "fine-grained recovery address; not an additional theorem"
    assert am["top_level_overlay"]["work"] == 39427
    e = engine([])
    counts = [len(e._rules), len(e._interfaces), len(catalogue())]
    assert counts == [94, 100, 54]
    active = am["top_level_overlay"]["active_search"]
    assert [active["supplied_native_rules"], active["supplied_native_interfaces"], active["literal_catalogue_objects"]] == counts
    assert active["all_atlas_records_are_composable"] is False
    supplied = []
    for tag in ("contour", "path"):
        given = read(f"search-examples/t288-{tag}-inputs.json")
        goal = read(f"search-examples/t288-{tag}-goal.json")
        request = read(f"search-examples/t288-{tag}-request.json")
        assert goal["accepted_statuses"] == ["constructed", "obstructed"]
        rule = e._rules[request["interface"]]
        assert list(rule.inputs) == [given[0]["type"]] and rule.output == goal["output_type"]
        ee = engine(given)
        result = ee.execute(ee.plan(goal), goal=goal, reviewer="independent publication audit",
                            evidence="literal frozen input replay", checker_budget=1)
        assert result["status"] == "constructed"
        supplied.append({"tag": tag, "outer_status": result["status"]})
    p = deepcopy(read("search-examples/t288-path-inputs.json")[0]["value"])
    c = deepcopy(read("search-examples/t288-contour-inputs.json")[0]["value"])
    wrong = deepcopy(p)
    wrong.pop("terms")
    wrong.update(kind="right-law", side="right", order="same", cutoff=1, degree_bound=1,
                 a={"source": "Phi", "target": "E", "arrows": ["v"]},
                 b={"source": "E", "target": "Phi", "arrows": ["c"]})
    bad_receiver = deepcopy(p)
    bad_receiver["receiver"]["presentation"] = "arbitrary-relations"
    hostiles = [("wrong variance", path, wrong), ("wrong coefficient", path, {**p, "coefficient": "C"}),
                ("unregistered source claim", path, {**p, "source_record": "t288-search"}),
                ("arbitrary presentation", path, bad_receiver),
                ("wrong branch", contour, {**c, "branch": "principal"}),
                ("outside decay sector", contour, {**c, "log_imag_pi": "2"})]
    for name, fn, value in hostiles:
        try:
            fn([value])
        except GuardError:
            pass
        else:
            raise AssertionError("hostile accepted: " + name)
    partial = path([{**p, "observer": "augmentation"}])
    assert partial["status"] == "constructed" and partial["value"]["status"] == "partial-receiver"
    assert not partial["value"]["normal_form_zero"]
    corpus = read("theory288-corpus.json")
    assert corpus["mirror_read_only"] and corpus["blind_before_literature"]
    for pin in corpus["source_files"]:
        check_pin(pin)
    policy = read("theory288-policy.json")
    assert policy["families"] == 6 and policy["native_source_bindings"] == 0
    assert not any(policy[k] for k in ("training_enabled", "reinforcement_learning_enabled", "return_conditioning_enabled", "weights_written"))
    assert policy["readiness"] == "closed" and not policy["temporal_holdout"] and not policy["whole_lineage_holdout"]
    halo, parent_halo = read("halo-deltas/theory288/manifest.json"), read("halo-deltas/theory287/manifest.json")
    assert halo["conditioned_obligation_cards"] == parent_halo["conditioned_obligation_cards"]
    assert len(halo["conditioned_obligation_cards"]) == 15 and halo["all_cards_open"]
    main = (ROOT / "theory288-main-integration.md").read_text()
    assert "NOT identified with central" in main and "guarded successor question, not a map" in main
    pins = ["apoly/theory288_publication.py", "theory288-publication-spec.json", "theory288-publication.json",
            "theory288-publication-clarifications.md", "theory288-main-integration.md", "apoly/theory288_native.py",
            "apoly/theory288_native_probes.py", "apoly/theory288_live_search_current.py", "theory288-native-probes.json",
            "search-current.json", "theory288-current-config.json", "search-manual.md", "theory288-search-manual-snapshot.md",
            current["data"]["atlas"], current["data"]["grammar"], current["data"]["coordinates"],
            "theory288-corpus.json", "theory288-policy.json", "halo-deltas/theory288/manifest.json",
            "apoly/theory288_review_publication.py"]
    return {"schema": "Theory288IndependentPublicationReview-v1", "automatic_promotions": 0,
            "all_assertions_passed": True, "new_counts": publication["new_counts"],
            "global_counts": publication["global_counts"], "grammar_added": 14, "grammar_total": len(grammar),
            "coordinates_added": 7, "coordinate_total": cm["target_count"], "works": [39396, 39427],
            "native_counts": {"rules": counts[0], "interfaces": counts[1], "catalogue": counts[2]},
            "literal_service_replays": supplied, "hostile_native_rejections": len(hostiles),
            "visible_partial_not_zero": True, "benchmark_cards_open": 15,
            "append_only_clarification": "PaidComposedEscape is conditional and nonexecutable, not a total solver",
            "source_record_casts": 0, "mirror_mutated_by_review": False,
            "publisher_or_atlas_mutated_by_review": False,
            "pins": [{"path": p, "sha256": sha(p)} for p in pins]}


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
