"""Work 576: scoped theorem family for the higher-jet sieve campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work576-higher-jet-sieve-theorem/v1"
EXPECTED_REPORT_DIGEST = "58dde4b2c1b237db3fcf42c26f198742b9b33b7ff8e0089a5bbe18014ce7cc76"
ARCHIVE_PATH = "evidence/higher-jet-sieve-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6b14d3e0aa67dcfaa075b90082f958eeb23624e4eff74afdd42497cf3e057d2e"
SOURCE_PINS = (
    ("apoly/higher_jet_sieve_charter.py", "2ebc998495de702c230c41448dfbc59d8b736638de269971d4ae9f619062fb24"),
    ("evidence/higher-jet-exact-kernel-v1.json", "18d73a04db261aa3f5c5ba77515d68c853528033119ddfc8e8c086c5d0082221"),
    ("evidence/derived-jet-tower-controls-v1.json", "9bc83e3200cc558e9e5037f06c6b0d4add7d223eb4b30fd466b2683f7820488e"),
    ("evidence/prime-coloured-block-census-v1.json", "eeadd98888233e5980ee4b28a1215cbe71d685c25ec18b603dbad2a89af5a168"),
    ("evidence/delayed-jet-collision-tournament-v1.json", "e129fb9d896995f6391158907cfc11767f737a4ebd921d4fbef9d1362583a7af"),
    ("evidence/delayed-jet-pair-theorem-v1.json", "bb7679b23ee12935a1dddda2174f85c8edb78a475a65a2b036f421c4bda12a31"),
    ("evidence/jet-partition-reconstruction-v1.json", "e496c1635a30e35fa8163f723c360a2d0e348a8bbe73ed53280a4c68209870d2"),
    ("evidence/whitehead-gamma-jet-intersection-v1.json", "a1210d5845bc45da7fe7f6b65e338cbf5c14a4c738205816c569bd2234433df4"),
    ("evidence/higher-jet-lineage-intersection-v1.json", "ce3665ff29607f1a81b156d16741ae657b966a19abb30f092b4c55d22e54964e"),
    ("evidence/reflective-higher-jet-feedback-r3.json", "596994856ec9691705eecd1b7a0a34ebe589bb14080cd2988ec7bed65332f18c"),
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
class TheoremPart:
    id: str
    kind: str
    statement: str
    hypotheses: tuple[str, ...]
    evidence: tuple[str, ...]
    dependencies: tuple[str, ...]
    forbidden_extensions: tuple[str, ...]


PARTS = (
    TheoremPart("HJS-1", "exact-derived-kernel",
        "For B_(a,m)=R/(a,q^m), literal Koszul base change to D_(ell,n) is contractible when ell differs from prime a and has dimensions (t,2t,t), t=min(m,n+1), in degrees H0,H1,H2 when ell=a.",
        ("R=Z[z,z^-1]", "q=z-1", "a and ell are primes", "the displayed complete Koszul resolution"),
        (SOURCE_PINS[1][0], SOURCE_PINS[2][0]), (),
        ("ordinary tensor equals derived tensor", "the formula for composite a", "all nonflat base changes")),
    TheoremPart("HJS-2", "directional-transition",
        "The adjacent derived transition D_(p,n)->D_(p,n-1) has ranks (min(m,n), min(m,n)+min(m-1,n), min(m-1,n)); top Tor transition is not generally the H0 projection.",
        ("matching prime characteristic", "n>=1", "one cyclic block B_(p,m)"),
        (SOURCE_PINS[1][0], SOURCE_PINS[2][0]), ("HJS-1",),
        ("transition maps are determined by dimensions in arbitrary complexes", "the tower direction may be reversed")),
    TheoremPart("HJS-3", "bounded-census",
        "The declared two-prime two-block total-length-six grammar has 25 ordered objects and nine within-prime-permutation quotient records, all with one common underlying abelian group and q-zero profile.",
        ("prime colours 2 and 3 fixed", "two positive blocks per prime", "total six", "block lengths at most five"),
        (SOURCE_PINS[3][0],), ("HJS-1", "HJS-2"),
        ("prime colours were quotiented", "all q-primary modules", "a candidate was encoded in the census")),
    TheoremPart("HJS-4", "unseeded-delayed-collision",
        "A property-only tournament over all 36 quotient pairs uniquely selects M with prime partitions (4,2)/(3,3) and N with the partitions swapped; their labelled towers agree through order one and their complete aggregate towers agree.",
        ("the frozen Work 569 census", "the declared collision and deterministic score", "aggregate includes dimensions and adjacent transition ranks"),
        (SOURCE_PINS[4][0],), ("HJS-3",),
        ("unbounded search completeness", "historical novelty outside the source pins", "finite survival proves equivalence")),
    TheoremPart("HJS-5", "exact-pair-separation",
        "M and N have the same underlying abelian group and reduced support but are nonisomorphic Laurent modules; prime-primary q^3 quotients and local annihilator/Fitt1 depths give reciprocal exact witnesses.",
        ("the Work 570 selected pair", "prime-primary decomposition retained"),
        (SOURCE_PINS[5][0],), ("HJS-4",),
        ("same Fitting support implies isomorphism", "underlying abelian Gamma already separates them", "arbitrary extensions have the same classification")),
    TheoremPart("HJS-6", "block-reconstruction",
        "For finite direct sums of R/(p,q^m) with prime labels retained, j_p(k)=dim(M_p/q^kM_p) reconstructs every block partition by first differences; a bound L makes powers through q^L complete.",
        ("finite direct sum of cyclic q-primary blocks", "fixed prime labels", "block lengths at most L for the finite truncation"),
        (SOURCE_PINS[6][0],), ("HJS-1",),
        ("classification of arbitrary Laurent modules", "classification after forgetting prime labels", "one uniform L for unbounded block lengths")),
    TheoremPart("HJS-7", "arbitrary-delay-family",
        "For every d>=1, partitions (d+2,d) and (d+1,d+1) agree through q^d and first differ at q^(d+1); swapping them across distinct primes preserves all aggregate derived profiles but yields nonisomorphic modules.",
        ("d>=1", "two distinct prime colours", "the cyclic block category"),
        (SOURCE_PINS[6][0],), ("HJS-6",),
        ("finite jets never classify a fixed bounded category", "same-prime swapping yields a distinct object", "derived dimensions add classification beyond H0 in this category")),
    TheoremPart("HJS-8", "quadratic-amplification",
        "The Work 571 pair has equal underlying Whitehead Gamma groups, but the deck-equivariant odd-primary Gamma images separate at jet order zero and the full two-primary images at order one, earlier than the source modules at order two.",
        ("Whitehead universal quadratic functor on the underlying pi2 candidates", "the induced deck action", "the displayed elementary primary groups"),
        (SOURCE_PINS[7][0],), ("HJS-5",),
        ("Gamma is a homology theory", "pi3 is computed without a realization", "the underlying Gamma group reflects deck action")),
    TheoremPart("HJS-9", "Bockstein-nonreflection",
        "The two-primary full Gamma q^2 quotients distinguish (4,2) and (3,3), while their complete mod-two divided-square nilpotent profiles coincide; the distinguishing data is in the Z/4 lift.",
        ("the six-dimensional elementary two-group", "full Gamma retained before mod-two reduction"),
        (SOURCE_PINS[7][0],), ("HJS-8",),
        ("mod-two Gamma reflects full Gamma", "every two-primary pair behaves this way", "Bockstein is a new cell dimension")),
    TheoremPart("HJS-10", "functor-relative-coherence",
        "Equality after a coarse jet observer is not automatically stable under a nonlinear constructor: the pair agrees through order one before Gamma but separates through the same observer after Gamma.",
        ("the Work 571 pair", "the Work 573 Gamma calculations", "observer equality means equality only in its declared target"),
        (SOURCE_PINS[7][0], SOURCE_PINS[8][0]), ("HJS-4", "HJS-8"),
        ("no observer comparison transports through any constructor", "Gamma never preserves jet equivalence", "coarse comparison is object equality")),
    TheoremPart("HJS-11", "lineage-intersection",
        "Ten loss-declared adapters and thirteen nonreflections connect jet depth to polynomial attachments, fold, ETP, EML/action, systems, factorization, object-per-dimension, Work2 local systems, Gamma, and reflective discovery; fold orientation preserves the block profile.",
        ("the scoped Work 574 adapters", "z inversion acts semilinearly", "q is changed by a Laurent unit"),
        (SOURCE_PINS[8][0],), ("HJS-6", "HJS-8", "HJS-10"),
        ("one common ontology", "the nonlinear EML germ is classified", "every module is topologically realized")),
    TheoremPart("HJS-12", "proof-carrying-reflection",
        "Additive reflective r3 requires a scope and external obligation for reflects=true and for every stable_under claim; the bounded full labelled jet observer is a valid positive control stable under orientation reversal.",
        ("the serialized r3 envelope", "external trusted roots", "the bounded cyclic block category"),
        (SOURCE_PINS[9][0],), ("HJS-6", "HJS-11"),
        ("self-certification", "r1 or r2 was retroactively changed", "reflection outside the declared scope", "unlisted constructor stability")),
)


def evidence_payload():
    loaded = {}
    for path, expected in SOURCE_PINS:
        full = _root() / path
        if hashlib.sha256(full.read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 576 source pin changed")
        if path.endswith(".json"):
            loaded[path] = json.loads(full.read_text())
    kernel = loaded[SOURCE_PINS[1][0]]
    controls = loaded[SOURCE_PINS[2][0]]
    census = loaded[SOURCE_PINS[3][0]]
    tournament = loaded[SOURCE_PINS[4][0]]
    pair = loaded[SOURCE_PINS[5][0]]
    family = loaded[SOURCE_PINS[6][0]]
    gamma = loaded[SOURCE_PINS[7][0]]
    intersection = loaded[SOURCE_PINS[8][0]]
    feedback = loaded[SOURCE_PINS[9][0]]
    checks = {
        "kernel_285_checks": kernel["check_count"] == kernel["passed"] == 285 and kernel["failures"] == 0,
        "controls_pass": controls["check_count"] == controls["passed"] == 12,
        "census_counts": census["raw_ordered_objects"] == 25 and census["quotient_objects"] == 9,
        "tournament_unique": tournament["eligible_candidate_count"] == 1 and not tournament["selected_is_seeded"],
        "pair_exact": not pair["theorem"]["modules_isomorphic"] and pair["theorem"]["first_separating_order"] == 2,
        "block_reconstruction": family["checks"]["bounded_partitions_reconstruct"] and family["checks"]["no_uniform_finite_bound_unbounded_lengths"],
        "arbitrary_delay": family["family_sample_count"] == 24 and all(row["aggregate_profiles_equal"] for row in family["family_samples"]),
        "Gamma_amplifies": gamma["result"]["first_separation"] == {"original_module": "jet order 2", "full_p2_Gamma": "jet order 1", "mod2_p2_Gamma_shadow": "not separated in the complete nilpotent profile", "p3_Gamma": "jet order 0"},
        "Bockstein_essential": gamma["checks"]["two_Bockstein_data_essential"],
        "ten_adapters": intersection["adapter_count"] == 10 and len(intersection["nonreflections"]) == 13,
        "r3_positive_control": sum(row["reflects"] for row in feedback["archive"]["observers"]) == 1,
        "r3_stability_control": sum(len(row["stable_under"]) for row in feedback["archive"]["observers"]) == 1,
        "r3_closes_seam": feedback["reflection_probe"]["r2_accepts_unobligated_positive_reflection"] and feedback["reflection_probe"]["r3_rejects_unobligated_positive_reflection"],
    }
    ids = {part.id for part in PARTS}
    payload = {
        "format_version": "Coh_poly/higher-jet-sieve-theorem/v1",
        "identifier": "Coh_poly/work576-higher-jet-sieve-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem_parts": [_canonical(part) for part in PARTS],
        "theorem_part_count": len(PARTS),
        "dependencies_resolved": all(set(part.dependencies) <= ids for part in PARTS),
        "evidence_checks": checks,
        "promoted_part_ids": [part.id for part in PARTS],
        "arbitrary_Laurent_module_classification_claimed": False,
        "finite_survival_proves_equivalence": False,
        "Gamma_is_homology_theory_claimed": False,
        "pi3_computed_unconditionally": False,
        "topological_realization_constructed": False,
        "common_ontology_claimed": False,
        "self_certification_claimed": False,
        "component_v5_completed": False,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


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
    theorem_parts: int
    dependencies_resolved: bool
    evidence_checks: int
    evidence_checks_passed: int
    forbidden_extensions: int
    parts_without_boundaries: int
    arbitrary_module_classification_claimed: bool
    finite_survival_proves_equivalence: bool
    Gamma_is_homology_theory_claimed: bool
    pi3_computed_unconditionally: bool
    topological_realization_constructed: bool
    common_ontology_claimed: bool
    self_certification_claimed: bool
    component_v5_completed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    checks = payload["evidence_checks"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    boundaries = all(part.hypotheses and part.evidence and part.forbidden_extensions
                     for part in PARTS)
    validation = (
        committed, len(PARTS) == 12, payload["dependencies_resolved"],
        all(checks.values()), boundaries,
        len({part.id for part in PARTS}) == len(PARTS),
        not payload["arbitrary_Laurent_module_classification_claimed"],
        not payload["finite_survival_proves_equivalence"],
        not payload["Gamma_is_homology_theory_claimed"],
        not payload["pi3_computed_unconditionally"],
        not payload["topological_realization_constructed"],
        not payload["common_ontology_claimed"],
        not payload["self_certification_claimed"],
        not payload["component_v5_completed"],
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(PARTS), payload["dependencies_resolved"], len(checks), sum(checks.values()),
        sum(len(part.forbidden_extensions) for part in PARTS),
        sum(not (part.hypotheses and part.evidence and part.forbidden_extensions)
            for part in PARTS),
        payload["arbitrary_Laurent_module_classification_claimed"],
        payload["finite_survival_proves_equivalence"],
        payload["Gamma_is_homology_theory_claimed"],
        payload["pi3_computed_unconditionally"],
        payload["topological_realization_constructed"],
        payload["common_ontology_claimed"], payload["self_certification_claimed"],
        payload["component_v5_completed"], sum(not check for check in validation),
        "twelve-scoped-parts-promote-the-exact-derived-tower-directional-transitions-bounded-census-unseeded-delayed-pair-block-reconstruction-arbitrary-delay-family-quadratic-amplification-Bockstein-nonreflection-functor-relative-coherence-ten-lineage-adapters-and-proof-carrying-r3-reflection-with-explicit-forbidden-extensions",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.parts_without_boundaries or report.self_certification_claimed:
        raise AssertionError("Work 576 higher jet sieve theorem")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 576 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 576 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 576 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
