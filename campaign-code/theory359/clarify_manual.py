"""Maintained documentation correction after the frozen v2 runtime review."""
import json
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": path, "sha256": sha256(data).hexdigest(), "bytes": len(data)}


old_path = "theory359-search-manual-v2.md"
old = (ROOT / old_path).read_text()
assert (ROOT / "search-manual.md").read_text() == old
assert not (ROOT / "theory359-search-manual-v3.md").exists()
old_claim = "Current query views expose the actual mathematical domain, keep the frozen value and parent debt separately, and attach correction provenance."
assert old.count(old_claim) == 1
corrected = old.replace(
    old_claim,
    "Current query views expose the actual mathematical domain and remaining parent debt, with correction provenance. "
    "The original value is preserved as frozen_value in the pinned correction record. "
    "The projected field frozen_receiver_scope preserves the value present in that particular source projection; "
    "it can be null when the projection omitted receiver_scope. The runtime review encountered this for "
    "t359-local-moment and t359-chosen-higher. Read the correction record for original-row provenance.",
)
corrected = corrected.replace(
    "# Search operator manual — current Theory359 revision2",
    "# Search operator manual — current Theory359 documentation revision3", 1,
).replace("frozen configuration `theory359-search-current-v2.json`; frozen manual `theory359-search-manual-v2.md`",
          "frozen configuration `theory359-search-current-v3.json`; frozen manual `theory359-search-manual-v3.md`", 1)
corrected = corrected.replace(
    "closure --scope campaign-code/theory359/execution-scope-v2.json",
    "closure --scope campaign-code/theory359/execution-scope-v3.json", 1,
)
note = (
    "Documentation revision3 clarifies projected metadata and points closure to the executed v3 descriptor. "
    "The backend, atlas, grammar, coordinate data, native ports, literal goals and authority boundaries remain "
    "the runtime-reviewed revision2. All nine documented operational recipes passed against the frozen v2 "
    "configuration; this revision changes no operational recipe or construction. The prospective v2 execution "
    "descriptor and its review pins remain frozen. See "
    "[the projection receipt](campaign-code/theory359/review/runtime/projected-frozen-scope-warning-v2.json) "
    "and [the documentation delta](theory359-documentation-clarification.json).\n\n"
)
marker = "Historical snapshots follow."
assert corrected.count(marker) == 1
corrected = corrected.replace(marker, note + marker)
(ROOT / "theory359-search-manual-v3.md").write_text(corrected)
(ROOT / "search-manual.md").write_text(corrected)
config = json.loads((ROOT / "theory359-search-current-v2.json").read_text())
assert json.loads((ROOT / "search-current.json").read_text()) == config
config["documentation_revision"] = {
    "version": 3,
    "manual_snapshot": "theory359-search-manual-v3.md",
    "previous_configuration": pin("theory359-search-current-v2.json"),
    "projection_warning": pin("campaign-code/theory359/review/runtime/projected-frozen-scope-warning-v2.json"),
    "executed_closure_descriptor": "campaign-code/theory359/execution-scope-v3.json",
    "operational_backend_and_data_changed": False,
}
encoded = json.dumps(config, indent=2, sort_keys=True) + "\n"
for name in ["theory359-search-current-v3.json", "search-current.json"]:
    (ROOT / name).write_text(encoded)
delta = {
    "schema": "Theory359DocumentationClarification-v1",
    "previous_manual": pin(old_path),
    "current_manual": pin("theory359-search-manual-v3.md"),
    "current_configuration": pin("theory359-search-current-v3.json"),
    "runtime_manifest": pin("campaign-code/theory359/review/runtime/runtime-review-manifest-v2.json"),
    "correction_record": pin("theory359-receiver-scope-clarification.json"),
    "root_disposition": "Projection absence is distinguished from lost original evidence; original frozen_value remains in the correction record. Actual receiver scope and remaining parent debt are correct. No mathematical or native repair required.",
    "operational_recipes_changed": False,
    "native_dependencies_changed": False,
    "automatic_promotions": 0,
}
(ROOT / "theory359-documentation-clarification.json").write_text(json.dumps(delta, indent=2, sort_keys=True) + "\n")
print("Maintained manual/configuration revision3; frozen operational v2 evidence preserved.")
