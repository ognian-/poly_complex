"""Work 455: stable-choice dynamics discovery charter.

The campaign asks whether attractor language adds invariant structure to the
already-frozen compatible-choice evidence.  It imports source identities and
reported counts only; it never calls a Work2 builder or replays a predecessor
experiment.  Terminal SCCs, choice nerves, and cell-enriched recurrence remain
competing models until later works discriminate them.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work455-stable-choice-dynamics-charter/v1"
EXPECTED_REPORT_DIGEST = "2de9b24ccfadda6f0da844b91fccc310a02c3f412f84bbb3dff5f790237df859"
ROOT_COMMIT = "727bf53d5faec0e3f6b8683ed76a64ddd3c1e6db"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class FrozenSource:
    name: str
    commit: str
    blob: str
    sha256: str
    imported_claim: str
    replayed: bool


SOURCES = (
    FrozenSource("Work2-47", "b80ea49f0672c6a847116bb1125bb17afa1629cb",
                 "eb68f14cf3b1a20150687cf88b5dd727ebf30d6a",
                 "aa1ed27b62752b1c849bda5e76d59a02ec725626d2fd21ae25989b1ac404d7c6",
                 "depth saturation fails for the selected constructor laws", False),
    FrozenSource("Work2-48", "c3bb1fce808f3c3158725725e93b978d93859899",
                 "0a177077a6c1030365c0e1112e9a04d04c9a07c1",
                 "25ede12385d5fc4fcc12964742be14cac1f40004b4da1dd116385abfe3e12085",
                 "a conservative history contraction does not repair global naturality", False),
    FrozenSource("Work2-49", "a35da0d3c99c23366ea278f07aeb7ba94276c2fe",
                 "24e8f50eacb52a05f011cd6ecda9cc4480d5b896",
                 "05daa32a2278574213e4d68da5bb5453660c2a5a0201469cf23bd4e159224033",
                 "zero of 436 first selected parent-child sinks agree", False),
    FrozenSource("Work2-50", "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e",
                 "3cec83a0465f2373d7666befe2341aabcd445441",
                 "a60415bc2a6cb4e6fa2076b8fba150bab4af8de4a66a8b2a33e29bf4fd5cbbc5",
                 "all 436 productive frames have compatible choices; 157 composite tails remain", False),
)


@dataclass(frozen=True, slots=True)
class CompetingModel:
    name: str
    carrier: str
    signal: str
    falsifier: str


MODELS = (
    CompetingModel("terminal-scc", "directed one-skeleton",
                   "terminal recurrent vertex sets and basins",
                   "higher-cell attachment changes the earned classification"),
    CompetingModel("choice-nerve", "compatible finite choice covers",
                   "homotopy type of jointly extendable alternatives",
                   "presentation refinements change the nerve without a comparison"),
    CompetingModel("cell-recurrence", "directed cellular carrier",
                   "recurrent subcomplex plus relative homology",
                   "it reduces to SCC labels on every charged fixture"),
    CompetingModel("conley-morse", "declared finite multivalued dynamics",
                   "isolating neighborhoods, Morse graph, and Conley homology",
                   "the isolating data are policy artifacts"),
)


@dataclass(frozen=True, slots=True)
class PromotionGate:
    name: str
    required_evidence: str
    failure_decision: str


GATES = (
    PromotionGate("beyond-scc", "one higher attachment changes an invariant missed by SCCs",
                  "retain ordinary graph dynamics only"),
    PromotionGate("choice-space", "the 436 local choices assemble or leave an exact obstruction",
                  "do not reinterpret local compatibility as an attractor"),
    PromotionGate("policy-robust", "comparison maps relate harmless policies and refinements",
                  "type the result as optimizer-specific"),
    PromotionGate("etp-transfer", "proof-cell attachment has a typed dynamical effect",
                  "keep ETP independent of dynamics"),
    PromotionGate("eml-transfer", "guarded representation alternatives form stable parameterized families",
                  "keep cost as an observer only"),
    PromotionGate("weighted-transfer", "one carrier supports typed Boolean/tropical/stochastic/complex folds",
                  "do not infer a common path semantics"),
    PromotionGate("lorenz-control", "kneading refinement and transfer/zeta data survive the typed comparison",
                  "freeze the control as an SCC baseline"),
    PromotionGate("fold-law", "basin-to-choice and choice-to-semantics folds compose with explicit fibers",
                  "publish an obstruction rather than an attractor-fold theorem"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (455, "charter", "freeze imports, rival models, and decision gates"),
    (456, "finite-dynamics", "implement SCC, nerve, cellular, and relative baselines"),
    (457, "work2-choice", "construct the bounded compatible-choice carrier"),
    (458, "higher-choice", "attach supplied comparison cells and locate remaining obstruction"),
    (459, "robustness", "attack policy, presentation, truncation, and refinement dependence"),
    (460, "etp", "test proof recurrence under declared higher proof cells"),
    (461, "eml", "test guarded macro/refinement attractors under two cost algebras"),
    (462, "weighted-paths", "compare four typed evaluations of one path complex"),
    (463, "lorenz", "run a finite kneading, transfer, and zeta control"),
    (464, "promotion", "derive an attractor-fold theorem or first obstruction"),
    (465, "review", "independently reconstruct decisive fixtures and attacks"),
    (466, "publication", "publish atlas, ledger, incorporation decision, and capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    sources: tuple[FrozenSource, ...]
    competing_models: tuple[CompetingModel, ...]
    promotion_gates: tuple[PromotionGate, ...]
    works: tuple[WorkItem, ...]
    predecessor_builders_called: int
    predecessor_experiments_replayed: int
    ontology_freezes_authorized: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    checks = (
        len(SOURCES) == 4 and all(not row.replayed for row in SOURCES),
        len(MODELS) == 4 and MODELS[0].name == "terminal-scc",
        len(GATES) == 8,
        tuple(row.number for row in WORKS) == tuple(range(455, 467)),
        all(row.falsifier for row in MODELS),
        all(row.failure_decision for row in GATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCES, MODELS, GATES, WORKS,
        0, 0, 0, sum(not check for check in checks),
        "four-rival-dynamics-models-and-eight-independent-gates-test-whether-compatible-choice-attractors-add-policy-robust-higher-cell-information-beyond-terminal-sccs-without-replaying-or-renaming-frozen-failures",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.predecessor_builders_called == 0
        and report.predecessor_experiments_replayed == 0
        and report.ontology_freezes_authorized == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 455 stable-choice dynamics charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
