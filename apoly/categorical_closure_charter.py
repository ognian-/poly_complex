"""Work 443: categorical-closure campaign charter.

The completed diagonal bridge of Work 442 is a strict split comparison, not
yet a deformation retract and not yet sourced by HH(End(K)).  This charter
keeps those gates independent.  It also records the filtration arithmetic
that makes the proposed perturbation meaningful: beta and B raise normalized
bar length by one, the inherited bar homotopy raises it by one, and hence
every Neumann correction raises length by two.

The file is deliberately a contract rather than a claimed construction.
Later works must freeze a map, homotopy, pairing, or first obstruction at
each gate.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work443-categorical-closure-charter/v1"
EXPECTED_REPORT_DIGEST = "87094cd00bdcea8b40e6e38ca4042cbc372cdfd988871df1c1f2e41b0f28c44a"
SOURCE_PINS = (
    ("apoly/completed_diagonal_bridge_theorem.py",
     "757c7b4fb594f084709fc175fdfe5a2840f1055b0e960c4fbe7fe102de711d1b",
     "Coh_poly/work442-completed-diagonal-bridge-theorem/v1",
     "6622e5c51d54a9fe8d4cf4bbc725745d07fc998aa7f2d73052dd3163172f6258"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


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
class CompletionDatum:
    identifier: str
    carrier: str
    filtration: str
    coordinate_rule: str
    continuity_witness: str
    conflated_with: tuple[str, ...]


COMPLETIONS = (
    CompletionDatum(
        "bar-length-product", "product_(n>=0) C_n(A)",
        "F^p=product_(n>=p) C_n(A)",
        "the output in bar length n receives only finitely many adjacent inputs",
        "b lowers length by one while beta and B raise it by one",
        ("direct-sum bars", "u-adic completion", "analytic convergence"),
    ),
    CompletionDatum(
        "u-adic", "C_hat[[u]]", "u^p C_hat[[u]]",
        "each u coefficient is a bar-length product",
        "uB raises u-order and bar length simultaneously",
        ("bar-length convergence", "curvature specialization"),
    ),
    CompletionDatum(
        "perturbation-history", "virtual words in {f,u}",
        "history weight at least p",
        "depth n is a schema with 2^n colors, not 2^n materialized carriers",
        "h(beta+uB) raises bar length by two per correction",
        ("a numerical series", "a finite expression tree"),
    ),
)


@dataclass(frozen=True, slots=True)
class Interface:
    identifier: str
    source: str
    target: str
    required_equation: str
    promotion_gate: str


INTERFACES = (
    Interface("uncurved-projection", "normalized Hochschild bars", "Omega_A",
              "p i=id and b h+h b=id-i p", "continuous diagonal SDR"),
    Interface("completed-inclusion", "twisted Omega_A[[u]]", "curved negative-cyclic bars",
              "D I=I(dW wedge+u d)", "filtered all-order map"),
    Interface("completed-projection", "curved negative-cyclic bars", "twisted Omega_A[[u]]",
              "P D=(dW wedge+u d)P", "continuous chain projection"),
    Interface("kernel-contraction", "ker(P)", "ker(P)[1]",
              "D H+H D=id-I P", "continuous completed homotopy"),
    Interface("order-change", "x-first section", "y-first section",
              "I_y-I_x=D S+S d_Omega", "internal kernel filler"),
    Interface("morita-evaluation", "Perf(End(K))", "MF(W)",
              "K dual K implements the diagonal", "dg bimodule triangles"),
    Interface("cyclic-source", "CC^-(End(K))", "curved Hochschild bars",
              "Tr(b+uB)=(b+beta+uB)Tr", "chain-level cyclic map"),
    Interface("chern-diagonal", "categorical cyclic source", "MF diagonal",
              "evaluation agrees with identity-kernel action", "commuting source triangle"),
    Interface("categorical-rank", "HH(End(K))", "Jac(W) dxdy",
              "induced rank equals Milnor number six", "cycle-level source, not raw words"),
    Interface("pairing", "categorical Hochschild homology squared", "Q",
              "Mukai pairing=c times residue pairing", "explicit nonzero scalar c"),
    Interface("transport", "categorical negative cyclic homology", "itself",
              "comparison intertwines Gauss-Manin/Coxeter on homology", "derived carrier stated"),
    Interface("control-A2", "x^3+y^2", "rank-two twisted/categorical sector",
              "same construction with changed divided differences", "rank two and pairing"),
    Interface("control-nonisolate", "non-isolated potential", "candidate semantic quotient",
              "failure localized to a declared finiteness/nondegeneracy gate", "first witness only"),
    Interface("typed-side-port", "fold/ETP/guarded EML data", "closure diagram",
              "signature and scope commute with an earned adapter", "no untyped identification"),
)


@dataclass(frozen=True, slots=True)
class Outcome:
    identifier: str
    positive_witness: str
    obstruction_witness: str
    ontology_freeze_forbidden: str


OUTCOMES = (
    Outcome("completed-sdr", "continuous H with DH+HD=id-IP",
            "a nonzero completed kernel homology class", "HKR can never be completed"),
    Outcome("order-coherence", "explicit homotopy between corrected sections",
            "first residual coordinate surviving the contraction equation", "coordinate order is intrinsically inequivalent"),
    Outcome("cyclic-morita-source", "dg cyclic map from End(K) with rank-six image",
            "first b/B/curvature square that cannot be filled", "compact generators cannot source the diagonal"),
    Outcome("categorical-pairing", "exact scalar comparison with residue",
            "explicit Gram discrepancy after all normalizations", "the pairings are unrelated"),
    Outcome("derived-symmetry", "Gauss-Manin/Coxeter intertwining on homology",
            "first noncommuting homology class", "symmetry has no categorical form"),
    Outcome("parametric-survival", "E6 and A2 plus symbolic mechanism",
            "first hypothesis-sensitive control failure", "the construction is only E6"),
    Outcome("higher-geometry", "maps/homotopies/coherences form typed 1/2/3-cells",
            "an unfillable boundary with its exact signature", "object-per-dimension is impossible"),
    Outcome("side-port", "a literal typed ETP or EML adapter",
            "a signature/domain mismatch", "ETP or EML is globally disconnected"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    identifier: str
    scope: str


WORKS = (
    WorkItem(443, "charter", "separate completion, contraction, Morita, pairing, and symmetry gates"),
    WorkItem(444, "diagonal-sdr", "descend and normalize the uncurved bar--Koszul contraction"),
    WorkItem(445, "filtered-perturbation", "construct virtual beta/u Neumann histories"),
    WorkItem(446, "kernel-theorem", "identify the transfer and completed HKR contraction"),
    WorkItem(447, "order-coherence", "fill or isolate the coordinate-order kernel difference"),
    WorkItem(448, "morita-data", "construct compact-generator evaluation/coevaluation data"),
    WorkItem(449, "cyclic-source", "test b/B/curvature and recover the categorical image"),
    WorkItem(450, "pairing", "compare Mukai and residue Gram forms with normalization"),
    WorkItem(451, "symmetry", "transport family and Coxeter action on the justified carrier"),
    WorkItem(452, "controls", "run A2 and a non-isolated falsifier"),
    WorkItem(453, "higher-adapters", "integrate fold, object-per-dimension, ETP, and guarded EML"),
    WorkItem(454, "publication", "publish, independently reconstruct, and capstone-test"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    completions: tuple[CompletionDatum, ...]
    interfaces: tuple[Interface, ...]
    outcomes: tuple[Outcome, ...]
    works: tuple[WorkItem, ...]
    perturbation_length_gain: int
    gates_kept_independent: int
    ontology_freezes_authorized: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(
        _sha(path) == source_hash
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == report_digest
        for path, source_hash, identifier, report_digest in SOURCE_PINS
    )
    checks = (
        pins,
        len(COMPLETIONS) == 3,
        len(INTERFACES) == 14,
        len(OUTCOMES) == 8,
        tuple(row.number for row in WORKS) == tuple(range(443, 455)),
        all(row.promotion_gate for row in INTERFACES),
        all(row.obstruction_witness and row.ontology_freeze_forbidden for row in OUTCOMES),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, COMPLETIONS, INTERFACES, OUTCOMES, WORKS,
        2, len(INTERFACES), 0, sum(not check for check in checks),
        "three-completions-fourteen-typed-interfaces-and-eight-competing-outcomes-govern-a-categorical-closure-campaign-in-which-every-perturbative-correction-gains-two-bar-lengths-and-contraction-Morita-pairing-symmetry-and-side-ports-remain-independent-promotion-gates",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.completions) == 3 and len(report.interfaces) == 14
        and len(report.outcomes) == 8 and len(report.works) == 12
        and report.perturbation_length_gain == 2
        and report.gates_kept_independent == 14
        and report.ontology_freezes_authorized == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 443 categorical closure charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
