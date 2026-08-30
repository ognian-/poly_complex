"""Work 467: History--Transfer Descent discovery charter.

The campaign connects finite weighted histories, rectangular presentation
changes, stable-choice resolutions, and the frozen Work2 frontier.  It
imports committed statements only and does not replay predecessor builders.
Universal path polynomials, RS/SR identities, refinement laws, and Work2
descent remain independently gated until witnessed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work467-history-transfer-descent-charter/v1"
EXPECTED_REPORT_DIGEST = "ab7eb145cfb34c24561a162840c7deff77a3001c9bec6d065f616bf285548218"
ROOT_COMMIT = "3117d60ea0f9ba7acfdc883cf04be581524e54e7"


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
    path: str
    sha256: str
    imported_claim: str
    replayed: bool


SOURCES = (
    FrozenSource("work-137.md", "7d53bfbb22a6567797b16c1614253e23da9b47dede53b09e7a2e14b2893810ec",
                 "exact finite path-support folds can self-witness under named acyclic hypotheses", False),
    FrozenSource("work-462.md", "e8cc2dbd3a54f6c9d5e1037aaa655c1dd87c8aa43415cac11205bcdb9f32a53b",
                 "four coefficient theories share a finite nested path fold and unit subdivision", False),
    FrozenSource("work-463.md", "32d6ba9f30969b45c0200e4fecfdf63d48fa2111f97e8cfbd664f5156e8c4670",
                 "one finite symbolic presentation pair satisfies A=RS and B=SR", False),
    FrozenSource("work-464.md", "e492ac118da83f3544a64081c753c161c07fb71a73a49e1cf2036d61b16a4344",
                 "same-semantic finite choice fibers admit rational special folds exactly when reduced homology vanishes", False),
    FrozenSource("theory-31.md", "e913320a8bd5bd1b470144d2a31f4465057b4216fbdc516ae7466a9dddfeaae3",
                 "history-transfer and Work2 descent are the preferred next intersection", False),
    FrozenSource("stable-choice-resolution-atlas.md", "a0ee21016e399ab1dc5156635823986925f20fb523d60f530574e6b72b845ff4",
                 "global Work2 incidence and analytic path-integral data remain explicitly absent", False),
)


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    required_evidence: str
    nonpromotion: str


GATES = (
    Gate("universal-history", "one free finite history polynomial specializes by certified semiring maps",
         "retain four unrelated evaluators"),
    Gate("rectangular-trace", "trace equality is proved under an exact coefficient hypothesis",
         "freeze RS/SR as one integer fixture"),
    Gate("determinant-zeta", "a commutative-ring Sylvester identity is independently checked",
         "do not speak of zeta over arbitrary semirings"),
    Gate("noncommutative-boundary", "a counterexample or cyclic-trace replacement is explicit",
         "do not commute weights silently"),
    Gate("refinement", "subdivision and state splitting carry comparison maps and preserve the universal fold",
         "treat each discretization separately"),
    Gate("finite-action", "time slicing is exact for formal action weights",
         "do not call the result a continuum path integral"),
    Gate("work2-descent", "actual cross-frame incidence is reconstructed or its minimal absence is frozen",
         "retain only local V contractions"),
    Gate("choice-transfer", "stable-choice contractions commute with weighted release under stated hypotheses",
         "publish the obstruction square"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (467, "charter", "freeze imports, hypotheses, boundaries, and promotion gates"),
    (468, "universal-history", "construct the free finite history polynomial and typed specializations"),
    (469, "rectangular-presentation", "prove tiered RS/SR trace, determinant, and noncommutative results"),
    (470, "refinement", "derive subdivision, state-splitting, and cylindrical consistency"),
    (471, "formal-action", "derive finite time slicing without analytic overpromotion"),
    (472, "work2-excavation", "inspect frozen Work2 artifacts for cross-frame choice incidence"),
    (473, "work2-descent", "execute descent or publish the minimal exact export obstruction"),
    (474, "choice-transfer", "prove compatibility of stable-choice contraction and weighted release"),
    (475, "attacks", "test multiplicity, cancellation, noncommutativity, floating, truncation, and policy"),
    (476, "review", "independently reconstruct all decisive evidence"),
    (477, "publication", "publish theorem, atlas, ledger, incorporation decision, and capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    sources: tuple[FrozenSource, ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    predecessor_builders_called: int
    predecessor_experiments_replayed: int
    continuum_integrals_claimed: int
    conley_theorems_claimed: int
    ontology_freezes_authorized: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    checks = (
        len(SOURCES) == 6 and all(not row.replayed for row in SOURCES),
        len(GATES) == 8 and all(row.nonpromotion for row in GATES),
        tuple(row.number for row in WORKS) == tuple(range(467, 478)),
        WORKS[1].name == "universal-history",
        WORKS[-1].name == "publication",
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCES, GATES, WORKS, 0, 0, 0, 0, 0,
        sum(not check for check in checks),
        "eleven-works-test-whether-a-universal-finite-history-polynomial-typed-rs-sr-presentation-laws-and-explicit-refinement-maps-can-connect-weighted-path-folds-stable-choice-resolutions-and-the-actual-work2-frontier-without-replaying-predecessors-or-promoting-a-continuum-integral",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.predecessor_builders_called == 0
        and report.predecessor_experiments_replayed == 0
        and report.continuum_integrals_claimed == 0
        and report.conley_theorems_claimed == 0
        and report.ontology_freezes_authorized == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 467 history-transfer descent charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
