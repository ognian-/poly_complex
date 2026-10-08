"""Pin the complete opening before new mathematical probes and source intake."""
import json
import subprocess
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": path, "sha256": sha256(data).hexdigest(), "bytes": len(data)}


def install(path, data):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        assert target.read_bytes() == data, path
    else:
        target.write_bytes(data)


def write(path, value):
    install(path, (json.dumps(value, indent=2, sort_keys=True) + "\n").encode())


head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
assert head == "045a79f11a5de10629a403546ed8ba54b96fc17d"
scope = json.loads((ROOT / "planning/after-theory359/scope-v1.json").read_text())
assert len(scope["questions"]) == 63
current = json.loads((ROOT / "search-current.json").read_text())
for path in ["search-current.json", "search-manual.md", "research-frontier-current.json"]:
    install("theory360-baseline-" + path, (ROOT / path).read_bytes())
paths = ["AGENTS.md", "SETUP.md", "research-continuity-protocol.md", "benchmark-halo-protocol.md",
         "corpus-observatory.md", "mechanism-discovery-protocol.md", "atlas-trajectory-synthesis-protocol.md",
         "planning/after-theory359/scope-v1.json", "discovery-frontier/manifest-v7.json",
         "discovery-frontier/commitments-v1.jsonl", "theory359-runtime-dependencies.json",
         "theory359-search-revision-dependencies.json", "theory359-scope-publication.json",
         "theory359-addendum-publication.json", "adjudication/theory359/manifest-v2.json",
         "theory359-question-context.json", "theory359-commitment-adjudication-v2.json",
         "literature/september-2026/assignments-manifest.json",
         "literature/october-2026-high-value/assignments-manifest.json",
         "literature/intake-backlog/theory356/manifest.json"]
write("theory360-baseline.json", {
    "schema": "Theory360Baseline-v1", "commit": head,
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "data": current["data"], "data_pins": {k: pin(v) for k, v in current["data"].items()},
    "policy_snapshots": [pin("theory360-baseline-" + p) for p in ["search-current.json", "search-manual.md", "research-frontier-current.json"]],
    "pins": [pin(p) for p in paths],
    "counts": {"nodes": 29250, "grammar": 45712, "coordinates": 1433,
               "native_rules": 406, "native_interfaces": 418, "manual_bindings": 59,
               "full_pending_questions": 63, "closed_historical_questions": 15, "ledger_events": 292},
    "source_boundary": "poly-assist and OpenAI math mirrors are read-only; exact physical source bytes are pinned upon consumption",
    "automatic_promotions": 0,
})
execution = deepcopy(scope)
execution.update(schema="ResearchCommitmentScope-v1", scope_id="theory360-complete-execution-v1",
                 execution_status="prospective", parent_scope=pin("planning/after-theory359/scope-v1.json"),
                 baseline=pin("theory360-baseline.json"), opening_event_count=292,
                 opening_prefix=pin("discovery-frontier/commitments-v1.jsonl"))
write("campaign-code/theory360/execution-scope.json", execution)
write("campaign-code/theory360/root-prospective.json", {
    "schema": "Theory360RootProspective-v1", "baseline": pin("theory360-baseline.json"),
    "questions": [{"commitment_id": r["commitment_id"], "question": r["question"],
                   "completion_test": r["completion_test"], "original_registered_next_action": r["original_registered_next_action"],
                   "next_action": r["next_action"], "retained_facets": r["retained_facets"],
                   "watch_inputs": r["watch_inputs"], "watch_lines": r["watch_lines"]} for r in scope["questions"]],
    "proposals": [
        {"parents": ["foxh-positive-heat-producer", "gamma-diffuse-torus-subordination", "semigroup-difference-regularity", "gamma-stein-charts", "gamma-stein-jump", "rdic-normalized-diffuse-gamma"],
         "question": "Can the actual original clock supply its full complex moment strip and a rigorously controlled positive-a and positive-gap operator Mellin inversion?",
         "initial_visible_facts": "Theory359 proves negative moments 0<s<u/2 and the exact large-a clock remainder; actual SNC form/norm comparison and positive gap are retained inputs.",
         "probe": "Derive small-a bounds from the defining integral, test positive-moment endpoint and full strip, then prove contour integrability and explicit truncation bounds with zero sector retained.",
         "hostiles": ["stable/Gamma replacement clock", "unjustified Gamma quotient or Fox-H identification", "missing zero/gap/domain", "Hilbert unitary as algebra map", "outside-strip moments"]},
        {"parents": ["gamma-native-finite-ancilla", "gamma-relative-optimal-entropy", "object-variety-law-adapter", "object-jacobian-metric-gamma-rdic"],
         "question": "Can a genuinely complex rank-deficient entangled density have a native exact support-log and conditional-expectation receiver on the original finite Gamma carrier?",
         "probe": "Bind literal complex Gram factors and actual expectation/generator, prove support containment, compute spectral support and entropy identities, and reject mismatched support or a changed receiver.",
         "hostiles": ["real companion treated as complex", "formal eigenvalues without positivity/support", "rank-deficiency erased", "numerical entropy bound as optimal theorem", "finite receiver cast to diffuse"]},
    ],
    "success": "new receiver-local mathematical constructions, exact obstructions and useful partial maps; current searchable publication and full question/facet/source/watch conservation",
    "non_claims": ["all63 broad questions solved by local examples", "standing Hodge or other gate discharged by changed receiver", "first-origin ranking success from visibility", "learned authority", "bounded search as unrestricted impossibility"],
    "automatic_promotions": 0,
})
print("Theory360 opening pinned: all63 questions, current data/policies and292-event ledger prefix.")
