"""Work 627: discovery charter for secondary fibres and descent.

The campaign freezes finite grammars of forgetful maps before asking which
fibres look alike.  Search may expose a relation; only an explicit map,
symmetry quotient, preservation/loss proof, and external mathematical check
may promote it.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work627-secondary-fibre-charter/v1"
EXPECTED_REPORT_DIGEST = "4dbadfd270d1df1598c0cd630913273c3a84906d4a5ceb15805971a607ed7df1"
ROOT_COMMIT = "ee434ba638aa5aa304155468a52cb7696687c250"
SOURCE_PINS = (
    ("work-626.md", "db337bba604597fd509a05a51be03ecf718cb1486533495270f2213dc9500f0a"),
    ("theory-43.md", "1c88bbe6a9bb9fd2a8b51bc642bdd6b1807ae2df4a93088db516d00a1d1d321f"),
    ("theorem-ledger-43.json", "b37943074112ba466d7831e4b1630bbc67e3abf55b0334ac70208d16aa2d907a"),
    ("finite-cover-metric-atlas.md", "0962dcdc92694df00cbae74f8ca4cee56247c2438f1667c97ff5f2027bae3cdd"),
    ("apoly/metric_realization_capstone.py", "ce5a32c07d5a0d22e44dd45779a7a31951b3e09008a443ce97f3d9223a9d59da"),
)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    required_evidence: str
    forbidden_shortcut: str


GATES = tuple(Gate(*row) for row in (
    ("fibre-type", "distinguish strict fibre, kernel torsor, homotopy fibre, and orbit groupoid", "call every preimage a torsor"),
    ("factorization", "prove an observer factors through the forgetful map before declaring it fibre-blind", "infer blindness from sampled collisions"),
    ("symmetry", "state the acting group and whether it is certified, partial, or conjectural", "replace the full self-equivalence group by a convenient surrogate"),
    ("secondary", "construct a lift-sensitive operation and prove its transformation law", "name cup or Postnikov data without computing a map"),
    ("X_A", "separate the raw Gamma(M_A)^d torsor from its unknown full self-equivalence quotient", "promote raw coordinates as homotopy invariants"),
    ("ETP", "fix a proof boundary and calculate fillers modulo higher boundaries", "identify operation paths with proof fillers"),
    ("EML", "separate logarithmic deck branches from higher-jet truncation fibres", "treat equal values, equal jets, and equal germs as one relation"),
    ("metric", "distinguish real orthogonal Gram fibres from their arithmetic integral orbits", "infer Fitting data from singular values"),
    ("descent", "calculate sections, stabilizers, and obstruction cocycles in the correct groupoid", "force nonrigid choices into ordinary cohomology"),
    ("Fourier", "form character sectors only on a proved finite abelian torsor and record origin covariance", "call a chosen-origin coefficient canonical"),
    ("path-integral", "use a genuine externally justified weight and make gauge aggregation explicit", "manufacture lift sensitivity from a chain-constant action"),
    ("nested", "verify the comparison map between fibres of a composite", "infer a fibre sequence from a suggestive diagram"),
    ("candidate-free", "freeze complete bounded grammars before evaluating shared properties", "seed a desired three-lineage match"),
    ("intersection", "require an explicit adapter and loss theorem, not a common signature alone", "promote analogy by equal counts"),
    ("promotion", "require a map, computed fibre, symmetry quotient, loss boundary, and counterexample", "promote a bounded census frequency"),
    ("reflection", "leave every undisclosed external checker obligation open", "allow search or the typed complex to certify itself"),
    ("clean-room", "reconstruct current finite mathematics directly with standard-library arithmetic", "replay historical Works as provenance ritual"),
    ("publication", "publish negative and conditional results as live mathematical boundaries", "freeze an unsuccessful probe as a dead ontology"),
))


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (627, "charter", "freeze fibre types, grammars, controls, and promotion gates"),
    (628, "fibre-calculus", "prove kernel-torsor, orbit, factorization-blindness, nested-fibre, and Fourier lemmas"),
    (629, "XA-symmetry", "compute certified bounded Gamma-torsor symmetry data without claiming the full self-equivalence quotient"),
    (630, "secondary-shadow", "construct and test universal-quadratic and cohomological shadows, retaining external topological obligations"),
    (631, "ETP-fillers", "calculate fixed-boundary proof fillers and higher-boundary quotients"),
    (632, "EML-branches-jets", "calculate logarithmic branch torsors and finite jet-truncation fibres"),
    (633, "arithmetic-Gram-fibres", "classify real Gram fibres and bounded arithmetic orbit splitting"),
    (634, "groupoid-descent", "compare CRT signs, metric gauges, branches, fillers, and attaching lifts through descent groupoids"),
    (635, "finite-path-integral", "derive character-sector covariance and test only justified fibre weights"),
    (636, "fibre-census", "enumerate the frozen bounded grammars without candidate, score, or target property"),
    (637, "intersection-tournament", "select property-defined multi-lineage intersections only after the census"),
    (638, "adapters-reflective-r7", "build loss-declared comparison cells and externally obligated reflective routes"),
    (639, "promotion", "state only scoped fibre/descent theorems supported by proofs"),
    (640, "attacks-clean-room", "attack every promoted part and independently rebuild the finite mathematics"),
    (641, "publication", "publish Theory/Ledger/Atlas 44 and update the living unification documents"),
))


@dataclass(frozen=True, slots=True)
class SearchGrammar:
    XA_moduli: tuple[int, int]
    XA_ranks: tuple[int, ...]
    XA_data: str
    proof_fields: tuple[int, ...]
    proof_ranks: tuple[int, int]
    proof_data: str
    jet_fields: tuple[int, ...]
    jet_degree: int
    jet_orders: tuple[int, int]
    Gram_dimensions_and_bounds: tuple[tuple[int, int], ...]
    CRT_component_counts: tuple[int, int]
    Fourier_kernel_orders: tuple[int, int]
    quotients_before_observation: tuple[str, ...]
    named_controls_only_after_census: tuple[str, ...]
    candidate: None
    score: None
    target_property: None


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    grammar: SearchGrammar
    full_XA_self_equivalence_known_claimed: bool
    raw_lift_coordinate_invariant_claimed: bool
    common_fibre_ontology_claimed: bool
    unproved_path_integral_weight_allowed: bool
    common_signature_counts_as_relation: bool
    old_work_replays: int
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    grammar = SearchGrammar(
        XA_moduli=(2, 12),
        XA_ranks=(1, 2),
        XA_data="all Gamma-group orders and certified algebraic symmetries; full topological quotient withheld",
        proof_fields=(2, 3),
        proof_ranks=(1, 2),
        proof_data="all composable matrices of ranks at most two with d2*d3=0",
        jet_fields=(2, 3),
        jet_degree=4,
        jet_orders=(0, 3),
        Gram_dimensions_and_bounds=((2, 6), (3, 3)),
        CRT_component_counts=(1, 5),
        Fourier_kernel_orders=(2, 12),
        quotients_before_observation=(
            "literal equality only",
            "certified symmetries stored as annotations",
            "no unknown X_A self-equivalence quotient",
        ),
        named_controls_only_after_census=(
            "Hopf-cell pair",
            "N=12 CRT sign controls",
            "Work-618 higher-moment pair",
            "Work-621 Gram/Fitting row controls",
        ),
        candidate=None,
        score=None,
        target_property=None,
    )
    checks = (
        len(SOURCE_PINS) == 5,
        len(GATES) == 18,
        tuple(row.number for row in WORKS) == tuple(range(627, 642)),
        len({row.name for row in WORKS}) == len(WORKS),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
        grammar.candidate is grammar.score is grammar.target_property is None,
        grammar.XA_ranks == (1, 2),
        grammar.proof_fields == grammar.jet_fields == (2, 3),
    )
    return seal(Report(
        identifier=IDENTIFIER,
        root_commit=ROOT_COMMIT,
        source_pins=SOURCE_PINS,
        gates=GATES,
        works=WORKS,
        grammar=grammar,
        full_XA_self_equivalence_known_claimed=False,
        raw_lift_coordinate_invariant_claimed=False,
        common_fibre_ontology_claimed=False,
        unproved_path_integral_weight_allowed=False,
        common_signature_counts_as_relation=False,
        old_work_replays=0,
        permanent_dead_ends=0,
        failures=sum(not check for check in checks),
        conclusion=(
            "search-the-fibres-of-lossy-adapters-and-their-symmetry-quotients-"
            "before-searching-for-a-universal-invariant-and-permit-secondary-"
            "characters-only-after-their-mathematical-weight-is-externally-justified"
        ),
        digest="",
    ))


def self_check(freeze_digest=True):
    report = build_report()
    checks = (
        report.identifier == IDENTIFIER,
        report.root_commit == ROOT_COMMIT,
        report.failures == 0,
        tuple(row.number for row in report.works) == tuple(range(627, 642)),
        report.grammar.candidate is None,
        report.grammar.score is None,
        report.grammar.target_property is None,
        not report.full_XA_self_equivalence_known_claimed,
        not report.raw_lift_coordinate_invariant_claimed,
        not report.common_fibre_ontology_claimed,
        not report.unproved_path_integral_weight_allowed,
        not report.common_signature_counts_as_relation,
        report.old_work_replays == 0,
        report.permanent_dead_ends == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 627 secondary-fibre charter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(self_check(False)), indent=2, sort_keys=True))
