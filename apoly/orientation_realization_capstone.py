"""Work 612: read-only seal for Theory/Ledger/Atlas 42.

This seal trusts frozen evidence as evidence. It reads exact hashes and
publication contracts but does not replay old work, invoke git, import
campaign modules, run a subprocess, or use a network.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work612-orientation-realization-capstone/v1"
EXPECTED_REPORT_DIGEST = "34d87ae931249f2126674f63b4b52c4c059c41d77e19862aa0f1feccaef702a6"

CHARTER_SOURCE = (
    ("apoly/rank_d_orientation_reopening_charter.py", "ee72bd76b611b3c02bc895e508118789762e6da2fe118ab5ae45e5ad2863a593"),
)

FROZEN_EVIDENCE = (
    ("evidence/rank-d-composite-resolution-v1.json", "303fc90797241d918f7801ca693af60813fa6c4df406c61cc24d4d6bcbf16986"),
    ("evidence/rank-d-cellular-realization-v1.json", "f91bdb426325223c5c53ed5304c0034e2852c0100e3fcc02df95d34cfed9e0f2"),
    ("evidence/orientation-reversal-criterion-v1.json", "cf21509c7b4ac0cff9d7f9bf47928b52ac16acf3136f4cbf85c1f2c08d6aac03"),
    ("evidence/crt-orientation-census-v1.json", "b28900b92313cbe8bf563272d73a680252390af18834ac88dff3e39a278c360d"),
    ("evidence/crt-sign-tournament-v1.json", "0e2e572549c7b3d4647b856b807ff9b38120aba21ef380e85e4cb465f2687fb7"),
    ("evidence/crt-sign-synchronization-theorem-v1.json", "97bdd428a4a579f2ce1df5c79c71f65d533feeea6b74c89455b404bdfb47ffa4"),
    ("evidence/rank-d-quadratic-transport-v1.json", "aee82a51d6e05d719e3b7bf543086980b9109cb59daee2494d5d7c40f5ce38d5"),
    ("evidence/crt-observer-intersection-v1.json", "1d2e4e3a6906727ab2e069b122b9c0358a59f0f7d19cdb74ec0833cc2e706837"),
    ("evidence/higher-rank-orientation-controls-v1.json", "30077d855128b33e1badfd51feeb9f25c8d6be8cd62a7d51ca6fefd8eaec24d4"),
    ("evidence/orientation-realization-lineage-intersection-v1.json", "f6094439d5ad436a179ce9cd7b60cae1c2b2c5c12fd112b1b3a3cf076536d600"),
    ("evidence/reflective-orientation-realization-r5.json", "f5d6ebf88df69a070f877a957738b3328bbd9a4f2a392250b4f5006c29509b71"),
    ("evidence/orientation-realization-theorem-v1.json", "314040c181c5ff1862ecb15ae479c39712f74649233e2e36d9ee7c1dd76b4968"),
    ("evidence/orientation-realization-attacks-v1.json", "b002fc23fc878bb027b3af5bdc01fd9aa467be88e63ad1dc7e39a70edb9374dd"),
    ("evidence/orientation-realization-cleanroom-v1.json", "aa850bbbe8f8ccf571ce1e5f2887ee811df3f1ffbebc6d2c0bee823aaca45370"),
)

REVIEW_SOURCES = (
    ("apoly/orientation_realization_lineage_intersection.py", "da77dee9e0a1e91c9649e350968e850f1d5248d206e69de5e3ed449a5e2d9ae6"),
    ("apoly/reflective_orientation_realization_r5.py", "c7b203237f6e5dc6fdf871266c6851e8c3e4e9857768acd46736ecad2a840abb"),
    ("apoly/orientation_realization_theorem.py", "de3d31e4fa3a0b14492ffa1c4a5bdf2eb01f81ffd91a716e3f024cc6244a05ca"),
    ("apoly/orientation_realization_attacks.py", "1fcd28df4876be496c9dead9906149b3dde708c17f6acd526cbca2090772324d"),
    ("apoly/orientation_realization_cleanroom.py", "78d0dd74ec93852e0ceea23c1431328979c455df4a6ab9dc79d7799468f5271e"),
)

PUBLICATIONS = (
    ("theory-42.md", "9b9e5478c50a5896f8d951d26f0f863e9bb73cc1e6425f7425c23ac49ca5fa5d"),
    ("theorem-ledger-42.json", "88f41580474a6caa452ac99c3f9ccd501ba99bfe72a662c36ebe1b259a76fabb"),
    ("orientation-realization-atlas.md", "ae9f40ead10c3b724f46fd0183e3535aea3c8e24b75ed2d893e315e964db7bef"),
    ("work-612.md", "9813471c72ae181410d93350e5aa16456d0b7f66529b805615ee60e3aab79092"),
)

PREDECESSOR_PUBLICATIONS = (
    ("theory-41.md", "e11592265772bf096f38d85a6efb8e5f5d7787d639ab577326097acfb9e0aacb"),
    ("theorem-ledger-41.json", "5cffb480f1c2a10b74f30beda29023d5815732c4848953d567da323c92152b80"),
    ("bifiltered-quadratic-realization-atlas.md", "b35e8afd84f1d29d9e905cc94fa6c62f47cb1a1a2d0494ff5be8ffe2832c2804"),
)

LIVING_DOCUMENTS = (
    ("typed-complex.md", "2975e98b4c5a6480503676d2a0f29685ef9a99bf8dfc00d56512bfa7149f5b85"),
    ("operation-fold-geometry.md", "c54d5232359758bc0730ae5874002bc1b0162b4a5b743c18a1188ce2f1a129fc"),
)


def root():
    return Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def load(path):
    return json.loads((root() / path).read_text())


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


def hashes_exact(rows):
    return all(sha(path) == expected for path, expected in rows)


def stdlib_only(path):
    allowed = {
        "__future__", "collections", "dataclasses", "ast", "hashlib",
        "itertools", "json", "math", "pathlib", "sys",
    }
    tree = ast.parse((root() / path).read_text())
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append((node.module or "").split(".")[0])
    return set(imports) <= allowed


def ledger_contract():
    ledger = load("theorem-ledger-42.json")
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
    dependencies = all(
        dependency in known
        for row in records for dependency in row["dependencies"]
    )
    artifacts = all(
        (root() / artifact).exists()
        for row in records for artifact in row["artifacts"]
    )
    return ledger, ids, dependencies, artifacts


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    charter_exact: bool
    frozen_evidence_count: int
    frozen_evidence_exact: bool
    review_sources_exact: bool
    publications_exact: bool
    predecessor_exact: bool
    living_documents_exact: bool
    ledger_schema: int
    ledger_records: int
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    arbitrary_rank_resolution: bool
    finite_CW_realized: bool
    pi3_identified: bool
    orientation_classified: bool
    census_objects: int
    tournament_eligible: int
    CRT_descent_exact: bool
    arbitrary_defect_family: bool
    Gamma_controls: int
    even_parity_exact: bool
    observer_nonuniversality: bool
    branch_double_fibres: int
    Gamma_source_orbits: int
    Gamma_image_orbits: int
    lineage_adapters: int
    r5_constructors: int
    r5_promotions: int
    theorem_parts: int
    forbidden_extensions: int
    attacks_passed: int
    cleanroom_checks: int
    cleanroom_stdlib_only: bool
    old_work_replays: int
    anchor_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    resolution = load(FROZEN_EVIDENCE[0][0])
    cellular = load(FROZEN_EVIDENCE[1][0])
    orientation = load(FROZEN_EVIDENCE[2][0])
    census = load(FROZEN_EVIDENCE[3][0])
    tournament = load(FROZEN_EVIDENCE[4][0])
    descent = load(FROZEN_EVIDENCE[5][0])
    quadratic = load(FROZEN_EVIDENCE[6][0])
    observers = load(FROZEN_EVIDENCE[7][0])
    higher = load(FROZEN_EVIDENCE[8][0])
    lineage = load(FROZEN_EVIDENCE[9][0])
    r5 = load(FROZEN_EVIDENCE[10][0])
    theorem = load(FROZEN_EVIDENCE[11][0])
    attacks = load(FROZEN_EVIDENCE[12][0])
    clean = load(FROZEN_EVIDENCE[13][0])
    ledger, ids, dependencies, artifacts = ledger_contract()

    theory_text = (root() / "theory-42.md").read_text()
    atlas_text = (root() / "orientation-realization-atlas.md").read_text()
    typed_text = (root() / "typed-complex.md").read_text()
    fold_text = (root() / "operation-fold-geometry.md").read_text()
    anchors = (
        "Arbitrary-rank composite resolution" in theory_text,
        "Global orientation is sign descent" in theory_text,
        "Exact quadratic transport" in theory_text,
        "is not a reflector" in theory_text,
        "Evidence and live frontier" in theory_text,
        "Exact ladder panel" in atlas_text,
        "Orientation/descent panel" in atlas_text,
        "Branch panel" in atlas_text,
        "Nonreflection panel" in atlas_text,
        "Reopening panel" in atlas_text,
        "Post–Work-612 orientation-realization descent" in typed_text,
        "Post–Work-612 orientation descent and branch strata" in fold_text,
    )
    r5_archive = r5["archive"]
    old_replays = (
        int(attacks["historical_replay_performed"])
        + int(clean["historical_replay_performed"])
    )
    checks = (
        hashes_exact(CHARTER_SOURCE),
        hashes_exact(FROZEN_EVIDENCE),
        hashes_exact(REVIEW_SOURCES),
        hashes_exact(PUBLICATIONS),
        hashes_exact(PREDECESSOR_PUBLICATIONS),
        hashes_exact(LIVING_DOCUMENTS),
        ledger["schema_version"] == 42,
        len(ids) == 30,
        len(ids) == len(set(ids)),
        dependencies,
        artifacts,
        resolution["checks"]["all_shapes_generalize"],
        cellular["checks"]["all_cell_counts_4d_plus_4"],
        cellular["checks"]["pi3_is_Gamma"],
        orientation["checks"]["two_type_converse_promoted"],
        census["quotient_objects"] == 1111,
        tournament["eligible_count"] == 30,
        descent["checks"]["criterion_uses_intersection"],
        descent["checks"]["arbitrary_many_component_family"],
        quadratic["checks"]["forty_four_controls"],
        quadratic["checks"]["even_formula_has_D"],
        observers["checks"]["no_single_observer_reflection_claim"],
        higher["checks"]["N12_counts_exact"],
        higher["checks"]["Gamma_full_action_nonreflection"],
        lineage["checks"]["ten_adapters"],
        len(r5_archive["constructors"]) == 9,
        len(r5_archive["promotions"]) == 4,
        len(theorem["theorem_parts"]) == 18,
        len(theorem["forbidden_extensions"]) == 18,
        len(attacks["attacks"]) == sum(
            row["passed"] for row in attacks["attacks"]
        ) == 108,
        clean["check_count"] == clean["passed"] == 74,
        stdlib_only("apoly/orientation_realization_cleanroom.py"),
        old_replays == 0,
        all(anchors),
    )
    failures = sum(not value for value in checks)
    return seal(Report(
        IDENTIFIER, checks[0], len(FROZEN_EVIDENCE), checks[1], checks[2],
        checks[3], checks[4], checks[5], ledger["schema_version"], len(ids),
        len(ids) == len(set(ids)), dependencies, artifacts, checks[11],
        checks[12], checks[13], checks[14], census["quotient_objects"],
        tournament["eligible_count"], checks[17], checks[18],
        len(quadratic["controls"]), checks[20], checks[21],
        next(row["double_fibres"] for row in higher["branch_records"]
             if row["modulus"] == 12),
        higher["Gamma_source_orientation_orbits"],
        higher["Gamma_image_orientation_orbits"], len(lineage["adapters"]),
        len(r5_archive["constructors"]), len(r5_archive["promotions"]),
        len(theorem["theorem_parts"]), len(theorem["forbidden_extensions"]),
        sum(row["passed"] for row in attacks["attacks"]), clean["passed"],
        stdlib_only("apoly/orientation_realization_cleanroom.py"),
        old_replays, sum(not value for value in anchors), failures,
        "Theory-Ledger-and-Atlas-42-seal-the-arbitrary-rank-composite-orientation-realization-ladder-from-exact-polynomial-resolution-through-CRT-sign-descent-to-actual-quadratic-homotopy-while-Gamma-nonreflection-and-seven-live-reopenings-keep-the-unified-framework-discovery-driven",
        "",
    ))


def self_check(freeze=True):
    report = build_report()
    if (report.failures or not report.charter_exact
            or report.frozen_evidence_count != 14
            or not report.frozen_evidence_exact
            or report.ledger_schema != 42 or report.ledger_records != 30
            or not report.ledger_ids_unique
            or not report.ledger_dependencies_resolve
            or not report.ledger_artifacts_exist
            or not report.arbitrary_rank_resolution
            or not report.finite_CW_realized or not report.pi3_identified
            or not report.orientation_classified
            or report.census_objects != 1111 or report.tournament_eligible != 30
            or not report.CRT_descent_exact or not report.arbitrary_defect_family
            or report.Gamma_controls != 44 or not report.even_parity_exact
            or not report.observer_nonuniversality
            or report.branch_double_fibres != 24
            or (report.Gamma_source_orbits, report.Gamma_image_orbits) != (8, 7)
            or report.lineage_adapters != 10
            or (report.r5_constructors, report.r5_promotions) != (9, 4)
            or (report.theorem_parts, report.forbidden_extensions) != (18, 18)
            or report.attacks_passed != 108 or report.cleanroom_checks != 74
            or not report.cleanroom_stdlib_only or report.old_work_replays
            or report.anchor_failures):
        raise AssertionError("Work 612 capstone")
    if report.digest != digest(replace(report, digest="")):
        raise AssertionError("Work 612 report digest")
    if freeze and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 612 frozen report")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(self_check(False)), indent=2, sort_keys=True))
