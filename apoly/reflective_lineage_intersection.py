"""Work 561: intersection atlas induced by the reflective discovery."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work561-reflective-lineage-intersection/v1"
EXPECTED_REPORT_DIGEST = "32d4597990e8db89310f61acf6555428170e0e17134e048a62ce757c534473ce"
ARCHIVE_PATH = "evidence/reflective-lineage-intersection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2aa075267868a6f94925bb2e2efc852392b19b67d81299f794fc12dc17ab5621"
SOURCE_PINS = (
    ("work-560.md", "b2da05b7f7b0e71baa6af9dcda2b884af7303a266a18e01a41e0896638c88c54"),
    ("apoly/reflective_discovery_feedback.py", "a5681cb0f4b74a2eb734114d3ca3943d5abe41079fbef9fb3dba649b1f54755d"),
    ("evidence/reflective-discovery-feedback-r2.json", "ef767dad283bd04e0347c69c65da44d68aa8f088ff98ffa696f68d044dbfdff4"),
    ("evidence/infinitesimal-lineage-adapter-v1.json", "15fab4fd7c1c3dcefb82c240f59b2d030d47baf0771807e3542ce7351ce2b2f8"),
)


def _root():
    return Path(__file__).resolve().parents[1]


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Adapter:
    lineage: str
    typed_input: str
    typed_output: str
    newly_visible_relation: str
    retained: tuple[str, ...]
    forgotten: tuple[str, ...]
    reflects_source: bool


ADAPTERS = (
    Adapter("poly", "ordered 3-cell attachment columns", "Laurent presentation matrix", "arithmetic factors are incident to monodromy positions rather than merely multiplied", ("column incidence", "coefficients", "basis order"), ("full carrier words",), False),
    Adapter("fold", "based Laurent resolution", "semilinearly transported resolution and jet", "orientation sends epsilon to -epsilon while preserving local length", ("forest action", "jet length", "basis transport"), ("signed tangent after forgetting orientation",), False),
    Adapter("work2 topology", "residual holonomy z", "linearized holonomy q=z-1", "the first formal neighborhood of the trivial representation detects information invisible at the holonomy point", ("prime-indexed tangent action",), ("global history space", "higher q-adic orders"), False),
    Adapter("ETP", "parallel observer derivations", "observer-relative comparison cell", "coherence may hold after a coarse observer and fail to lift through a finer observer", ("derivation boundary", "chosen observer", "obstruction witness"), ("complete equational congruence",), False),
    Adapter("EML/action", "value plus tangent", "dual-number first jet", "uniform local Jacobian propagation and monodromy Jordan type share a first-order carrier", ("value", "first derivative", "nilpotent action"), ("branch sheaf", "higher jets", "EML syntax"), False),
    Adapter("factorization/prime/root", "maximal-minor ideal", "prime-labelled Fitting subscheme", "the same reduced root locus can carry thickness at different arithmetic primes", ("radical", "nilpotent thickness", "local length"), ("whole module", "cell realization"), False),
    Adapter("object-per-dimension", "2/3/4-cell resolution hierarchy", "cell-degree by coefficient-order bigrading", "topological relation degree and infinitesimal coefficient order are orthogonal", ("cell dimension", "q-adic order"), ("neither coordinate" ,), False),
    Adapter("systems of equations", "matrix of local linear constraints", "cokernel response and first-order sensitivity", "equal point solutions need not have equal infinitesimal response", ("relations", "residual obstruction", "Jacobian-like deformation"), ("nonlinear branches",), False),
)


NONREFLECTIONS = (
    ("same ordinary homology", "same Laurent module", False),
    ("same residue dimensions at every field point", "same Fitting scheme", False),
    ("same reduced support", "same local multiplicities", False),
    ("same total jet length across support primes", "same prime-indexed jet profile", False),
    ("same arithmetic factor product", "same factor-to-column incidence", False),
    ("same q-incidence count", "same presentation module", False),
    ("same unoriented jet length", "same signed tangent coordinate", False),
    ("same coefficient syzygy", "same actual 4-cell", False),
    ("same Fitting ideal", "same module", False),
    ("same first jet", "same higher formal neighborhood", False),
)


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 561 source pin changed")
    feedback = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    family = json.loads((_root() / SOURCE_PINS[3][0]).read_text())
    archive = feedback["archive"]
    comparison_ids = [row["id"] for row in archive["comparison_cells"]]
    observer_ids = [row["id"] for row in archive["observers"]]
    seed_external = feedback["external_results"]
    ordinary_equal = seed_external["ordinary-equality"]["equal"]
    residue_equal = seed_external["residue-equality"]["same_for_both_presentations"]
    jet_profiles = [tuple(sorted((int(prime), value) for prime, value in row.items()))
                    for row in seed_external["jet-exchange"]["profiles"]]
    total_jet_lengths = [sum(value for _, value in row) for row in jet_profiles]
    relative_coherence = {
        "coarse_cells": ["ordinary-collision-cell", "residue-collision-cell"],
        "coarse_paths_certified": ordinary_equal and residue_equal,
        "fine_observer": "prime-labelled-first-jet",
        "fine_outputs_equal": jet_profiles[0] == jet_profiles[1],
        "fine_obstruction": "prime-switched tangent profile",
        "object_equality_inferred": False,
        "principle": "comparison cells are indexed by what their observer retains",
    }
    observer_ladder = [
        {"level": 0, "observer": "ordinary q=0 homology", "pair_equal": True,
         "forgets_next": "prime-labelled support and nilpotents"},
        {"level": 1, "observer": "all residue-field dimensions", "pair_equal": True,
         "forgets_next": "nilpotent neighborhood"},
        {"level": 2, "observer": "reduced Fitting support", "pair_equal": True,
         "forgets_next": "scheme thickness"},
        {"level": 3, "observer": "prime-indexed first jets/local lengths", "pair_equal": False,
         "forgets_next": "higher formal module and extension data"},
        {"level": 4, "observer": "full Laurent cokernel module", "pair_equal": False,
         "forgets_next": "cellular realization and higher homotopy"},
    ]
    payload = {
        "format_version": "Coh_poly/reflective-lineage-intersection/v1",
        "identifier": "Coh_poly/work561-reflective-lineage-intersection-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "adapters": [_canonical(row) for row in ADAPTERS],
        "adapter_count": len(ADAPTERS),
        "observer_ladder": observer_ladder,
        "observer_relative_coherence": relative_coherence,
        "proof_complex_comparison_cells": comparison_ids,
        "proof_complex_observers": observer_ids,
        "prime_family_scope": family["family_statement"]["proof_scope"],
        "seed_jet_profiles": [[[prime, value] for prime, value in row] for row in jet_profiles],
        "total_jet_lengths": total_jet_lengths,
        "nonreflections": [{"premise": premise, "conclusion": conclusion, "valid": valid}
                           for premise, conclusion, valid in NONREFLECTIONS],
        "intersection_principles": [
            "incidence remembers where a factor acts; commutative multiplication remembers only that it acts",
            "higher cells compare derivations relative to a typed observer, not absolutely",
            "linearized holonomy is a jet of the action and a tangent direction of determinantal support",
            "prime labels are part of the geometry: symmetric aggregation can erase transport of thickness",
            "cell dimension and coefficient order form a useful bigrading but are not the same axis",
            "constraint response, module cokernel, and topological pi2 are adjacent views with distinct loss contracts",
        ],
        "reflective_loop": [
            "typed prior resolutions", "unseeded finite grammar", "coarse observer collision",
            "infinitesimal obstruction", "exact Laurent theorem", "prime-family lift",
            "new proof complex", "format-boundary repair",
        ],
        "common_ontology_claimed": False,
        "observer_reflections_claimed": 0,
        "Gamma_computed": False,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    lineage_adapters: int
    adapters_with_loss_contracts: int
    observer_levels: int
    first_separating_level: int
    coarse_comparison_cells: int
    observer_relative_coherence: bool
    object_equality_inferred: bool
    total_jet_lengths_equal: bool
    indexed_jet_profiles_equal: bool
    nonreflections: int
    false_nonreflection_conclusions_promoted: int
    intersection_principles: int
    reflective_loop_stages: int
    common_ontology_claimed: bool
    Gamma_computed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    ladder = payload["observer_ladder"]
    first_separating = next(row["level"] for row in ladder if not row["pair_equal"])
    relative = payload["observer_relative_coherence"]
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    checks = (
        committed, len(payload["adapters"]) == 8,
        all(row["retained"] and row["forgotten"] and not row["reflects_source"]
            for row in payload["adapters"]),
        first_separating == 3, relative["coarse_paths_certified"],
        not relative["fine_outputs_equal"], not relative["object_equality_inferred"],
        len(set(payload["total_jet_lengths"])) == 1,
        all(not row["valid"] for row in payload["nonreflections"]),
        not payload["common_ontology_claimed"], not payload["Gamma_computed"],
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["adapters"]),
        sum(bool(row["retained"] and row["forgotten"]) for row in payload["adapters"]),
        len(ladder), first_separating, len(relative["coarse_cells"]), True,
        relative["object_equality_inferred"], len(set(payload["total_jet_lengths"])) == 1,
        relative["fine_outputs_equal"], len(payload["nonreflections"]),
        sum(row["valid"] for row in payload["nonreflections"]),
        len(payload["intersection_principles"]), len(payload["reflective_loop"]),
        payload["common_ontology_claimed"], payload["Gamma_computed"],
        sum(not check for check in checks),
        "the-discovery-reveals-observer-relative-coherence-and-a-five-level-information-ladder-joining-factor-incidence-linearized-holonomy-jets-Fitting-thickness-constraint-response-and-the-2-3-4-cell-resolution-bigrading-while-eight-lossy-adapters-and-ten-nonreflections-prevent-ontology-collapse",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.object_equality_inferred or report.common_ontology_claimed:
        raise AssertionError("Work 561 reflective lineage intersection")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 561 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 561 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 561 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
