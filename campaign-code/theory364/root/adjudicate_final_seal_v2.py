"""Accept the final additive author/root crosswalk; prior lane evidence stays intact."""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]


def read(path):
    return json.loads((R / path).read_text())


def pin(path):
    data = (R / path).read_bytes()
    return dict(path=path, bytes=len(data), sha256=sha256(data).hexdigest())


base = "campaign-code/theory364/trajectory/"
seal = read(base + "final-freeze-manifest-v2.json")
for item in seal["artifact_refs"]:
    assert item == pin(item["path"]), item["path"]
crosswalk = read(base + "author-root-family-crosswalk-v1.json")
book = read("theory364-discovery-candidates-v2.json")
root_ids = {f["facet_id"] for f in book["facets"]}
covered = [fid for row in crosswalk["rows"] for fid in row["exact_root_facet_ids"]]
assert len(covered) == len(set(covered)) == len(root_ids) == 19
assert set(covered) == root_ids
action_ids = [value for row in crosswalk["rows"] for value in row["action_ids"]]
transcripts = read(base + "finite-checker-transcripts-v1.json")
assert len(action_ids) == len(set(action_ids)) == 40
assert set(action_ids) == {row["action_id"] for row in transcripts["arms"]["symbolic-canonical"]}
assert not crosswalk["author_ids_equal_root_ids_claimed"]
for row in crosswalk["rows"]:
    assert not row["new_authority_granted"]
    for view in row["root_views"]:
        value = book
        for part in view["json_pointer"].split("/")[1:]:
            value = value[int(part)] if isinstance(value, list) else value[part]
        digest = sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()).hexdigest()
        assert digest == view["record_canonical_sha256"]
target = R / "theory364-trajectory-final-seal-adjudication-v1.json"
assert not target.exists()
target.write_text(json.dumps(dict(
    schema="Theory364RootFinalTrajectorySealAdjudication-v1", adjudicated_by="root",
    prior_adjudication=pin("theory364-trajectory-adjudication-v1.json"),
    final_seal=pin(base + "final-freeze-manifest-v2.json"),
    supplement=pin(base + "manifest-v2.json"),
    crosswalk=pin(base + "author-root-family-crosswalk-v1.json"),
    status="PASS", exact_final_artifact_refs=len(seal["artifact_refs"]),
    all19_root_facets_retained=True, all40_frozen_actions_retained=True,
    author_aliases_preserved_as_historical_metadata=True,
    authority="The additive crosswalk preserves all root labels and guards. It grants no mathematical or native authority beyond the separate root admissions.",
    mathematical_constructors_replayed=0, source_queries=0, native_checker_calls=0,
    training_performed=False, automatic_promotions=0,
), sort_keys=True, indent=2) + "\n")
print("PASS final additive seal and lossless 19-facet / 40-action crosswalk")
