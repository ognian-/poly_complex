"""Work 596: read-only seal for Theory/Ledger/Atlas 41.

The seal reads the campaign's frozen evidence and independent reconstruction.
It deliberately does not replay old work, invoke git, import campaign modules,
or rerun a search.  Earlier evidence is trusted as evidence; this file checks
that the promoted synthesis still says exactly what that evidence supports.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import sys


IDENTIFIER = "Coh_poly/work596-bifiltered-quadratic-realization-capstone/v1"
EXPECTED_REPORT_DIGEST = "7254f2ef62f14310154e740c6f17da589411b44917cf5533788f087074eb40f7"


FROZEN_EVIDENCE = (
    ("evidence/bifiltered-derived-kernel-v1.json", "48fbe59aa050b20bcb8a201ebef760a9fd1e90d3ebdf1072f8cd33252702e25d"),
    ("evidence/bifiltered-marginal-controls-v1.json", "93198f2ad650917ffb4882a531f6b769cd34b93182ed5c55e0825f442ec62a0d"),
    ("evidence/rectangular-bifiltration-census-v1.json", "a1679e6381a7dbcace69160699d885905679ea3f7824b9d610c5aa534bca4113"),
    ("evidence/mixed-coupling-tournament-v1.json", "9818a6a1cc990e2181c5a846547ee92f7016cc876d23628ea5b7ca7aaed13885"),
    ("evidence/mixed-coupling-theorem-v1.json", "70ca98ab4750872426115d9cbda8e994204eb611a7a51a6abbf97ffa1c625875"),
    ("evidence/bifiltered-mobius-reconstruction-v1.json", "e248e1913efa6502f65b947e56c178e4ecefdbc3c2102e5a651ffe6bfcacd94a"),
    ("evidence/square-zero-extension-census-v1.json", "1d353d46eb6ed452588dd2693c9691d25f98c2b30852d0c168c4c12294cbf55e"),
    ("evidence/normalized-extension-theorem-v1.json", "a118f2209e35a68df6862dee1f3ab27e49315e2f3dd73300a67a6f8cc56dbb93"),
    ("evidence/quadratic-resonance-v1.json", "5a79a5cb5bd19d8e1e56fc45f2f7635cf3196cd09631563c4d1e5acffc2aacf2"),
    ("evidence/cellular-extension-realization-v1.json", "3821ef48f981958476b5598312b7ea7dc09d9d06ce3021813b030f4086b491a9"),
    ("evidence/bifiltered-realization-lineage-intersection-v1.json", "3f86807987ddbfcf7073127686906a3f0dc090309e4bd23825328d8faaba1cf1"),
    ("evidence/reflective-realization-r4.json", "18a03fa73a85c30e1e44c2b71572e9da1dd4ab9aa79da4e9b562741a215edcaa"),
    ("evidence/bifiltered-quadratic-realization-theorem-v1.json", "f46a128562c3b678f979af749936d68e580722398b0489b5688b1a9dc5bd2b21"),
    ("evidence/bifiltered-quadratic-realization-attacks-v1.json", "4003cee6a3eac9ebf8b17960d279022bf3e314ab66caa5703a4942a078ece130"),
    ("evidence/bifiltered-quadratic-realization-cleanroom-v1.json", "24f7b095f104d4cb4d458a0ea0b95fdcb76f1e4f3b22d098167e0dd083dbdffd"),
)

REVIEW_SOURCES = (
    ("apoly/bifiltered_quadratic_realization_theorem.py", "38717b6b7abcb2d0161e3cc88b8a8cf6db79f710cf3a8c96ec3af6ad2fe9d407"),
    ("apoly/bifiltered_quadratic_realization_attacks.py", "fa1c33706d6cc85e0fed839ef25b71cf05a2a31cee0a4ff5e3a0b83b4585312c"),
    ("apoly/bifiltered_quadratic_realization_cleanroom.py", "6197805549d0061a51e3cd2f7c5cba63ffa7a6dc199037d065fbebb8ea140c29"),
)

PUBLICATIONS = (
    ("theory-41.md", "e11592265772bf096f38d85a6efb8e5f5d7787d639ab577326097acfb9e0aacb"),
    ("theorem-ledger-41.json", "5cffb480f1c2a10b74f30beda29023d5815732c4848953d567da323c92152b80"),
    ("bifiltered-quadratic-realization-atlas.md", "b35e8afd84f1d29d9e905cc94fa6c62f47cb1a1a2d0494ff5be8ffe2832c2804"),
    ("work-596.md", "a1bddd689f8dd66a400c6bce03953d029cdb2744cf0bf99f669d2b5122f25702"),
)

PREDECESSOR_PUBLICATIONS = (
    ("theory-40.md", "12752b1be82da0f51657994e70446b2e13dc81b73a433703a23b8baec274ea78"),
    ("theorem-ledger-40.json", "7d7ffcddd27f7ae6aa135d735ec0c5117390b5acf70076f34ec31f00eb8544e3"),
    ("composable-adapter-atlas.md", "0ddee98b0417b0bd78d2a06c5b01075f9f5b3edbb8bf93be5ca7843d464c5be0"),
)

LIVING_DOCUMENTS = (
    ("typed-complex.md", "545fdd6f73cb400be20e73970c7c0deb4e2769a2aafd1c16fb33e2956c023341"),
    ("operation-fold-geometry.md", "15d51533c228ff2c67edbe54ca507e91404194ae9fd60db5f23cb48d8ffff88e"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha(relative: str) -> str:
    return hashlib.sha256((_root() / relative).read_bytes()).hexdigest()


def _load(relative: str):
    return json.loads((_root() / relative).read_text())


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value) -> str:
    payload = json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _hashes_exact(rows) -> bool:
    return all(_sha(path) == digest for path, digest in rows)


def _stdlib_only(relative: str):
    allowed = {
        "__future__", "dataclasses", "hashlib", "itertools", "json",
        "pathlib", "sys",
    }
    tree = ast.parse((_root() / relative).read_text())
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append((node.module or "").split(".")[0])
    return all(name in allowed for name in imports), tuple(imports)


def _ledger_contract():
    ledger = _load("theorem-ledger-41.json")
    records = ledger["records"]
    ids = tuple(row["id"] for row in records)
    known = set(ids)
    predecessor = ledger.get("predecessor")
    seen = set()
    while predecessor and predecessor not in seen:
        seen.add(predecessor)
        earlier = _load(predecessor)
        known.update(row["id"] for row in earlier["records"])
        predecessor = earlier.get("predecessor")
    dependencies = all(
        dependency in known
        for row in records
        for dependency in row["dependencies"]
    )
    artifacts = all(
        (_root() / artifact).exists()
        for row in records
        for artifact in row["artifacts"]
    )
    return ledger, ids, dependencies, artifacts


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    frozen_evidence_count: int
    frozen_evidence_exact: bool
    review_sources_exact: bool
    publications_exact: bool
    predecessor_publications_exact: bool
    living_documents_exact: bool
    ledger_schema: int
    ledger_records: int
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    derived_kernel_checks: int
    split_reconstructions: int
    nonsplit_similarity_classes: int
    scalar_grid_depends_only_on_rank: bool
    normalized_map_separates: bool
    odd_quadratic_transport: bool
    characteristic_three_resonance: bool
    two_primary_amplification: bool
    finite_cw_realized: bool
    universal_cover_linear_gap: bool
    actual_pi3_identified: bool
    lineage_adapters: int
    lineage_adapters_nonreflecting: bool
    common_ontology_claimed: bool
    r4_constructors: int
    r4_promotions: int
    r4_self_certification_forbidden: bool
    theorem_parts: int
    forbidden_extensions: int
    attacks_passed: int
    attack_categories: int
    theorem_retractions: int
    cleanroom_checks: int
    cleanroom_stdlib_only: bool
    old_work_replays: int
    theory_anchor_failures: int
    atlas_anchor_failures: int
    living_anchor_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report() -> Report:
    derived = _load("evidence/bifiltered-derived-kernel-v1.json")
    reconstruction = _load("evidence/bifiltered-mobius-reconstruction-v1.json")
    extension = _load("evidence/square-zero-extension-census-v1.json")
    normalized = _load("evidence/normalized-extension-theorem-v1.json")
    quadratic = _load("evidence/quadratic-resonance-v1.json")
    realization = _load("evidence/cellular-extension-realization-v1.json")
    intersection = _load("evidence/bifiltered-realization-lineage-intersection-v1.json")
    r4 = _load("evidence/reflective-realization-r4.json")["archive"]
    theorem = _load("evidence/bifiltered-quadratic-realization-theorem-v1.json")
    attacks = _load("evidence/bifiltered-quadratic-realization-attacks-v1.json")
    clean = _load("evidence/bifiltered-quadratic-realization-cleanroom-v1.json")
    ledger, ids, dependencies, artifacts = _ledger_contract()
    clean_stdlib, _ = _stdlib_only(
        "apoly/bifiltered_quadratic_realization_cleanroom.py",
    )

    theory_text = (_root() / "theory-41.md").read_text()
    atlas_text = (_root() / "bifiltered-quadratic-realization-atlas.md").read_text()
    typed_text = (_root() / "typed-complex.md").read_text()
    fold_text = (_root() / "operation-fold-geometry.md").read_text()
    theory_anchors = (
        "Exact \\(p/q\\)-derived kernel" in theory_text,
        "The normalized connecting map" in theory_text,
        "The actual \\(\\pi_3\\) theorem" in theory_text,
        "Reflective r4" in theory_text,
        "Constructive frontier" in theory_text,
        "Freeze evidence, not ontology" in theory_text,
    )
    atlas_anchors = tuple(
        heading in atlas_text
        for heading in (
            "Exact observer panel", "Discovery panel",
            "Split versus nonsplit panel", "Four-view extension panel",
            "Characteristic panel", "Cellular realization panel",
            "Object-per-dimension panel", "Lineage panel",
            "Evidence panel", "Constructive frontier panel",
        )
    )
    living_anchors = (
        "Post–Work-596 exact-quadratic realization ladder" in typed_text,
        "Post–Work-596 realized extension and quadratic fold" in fold_text,
    )

    quadratic_checks = quadratic["checks"]
    realization_checks = realization["checks"]
    normalized_checks = normalized["checks"]
    extension_checks = extension["checks"]
    r4_contract = r4["external_checker_contract"]
    scalar_rank_only = extension_checks["profile_depends_only_on_rank"]
    normalized_separates = (
        normalized_checks["beta_is_module_invariant_up_to_similarity"]
        and normalized_checks["no_similarity_conjugator"]
        and normalized_checks["modules_nonisomorphic"]
    )
    odd_transport = quadratic_checks["odd_gamma_formula_exact_mod_p_squared"]
    p3_resonance = (
        quadratic_checks["p3_trace_resonates"]
        and quadratic_checks["p3_normalized_actions_not_similar"]
    )
    p2_amplification = (
        quadratic_checks["p2_image_orders_differ"]
        and quadratic_checks["p2_profiles_separate_at_full_depth"]
    )
    linear_gap = realization_checks["H3_zero"] and realization_checks["H4_zero"]

    checks = (
        _hashes_exact(FROZEN_EVIDENCE),
        _hashes_exact(REVIEW_SOURCES),
        _hashes_exact(PUBLICATIONS),
        _hashes_exact(PREDECESSOR_PUBLICATIONS),
        _hashes_exact(LIVING_DOCUMENTS),
        ledger["schema_version"] == 41,
        len(ids) == 36,
        len(ids) == len(set(ids)),
        dependencies,
        artifacts,
        derived["failures"] == 0 and derived["check_count"] == 104,
        reconstruction["bounded_reconstruction_count"] == 815,
        extension["similarity_classes"] == 12,
        scalar_rank_only,
        normalized_separates,
        odd_transport,
        p3_resonance,
        p2_amplification,
        realization["construction"]["finite_CW"],
        linear_gap,
        realization_checks["pi3_identified_with_Gamma"],
        len(intersection["adapters"]) == 10,
        all(not adapter["reflects"] for adapter in intersection["adapters"]),
        not intersection["common_ontology_claimed"],
        len(r4["constructors"]) == 5,
        len(r4["promotions"]) == 2,
        r4_contract["self_certification"] == "forbidden",
        len(theorem["theorem_parts"]) == 17,
        len(theorem["forbidden_extensions"]) == 16,
        attacks["passed"] == 108 and attacks["failures"] == 0,
        attacks["category_count"] == 20,
        attacks["theorem_parts_retracted"] == 0,
        clean["passed"] == 61 and clean["failures"] == 0,
        clean_stdlib and clean["independence_contract"]["standard_library_only"],
        all(theory_anchors), all(atlas_anchors), all(living_anchors),
    )
    failures = sum(not check for check in checks)
    return _seal(Report(
        identifier=IDENTIFIER,
        frozen_evidence_count=len(FROZEN_EVIDENCE),
        frozen_evidence_exact=checks[0],
        review_sources_exact=checks[1],
        publications_exact=checks[2],
        predecessor_publications_exact=checks[3],
        living_documents_exact=checks[4],
        ledger_schema=ledger["schema_version"],
        ledger_records=len(ids),
        ledger_ids_unique=len(ids) == len(set(ids)),
        ledger_dependencies_resolve=dependencies,
        ledger_artifacts_exist=artifacts,
        derived_kernel_checks=derived["check_count"],
        split_reconstructions=reconstruction["bounded_reconstruction_count"],
        nonsplit_similarity_classes=extension["similarity_classes"],
        scalar_grid_depends_only_on_rank=scalar_rank_only,
        normalized_map_separates=normalized_separates,
        odd_quadratic_transport=odd_transport,
        characteristic_three_resonance=p3_resonance,
        two_primary_amplification=p2_amplification,
        finite_cw_realized=realization["construction"]["finite_CW"],
        universal_cover_linear_gap=linear_gap,
        actual_pi3_identified=realization_checks["pi3_identified_with_Gamma"],
        lineage_adapters=len(intersection["adapters"]),
        lineage_adapters_nonreflecting=all(
            not adapter["reflects"] for adapter in intersection["adapters"]
        ),
        common_ontology_claimed=intersection["common_ontology_claimed"],
        r4_constructors=len(r4["constructors"]),
        r4_promotions=len(r4["promotions"]),
        r4_self_certification_forbidden=(
            r4_contract["self_certification"] == "forbidden"
        ),
        theorem_parts=len(theorem["theorem_parts"]),
        forbidden_extensions=len(theorem["forbidden_extensions"]),
        attacks_passed=attacks["passed"],
        attack_categories=attacks["category_count"],
        theorem_retractions=attacks["theorem_parts_retracted"],
        cleanroom_checks=clean["passed"],
        cleanroom_stdlib_only=(
            clean_stdlib
            and clean["independence_contract"]["standard_library_only"]
        ),
        old_work_replays=0,
        theory_anchor_failures=sum(not item for item in theory_anchors),
        atlas_anchor_failures=sum(not item for item in atlas_anchors),
        living_anchor_failures=sum(not item for item in living_anchors),
        failures=failures,
        conclusion=(
            "Theory 41 promotes the scoped bifiltered-extension-quadratic-"
            "realization ladder; the rank-d/composite-modulus pattern and "
            "all broader ontologies remain constructive frontiers."
        ),
        digest="",
    ))


def self_check(freeze_digest: bool = True) -> Report:
    report = build_report()
    if report.failures:
        raise AssertionError(f"capstone failures: {report.failures}")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError(
            f"digest mismatch: expected {EXPECTED_REPORT_DIGEST}, got {report.digest}"
        )
    return report


if __name__ == "__main__":
    draft = "--draft" in sys.argv
    print(json.dumps(
        _canonical(self_check(not draft)), sort_keys=True, indent=2,
    ))
