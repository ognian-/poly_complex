"""Work 478: Work2 Incidence and Twisted Choice Descent charter.

The campaign has two independently gated inputs: one immutable export of the
already computed Work2-50 rows, and a finite local-system theorem for choice
fibers.  They meet only after both validate.  A failed or unavailable export
does not weaken the theorem, and the theorem does not license invented Work2
incidence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work478-work2-twisted-descent-charter/v1"
EXPECTED_REPORT_DIGEST = "251988315e7635b002c1e617ce146d86158f094f845224a61c55bb6414dacd82"
ROOT_COMMIT = "4b2c2fdef27c612116050ee67e461f930827ad7b"
WORK2_TIP = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
SOURCE_PINS = (
    ("work-472.md", "8b71952201157004c48d8d3c04a9d7c7ad5f80f3c403c82a2307a9ca5414d6c1"),
    ("work-473.md", "2b405b28a3f6e85e20345aed316f1f8079677ca676d33cedc5c8de2258cd070d"),
    ("work-474.md", "22b0571a035d748707cb2ffd0b9a9bd803599081dd0451252f8eae5d35518567"),
    ("work-477.md", "686b7d442b9c9e327ee06dfe03f765c0ce541585eb9890089e0ccdadae0aedff"),
    ("theory-32.md", "eda02fc5cace8e6f843cb83c6e9a3a00062450ed37e849617b154542da683f9c"),
    ("history-transfer-descent-atlas.md", "5b222004be3bbe80771b6a76b050905c58826b945effd620259cfc214707ef47"),
    ("apoly/work2_incidence_excavation.py", "df670db154caaff6ba3f3adc225a1b65df527b4aa94c110df9ceb8be490f4729"),
    ("apoly/work2_history_descent_contract.py", "5db21013dbc0db7725f2deda37c587be4e04aaf5f037f540ce636ff728f1f0be"),
    ("apoly/choice_weighted_transfer.py", "42d4f5bd6dab5d5f603ba43fb76ac85febf2524bb8ff9990685310c95293a31f"),
)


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
class Gate:
    name: str
    required_evidence: str
    forbidden_promotion: str


GATES = (
    Gate("export-schema", "versioned semantic rows plus optional complete witness archive",
         "serialize only counts or opaque pickles"),
    Gate("one-time-build", "frozen Work2 tree, pinned inputs, isolated process, one successful emission",
         "turn replay into a recurring trust ritual"),
    Gate("archive-integrity", "canonical JSON digests, certificate pins, row uniqueness and exact profiles",
         "accept partial or reordered evidence silently"),
    Gate("actual-incidence", "source/target rows reconstruct V=900,E=508,components=392 and residue=157",
         "infer placement from aggregate counts"),
    Gate("history-descent", "actual directed paths and component fibers feed the universal history object",
         "claim one global semantic point without a typed release partition"),
    Gate("twisted-graph", "unit transports, spanning-tree gauge and cycle holonomy criterion",
         "treat arbitrary scalar edge weights as a local system"),
    Gate("higher-flatness", "2-cell boundary holonomy and explicit torsion counterexamples",
         "infer trivial monodromy from rational acyclicity"),
    Gate("cross-lineage", "separate adapters for action, EML, ETP, factorization and Work2",
         "rename analogy as a common ontology"),
    Gate("attacks", "serialization, cycle, nonunit, gauge, component and observer countermodels",
         "promote a theorem that survives only its positive fixture"),
    Gate("publication", "independent reconstruction, ledger closure, atlas and capstone",
         "publish before the evidence and theorem gates resolve"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (478, "charter", "freeze evidence policy, independent gates and nonpromotion rules"),
    (479, "export-contract", "build and test the versioned exporter/consumer on synthetic rows"),
    (480, "actual-export", "run the frozen builder once and emit immutable Work2 incidence"),
    (481, "archive-atlas", "independently validate actual graph, components, generations and residue"),
    (482, "actual-history", "descend real Work2 incidence into free histories and typed folds"),
    (483, "twisted-theorem", "prove graph local-system descent by tree gauge and holonomy"),
    (484, "higher-adapters", "test 2-cell flatness, torsion and action/EML/ETP/factorization ports"),
    (485, "work2-twisted", "apply twisted descent to actual Work2 geometry or freeze its obstruction"),
    (486, "attacks", "stress serialization, nonunits, cycles, gauge, components and observers"),
    (487, "clean-review", "reconstruct decisive results without campaign imports or old builders"),
    (488, "publication", "publish Theory/Ledger/Atlas 33, incorporation and capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    work2_tip: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    work2_builder_successes_authorized: int
    recurring_predecessor_replays_authorized: int
    incidence_inference_from_hashes_authorized: int
    rational_acyclicity_implies_trivial_holonomy_claimed: bool
    continuum_path_integral_claimed: bool
    ontology_freezes_authorized: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    checks = (
        len(SOURCE_PINS) == 9,
        len(GATES) == 10 and len({row.name for row in GATES}) == 10,
        tuple(row.number for row in WORKS) == tuple(range(478, 489)),
        WORKS[2].name == "actual-export" and WORKS[5].name == "twisted-theorem",
        all(row.required_evidence and row.forbidden_promotion for row in GATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, WORK2_TIP, SOURCE_PINS, GATES, WORKS,
        1, 0, 0, False, False, 0, sum(not check for check in checks),
        "eleven-works-gate-one-immutable-work2-incidence-export-and-one-finite-twisted-choice-theorem-independently-before-combining-actual-history-geometry-with-local-system-holonomy-action-coboundaries-eml-branches-etp-proof-transport-and-factorization-without-recurring-replay-invented-incidence-or-ontology-freeze",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.work2_builder_successes_authorized == 1
        and report.recurring_predecessor_replays_authorized == 0
        and report.incidence_inference_from_hashes_authorized == 0
        and not report.rational_acyclicity_implies_trivial_holonomy_claimed
        and not report.continuum_path_integral_claimed
        and report.ontology_freezes_authorized == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 478 Work2 twisted descent charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
