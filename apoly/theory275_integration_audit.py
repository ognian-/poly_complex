"""Read-only final integration links/pins audit; does not materialize or search atlas."""
import ast
from hashlib import sha256
import json
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT/path).read_text())


def digest(path):
    return sha256((ROOT/path).read_bytes()).hexdigest()


def pinned_pairs(value):
    if isinstance(value, dict):
        if isinstance(value.get("path"), str) and isinstance(value.get("sha256"), str):
            yield value["path"], value["sha256"]
        for item in value.values():
            yield from pinned_pairs(item)
    elif isinstance(value, list):
        for item in value:
            yield from pinned_pairs(item)


def run():
    atlas = read("atlas-deltas/theory275/atlas/manifest.json")
    grammar = read("atlas-deltas/theory275/grammar-manifest.json")
    coordinate = read("theory275-coordinate-delta.json")
    publication = read("theory275-publication.json")
    rows = {}
    for collection, item in atlas["deltas"].items():
        assert digest(item["path"]) == item["file_sha256"]
        wrappers = [json.loads(line) for line in (ROOT/item["path"]).read_text().splitlines()]
        rows[collection] = [item["payload"] for item in wrappers]
        assert len(wrappers) == item["record_count"]
    counts = {key: len(value) for key, value in rows.items()}
    assert counts == {"nodes":17,"edges":23,"higher_cells":3,"proof_routes":10,"residual_signatures":10}
    assert sum(atlas["top_level_overlay"]["global_counts"].values()) == 237089
    work = atlas["top_level_overlay"]["phase_grouped_work_records"]
    assert (work["first"],work["last"],work["count"]) == (38988,39013,26)
    assert [item["work"] for item in work["records"]] == list(range(38988,39014))
    assert grammar["delta_length"] == 9 and grammar["target_length"] == 44506
    assert coordinate["new_count"] == 6 and coordinate["target_count"] == 593
    assert digest(grammar["delta_path"]) == grammar["delta_sha256"]
    assert digest(coordinate["jsonl"]) == coordinate["jsonl_sha256"]
    productions = [json.loads(line)["payload"] for line in (ROOT/grammar["delta_path"]).read_text().splitlines()]
    assert all(not row["semantic_executable"] and row["executor"] is None for row in productions)
    assert all(row["arity"] == len(row["input_sorts"]) for row in productions)
    coordinates = coordinate["records"]
    pdet = next(row for row in coordinates if row["id"] == "coord-t275-cover-pdet")
    assert pdet["values"] == [9**4,9**12] == [6561,282429536481]
    assert pdet["receiver_scope"]["omit_kernel"] and pdet["receiver_scope"]["ordinary_determinant"] == 0
    base_cache = read("theory275-search-attempt-001.json")["cache"]["path"]
    con = sqlite3.connect("file:"+base_cache+"?mode=ro",uri=True)
    nodes = {row["id"] for row in rows["nodes"]}
    try:
        for edge in rows["edges"]:
            for rid in (edge["source"],edge["target"]):
                assert rid in nodes or con.execute("SELECT 1 FROM records WHERE id=?",(rid,)).fetchone()
    finally:
        con.close()
    edges = {row["id"] for row in rows["edges"]}
    assert all(set(cell["incidence"]) <= edges for cell in rows["higher_cells"])
    pin_occurrences = list(pinned_pairs([atlas,grammar,coordinate,publication,rows,productions,
                                        read("theory275-search-adjudication.json")]))
    pins = dict(pin_occurrences)
    for path, expected in pin_occurrences:
        assert digest(path) == expected, path
    for envelope in (atlas,grammar):
        assert digest(envelope["parent_manifest"]) == envelope["parent_manifest_sha256"]
    assert digest("search-manual.md") == digest("theory275-search-manual-snapshot.md")
    assert digest("search-current.json") == digest("theory275-search-config.json")
    config = read("search-current.json")
    assert config["backend"] == "theory275_live_search_current"
    assert config["data"]["atlas"] == "atlas-deltas/theory275/atlas/manifest.json"
    inherited = read("theory274-validation.json")
    assert (inherited["native_rules"],inherited["native_interfaces"],inherited["literal_objects"]) == (79,85,54)
    tree = ast.parse((ROOT/"apoly/theory275_live_search_current.py").read_text())
    classes = [node for node in tree.body if isinstance(node,ast.ClassDef)]
    assert len(classes)==1 and [node.name for node in classes[0].body if isinstance(node,ast.FunctionDef)] == ["__init__"]
    return {"schema":"Theory275IndependentIntegrationAudit-v1","status":"passed",
            "new_counts":counts,"global_records":237089,"works":[38988,39013,26],
            "grammar":[9,44506],"coordinates":[6,593],"pins_checked":len(pins),
            "all_new_edges_and_higher_cell_links_resolved":True,
            "new_grammar_executors":0,"native_counts_inherited_unchanged":[79,85,54],
            "native_counts_method":"parent validated counts plus current facade AST/source inspection; no native execution",
            "pdet_N3_r3":9**12,"manual_and_configuration_snapshots_match":True,
            "source_receipts":{p:digest(p) for p in ["atlas-deltas/theory275/atlas/manifest.json",
                 "atlas-deltas/theory275/grammar-manifest.json","theory275-coordinate-delta.json",
                 "theory275-publication.json","theory275-main-integration.md",
                 "theory275-mathematical-admission.md","theory275-search-adjudication.md",
                 "theory275.md","apoly/theory275_publication.py","search-manual.md"]},
            "expensive_search_replayed":False,"automatic_promotions":0}


if __name__ == "__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
