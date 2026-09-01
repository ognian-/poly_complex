"""Work 597: charter for the rank-d orientation-reopening campaign.

The campaign promotes a composite-modulus CW theorem only after exactness,
actual spherical attachments, and the Whitehead gate are all discharged.
Local sign choices are a candidate-free discovery lane, never proof input.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work597-rank-d-orientation-reopening-charter/v1"
EXPECTED_REPORT_DIGEST = "3442f49fc1244a09c1af8ba8416a6e964f635e938f13ea4b20ad8fff27d9d6e2"
ROOT_COMMIT = "d6df024f4210b17503f4a1e5dbb21aab880394c9"
SOURCE_PINS = (
    ("work-596.md", "a1bddd689f8dd66a400c6bce03953d029cdb2744cf0bf99f669d2b5122f25702"),
    ("theory-41.md", "e11592265772bf096f38d85a6efb8e5f5d7787d639ab577326097acfb9e0aacb"),
    ("theorem-ledger-41.json", "5cffb480f1c2a10b74f30beda29023d5815732c4848953d567da323c92152b80"),
    ("bifiltered-quadratic-realization-atlas.md", "b35e8afd84f1d29d9e905cc94fa6c62f47cb1a1a2d0494ff5be8ffe2832c2804"),
    ("apoly/bifiltered_quadratic_realization_capstone.py", "e920e873130281df32aaf84aa0ee79fe94d2c94e49f8b4c46c3edc1626e0cbb5"),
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
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    required_evidence: str
    forbidden_shortcut: str


GATES = tuple(Gate(*row) for row in (
    ("modulus", "use N=|n|>=2 and record the trivial unit-modulus boundary", "treat a signed presentation coefficient as a new modulus"),
    ("lift", "prove independence under A -> A+NB by explicit presentation equivalence", "silently choose an integer lift"),
    ("resolution", "prove ker(P_A)=im(S_A) over Z[z,z^-1] for every N,d", "infer exactness from P_AS_A=0"),
    ("realization", "supply the base complex and actual spherical 3/4-cell attachments", "equate a free resolution with a CW complex"),
    ("Whitehead", "verify integral-cover H4=H3=0 before identifying pi3", "promote Gamma(M) conditionally"),
    ("marked", "classify R-module isomorphism by similarity of A over Z/N", "replace similarity by rank or characteristic polynomial"),
    ("orientation", "allow exactly one global automorphism z -> z or z^-1", "choose orientation independently at each prime"),
    ("homotopy", "separate necessary pi2 obstructions, 2-type sufficiency, and full CW equivalence", "claim a complete homotopy classification from pi2"),
    ("candidate-free", "freeze moduli, ranks, units, CRT components, and quotient symmetries before search", "seed a mixed-sign pair"),
    ("local-global", "derive the intersection-of-local-sign-sets criterion", "infer a global fold from locally chosen folds"),
    ("quadratic", "compute Gamma with odd/even diagonal orders and exact induced action", "use Sym^2 at two"),
    ("observers", "compare scalar, Fitting, normalized, Gamma, and homotopy views with losses", "call any one view globally complete"),
    ("lineages", "give every poly/fold/ETP/EML/systems/topology adapter a loss contract", "declare one ontology"),
    ("reflection", "obligate realization and local-to-global constructors externally", "let search certify a theorem"),
    ("attacks", "probe composite torsion, lift changes, sign gluing, and attaching choices", "treat expected outputs as proofs"),
    ("clean-room", "reconstruct finite claims with standard-library mathematics and no old-work replay", "build provenance bureaucracy"),
    ("publication", "promote only attacked scoped results and retain live reopenings", "freeze an unproved converse as false"),
))


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (597, "charter", "freeze algebraic, cellular, orientation, discovery, and promotion boundaries"),
    (598, "exact-resolution", "prove arbitrary-rank/composite exactness, lift independence, and module classification"),
    (599, "cellular-realization", "construct the 4d+4-cell family and discharge Whitehead's pi3 gate"),
    (600, "orientation-criterion", "separate marked similarity, global reversal, 2-types, and full-space obstructions"),
    (601, "CRT-census", "enumerate the frozen rank-one local-sign grammar without a candidate or score"),
    (602, "sign-tournament", "select a local/global orientation failure by a property-only rule"),
    (603, "sign-synchronization", "prove the CRT sign-intersection theorem and arbitrary-component family"),
    (604, "quadratic-transport", "derive odd/even Gamma groups and exact deck actions in general rank"),
    (605, "observer-intersection", "prove the selected scalar collision and extension/Fitting/Gamma/topology separators"),
    (606, "higher-rank-controls", "test nonsemisimple, even, prime-power, composite, and chirality families"),
    (607, "lineage-intersection", "transport the realized sign defect across the unified lineages"),
    (608, "reflective-r5", "encode local-to-global sign gluing and realization choices as obligated constructors"),
    (609, "promotion", "state the scoped rank-d realization and orientation-synchronization theorem"),
    (610, "attacks", "attack every algebraic, cellular, orientation, quadratic, and scope claim"),
    (611, "clean-room", "independently reconstruct the exact formulas and finite discovery"),
    (612, "publication", "publish the next Theory/Ledger/Atlas and a no-replay capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    ring: str
    module_family: str
    presentation: str
    discovery_moduli: tuple[int, int]
    discovery_rank: int
    candidate_seeded: bool
    local_orientation_implies_global_claimed: bool
    pi2_classifies_full_space_claimed: bool
    pi3_before_realization_allowed: bool
    old_work_replays: int
    common_ontology_claimed: bool
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    checks = (
        len(SOURCE_PINS) == 5,
        len(GATES) == 17,
        tuple(row.number for row in WORKS) == tuple(range(597, 613)),
        len({row.name for row in WORKS}) == len(WORKS),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, WORKS,
        "R=Z[z,z^-1], q=z-1",
        "M_A=(Z/N^2)^d with q=NA, A in M_d(Z/N)",
        "P_A=[N^2 I_d | qI_d-NA], S_A=[-(qI_d-NA); N^2 I_d]",
        (2, 30), 1, False, False, False, False, 0, False, 0,
        sum(not check for check in checks),
        "the-campaign-will-promote-the-rank-d-composite-realization-only-after-exact-cellular-gates-and-will-use-a-candidate-free-CRT-search-to-test-whether-prime-local-fold-choices-synchronize-to-the-single-global-orientation-of-pi1",
        "",
    ))


def self_check(freeze_digest=True):
    report = build_report()
    checks = (
        report.identifier == IDENTIFIER,
        report.root_commit == ROOT_COMMIT,
        report.failures == 0,
        tuple(row.number for row in report.works) == tuple(range(597, 613)),
        not report.candidate_seeded,
        not report.local_orientation_implies_global_claimed,
        not report.pi2_classifies_full_space_claimed,
        not report.pi3_before_realization_allowed,
        report.old_work_replays == 0,
        not report.common_ontology_claimed,
        report.permanent_dead_ends == 0,
        report.digest == _digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 597 rank-d orientation reopening charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))
