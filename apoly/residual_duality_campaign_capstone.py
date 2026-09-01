"""Work 656: read-only seal for Theory/Ledger/Atlas 45.

The capstone checks hashes and publication contracts.  It imports no campaign
module, invokes no subprocess or network, and performs no historical replay.
Frozen evidence is consumed as evidence rather than regenerated.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work656-residual-duality-campaign-capstone/v1"
ARCHIVE_PATH = "evidence/residual-duality-campaign-capstone-v1.json"
EXPECTED_REPORT_DIGEST = "8eda8872767b3131a4a8d115d101511dba2b9cd305b00d356b2334af21eebef7"

CHARTER_SOURCE = (
    ("apoly/residual_groupoid_duality_charter.py", "889902f9ba36219f7cd0c4f3007e4a2c40d1eb7e35777212ab278235ba31273b"),
)

FROZEN_EVIDENCE = (
    ("evidence/residual-groupoid-probe-grammar-v1.json", "759bad45182a94f78b2353cf19329ad0070e5b9fbbf5396bd1a1f00368d7d637"),
    ("evidence/integral-ETP-bockstein-v1.json", "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"),
    ("evidence/XA-affine-envelope-v1.json", "f57a67f0b210f95db9156ea868afd72a603df10e4b58fd19aadcb4c6d2e1b809"),
    ("evidence/discriminant-duality-v1.json", "2d967147c2e467ad0ecb73ccdc357ffbafe038cc6a8e365fef5aefa0994a4fe8"),
    ("evidence/intrinsic-quadratic-characters-v1.json", "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"),
    ("evidence/algebraic-inertia-cotangent-v1.json", "328c517e1afac03e6e6120a8ad3ccf129f32a38916fc1472a0046900a6c71270"),
    ("evidence/arithmetic-Gram-reflection-v1.json", "d755730bfe681b1dcf068af2e50c14182dc6f4deadd02959315852fe5f92f5e0"),
    ("evidence/profinite-cylinder-integration-v1.json", "046f3c30f596788a97c63138016d2308ec051b1827175ea4edc139f26826e3a6"),
    ("evidence/intrinsic-transfer-traces-v1.json", "4659143a6fe09330985d67694df059001832f95b89234c100fa09cfaa5d5c659"),
    ("evidence/residual-duality-census-v1.json", "e7d4e1aca617dc09397eef66b249af7bcaaab651c2ee550798af3cb99640bba0"),
    ("evidence/residual-duality-tournament-v1.json", "b891b4b3b6b9c0609574691eb4f24fefe606ee80c2b9678c4e3a1975c4e867d8"),
    ("evidence/residual-duality-adapters-r8.json", "041a55a38312af75e3baa230a47133753fe77699ba86af57e25e2e759dfec4d1"),
    ("evidence/residual-duality-theorem-v1.json", "75b6785d1812dd83c8999f58ccceb9a936810f36b27d4ac1a758b432eb8de07b"),
    ("evidence/residual-duality-attacks-v1.json", "d382c0479b7437ba031c8d467c2b2f09bd42ff501da84536ad043373ba83414e"),
    ("evidence/residual-duality-cleanroom-v1.json", "83b7b84e16fa4584c26a3c6098acc94632261c385a40d33d7e524a2655bdf898"),
)

REVIEW_SOURCES = (
    ("apoly/residual_groupoid_probe_grammar.py", "07f3d3a79a0cfd58c838c5b97323f3e7f81774920ded05e78d8e9e52fc67fe4d"),
    ("apoly/integral_ETP_bockstein.py", "8a59ca2327e67781031a9004485f74e0b48c7dc3fdee903fb09cb7c3fe447a66"),
    ("apoly/XA_affine_envelope.py", "23cf7279c64119a98c3e2b6548834ab2081e65f541e79ac4dd4044d06c7e0208"),
    ("apoly/discriminant_duality.py", "211af0b15e5d3ff445e500126adf48b33315fbdfb89c425f8fa370cee6adc182"),
    ("apoly/intrinsic_quadratic_characters.py", "9e0d93d764a7cdb8d69e0476a761964e01932e192659d64be33c0dc3f8aa71e8"),
    ("apoly/algebraic_inertia_cotangent.py", "8e442e82aa7d3a3ebd79387b3bbe2523eae71b5bc7e41fc6f6edee037cee12f3"),
    ("apoly/arithmetic_Gram_reflection.py", "b5e85c61f76a79f216f4120c5ac7275521951289fbefe74be1a755a5304d5df2"),
    ("apoly/profinite_cylinder_integration.py", "ecd22fe132c709b4cc40920e4941edd0b0575f9cb20ab8fbc3afefe735596f99"),
    ("apoly/intrinsic_transfer_traces.py", "c65fbdb4904ca2b827aa6f7e72a584cbe8b3cb9d59fd17c46219c71800490149"),
    ("apoly/residual_duality_census.py", "d3977fa711fb784a80ee033b9a2d780c492c5e54ee60a8a07e4ce87f69918584"),
    ("apoly/residual_duality_tournament.py", "b8682908c3db86b4cc243b3b768ea1949bc3217aa83b7ba98f5d52a42e373e36"),
    ("apoly/residual_duality_adapters_r8.py", "a8f4eac81cfe7a9a93c002bd11cfcbd574d5285491c7f85e39ba07d7aa4ae19f"),
    ("apoly/residual_duality_theorem.py", "c015a6511252954d917116b5163f2c741575eff15b2b1f86ad6d8295db05a97f"),
    ("apoly/residual_duality_attacks.py", "d469e859fbc5bdbef9298bb0228de5c107e541b62d7a85b324f39042a74365b9"),
    ("apoly/residual_duality_cleanroom.py", "e4459212105c453555a7225abb3c26b6d1c5e44b1da937a1851c096162673ec8"),
)

PUBLICATIONS = (
    ("theory-45.md", "edc441236ec02528690630f99728d68948d2101c9a0dc7baa5ac2184e725071e"),
    ("theorem-ledger-45.json", "855aaa7ff4d6ac59c92dfdf70ce41969670abe7e415717c2672475a171118ea5"),
    ("residual-groupoid-duality-atlas.md", "586572e861385f43ae7dc8d639c492cbe9fceb0b4886a3b67cd63c06da325589"),
    ("work-656.md", "62f51e60f67d9f82ce96147f13280cbc25e8dca0408583c80e7f1182b74c5b53"),
)

PREDECESSOR_PUBLICATIONS = (
    ("theory-44.md", "d628505466de1751f0a24a7326345129c346c7e0245d93f77efaa37825a027e5"),
    ("theorem-ledger-44.json", "78945ceda03593e3c170da428a5b042a09f4a3becdcd31474227325717d4fd55"),
    ("secondary-fibre-atlas.md", "b365b5bdfd1b99b0b6709487a4937fbc329aafa5541cd7c2323aa6192f29f557"),
)

LIVING_DOCUMENTS = (
    ("typed-complex.md", "9434487cb1af35bf4a8979aa119eab2e6a1e1fae5efca9860d0df2888b9a2480"),
    ("operation-fold-geometry.md", "208abc5fac981688f11f42143ec13279eb01399ed88e16a50b55a256a1343a40"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def sha(path: str) -> str:
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def load(path: str):
    return json.loads((root() / path).read_text())


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def hashes_exact(rows) -> bool:
    return all(sha(path) == expected for path, expected in rows)


def stdlib_only(path: str) -> bool:
    allowed = {"__future__", "argparse", "ast", "cmath", "collections", "dataclasses", "fractions", "hashlib", "itertools", "json", "math", "pathlib"}
    tree = ast.parse((root() / path).read_text())
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append((node.module or "").split(".")[0])
    return set(imports) <= allowed


def ledger_contract():
    ledger = load("theorem-ledger-45.json")
    records = ledger["records"]
    ids = [row["id"] for row in records]
    known = set(ids)
    predecessor = ledger.get("predecessor")
    visited = set()
    while predecessor and predecessor not in visited:
        visited.add(predecessor)
        prior = load(predecessor)
        known.update(row["id"] for row in prior["records"])
        predecessor = prior.get("predecessor")
    dependencies = all(dependency in known for row in records for dependency in row["dependencies"])
    artifacts = all((root() / artifact).exists() for row in records for artifact in row["artifacts"])
    return ledger, ids, dependencies, artifacts


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    charter_exact: bool
    frozen_evidence_count: int
    frozen_evidence_exact: bool
    evidence_contracts_exact: bool
    review_source_count: int
    review_sources_exact: bool
    publications_exact: bool
    predecessor_exact: bool
    living_documents_exact: bool
    ledger_schema: int
    ledger_records: int
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    groupoid_actions: int
    integral_ETP_complexes: int
    coefficient_records: int
    nonzero_Bocksteins: int
    torsion_H2_complexes: int
    XA_panels: int
    XA_relative_splits: int
    lattice_panels: int
    discriminant_elements: int
    quadratic_character_panels: int
    algebraic_panels: int
    tame_panels: int
    wild_panels: int
    arithmetic_matrices: int
    split_Gram_fibres: int
    primitive_rigid_matrices: int
    profinite_bonds: int
    profinite_characters: int
    transfer_traces: int
    tower_intertwiners: int
    quadratic_transfers: int
    candidate_free_families: int
    candidate_free_records: int
    property_qualifiers: int
    r8_subjects: int
    r8_constructors: int
    r8_external_constructors: int
    r8_candidate_constructors: int
    r8_promotions: int
    r8_routes: int
    r8_candidate_routes: int
    hostile_mutations_rejected: int
    theorem_parts: int
    forbidden_extensions: int
    attacks_passed: int
    cleanroom_checks: int
    cleanroom_literals: int
    cleanroom_stdlib_only: bool
    campaign_imports: int
    old_work_replays: int
    anchor_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    evidence = [load(path) for path, _ in FROZEN_EVIDENCE]
    (groupoid, etp, xa, lattice, weight, algebraic, arithmetic, profinite,
     transfer, census, tournament, r8, theorem, attacks, clean) = evidence
    ledger, ids, dependencies, artifacts = ledger_contract()
    contracts = all(row["failures"] == 0 and row["passed"] == row["check_count"] for row in evidence)
    archive = r8["archive"]
    routes = archive["search_contract"]["routes"]
    constructors = archive["new_constructors"]
    candidate_free = (
        census["exclusions"]["candidate"] is None
        and census["exclusions"]["score"] is None
        and census["exclusions"]["target_property"] is None
        and census["exclusions"]["cross_family_filter"] is None
        and not census["exclusions"]["property_selected_records"]
    )
    theory_text = (root() / "theory-45.md").read_text()
    atlas_text = (root() / "residual-groupoid-duality-atlas.md").read_text()
    typed_text = (root() / "typed-complex.md").read_text()
    fold_text = (root() / "operation-fold-geometry.md").read_text()
    work_text = (root() / "work-656.md").read_text()
    anchors = (
        "The two-key transfer theorem" in theory_text,
        "Absolute and relative" in theory_text,
        "Algebraic inertia becomes ramification" in theory_text,
        "Conditional arithmetic reflection" in theory_text,
        "Property intersection" in atlas_text,
        "Reflective r8 panel" in atlas_text,
        "Post–Work-656 intrinsic structure on residual complexes" in typed_text,
        "Post–Work-656 folds with action, measure, and transfer" in fold_text,
        "Theory 45 publication and campaign seal" in work_text,
        "Freeze evidence, not ontology" in work_text,
    )
    attack_passes = sum(bool(row["passed"]) for row in attacks["attacks"])
    checks = (
        hashes_exact(CHARTER_SOURCE),
        hashes_exact(FROZEN_EVIDENCE),
        contracts,
        hashes_exact(REVIEW_SOURCES),
        hashes_exact(PUBLICATIONS),
        hashes_exact(PREDECESSOR_PUBLICATIONS),
        hashes_exact(LIVING_DOCUMENTS),
        ledger["schema_version"] == 45,
        len(ids) == 28,
        len(ids) == len(set(ids)),
        dependencies,
        artifacts,
        groupoid["summary"]["actions"] == 546,
        (etp["summary"]["integral_complexes"], etp["summary"]["coefficient_records"], etp["summary"]["nonzero_Bockstein_records"], etp["summary"]["torsion_H2_complexes"]) == (1226, 13486, 1440, 592),
        (xa["summary"]["records"], xa["summary"]["same_order_split_records"]) == (135, 91),
        (lattice["summary"]["lattices"], lattice["summary"]["discriminant_elements"]) == (120, 2726),
        weight["summary"]["flat_Fourier_panels"] == weight["summary"]["canonical_nonconstant_weights"] == 120,
        (algebraic["summary"]["quotient_laboratories"], algebraic["summary"]["tame_records"], algebraic["summary"]["wild_records"]) == (112, 82, 30),
        (arithmetic["summary"]["matrices"], arithmetic["partition_summary"]["Gram"]["split_fibres"], arithmetic["summary"]["primitive_rigid_matrices"]) == (15024, 34, 1920),
        (profinite["summary"]["bonding_maps"], profinite["summary"]["continuous_finite_characters"]) == (20, 425),
        (transfer["summary"]["trace_powers"], transfer["summary"]["tower_intertwiners"], transfer["summary"]["quadratic_transfer_operators"]) == (88, 8, 120),
        candidate_free and len(census["manifest"]) == 13 and sum(row["count"] for row in census["manifest"]) == 31430,
        tournament["qualifiers"] == ["discriminant-quadratic-transfer", "profinite-character-transfer"],
        (len(archive["subjects"]), archive["inherited_constructor_count"] + len(constructors)) == (33, 39),
        (sum(row["status"] == "externally-discharged" for row in constructors), sum(row["status"] == "candidate-only" for row in constructors), len(archive["promotions"])) == (15, 6, 13),
        (len(routes), sum(row["contains_candidate"] for row in routes)) == (257, 151),
        sum(bool(row) for row in r8["mutation_results"]) == 32,
        (len(theorem["theorem_parts"]), len(theorem["forbidden_extensions"])) == (24, 24),
        len(attacks["attacks"]) == attack_passes == 144,
        clean["check_count"] == clean["passed"] == 42 and clean["reconstruction"]["literal_total"] == 31430,
        stdlib_only("apoly/residual_duality_cleanroom.py"),
        not clean["method"]["campaign_modules_imported"] and not clean["method"]["campaign_builders_executed"],
        not clean["method"]["historical_works_replayed"] and not attacks["historical_replay_performed"],
        all(anchors),
    )
    return seal(Report(
        identifier=IDENTIFIER,
        charter_exact=checks[0],
        frozen_evidence_count=len(FROZEN_EVIDENCE),
        frozen_evidence_exact=checks[1],
        evidence_contracts_exact=checks[2],
        review_source_count=len(REVIEW_SOURCES),
        review_sources_exact=checks[3],
        publications_exact=checks[4],
        predecessor_exact=checks[5],
        living_documents_exact=checks[6],
        ledger_schema=ledger["schema_version"],
        ledger_records=len(ids),
        ledger_ids_unique=checks[9],
        ledger_dependencies_resolve=dependencies,
        ledger_artifacts_exist=artifacts,
        groupoid_actions=groupoid["summary"]["actions"],
        integral_ETP_complexes=etp["summary"]["integral_complexes"],
        coefficient_records=etp["summary"]["coefficient_records"],
        nonzero_Bocksteins=etp["summary"]["nonzero_Bockstein_records"],
        torsion_H2_complexes=etp["summary"]["torsion_H2_complexes"],
        XA_panels=xa["summary"]["records"],
        XA_relative_splits=xa["summary"]["same_order_split_records"],
        lattice_panels=lattice["summary"]["lattices"],
        discriminant_elements=lattice["summary"]["discriminant_elements"],
        quadratic_character_panels=weight["summary"]["flat_Fourier_panels"],
        algebraic_panels=algebraic["summary"]["quotient_laboratories"],
        tame_panels=algebraic["summary"]["tame_records"],
        wild_panels=algebraic["summary"]["wild_records"],
        arithmetic_matrices=arithmetic["summary"]["matrices"],
        split_Gram_fibres=arithmetic["partition_summary"]["Gram"]["split_fibres"],
        primitive_rigid_matrices=arithmetic["summary"]["primitive_rigid_matrices"],
        profinite_bonds=profinite["summary"]["bonding_maps"],
        profinite_characters=profinite["summary"]["continuous_finite_characters"],
        transfer_traces=transfer["summary"]["trace_powers"],
        tower_intertwiners=transfer["summary"]["tower_intertwiners"],
        quadratic_transfers=transfer["summary"]["quadratic_transfer_operators"],
        candidate_free_families=len(census["manifest"]),
        candidate_free_records=sum(row["count"] for row in census["manifest"]),
        property_qualifiers=len(tournament["qualifiers"]),
        r8_subjects=len(archive["subjects"]),
        r8_constructors=archive["inherited_constructor_count"] + len(constructors),
        r8_external_constructors=sum(row["status"] == "externally-discharged" for row in constructors),
        r8_candidate_constructors=sum(row["status"] == "candidate-only" for row in constructors),
        r8_promotions=len(archive["promotions"]),
        r8_routes=len(routes),
        r8_candidate_routes=sum(row["contains_candidate"] for row in routes),
        hostile_mutations_rejected=sum(bool(row) for row in r8["mutation_results"]),
        theorem_parts=len(theorem["theorem_parts"]),
        forbidden_extensions=len(theorem["forbidden_extensions"]),
        attacks_passed=attack_passes,
        cleanroom_checks=clean["passed"],
        cleanroom_literals=clean["reconstruction"]["literal_total"],
        cleanroom_stdlib_only=checks[30],
        campaign_imports=len(clean["method"]["campaign_modules_imported"]),
        old_work_replays=len(clean["method"]["historical_works_replayed"]),
        anchor_failures=sum(not value for value in anchors),
        failures=sum(not value for value in checks),
        conclusion="Theory-Ledger-and-Atlas-45-seal-a-two-key-residual-structure-ladder-joining-integral-ETP-relative-XA-discriminant-actions-cotangent-ramification-arithmetic-reflection-profinite-measure-and-transfer-without-making-any-adapter-automatic",
        digest="",
    ))


def archive_bytes(report) -> bytes:
    return (json.dumps(canonical(report), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
    report = build_report()
    (root() / ARCHIVE_PATH).write_bytes(archive_bytes(report))


def self_check(freeze=True, check_committed=True):
    report = build_report()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == archive_bytes(report))
    checks = (
        report.failures == 0 and committed,
        report.frozen_evidence_count == report.review_source_count == 15,
        report.ledger_schema == 45 and report.ledger_records == 28,
        (report.groupoid_actions, report.integral_ETP_complexes, report.coefficient_records) == (546, 1226, 13486),
        (report.nonzero_Bocksteins, report.torsion_H2_complexes, report.XA_panels, report.XA_relative_splits) == (1440, 592, 135, 91),
        (report.lattice_panels, report.discriminant_elements, report.quadratic_character_panels) == (120, 2726, 120),
        (report.algebraic_panels, report.tame_panels, report.wild_panels) == (112, 82, 30),
        (report.arithmetic_matrices, report.split_Gram_fibres, report.primitive_rigid_matrices) == (15024, 34, 1920),
        (report.profinite_bonds, report.profinite_characters, report.transfer_traces, report.tower_intertwiners, report.quadratic_transfers) == (20, 425, 88, 8, 120),
        (report.candidate_free_families, report.candidate_free_records, report.property_qualifiers) == (13, 31430, 2),
        (report.r8_subjects, report.r8_constructors, report.r8_external_constructors, report.r8_candidate_constructors, report.r8_promotions) == (33, 39, 15, 6, 13),
        (report.r8_routes, report.r8_candidate_routes, report.hostile_mutations_rejected) == (257, 151, 32),
        (report.theorem_parts, report.forbidden_extensions, report.attacks_passed) == (24, 24, 144),
        report.cleanroom_checks == 42 and report.cleanroom_literals == 31430,
        report.cleanroom_stdlib_only and report.campaign_imports == report.old_work_replays == report.anchor_failures == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 656 residual duality campaign capstone")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
