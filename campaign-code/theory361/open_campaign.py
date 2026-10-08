"""Freeze complete Theory361 input and adaptive four-campaign continuity."""
import json
import subprocess
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, sha256=sha256(raw).hexdigest(), bytes=len(raw))


def write(path, value):
    target = ROOT / path
    assert not target.exists(), path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
assert head == "b5d31573f6f6e40924d9aa5e151eb617dd34aebc"
parent = "planning/after-theory360/scope-v1.json"
scope = json.loads((ROOT / parent).read_text())
current = json.loads((ROOT / "search-current.json").read_text())
previous = json.loads((ROOT / "theory360-validation.json").read_text())
assert len(scope["questions"]) == len(scope["carried_commitment_ids"]) == 63
assert scope["opening_event_count"] == 356
snapshots = []
for name in ("search-current.json", "search-manual.md", "research-frontier-current.json"):
    target = "theory361-baseline-" + name
    assert not (ROOT / target).exists()
    (ROOT / target).write_bytes((ROOT / name).read_bytes())
    snapshots.append(pin(target))
paths = ["AGENTS.md", "SETUP.md", "research-continuity-protocol.md",
         "benchmark-halo-protocol.md", "corpus-observatory.md",
         "atlas-trajectory-synthesis-protocol.md", "mechanism-discovery-protocol.md",
         parent, "discovery-frontier/manifest-v8.json", "discovery-frontier/commitments-v1.jsonl",
         "theory360-runtime-dependencies.json", "theory360-search-revision-dependencies.json",
         "theory360-publication.json", "theory360-current-context-publication.json",
         "theory360-commitment-adjudication-v3.json", "theory360-question-context-v3.json",
         "theory360-final-continuity.json", "theory360-validation.json",
         "literature/september-2026/assignments-manifest.json",
         "literature/october-2026-high-value/assignments-manifest.json",
         "literature/intake-backlog/theory356/manifest.json"]
counts = deepcopy(previous["current_counts"])
counts.update(full_pending_questions=63, historical_closed_questions=15, ledger_events=356)
write("theory361-baseline.json", dict(
    schema="Theory361Baseline-v1", automatic_promotions=0, commit=head,
    created_at_utc=datetime.now(timezone.utc).isoformat(), counts=counts,
    data=current["data"], data_pins={key: pin(value) for key, value in current["data"].items()},
    backend=current["backend"], policy_snapshots=snapshots, pins=[pin(p) for p in paths],
    source_boundary="poly-assist and OpenAI math mirrors read-only; exact consumed bytes pinned",
    previous_goal_turn="Completed requested four-campaign goal registration and verified baseline/scope; no campaign mathematics claimed"))
execution = deepcopy(scope)
execution.update(scope_id="theory361-complete-execution-v1", execution_status="prospective",
                 parent_scope=pin(parent), baseline=pin("theory361-baseline.json"),
                 opening_prefix=pin("discovery-frontier/commitments-v1.jsonl"))
write("campaign-code/theory361/execution-scope.json", execution)
write("planning/four-campaigns-theory361-364/manifest-v1.json", dict(
    schema="FourConsecutiveDiscoveryCampaigns-v1", automatic_promotions=0,
    initial_baseline=pin("theory361-baseline.json"), complete_first_scope=pin(parent),
    campaigns=[dict(theory=n, baseline="Theory" + str(n-1) + " validated closure commit",
                    scope="complete successor of preceding closed campaign, including later discoveries",
                    status="opening" if n == 361 else "await preceding mathematical discoveries") for n in range(361,365)],
    continuity="All full questions/actions/facets/sources/guards/dependencies/watches survive. Every campaign advances missing maps, integrates genuine local debt, and preserves useful alternatives. Priorities sequence without narrowing.",
    execution="Fresh blind then source/math/surprise/skeptic lanes; root adjudication; actual prospective and postchange search; compact recurrent halo/policy; append-only typed publication; conservation/coverage/closure; semantic commits",
    completion="Four actual closed campaigns with chained complete scopes, tested current atlas/manual/config and final comparative synthesis"))
write("campaign-code/theory361/root-prospective.json", dict(
    schema="Theory361RootProspective-v1", automatic_promotions=0,
    baseline=pin("theory361-baseline.json"), scope=pin("campaign-code/theory361/execution-scope.json"),
    questions=execution["questions"],
    proposals=[
        dict(question="Can an actual retained compact phase torus in the original affine poly carrier supply a unital measured-algebra and closed-form domain map for the original Gamma clock?",
             parents=["object-variety-law-adapter", "object-jacobian-metric-gamma-rdic", "poly-log-metric-cell-adapter", "rdic-normalized-diffuse-gamma", "gamma-diffuse-torus-subordination", "ricci-integral-period-heat-bridge"],
             probe="Use the actual marked embedding/Gram and retained sheet; construct pullback algebra/state and form domain, retain constants, and test determinant-only, Hilbert-unitary and changed-trace substitutes.",
             nonclaim="No global open-carrier or optimal complete-entropy theorem from a local compact example"),
        dict(question="Can the original continuous Gamma subordinator give certified native cell probabilities rather than symbolic inversion or an atomic replacement?",
             parents=["foxh-positive-heat-producer", "gamma-stein-charts", "gamma-stein-jump", "cosine-metric-gamma-native-adapter"],
             probe="Search exact Laplace/Mellin/jump-law mechanisms before choosing a circuit; derive positive-law enclosures with explicit tails and domain guards.",
             nonclaim="A numerical contour receipt or finite-Gamma quotient does not identify the original law or Fox-H"),
        dict(question="Can a distinct nonlinear EML primitive pair and an operation-stable nongenerator class consume the exp-plus-log macro without classifying all laws?",
             parents=["eml-generator-laws", "eml-generator-completeness-invariant", "hsi-polynomial-fibre-fold", "object-variety-law-adapter"],
             probe="Search old EML/inverse/branch invariants first; test actual nonlinear positive charts and closure under admitted operations, preserving constants, inverse and translation choices.",
             nonclaim="A selected invariant or local generator pair is not universal completeness")],
    success="New actual maps, exact obstructions and reusable intermediate constructions, consumed across lineages and made searchable; all63 facets receive substantive fresh work",
    authority="receiver-local root mathematics; full parents stay partial unless their literal tests are answered"))
print("Theory361 opening frozen: complete63 questions,356-event prefix and adaptive four-campaign chain")
