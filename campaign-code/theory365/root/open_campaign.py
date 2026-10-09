"""Pin the complete clean predecessor before any Theory365 construction choice."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
from copy import deepcopy
import importlib.util
import json
import subprocess

R = Path(__file__).resolve().parents[3]
BASELINE = "f327d1b241c78a07a5a02bc30fb1e30521afd296"
HANDOFF = "planning/after-theory364/scope-v1.json"


def read(path):
    return json.loads((R / path).read_text())


def pin(path):
    raw = (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def write(path, value):
    target = R / path
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("x") as handle:
        handle.write(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n")


assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=R, text=True).strip() == BASELINE
assert pin(HANDOFF)["sha256"] == "86f5cdc383ca8a03a15c972efdc95ac2dd62fdd9189df405af1dabb11a77d32d"
assert (R / "search-current.json").read_bytes() == (R / "theory364-search-current-v1.json").read_bytes()
assert (R / "search-manual.md").read_bytes() == (R / "theory364-search-manual-v1.md").read_bytes()
old = read(HANDOFF)
spec = importlib.util.spec_from_file_location("inventory", R / "campaign-code/theory364/discovery-prep/common.py")
common = importlib.util.module_from_spec(spec)
spec.loader.exec_module(common)
questions, facets, current, candidates = common.inventory(old)
assert len(questions) == 63 and len(facets) == 118
assert sum(len(value["record_variants"]) for value in facets.values()) == 256
assert len(current) == 76 and len(candidates) == 6
ledger = (R / "discovery-frontier/commitments-v1.jsonl").read_bytes()
assert len(ledger.splitlines()) == 635
assert sha256(ledger).hexdigest() == "13758fb1bfec60f17de2d1ef13010049835d1a656068ddeaa4e857355d530e04"
protocols = ["AGENTS.md", "research-continuity-protocol.md", "benchmark-halo-protocol.md", "corpus-observatory.md", "atlas-trajectory-synthesis-protocol.md", "mechanism-discovery-protocol.md", "SETUP.md"]
baseline = dict(
    schema="Theory365CleanPredecessorBaseline-v1", campaign=365,
    repository_commit=BASELINE, clean_tree_observed_before_agent_opening=True,
    clean_observation="Root actual git status --short returned empty before fresh subagents or new files.",
    created_utc=datetime.now(timezone.utc).isoformat(),
    complete_inherited_scope=pin(HANDOFF),
    predecessor_closure=pin("theory364-closure-v1.json"),
    predecessor_validation=pin("theory364-validation.json"),
    atlas=pin("atlas-deltas/theory364/atlas/manifest.json"),
    grammar=pin("atlas-deltas/theory364/grammar-manifest.json"),
    coordinates=pin("theory364-coordinate-delta.json"),
    current_configuration=pin("theory364-search-current-v1.json"),
    current_manual=pin("theory364-search-manual-v1.md"),
    ledger_prefix=pin("discovery-frontier/commitments-v1.jsonl"),
    opening_event_count=635,
    inherited_counts=dict(full_questions=63, facet_ids=118, complete_variants=256,
                          current_facet_ids=76, candidates=6, CP_tests=9, P_tests=9, projector_actions=5),
    protocols=[pin(path) for path in protocols],
    source_boundary="Both literature mirrors remain read-only; blind packet precedes corpus and constructor selection.",
    automatic_promotions=0,
)
write("theory365-baseline.json", baseline)
scope = deepcopy(old)
scope.update(
    scope_id="theory365-complete-execution-v1", execution_status="prospective",
    baseline=pin("theory365-baseline.json"),
    prospective_complete_successor=pin(HANDOFF),
    opening_event_count=635, opening_prefix=pin("discovery-frontier/commitments-v1.jsonl"),
    campaign_local_query_routing="Use current_parent_remaining_operand/root_theory364_next_action for operative proposals. Preserve historical exact_missing_operand/concrete_new_probe in the lossless context without replaying completed local tests.",
    campaign_success_criteria=[
        "New receiver-local mathematics or precise newly investigated missing maps; prioritize transport of actual producers and pursue cross-line discoveries.",
        "Every complete original question and all inherited/current/new facets receive substantive new source/search/construction work and actual later changed-backend watches.",
        "All new authority remains manually receiver-adjudicated; native ports must verify actual declared inputs and independent targets.",
        "Append-only searchable publication, full successor, proportionate verification and required recurrent lanes, semantic commits and clean closure.",
    ],
    campaign_hostile_controls=[
        "Generally K-defined rational cycles are not Q-defined or integral cycles; standing target coefficients and maps must actually be supplied.",
        "Abstract all-S singular lifts are not addressed native84/T/MHS maps; retain physical markings, orientations and coefficient guards.",
        "Normal spatial von Neumann states and finite informative Araki entropy do not authorize singular states, optimal constants or a changed clock.",
        "Bounded GEM/finite-jet truncations do not erase heavy tails, analytic completion, inverse selection weight or unit-division guards.",
        "Changed Heis graph carriers are not the original cubical complex; Z-freeness/group faithfulness do not imply group-ring flatness.",
        "Ordered history, native floor seams, simultaneous routing and prescribed forcing remain distinct from the selected local prism.",
        "SourceCard, source theorem, symbolic callable and written schema are not native raw operands or executable grammar rules.",
    ],
    campaign_nonclaims="No general Hodge or other standing benchmark theorem, new native producer, general analytic classification or machine realization follows from retrieval, rank counts, local examples or agent agreement.",
    automatic_promotions=0,
)
write("campaign-code/theory365/execution-scope-v1.json", scope)
prep = R / "campaign-code/theory365/discovery-prep"
prep.mkdir(parents=True, exist_ok=True)
for name in ("common.py", "prepare_portfolio.py", "run_portfolio.py", "finalize_execution.py"):
    data = (R / "campaign-code/theory364/discovery-prep" / name).read_text()
    if name == "prepare_portfolio.py":
        data = data.replace("Root-gated dynamic 363/364 preparation", "Root-gated complete successor preparation")
        before = '''operand = dict(current_next_action=record["next_action"],
                       exact_missing_operand=record.get("exact_missing_operand"),
                       current_local_debt_transition=record.get("local_debt_transition_note"))'''
        after = '''operand = dict(current_remaining_operand=record.get("current_parent_remaining_operand", record.get("root_theory364_next_action", record["next_action"])))'''
        assert data.count(before) == 1
        data = data.replace(before, after)
    with (prep / name).open("x") as handle:
        handle.write(data)
write("campaign-code/theory365/root/query-routing-v1.json", dict(
    schema="Theory365CurrentOperandRouting-v1", status="Prepared before source queries or constructor choice",
    reason="Historical concrete/exact-missing fields predate completed Theory364 local tests. Full source/guard history is retained, while the current operand governs prospective action proposals.",
    full_context_preserved=True, no_mathematical_authority_change=True,
    preparer=pin("campaign-code/theory365/discovery-prep/prepare_portfolio.py"),
    automatic_promotions=0,
))
print("PASS pinned complete Theory365 opening; 63 parents / 118 IDs / 256 variants / 635 ledger events")
