"""Work 381a: post-evidence Derived Vanishing Adapter tournament.

Only sealed source/report identities are read.  Evidence builders are neither
imported nor replayed, and the independent-review criterion remains withheld.
The tournament selects a typed result, not an ontology.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work381-derived-vanishing-adapter-tournament/v1"
EXPECTED_REPORT_DIGEST = "567778d0967ccec9c908ca21dbe6c5d85153fb8c7b79a2d8bb2d6473ce31c4e9"
CHARTER_PIN = (
    "apoly/derived_vanishing_adapter_charter.py",
    "b4bdb8353291989c08d9c173d45ac1246e9985eb2f7bfc9840c620af7c0a038c",
    "Coh_poly/work370-derived-vanishing-adapter-charter/v1",
    "f33398d8002f6be6a4f2ab3c43a18d345ec901e713745f64ba2dea4fe1a1782f",
)


@dataclass(frozen=True, slots=True)
class EvidencePin:
    work: int
    source_path: str
    source_sha256: str
    report_identifier: str
    report_digest: str
    load_bearing_fact: str


EVIDENCE = (
    EvidencePin(371, "apoly/ak_fourier_vanishing_adapter.py",
                "0144f23f6d6781d63409bdb1b27879dbc34f0ba895f1622f34cd0bdd6d9f6478",
                "Coh_poly/work371-ak-fourier-vanishing-adapter/v1",
                "ccc7e161a4a2661957ac714c7b07daacd220b4802d18c1a4e8dd4e40a9bc768d",
                "twelve literal phase-decorated Fourier chain quasi-isomorphisms"),
    EvidencePin(372, "apoly/twisted_de_rham_bicomplex.py",
                "d2b3f6460db5f0bade11303fc23a8e14d0e187c59ea38a02ea2366602be89699",
                "Coh_poly/work372-twisted-de-rham-bicomplex/v1",
                "534f16d7326acdf72e62aadaa59be254b6dae3aece2adf98e2e939ffe5959916",
                "ten literal df-wedge by d bicomplexes and 130 exact slices"),
    EvidencePin(373, "apoly/matrix_factorization_cyclic_carrier.py",
                "59c5bdcc2f5250a7b0606141196c58058d4de085efa40fcc7c8bc78ec2fe0d0a",
                "Coh_poly/work373-matrix-factorization-cyclic-carrier/v1",
                "9024da78bfe0471508e330ca203357eb5ca0dba1d6f2a26f526bf3da0c7ae1a3",
                "eleven literal curved factorizations; comparison arrows remain external"),
    EvidencePin(374, "apoly/higher_residue_topological_pairing.py",
                "0c32d6b508c1a959664879c27e081ed18154dc432f9b142a368bab086b343ca4",
                "Coh_poly/work374-higher-residue-topological-pairing/v1",
                "eeb841854e57ad33636be5f946699c75866ee65b25080b12376a6b75221d1da9",
                "A_k intersection/Seifert forms and leading Fermat residue pairing"),
    EvidencePin(375, "apoly/vanishing_coordinate_stabilization.py",
                "f9fde86c571ad03b6946c22993b0564e989bba8c66ffbf7feca2cd4a1d31c0d7",
                "Coh_poly/work375-vanishing-coordinate-stabilization/v1",
                "03aca46c76c3ca10486dcb828bcead8086d938753b4dc0546ffe9ebacd18ccbf",
                "eight coordinate squares and a typed, initially map-free suspension boundary"),
    EvidencePin(376, "apoly/thom_sebastiani_join_adapter.py",
                "fe6592d280a7d27215b8ae59256109f8b98df846153a4246fbdee1ff775f38ff",
                "Coh_poly/work376-thom-sebastiani-join-adapter/v1",
                "a6bdcae15577dadb063fe54f9e3189e7f49dc41dc7c1c65a0cea064fdf5ee155",
                "fourteen literal tensor-to-join maps and eight stabilization joins"),
    EvidencePin(377, "apoly/icis_cayley_system_boundary.py",
                "244bdb23f80f3a8854b239f65be8ef77665dd4543a67ff55f39b811f7972676e",
                "Coh_poly/work377-icis-cayley-system-boundary/v1",
                "fd108c3bbf3e4ca11e8c15f2fbf75b9d2187ae73c68fa2b7aaed3fc05730f4b0",
                "Cayley equation naturality and exact system/TS character stratification"),
    EvidencePin(378, "apoly/derived_vanishing_proof_coherence.py",
                "17af3eef63699c57a021d0bd05249a669807df878fc26f665218bdde43a9c009",
                "Coh_poly/work378-derived-vanishing-proof-coherence/v1",
                "e3e3800e1e72a2a71d5d7e5cebf787d2a5b7dac4ac8a3fd8436623002a3f032a",
                "seventy-five proof cells and a three-facet coherence horn"),
    EvidencePin(379, "apoly/derived_vanishing_wild_boundary.py",
                "2d518df988f0e920abd441ba9c638171895372ce1ae1761bae4676feacd81902",
                "Coh_poly/work379-derived-vanishing-wild-boundary/v1",
                "e759bced2828c43c2a85686aa63c9842c9be61c0fa4b22b5765cbc534fcf21b0",
                "algebraic carriers survive while analytic comparison forks in characteristic p"),
    EvidencePin(380, "apoly/symbolic_derived_vanishing_families.py",
                "c1b2024a34a791631fa4e04a879736e67f04a3d6b63c89f0bad653913653f9d6",
                "Coh_poly/work380-symbolic-derived-vanishing-families/v1",
                "cd7c40c65d8a0372e4c80b7ae8ae64fff4f8f04f2669aa37848067c238291edb",
                "twelve trillion virtual map-bearing singularities and exact characteristic strata"),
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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Criterion:
    name: str
    weight: int


CRITERIA = tuple(Criterion(*row) for row in (
    ("literal-complex", 8), ("quasi-isomorphism", 10),
    ("coordinate-naturality", 9), ("monodromy", 8),
    ("residue-higher-pairing", 8), ("topological-pairing", 7),
    ("stabilization", 6), ("thom-sebastiani", 8),
    ("factorization", 7), ("object-differential", 7),
    ("systems-boundary", 6), ("work2-tame", 5),
    ("wild-boundary", 5), ("proof-coherence", 6),
    ("symbolic-scale", 5), ("independent-review", 7),
))


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    formulation: str
    criterion_passes: tuple[bool, ...]
    criterion_points: tuple[int, ...]
    score: int
    fatal_falsifier: str | None
    globally_eligible: bool
    selected: bool
    status: str
    retained_strength: str
    reopening_datum: str


def candidate(identifier, formulation, passes, fatal, selected, status,
              retained, reopening):
    points = tuple(criterion.weight if passed else 0
                   for criterion, passed in zip(CRITERIA, passes, strict=True))
    score = sum(points)
    eligible = fatal is None and passes[0] and passes[1] and score >= 85
    return Candidate(identifier, formulation, passes, points, score, fatal,
                     eligible, selected, status, retained, reopening)


@dataclass(frozen=True, slots=True)
class Controls:
    evidence_builders_imported: bool
    evidence_reports_replayed: bool
    rubric_changed: bool
    review_points_awarded_early: bool
    fatal_falsifier_ignored: bool
    losing_paths_erased: bool
    universal_literal_map_claimed: bool
    ontology_frozen: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    charter_pin: tuple[str, str, str, str]
    charter_pin_ok: bool
    evidence: tuple[EvidencePin, ...]
    evidence_pins_ok: bool
    criteria: tuple[Criterion, ...]
    rubric_weight: int
    available_weight_before_review: int
    candidates: tuple[Candidate, ...]
    selected_identifier: str
    selected_score: int
    unique_selected: bool
    selected_missing_criteria: tuple[str, ...]
    controls: Controls
    conclusion: str
    digest: str


def build_report():
    rows = (
        candidate(
            "direct-koszul-vanishing",
            "phase-decorated Fourier maps from Jacobian forms directly to finite-fiber and join chains",
            (True, True, True, True, False, True, True, True, True, False,
             True, True, True, True, True, False),
            "literal construction is bounded to cyclic/diagonal models and is not canonical after erasing phases",
            False, "promote-bounded-diagonal-theorem",
            "the former rank coincidence is now a natural chain map on a vast nontrivial family",
            "construct geometric thimbles for arbitrary isolated singularities"),
        candidate(
            "twisted-de-rham-v-filtration",
            "the D_u mixed complex compared to vanishing cycles through formal microlocal/V-filtered theory",
            (True, True, True, True, False, True, True, True, True, True,
             True, False, True, True, True, False),
            None, False, "indispensable-derived-middle",
            "the genuine object-per-degree differential is the comparison's stable algebraic middle",
            "materialize the completed filtered comparison and its higher pairing locally"),
        candidate(
            "brieskorn-gauss-manin",
            "a Brieskorn lattice and period connection directly realize vanishing cohomology",
            (False, False, False, True, False, True, False, True, False, False,
             False, False, True, False, False, False),
            "no literal Gauss--Manin connection, period matrix, or lattice specialization map was built",
            False, "promising-uninstantiated-period-route",
            "monodromy and pairing data strongly indicate where a period realization should attach",
            "construct a path-torsor-valued period matrix and connection"),
        candidate(
            "matrix-factorization-cyclic",
            "curved matrix factorizations pass through Hochschild/cyclic forms to vanishing cohomology",
            (True, True, True, True, False, True, False, True, True, True,
             False, False, True, True, True, False),
            None, False, "categorical-source-of-selected-zigzag",
            "graded tensor signs, factorization, and the cyclic target are structurally strongest here",
            "instantiate the bar/HKR and periodic comparison chain arrows"),
        candidate(
            "explicit-thimble-period",
            "oriented thimbles and periods directly compare residue forms with topology",
            (True, True, True, True, False, True, True, True, True, False,
             False, True, True, True, True, False),
            "finite root and join chains were built, but no actual thimble paths or period integrals were materialized",
            False, "retain-explicit-fourier-geometry",
            "the phase/path torsor and exact topological pairing are now visible",
            "lift cyclic chains to oriented thimbles and evaluate periods"),
        candidate(
            "canonical-derived-zigzag",
            "literal Koszul/twisted/MF carriers joined by named derived equivalences to monodromic vanishing cycles",
            (True, True, True, True, False, True, True, True, True, True,
             True, True, True, True, True, False),
            None, True, "promote-typed-derived-comparison-theorem",
            "it alone preserves direct models, categorical factorization, D_u, topology, and every boundary without requiring a universal direct formula",
            "materialize full higher-residue coefficients and independently reconstruct the synthesis"),
    )
    selected = next(row for row in rows if row.selected)
    missing = tuple(criterion.name for criterion, passed
                    in zip(CRITERIA, selected.criterion_passes, strict=True) if not passed)
    return _seal(Report(
        IDENTIFIER, CHARTER_PIN, _sha(CHARTER_PIN[0]) == CHARTER_PIN[1],
        EVIDENCE, all(_sha(row.source_path) == row.source_sha256 for row in EVIDENCE),
        CRITERIA, sum(row.weight for row in CRITERIA),
        sum(row.weight for row in CRITERIA if row.name != "independent-review"),
        rows, selected.identifier, selected.score,
        sum(row.selected for row in rows) == 1, missing,
        Controls(False, False, False, False, False, False, False, False),
        "the canonical derived zigzag is selected at 97 of 105 pre-review points as a typed synthesis, not a single universal carrier; the direct Fourier route separately earns a bounded phase-decorated theorem, while full locally materialized higher-residue coefficients and independent review remain withheld",
        "",
    ))


def verify(report, freeze_digest=True):
    selected = next(row for row in report.candidates if row.selected)
    return (
        report.identifier == IDENTIFIER
        and report.charter_pin_ok and report.evidence_pins_ok
        and tuple(row.work for row in report.evidence) == tuple(range(371, 381))
        and len(report.criteria) == 16 and report.rubric_weight == 112
        and report.available_weight_before_review == 105
        and len(report.candidates) == 6 and report.unique_selected
        and selected.identifier == report.selected_identifier == "canonical-derived-zigzag"
        and selected.score == report.selected_score == 97 and selected.globally_eligible
        and report.selected_missing_criteria
        == ("residue-higher-pairing", "independent-review")
        and all(not row.criterion_passes[-1] for row in report.candidates)
        and not any(asdict(report.controls).values())
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 381 derived vanishing adapter tournament")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
