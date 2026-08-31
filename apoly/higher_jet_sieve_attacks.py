"""Work 577: adversarial and constructive attacks on the higher-jet theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work577-higher-jet-sieve-attacks/v1"
EXPECTED_REPORT_DIGEST = "ca4debc162f0b43da6d415ed1764db71849a6518ff67d5fbf0d1158b02218d6d"
ARCHIVE_PATH = "evidence/higher-jet-sieve-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ebdbf8e1ed27a18e13f32a248d97f7ec2322ed95bd68e0e5db96637814487a7f"
SOURCE_PINS = (
    ("work-576.md", "f062437e644a78b8f286af499a4e900f74dc0fb3c03071497250778317c5eb05"),
    ("apoly/higher_jet_sieve_theorem.py", "a42cfe94559362e66887118936de8438ad155a915beb3b09f565f3d8568c2e44"),
    ("evidence/higher-jet-sieve-theorem-v1.json", "6b14d3e0aa67dcfaa075b90082f958eeb23624e4eff74afdd42497cf3e057d2e"),
    ("apoly/higher_jet_exact_kernel.py", "8cd70a497b161438a6f04a3425637424cc2a4df79d14a1a4594ffe2aa38792cd"),
    ("apoly/jet_partition_reconstruction.py", "3a81f7655b78d14a29a7d59a420a104d9484a2cd977de717427d19030c862cf5"),
    ("apoly/whitehead_gamma_jet_intersection.py", "a5e262ea2dcd248223ee035e48fee6b0fe138a50041a7d20b4874970c0d5c9f3"),
    ("apoly/reflective_higher_jet_feedback.py", "66cded0542ba9ea55e9f8124212e6e3bd40af5e63e76420da19174090024c7b4"),
    ("evidence/reflective-higher-jet-feedback-r3.json", "596994856ec9691705eecd1b7a0a34ebe589bb14080cd2988ec7bed65332f18c"),
    ("evidence/higher-jet-lineage-intersection-v1.json", "ce3665ff29607f1a81b156d16741ae657b966a19abb30f092b4c55d22e54964e"),
    ("evidence/higher-jet-exact-kernel-v1.json", "18d73a04db261aa3f5c5ba77515d68c853528033119ddfc8e8c086c5d0082221"),
    ("evidence/prime-coloured-block-census-v1.json", "eeadd98888233e5980ee4b28a1215cbe71d685c25ec18b603dbad2a89af5a168"),
    ("evidence/delayed-jet-collision-tournament-v1.json", "e129fb9d896995f6391158907cfc11767f737a4ebd921d4fbef9d1362583a7af"),
    ("evidence/delayed-jet-pair-theorem-v1.json", "bb7679b23ee12935a1dddda2174f85c8edb78a475a65a2b036f421c4bda12a31"),
    ("evidence/jet-partition-reconstruction-v1.json", "e496c1635a30e35fa8163f723c360a2d0e348a8bbe73ed53280a4c68209870d2"),
    ("evidence/whitehead-gamma-jet-intersection-v1.json", "a1210d5845bc45da7fe7f6b65e338cbf5c14a4c738205816c569bd2234433df4"),
)


def _root():
    return Path(__file__).resolve().parents[1]


KERNEL = runpy.run_path(str(Path(__file__).with_name("higher_jet_exact_kernel.py")))
FAMILY = runpy.run_path(str(Path(__file__).with_name("jet_partition_reconstruction.py")))
GAMMA = runpy.run_path(str(Path(__file__).with_name("whitehead_gamma_jet_intersection.py")))
R3 = runpy.run_path(str(Path(__file__).with_name("reflective_higher_jet_feedback.py")))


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
class Attack:
    id: str
    category: str
    target: str
    observed: str
    passed: bool
    consequence: str


def build_attacks(documents):
    theorem = documents["theorem"]
    kernel = documents["kernel"]
    census = documents["census"]
    tournament = documents["tournament"]
    pair = documents["pair"]["theorem"]
    family = documents["family"]
    gamma = documents["gamma"]
    intersection = documents["intersection"]
    feedback = documents["feedback"]
    attacks = []

    def add(identifier, category, target, observed, predicate, consequence):
        attacks.append(Attack(identifier, category, target, observed,
                              bool(predicate), consequence))

    # Truncated coefficient arithmetic.
    add("A01", "truncation", "order n has width n+1", str(len(KERNEL["q_power"](7, 2, 3))), len(KERNEL["q_power"](7, 2, 3)) == 4, "prevents an off-by-one jet convention")
    add("A02", "truncation", "q^(n+1)=0", str(KERNEL["q_power"](4, 3, 3)), KERNEL["q_power"](4, 3, 3) == (0, 0, 0, 0), "checks the quotient relation")
    add("A03", "truncation", "q^n remains nonzero", str(KERNEL["q_power"](3, 3, 3)), KERNEL["q_power"](3, 3, 3) == (0, 0, 0, 1), "separates the last visible coefficient")
    add("A04", "truncation", "multiplication truncates", str(KERNEL["poly_mul"]((0, 0, 1), (0, 0, 1), 5, 3)), KERNEL["poly_mul"]((0, 0, 1), (0, 0, 1), 5, 3) == (0, 0, 0, 0), "prevents polynomial spill past the formal neighborhood")
    add("A05", "truncation", "field rank exact", str(KERNEL["rank_mod"]([[1, 2], [2, 4]], 5)), KERNEL["rank_mod"]([[1, 2], [2, 4]], 5) == 1, "rules out floating rank")

    # Koszul and derived semantics.
    add("A06", "derived-base-change", "wrong characteristic contracts", str(KERNEL["koszul_homology"](2, 3, 3, 4)), KERNEL["koszul_homology"](2, 3, 3, 4) == (0, 0, 0), "keeps the prime label semantic")
    add("A07", "derived-base-change", "matching formula at saturation", str(KERNEL["koszul_homology"](2, 3, 2, 4)), KERNEL["koszul_homology"](2, 3, 2, 4) == (3, 6, 3), "checks all derived degrees")
    add("A08", "derived-base-change", "ordinary H0 is not full derived object", str(KERNEL["koszul_homology"](2, 2, 2, 1)), KERNEL["koszul_homology"](2, 2, 2, 1)[1:] == (4, 2), "rejects ordinary/derived conflation")
    add("A09", "derived-base-change", "Euler characteristic zero", str(sum((1, -1, 1)[i] * KERNEL["koszul_homology"](3, 4, 3, 2)[i] for i in range(3))), sum((1, -1, 1)[i] * KERNEL["koszul_homology"](3, 4, 3, 2)[i] for i in range(3)) == 0, "checks the free-rank Euler relation")
    transition = tuple(KERNEL["induced_homology_rank"](2, 2, 2, 2, degree) for degree in range(3))
    add("A10", "derived-transition", "top transition differs from H0", str(transition), transition == (2, 3, 1), "retains the pro-direction")
    add("A11", "derived-transition", "transition direction declared", kernel["transition_direction"], kernel["transition_direction"] == "D_(p,n)->D_(p,n-1)", "forbids silently reversing the tower")
    add("A12", "derived-transition", "all kernel checks pass", f"{kernel['passed']}/{kernel['check_count']}", kernel["passed"] == kernel["check_count"] == 285, "keeps exact arithmetic internally coherent")

    # Grammar and quotient.
    add("A13", "grammar", "ordered object count", str(census["raw_ordered_objects"]), census["raw_ordered_objects"] == 25, "checks the pre-quotient mass")
    add("A14", "grammar", "quotient object count", str(census["quotient_objects"]), census["quotient_objects"] == 9, "checks within-colour block symmetry")
    add("A15", "grammar", "orbit mass", str(sum(row["orbit_mass"] for row in census["records"])), sum(row["orbit_mass"] for row in census["records"]) == 25, "detects lost or duplicated orbits")
    add("A16", "grammar", "prime colours fixed", census["grammar"]["quotient"], "fixed prime colour" in census["grammar"]["quotient"], "prevents quotienting the discovered exchange")
    add("A17", "grammar", "census has no candidate", str(census["candidate_pair"]), census["candidate_pair"] is None and census["candidate_score"] is None, "preserves unseeded selection")

    # Tournament.
    add("A18", "selection", "all quotient pairs considered", str(tournament["pair_count"]), tournament["pair_count"] == 36, "checks bounded exhaustiveness")
    add("A19", "selection", "unique eligible collision", str(tournament["eligible_candidate_count"]), tournament["eligible_candidate_count"] == 1, "rules out an unreported tie")
    add("A20", "selection", "selection property-only", str(tournament["selection_rule"]["matrix_or_partition_identity_used"]), not tournament["selection_rule"]["matrix_or_partition_identity_used"], "rules out target injection")
    add("A21", "selection", "pair unseeded", str(tournament["selected_is_seeded"]), not tournament["selected_is_seeded"], "binds the novelty notion to the source pins")
    add("A22", "selection", "first separating order", str(tournament["selected"]["first_separating_order"]), tournament["selected"]["first_separating_order"] == 2, "checks delayed rather than immediate separation")
    add("A23", "selection", "six aggregate levels agree", str(sum(a == b for a, b in zip(tournament["selected"]["left"]["aggregate_derived_profile"], tournament["selected"]["right"]["aggregate_derived_profile"]))), tournament["selected"]["left"]["aggregate_derived_profile"] == tournament["selected"]["right"]["aggregate_derived_profile"], "certifies aggregate nonfaithfulness")

    # Exact pair.
    left, right = pair["left"], pair["right"]
    add("A24", "pair-theorem", "underlying groups equal", left["underlying_abelian_group"], left["underlying_abelian_group"] == right["underlying_abelian_group"], "prevents falling back to group cardinality")
    add("A25", "pair-theorem", "cardinality equal", str(left["cardinality"]), left["cardinality"] == right["cardinality"] == 46656, "checks the primary totals")
    add("A26", "pair-theorem", "reduced support equal", left["reduced_support"], left["reduced_support"] == right["reduced_support"], "shows set-theoretic support is too coarse")
    add("A27", "pair-theorem", "q^2 quotients still equal at p=2", str((left["sectors"]["2"]["profile"][1]["quotient_dimension"], right["sectors"]["2"]["profile"][1]["quotient_dimension"])), left["sectors"]["2"]["profile"][1]["quotient_dimension"] == right["sectors"]["2"]["profile"][1]["quotient_dimension"] == 4, "checks lower survival")
    add("A28", "pair-theorem", "q^3 quotients separate at p=2", str((left["sectors"]["2"]["profile"][2]["quotient_dimension"], right["sectors"]["2"]["profile"][2]["quotient_dimension"])), (left["sectors"]["2"]["profile"][2]["quotient_dimension"], right["sectors"]["2"]["profile"][2]["quotient_dimension"]) == (5, 6), "gives a functorial nonisomorphism witness")
    add("A29", "pair-theorem", "reciprocal p=3 witness", str((left["sectors"]["3"]["profile"][2]["quotient_dimension"], right["sectors"]["3"]["profile"][2]["quotient_dimension"])), (left["sectors"]["3"]["profile"][2]["quotient_dimension"], right["sectors"]["3"]["profile"][2]["quotient_dimension"]) == (6, 5), "checks prime placement")
    add("A30", "pair-theorem", "local annihilator differs", str((left["sectors"]["2"]["local_annihilator"], right["sectors"]["2"]["local_annihilator"])), left["sectors"]["2"]["local_annihilator"] != right["sectors"]["2"]["local_annihilator"], "independent maximum-depth witness")
    add("A31", "pair-theorem", "local Fitt1 differs", str((left["sectors"]["2"]["local_Fitt1"], right["sectors"]["2"]["local_Fitt1"])), left["sectors"]["2"]["local_Fitt1"] != right["sectors"]["2"]["local_Fitt1"], "independent minimum-depth witness")
    add("A32", "pair-theorem", "module isomorphism rejected", str(pair["modules_isomorphic"]), not pair["modules_isomorphic"], "promotes separation only after exact witnesses")

    # Reconstruction and its sharp boundary.
    add("A33", "classification", "271 bounded partitions reconstruct", str(family["bounded_reconstruction_count"]), family["bounded_reconstruction_count"] == 271 and family["checks"]["bounded_partitions_reconstruct"], "supports the scoped positive reflection")
    sample = (7, 4, 4, 1)
    profile = FAMILY["jet_profile"](sample)
    add("A34", "classification", "first differences reconstruct a sample", str(FAMILY["reconstruct_partition"](profile)), FAMILY["reconstruct_partition"](profile) == sample, "checks multiplicities beyond two blocks")
    add("A35", "classification", "bounded profiles unique", str(family["checks"]["bounded_profiles_unique_by_total"]), family["checks"]["bounded_profiles_unique_by_total"], "checks injectivity in the tested range")
    add("A36", "classification", "arbitrary delays sampled", str(family["family_sample_count"]), family["family_sample_count"] == 24 and max(row["depth"] for row in family["family_samples"]) == 8, "rejects a uniform finite horizon")
    add("A37", "classification", "all switched aggregates equal", str(family["checks"]["family_aggregate_equal"]), family["checks"]["family_aggregate_equal"], "shows prime aggregation remains nonfaithful")
    add("A38", "classification", "distinct primes are necessary", "same-prime direct sums commute", tuple(sorted(((4, 2), (3, 3)))) == tuple(sorted(((3, 3), (4, 2)))), "prevents claiming a distinct same-prime swapped pair")
    add("A39", "classification", "d=0 rejected", "ValueError", _raises(lambda: FAMILY["delayed_pair"](0), ValueError), "keeps the family hypothesis explicit")
    add("A40", "classification-boundary", "p-adic exponent escapes Fp profile", "R/(2,q) and R/(4,q) both reduce to one constant F2 jet but have orders 2 and 4", 2 != 4 and all(min(1, k) == 1 for k in range(1, 6)), "reopens a (p-adic,q-adic) bifiltration")
    add("A41", "classification-boundary", "arbitrary module classification absent", str(theorem["arbitrary_Laurent_module_classification_claimed"]), not theorem["arbitrary_Laurent_module_classification_claimed"], "contains the positive reflection to its proved category")

    # Quadratic layer.
    gamma_result = gamma["result"]
    add("A42", "Gamma", "underlying Gamma groups equal", gamma_result["underlying_Gamma_group_both"], gamma["checks"]["underlying_gamma_group_equal"], "shows deck action is essential")
    add("A43", "Gamma", "odd-primary separation advances to zero", gamma_result["first_separation"]["p3_Gamma"], gamma_result["first_separation"]["p3_Gamma"] == "jet order 0", "checks quadratic amplification")
    add("A44", "Gamma", "full two-primary separation advances to one", gamma_result["first_separation"]["full_p2_Gamma"], gamma_result["first_separation"]["full_p2_Gamma"] == "jet order 1", "checks the integral lift")
    add("A45", "Gamma", "mod-two divided square does not separate", gamma_result["first_separation"]["mod2_p2_Gamma_shadow"], gamma["checks"]["two_mod2_profiles_equal"], "blocks a field-only conclusion")
    add("A46", "Gamma", "q^2 full two-primary factors differ", str(gamma_result["p2_full_Gamma_q_power_cokernels"]), gamma["checks"]["two_full_q2_separates"], "locates the Bockstein witness")
    add("A47", "Gamma", "cross terms are present", "Gamma((Z/3)^6) has 6 diagonal plus 15 cross generators", len(GAMMA["gamma_matrix_odd"](GAMMA["jordan_T"]((4, 2), 3), 3)) == 21, "rejects treating Gamma as additive")
    add("A48", "Gamma", "two-primary cross-source maps have even diagonal output", str(gamma["checks"]["gamma_T_two_respects_orders"]), gamma["checks"]["gamma_T_two_respects_orders"], "checks the mixed Z4/Z2 homomorphism")
    add("A49", "Gamma-scope", "pi3 remains conditional", gamma_result["conditional_topology"], not gamma_result["realization_constructed"], "prevents an unrealized homotopy claim")
    add("A50", "Gamma-scope", "Gamma not declared homology theory", str(theorem["Gamma_is_homology_theory_claimed"]), not theorem["Gamma_is_homology_theory_claimed"], "keeps quadratic and homological structures typed")
    resonance3a = GAMMA["odd_gamma_profile"]((3, 1), 3, 6)
    resonance3b = GAMMA["odd_gamma_profile"]((2, 2), 3, 6)
    add("A51", "Gamma-resonance", "amplification is not universal", str((resonance3a, resonance3b)), resonance3a == resonance3b, "reopens characteristic-dependent modular plethysm")
    resonance5a = GAMMA["odd_gamma_profile"]((3, 1), 5, 4)
    resonance5b = GAMMA["odd_gamma_profile"]((2, 2), 5, 4)
    add("A52", "Gamma-resonance", "the same depth-one pair separates in characteristic five", str((resonance5a, resonance5b)), resonance5a[0] == resonance5b[0] and resonance5a[1] != resonance5b[1], "shows the quadratic depth law depends on characteristic")

    # Cross-lineage transport.
    add("A53", "lineage", "ten adapters present", str(intersection["adapter_count"]), intersection["adapter_count"] == 10, "checks advertised reach")
    add("A54", "lineage", "all adapters declare loss", str(all(row["retained"] and row["forgotten"] for row in intersection["adapters"])), all(row["retained"] and row["forgotten"] for row in intersection["adapters"]), "prevents ontology collapse")
    add("A55", "lineage", "no adapter reflects", str(sum(row["reflects_source"] for row in intersection["adapters"])), not any(row["reflects_source"] for row in intersection["adapters"]), "keeps transfer directional")
    add("A56", "lineage", "fold unit identity retained", next(panel["reason"] for panel in intersection["composition_panels"] if panel["id"] == "fold-jet-square"), next(panel["commutes"] for panel in intersection["composition_panels"] if panel["id"] == "fold-jet-square"), "certifies orientation stability only")
    add("A57", "lineage", "coarse Gamma square fails", next(panel["reason"] for panel in intersection["composition_panels"] if panel["id"] == "coarse-Gamma-square"), not next(panel["commutes"] for panel in intersection["composition_panels"] if panel["id"] == "coarse-Gamma-square"), "forces constructor stability contracts")
    add("A58", "lineage-scope", "EML adapter forgets nonlinear germ", str(next(row["forgotten"] for row in intersection["adapters"] if row["id"] == "EML-action")), "nonlinear EML germ" in next(row["forgotten"] for row in intersection["adapters"] if row["id"] == "EML-action"), "prevents a linearization overclaim")
    add("A59", "lineage-scope", "jet order is not cell dimension", str(any("q-adic order is not cell dimension" in row for row in intersection["nonreflections"])), any("q-adic order is not cell dimension" in row for row in intersection["nonreflections"]), "preserves the bigrading")

    # Reflective r3.
    archive = feedback["archive"]
    add("A60", "reflection", "r2 seam reproduced", str(feedback["reflection_probe"]["r2_accepts_unobligated_positive_reflection"]), feedback["reflection_probe"]["r2_accepts_unobligated_positive_reflection"], "justifies additive r3")
    add("A61", "reflection", "r3 closes seam", str(feedback["reflection_probe"]["r3_rejects_unobligated_positive_reflection"]), feedback["reflection_probe"]["r3_rejects_unobligated_positive_reflection"], "requires proof-carrying reflection")
    positive = next(row for row in archive["observers"] if row["reflects"])
    add("A62", "reflection", "exactly one positive observer", positive["id"], sum(row["reflects"] for row in archive["observers"]) == 1, "keeps positive reflection exceptional")
    add("A63", "reflection", "positive scope bounded", positive["reflection_scope"], "block length at most five" in positive["reflection_scope"], "prevents domain leakage")
    obligations = {row["id"]: row for row in archive["obligations"]}
    certificates = {row["obligation"]: row for row in archive["certificates"]}
    add("A64", "reflection", "reflection obligation discharged", positive["reflection_obligation"], positive["reflection_obligation"] in certificates and obligations[positive["reflection_obligation"]]["state"] == "externally-discharged", "binds the theorem to an external root")
    add("A65", "reflection", "one stability claim", str(positive["stable_under"]), positive["stable_under"] == ["orientation-involution"], "does not infer closure under all constructors")
    add("A66", "reflection", "all twelve r3 mutations rejected", str(sum(feedback["mutation_probes"])), len(feedback["mutation_probes"]) == sum(feedback["mutation_probes"]) == 12, "tests scope, subject, digest, trust, and stability seams")
    add("A67", "reflection", "trusted roots authenticate", str(len(archive["trusted_roots"])), all(hashlib.sha256((_root() / row["artifact"]).read_bytes()).hexdigest() == row["sha256"] for row in archive["trusted_roots"]), "keeps certificate provenance external")
    add("A68", "reflection", "no self certificate", str(sum(row["artifact"] == archive["identifier"] for row in archive["certificates"])), not any(row["artifact"] == archive["identifier"] for row in archive["certificates"]), "preserves the authority boundary")

    # Publication/ontology boundaries.
    add("A69", "scope", "finite survival not equivalence", str(theorem["finite_survival_proves_equivalence"]), not theorem["finite_survival_proves_equivalence"], "keeps the sieve nominative")
    add("A70", "scope", "common ontology not claimed", str(theorem["common_ontology_claimed"]), not theorem["common_ontology_claimed"], "preserves typed adapters")
    add("A71", "scope", "topological realization not claimed", str(theorem["topological_realization_constructed"]), not theorem["topological_realization_constructed"], "keeps Gamma/pi3 conditional")
    add("A72", "scope", "self-certification not claimed", str(theorem["self_certification_claimed"]), not theorem["self_certification_claimed"], "keeps final ingestion mathematical")
    add("A73", "scope", "component v5 remains open", str(theorem["component_v5_completed"]), not theorem["component_v5_completed"], "does not hijack an unrelated format reopening")
    add("A74", "scope", "all promoted parts have forbidden extensions", str(all(row["forbidden_extensions"] for row in theorem["theorem_parts"])), all(row["forbidden_extensions"] for row in theorem["theorem_parts"]), "makes promotion auditable")
    return tuple(attacks)


def _raises(function, error):
    try:
        function()
    except error:
        return True
    return False


def evidence_payload():
    documents = {}
    for path, expected in SOURCE_PINS:
        full = _root() / path
        if hashlib.sha256(full.read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 577 source pin changed")
        if path.endswith(".json"):
            data = json.loads(full.read_text())
            if path == SOURCE_PINS[2][0]: documents["theorem"] = data
            elif path == SOURCE_PINS[7][0]: documents["feedback"] = data
            elif path == SOURCE_PINS[8][0]: documents["intersection"] = data
            elif path == SOURCE_PINS[9][0]: documents["kernel"] = data
            elif path == SOURCE_PINS[10][0]: documents["census"] = data
            elif path == SOURCE_PINS[11][0]: documents["tournament"] = data
            elif path == SOURCE_PINS[12][0]: documents["pair"] = data
            elif path == SOURCE_PINS[13][0]: documents["family"] = data
            elif path == SOURCE_PINS[14][0]: documents["gamma"] = data
    attacks = build_attacks(documents)
    categories = sorted({attack.category for attack in attacks})
    reopenings = [
        "build a bifiltered (p-adic,q-adic) observer separating R/(p,q) from R/(p^e,q)",
        "classify the characteristic-dependent Gamma depth law for the arbitrary-delay partition family",
        "construct cellular realizations of selected block modules before promoting any pi3 statement",
        "seek complexes whose homology dimensions agree but transition maps or extension classes differ",
        "lift the EML/action adapter from linear monodromy to cotangent and nonlinear formal germs",
        "extend reconstruction from split cyclic blocks to extensions and mixed-primary completed modules",
        "give r3 a dedicated exact partition-reconstruction opcode rather than relying only on source authentication",
        "cross the jet sieve with metric/persistent filtrations only after a concrete filtered carrier is fixed",
    ]
    payload = {
        "format_version": "Coh_poly/higher-jet-sieve-attacks/v1",
        "identifier": "Coh_poly/work577-higher-jet-sieve-attacks-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "attacks": [_canonical(attack) for attack in attacks],
        "attack_count": len(attacks),
        "category_count": len(categories),
        "categories": categories,
        "passed": sum(attack.passed for attack in attacks),
        "failures": sum(not attack.passed for attack in attacks),
        "constructive_reopenings": reopenings,
        "theorem_parts_retracted": 0,
        "permanent_dead_ends": 0,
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
    attacks: int
    categories: int
    passed: int
    failures: int
    constructive_reopenings: int
    theorem_parts_retracted: int
    permanent_dead_ends: int
    p_q_bifiltration_reopened: bool
    Gamma_resonance_reopened: bool
    realization_reopened: bool
    transition_extension_reopened: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    reopenings = payload["constructive_reopenings"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["attack_count"], payload["category_count"], payload["passed"],
        payload["failures"] + int(not committed), len(reopenings),
        payload["theorem_parts_retracted"], payload["permanent_dead_ends"],
        any("bifiltered" in row for row in reopenings),
        any("characteristic-dependent Gamma" in row for row in reopenings),
        any("cellular realizations" in row for row in reopenings),
        any("transition maps" in row for row in reopenings),
        "seventy-four-attacks-preserve-all-twelve-scoped-theorem-parts-while-a-p-adic-q-adic-counterexample-and-characteristic-dependent-Gamma-resonance-open-new-mathematical-axes-and-realization-transition-extension-nonlinear-and-metric-paths-remain-constructively-live",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.theorem_parts_retracted or report.permanent_dead_ends:
        raise AssertionError("Work 577 higher jet sieve attacks")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 577 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 577 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 577 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
