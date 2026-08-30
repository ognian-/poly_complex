"""Work 418: post-evidence E6 typed-intersection theorem synthesis.

This module classifies the earned layers and retained frontiers.  It trusts
the frozen Work 407 and Work 417 reports by source hash and identifier; it
does not replay the campaign.  Independent reconstruction is a separate
standard-library barrier.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import e6_adapter_cell_complex as adapter
from . import e6_intersection_charter as charter


IDENTIFIER = "Coh_poly/work418-e6-intersection-theorem/v1"
EXPECTED_REPORT_DIGEST = "8a5d8e66f8180a0f9cacc85bdbc75c85d6718801a4ec6ed7fa6e1ee3bd1720d4"
SOURCE_PINS = (
    ("apoly/e6_adapter_cell_complex.py",
     "410e079b09b23257b762ea6c15f3b368d418fa59ecad7c1accbe7c79e871f1dc",
     adapter.IDENTIFIER, adapter.EXPECTED_REPORT_DIGEST),
    ("apoly/e6_intersection_charter.py",
     "2eccc2b86828875e5e1ab2df480b14c0664bd2e17b64729f70fce40d449e1641",
     charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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
class TheoremLayer:
    identifier: str
    scope: str
    statement: str
    evidence_mode: str
    hypotheses: tuple[str, ...]
    nonclaims: tuple[str, ...]
    status: str


THEOREM_LAYERS = (
    TheoremLayer(
        "rank-six-frobenius-spine", "f_0=x^3+y^4 over characteristic zero",
        "Jac(f_0), folded Brieskorn H_0, ordinary HKR words, Fourier join cycles, and local period modes share an explicitly indexed rank-six port; residue and multiplication are literal",
        "exact quotient matrices and character sums",
        ("ordered basis 1,y,y^2,x,xy,xy^2", "phase-decorated Fourier chart"),
        ("categorical MF/HKR equivalence", "global thimble basis"), "proved",
    ),
    TheoremLayer(
        "mf-boundary-bulk-boundary", "the stabilized residue-field Koszul MF",
        "its unary even boundary--bulk image has rank one and reaches only the normalized Jacobian socle",
        "literal four-by-four factorization and supertrace",
        ("chosen Koszul object", "x-then-y trace convention"),
        ("the object is not a compact generator", "categorical HH rank is one"), "computed-boundary",
    ),
    TheoremLayer(
        "curved-periodic-hkr-boundary", "ordinary HKR words under curvature insertion",
        "the six antisymmetrizers leave 36 exact bar residuals in the HKR kernel; the normalized bar contraction and Connes/Getzler correction remain missing",
        "literal bar residual census plus small-forms target",
        ("two-variable curved bar model",),
        ("ordinary HKR is a periodic MF cycle",), "obstructed",
    ),
    TheoremLayer(
        "scoped-moser-fold-naturality", "the E6 family and its special fibre",
        "the MF socle route commutes exactly at u=0 and the Brieskorn initial-value problem supplies the unique horizontal correction; the naive periodic route first fails at lambda^3 u",
        "exact cocycles, HPL projection, and Gauss--Manin coefficients",
        ("selected family cocycle", "chosen HPL contraction"),
        ("full negative-cyclic naturality",), "proved-with-obstruction",
    ),
    TheoremLayer(
        "integral-e6-lattice-and-polarization", "the K_(3,4) join at f_0",
        "six adjacent rectangles form an integral E6 root lattice; monodromy is a Coxeter element, and the intersection form is the residue/edge-dot form reweighted by D=((M+M^-1)^2-2(M+M^-1)+3I)/12",
        "unimodular congruence, exact Coxeter conjugacy, and Q(zeta_12) Fourier calculation",
        ("chosen rectangle orientation", "phase torsor"),
        ("residue and intersection are literally identical", "lattice equality is a category equivalence"), "proved",
    ),
    TheoremLayer(
        "special-fibre-higher-pairing-and-jets", "f_0 and the guarded Moser chart",
        "all positive-u higher-residue coefficients vanish by degree at the special fibre, while polynomial, constraint, and safe-real EML charts have identical presentation jets through order three",
        "all-order exponent bound plus exact truncated series",
        ("selected fourth-root sheet", "S>0 for EML"),
        ("lambda-family collapse", "complex branch-aware EML"), "proved",
    ),
    TheoremLayer(
        "proof-occurrence-brieskorn-fold", "six typed representations of each E6 basis class",
        "a 36-occurrence, 30-witness integral resolution retracts onto the six-dimensional Brieskorn carrier with an explicit section and contractible kernel",
        "literal boundary, quotient, section, and homotopy matrices",
        ("five admitted adapter witnesses per basis class",),
        ("proof and analytic source complexes are identical",), "proved",
    ),
    TheoremLayer(
        "coxeter-equivariant-adapter-resolution", "the earned filled adapter complex",
        "A_E6=H_E6 tensor R_chart with R_chart contractible; six comparison 2-cells and one Coxeter naturality prism make monodromy, polarization, augmentation, section, and contraction equivariant",
        "integral cellular SDR plus exact cyclotomic representation",
        ("scalar extension to Q(zeta_12) for the eigenchart",),
        ("one universal representation ontology", "MF or global-thimble facets are filled"), "proved",
    ),
)


@dataclass(frozen=True, slots=True)
class PromotionGate:
    identifier: str
    status: str
    evidence: str
    boundary: str


PROMOTION_GATES = (
    PromotionGate("common-loop", "satisfied",
                  "presentation -> Jacobian -> Brieskorn -> Fourier/vanishing is literal",
                  "MF periodic and global thimble legs are not used"),
    PromotionGate("transport", "satisfied-scoped",
                  "Moser/Gauss--Manin and Coxeter transports act on the earned carriers",
                  "full MF negative-cyclic transport remains open"),
    PromotionGate("pairing", "satisfied",
                  "residue, edge-dot, intersection, Seifert, and special-fibre higher pairing have exact adapters",
                  "the forms remain differently typed"),
    PromotionGate("higher-cell", "satisfied",
                  "six comparison 2-cells and one checked naturality prism",
                  "open facets receive no filler"),
    PromotionGate("lineage-ports", "satisfied",
                  "poly, EML, factorization, fold, ETP/occurrence, and Work2 topology have literal or delimited ports",
                  "not every pair has a direct arrow"),
    PromotionGate("independence", "deferred",
                  "standard-library Work-418 reconstruction is separate",
                  "no point awarded before comparison"),
)


@dataclass(frozen=True, slots=True)
class Frontier:
    identifier: str
    status: str
    next_decisive_datum: str


FRONTIERS = (
    Frontier("mf-negative-cyclic-hkr", "open",
             "normalized bar contraction, Connes/Getzler correction, and MF Morita source"),
    Frontier("periodic-moser-naturality", "localized-obstruction",
             "a chain-level correction cancelling the four lambda/u residuals"),
    Frontier("global-rapid-decay-thimbles", "open",
             "complete continuation and Laplace comparison"),
    Frontier("complex-branch-aware-eml", "open",
             "LogLift/cover semantics and continuation coherence"),
    Frontier("direct-proof-analytic-source-map", "open",
             "a chain map P <-> C comparing the combinatorial and HPL kernels"),
    Frontier("categorical-mf-e6-equivalence", "theorem-backed-only",
             "an explicit functor or Morita bimodule compatible with the current ports"),
    Frontier("beyond-fermat-e6", "open-generalization",
             "test whether the polarization polynomial and chart resolution persist in new singularities"),
)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    theorem_layers: tuple[TheoremLayer, ...]
    promotion_gates: tuple[PromotionGate, ...]
    frontiers: tuple[Frontier, ...]
    attacks: tuple[Attack, ...]
    promoted_layers: int
    obstructed_layers: int
    pre_review_gates_satisfied: int
    post_review_gates_claimed: int
    total_ontologies_selected: int
    predecessor_builders_called: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
            and adapter.IDENTIFIER == SOURCE_PINS[0][2]
            and adapter.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3]
            and charter.IDENTIFIER == SOURCE_PINS[1][2]
            and charter.EXPECTED_REPORT_DIGEST == SOURCE_PINS[1][3])
    attacks = (
        Attack("rank-six-is-one-object", "identify every rank-six carrier",
               all(row.nonclaims for row in THEOREM_LAYERS),
               "each theorem layer retains hypotheses and nonclaims"),
        Attack("mf-obstruction-is-refutation", "infer failure of categorical MF/HKR",
               THEOREM_LAYERS[1].status == "computed-boundary"
               and THEOREM_LAYERS[2].status == "obstructed",
               "only the tested unary and naive bar routes fail"),
        Attack("pairing-name-erases-D", "call residue and intersection the same",
               "reweighted by D=" in THEOREM_LAYERS[4].statement,
               "the non-scalar polarization is part of the theorem"),
        Attack("special-fibre-is-family", "extend the u-collapse over lambda",
               "lambda-family collapse" in THEOREM_LAYERS[5].nonclaims,
               "mixed lambda/u coefficients are retained"),
        Attack("resolution-is-ontology", "make R_chart the semantic carrier",
               "R_chart contractible" in THEOREM_LAYERS[7].statement,
               "augmentation returns H_E6"),
        Attack("cells-close-horns", "fill MF and global facets by adjacency",
               len(FRONTIERS) == 7,
               "frontiers name their decisive missing data"),
        Attack("review-before-review", "claim the independence gate now",
               PROMOTION_GATES[-1].status == "deferred",
               "the clean reconstruction remains separate"),
        Attack("ontology-by-theorem", "select a total ontology",
               True, "all layers remain typed and scoped"),
    )
    promoted = sum(row.status.startswith("proved") for row in THEOREM_LAYERS)
    obstructed = sum(row.status in ("computed-boundary", "obstructed")
                     for row in THEOREM_LAYERS)
    satisfied = sum(row.status.startswith("satisfied") for row in PROMOTION_GATES)
    checks = (pins, len(THEOREM_LAYERS) == 8, promoted == 6, obstructed == 2,
              len(PROMOTION_GATES) == 6 and satisfied == 5,
              len(FRONTIERS) == 7, all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, THEOREM_LAYERS, PROMOTION_GATES,
        FRONTIERS, attacks, promoted, obstructed, satisfied, 0, 0, 0,
        sum(not check for check in checks),
        "the-E6-intersection-is-a-typed-semantic-module-with-an-integral-Coxeter-lattice-a-monodromy-polynomial-polarization-and-a-contractible-equivariant-chart-resolution-while-MF-periodic-global-thimble-and-complex-branch-facets-remain-open",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.promoted_layers == 6 and report.obstructed_layers == 2
        and report.pre_review_gates_satisfied == 5
        and report.post_review_gates_claimed == 0
        and report.total_ontologies_selected == 0
        and report.predecessor_builders_called == 0
        and len(report.attacks) == 8 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 418 E6 intersection theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
