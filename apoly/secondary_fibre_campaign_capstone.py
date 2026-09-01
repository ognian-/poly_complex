"""Work 641: read-only seal for Theory/Ledger/Atlas 44.

The seal treats frozen evidence as evidence.  It checks exact hashes and the
publication contract without replaying historical Works, importing campaign
modules, invoking a subprocess, or using a network.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work641-secondary-fibre-campaign-capstone/v1"
ARCHIVE_PATH = "evidence/secondary-fibre-campaign-capstone-v1.json"
EXPECTED_REPORT_DIGEST = "28fbbb4026f5a6dc6b761388289990b81f17e6a981e9ff03aee25c7545b1dbb9"

CHARTER_SOURCE = (
    ("apoly/secondary_fibre_charter.py", "44e3db8510594d94f79154fbea0a6a04e75aee9786dd2bcd46a6b95108530ffd"),
)

FROZEN_EVIDENCE = (
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("evidence/XA-attaching-symmetry-v1.json", "f77280a1054d17a116424420774cdf8fcef745d3881b6ea5f57877518ce4b0db"),
    ("evidence/XA-secondary-pinch-shadow-v1.json", "cbd3fe2e0dfb03c2dfbf58de49d279b9e973da7ab44aa4e1cf8dff8e2904dc9c"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("evidence/arithmetic-Gram-fibres-v1.json", "fd4eafab7aec4b1ca6469fc6dd196870c8e747c9cf341339a3f0e79ea31f756e"),
    ("evidence/fibre-groupoid-descent-v1.json", "aedb5c9a2624e1b4f553a305398116959e77073838a9b77cf1a4e7f2536a7c08"),
    ("evidence/finite-torsor-path-integral-v1.json", "2246b4d09039b5152d2ba7ec0e8f14e745ab7f1dce5e46dda1d0a08bcef183ac"),
    ("evidence/secondary-fibre-census-v1.json", "3b9958e3873261fbb8928722bcdd2e3f1da0df2810d257a43d6b55ee6c7d9790"),
    ("evidence/secondary-fibre-intersection-tournament-v1.json", "914e08e819496a94724633ee0c07b80b1f8e7db3956982890f165551141d99f5"),
    ("evidence/secondary-fibre-adapters-r7.json", "9271d005f85cf4eb4b737f03be5c02ed5763401cd5bc031f458ea5c9462934da"),
    ("evidence/secondary-fibre-descent-theorem-v1.json", "b21b0e710bc61588897e2957c0a9c8d8cb0069346b3714c3e560be96a80c93b1"),
    ("evidence/secondary-fibre-descent-attacks-v1.json", "2351d0e1ea7b39117270e345bd3c60267d404bd7efaadd0858868d626efce4e5"),
    ("evidence/secondary-fibre-descent-cleanroom-v1.json", "78aefa26597b4a9559eca9ac7d366acf243512628c6aca583d8375068c194e7f"),
)

REVIEW_SOURCES = (
    ("apoly/secondary_fibre_calculus.py", "245d7cd84e628be19e80cbc78f0e5dfb00a6e55cd3a93599fe1fc02257c374b8"),
    ("apoly/XA_attaching_symmetry.py", "8b3e0a9825eca1fa8c1e898fa2513e14334fce7d8c6c6844141314faae642ce1"),
    ("apoly/XA_secondary_pinch_shadow.py", "fb61db32b3fc38b540518419da38f4bce54a8720d2b934786b0a23a5404a0ba2"),
    ("apoly/ETP_filler_fibres.py", "eb7eb671d97d6c5b1d3d423103ed057f20db6ff00e2cfb42cb7c0c3071012d7a"),
    ("apoly/EML_branch_jet_fibres.py", "77e2814ba2dd7dc039dfa7e28c68c1bfc8fdb8d09d7a957e3a865765ba8653ba"),
    ("apoly/arithmetic_Gram_fibres.py", "1a64a350430d1a1de1acd91f7efe017e48eab8a9c6aa0a447aa19460fb7e55f2"),
    ("apoly/fibre_groupoid_descent.py", "58cceb373070dfe45f07f41ee1ad1a59b2458dbea019d3086f71da12ffaab2b5"),
    ("apoly/finite_torsor_path_integral.py", "a92bea30a469d7b78c8f5173ee8d6da9d7b0a5c4e295f6d35ff4b001172d4c01"),
    ("apoly/secondary_fibre_census.py", "caf16bcb5fc8171c89628c1664a431e53135399c8d91d9102e71ee09e9e0f329"),
    ("apoly/secondary_fibre_intersection_tournament.py", "359159e6c52f1c9080645ef58d7ebd18490a59cb07a85543d7cf45a95b399f87"),
    ("apoly/secondary_fibre_adapters_r7.py", "aefa0398c36963fdf78041f20e2d8bf46917f7c92cd56d4e9f1921471b55903b"),
    ("apoly/secondary_fibre_descent_theorem.py", "4bc53f1ac95caf06d40e2e8f90f7c4329a480fc856f8bf191648a31037e51331"),
    ("apoly/secondary_fibre_descent_attacks.py", "e2d3569c7a32f50cfae3fa938c98d0b9b34a93c1fc172d6d156a1a743bfa549b"),
    ("apoly/secondary_fibre_descent_cleanroom.py", "3b056bfd03f30b5c0acebb3101d7725720769061cf21b989d89510b0611439be"),
)

PUBLICATIONS = (
    ("theory-44.md", "d628505466de1751f0a24a7326345129c346c7e0245d93f77efaa37825a027e5"),
    ("theorem-ledger-44.json", "78945ceda03593e3c170da428a5b042a09f4a3becdcd31474227325717d4fd55"),
    ("secondary-fibre-atlas.md", "b365b5bdfd1b99b0b6709487a4937fbc329aafa5541cd7c2323aa6192f29f557"),
    ("work-641.md", "3f70ab0d880b614c98868e480c1cae4bd4577a0d07f6896b278ace0a8063fa50"),
)

PREDECESSOR_PUBLICATIONS = (
    ("theory-43.md", "1c88bbe6a9bb9fd2a8b51bc642bdd6b1807ae2df4a93088db516d00a1d1d321f"),
    ("theorem-ledger-43.json", "b37943074112ba466d7831e4b1630bbc67e3abf55b0334ac70208d16aa2d907a"),
    ("finite-cover-metric-atlas.md", "0962dcdc92694df00cbae74f8ca4cee56247c2438f1667c97ff5f2027bae3cdd"),
)

LIVING_DOCUMENTS = (
    ("typed-complex.md", "4a982b2160d4cb50c828a3da17a7669daede01b9e3012485acf160a881682577"),
    ("operation-fold-geometry.md", "98e52d31456cb884d392f791a1d00048be31bddcb6830b38717e3fd3aac15307"),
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
        "__future__", "ast", "cmath", "dataclasses", "hashlib",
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
    ledger = load("theorem-ledger-44.json")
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


def manifest_count(census, family):
    return next(row["count"] for row in census["manifest"]
                if row["family"] == family)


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
    strict_reduction_records: int
    orbit_fibre_records: int
    nested_kernel_records: int
    XA_deck_controls: int
    XA_pinch_controls: int
    ETP_complexes: int
    EML_jet_records: int
    Gram_rows: int
    Gram_matrices: int
    split_Gram_fibres: int
    affine_actions: int
    nontrivial_affine_H1: int
    CRT_patterns: int
    binary_weights: int
    candidate_free_families: int
    candidate_free_records: int
    qualified_relations: int
    rejected_or_open_relations: int
    r7_subjects: int
    r7_constructors: int
    r7_external_constructors: int
    r7_candidate_constructors: int
    r7_promotions: int
    r7_routes: int
    r7_candidate_routes: int
    hostile_mutations_rejected: int
    theorem_parts: int
    forbidden_extensions: int
    attacks_passed: int
    cleanroom_checks: int
    cleanroom_stdlib_only: bool
    campaign_imports: int
    old_work_replays: int
    anchor_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    evidence = [load(path) for path, _ in FROZEN_EVIDENCE]
    (calculus, attaching, pinch, etp, eml, gram, groupoid, path,
     census, tournament, r7, theorem, attacks, clean) = evidence
    ledger, ids, dependencies, artifacts = ledger_contract()

    evidence_contracts = all(
        row["failures"] == 0 and row["passed"] == row["check_count"]
        for row in evidence
    )
    nontrivial_H1 = sum(
        row["H1_order"] > 1 for row in groupoid["cyclic_affine_records"]
    )
    routes = r7["archive"]["search_contract"]["routes"]
    constructors = r7["archive"]["constructors"]
    external = sum(row["status"] == "externally-discharged"
                   for row in constructors)
    candidates = sum(row["status"] == "candidate-only"
                     for row in constructors)
    attack_passes = sum(bool(row["passed"]) for row in attacks["attacks"])
    census_records = sum(row["count"] for row in census["manifest"])
    candidate_free = (
        census["exclusions"]["property_selected_records"] == []
        and not census["exclusions"]["shared_signature_computed"]
        and census["exclusions"]["named_controls_admitted_to_discovery_pool"] == []
    )

    theory_text = (root() / "theory-44.md").read_text()
    atlas_text = (root() / "secondary-fibre-atlas.md").read_text()
    typed_text = (root() / "typed-complex.md").read_text()
    fold_text = (root() / "operation-fold-geometry.md").read_text()
    work_text = (root() / "work-641.md").read_text()
    anchors = (
        "From observer collisions to structured fibres" in theory_text,
        "The cell-pinch quotient" in theory_text,
        "The derived-incidence triad" in theory_text,
        "Metric fibres split arithmetically" in theory_text,
        "Path integration does not manufacture information" in theory_text,
        "Candidate-free discovery panel" in atlas_text,
        "Reflective r7 panel" in atlas_text,
        "Post–Work-641 secondary fibres and derived descent" in typed_text,
        "Post–Work-641 fold fibres, inertia, and integration" in fold_text,
        "Theory 44 publication and campaign seal" in work_text,
        "Freeze evidence, not ontology" in work_text,
    )

    checks = (
        hashes_exact(CHARTER_SOURCE),
        hashes_exact(FROZEN_EVIDENCE),
        evidence_contracts,
        hashes_exact(REVIEW_SOURCES),
        hashes_exact(PUBLICATIONS),
        hashes_exact(PREDECESSOR_PUBLICATIONS),
        hashes_exact(LIVING_DOCUMENTS),
        ledger["schema_version"] == 44,
        len(ids) == 26,
        len(ids) == len(set(ids)),
        dependencies,
        artifacts,
        [len(calculus[key]) for key in
         ("reduction_records", "orbit_records", "nested_records",
          "Fourier_records")] == [34, 87, 73, 11],
        (len(attaching["rank_one_records"]),
         len(attaching["deck_linear_records"]),
         len(attaching["arbitrary_rank_records"])) == (11, 77, 22),
        (len(pinch["rank_one_records"]),
         len(pinch["laboratory_controls"])) == (77, 2),
        etp["complex_count"] == 944,
        (len(eml["branch_records"]), len(eml["jet_records"])) == (11, 1100),
        len(gram["row_records"]) == 510,
        (gram["matrix_panel"]["raw_full_rank_matrices"],
         gram["matrix_panel"]["real_Gram_fibres"],
         gram["matrix_panel"]["fibres_split_arithmetically"])
        == (15024, 372, 34),
        (len(groupoid["cyclic_affine_records"]), nontrivial_H1,
         len(groupoid["CRT_patterns"])) == (117, 51, 62),
        manifest_count(census, "finite_binary_weights") == 8188,
        candidate_free and len(census["manifest"]) == 11
        and census_records == 11119,
        (len(tournament["qualified_relations"]),
         len(tournament["rejected_or_open_relations"])) == (5, 3),
        (len(r7["archive"]["subjects"]), len(constructors), external,
         candidates, len(r7["archive"]["promotions"])) == (16, 18, 15, 3, 13),
        (len(routes), sum(row["contains_candidate"] for row in routes))
        == (72, 27),
        sum(bool(row) for row in r7["mutation_results"]) == 33,
        (len(theorem["theorem_parts"]),
         len(theorem["forbidden_extensions"])) == (20, 20),
        len(attacks["attacks"]) == attack_passes == 120,
        clean["check_count"] == clean["passed"] == 33,
        stdlib_only("apoly/secondary_fibre_descent_cleanroom.py"),
        clean["campaign_module_imports"] == clean["subprocess_calls"]
        == clean["network_calls"] == 0,
        clean["historical_replays"] == 0
        and not attacks["historical_replay_performed"],
        all(anchors),
    )
    failures = sum(not value for value in checks)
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
        strict_reduction_records=len(calculus["reduction_records"]),
        orbit_fibre_records=len(calculus["orbit_records"]),
        nested_kernel_records=len(calculus["nested_records"]),
        XA_deck_controls=len(attaching["deck_linear_records"]),
        XA_pinch_controls=len(pinch["rank_one_records"]),
        ETP_complexes=etp["complex_count"],
        EML_jet_records=len(eml["jet_records"]),
        Gram_rows=len(gram["row_records"]),
        Gram_matrices=gram["matrix_panel"]["raw_full_rank_matrices"],
        split_Gram_fibres=gram["matrix_panel"]["fibres_split_arithmetically"],
        affine_actions=len(groupoid["cyclic_affine_records"]),
        nontrivial_affine_H1=nontrivial_H1,
        CRT_patterns=len(groupoid["CRT_patterns"]),
        binary_weights=manifest_count(census, "finite_binary_weights"),
        candidate_free_families=len(census["manifest"]),
        candidate_free_records=census_records,
        qualified_relations=len(tournament["qualified_relations"]),
        rejected_or_open_relations=len(tournament["rejected_or_open_relations"]),
        r7_subjects=len(r7["archive"]["subjects"]),
        r7_constructors=len(constructors),
        r7_external_constructors=external,
        r7_candidate_constructors=candidates,
        r7_promotions=len(r7["archive"]["promotions"]),
        r7_routes=len(routes),
        r7_candidate_routes=sum(row["contains_candidate"] for row in routes),
        hostile_mutations_rejected=sum(bool(row) for row in r7["mutation_results"]),
        theorem_parts=len(theorem["theorem_parts"]),
        forbidden_extensions=len(theorem["forbidden_extensions"]),
        attacks_passed=attack_passes,
        cleanroom_checks=clean["passed"],
        cleanroom_stdlib_only=checks[29],
        campaign_imports=clean["campaign_module_imports"],
        old_work_replays=clean["historical_replays"],
        anchor_failures=sum(not value for value in anchors),
        failures=failures,
        conclusion=(
            "Theory-Ledger-and-Atlas-44-seal-a-typed-loss-fibre-derived-"
            "incidence-action-groupoid-and-descent-calculus-joining-XA-"
            "Ext-ETP-H2-EML-branches-and-jets-arithmetic-Gram-inertia-and-"
            "finite-pushforward-without-identifying-their-ontologies"
        ),
        digest="",
    ))


def archive_bytes(report):
    return (json.dumps(canonical(report), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    report = build_report()
    (root() / ARCHIVE_PATH).write_bytes(archive_bytes(report))


def self_check(freeze=True, check_committed=True):
    report = build_report()
    committed = (not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == archive_bytes(report)
    ))
    if (report.failures or not committed
            or report.frozen_evidence_count != 14
            or report.review_source_count != 14
            or report.ledger_schema != 44 or report.ledger_records != 26
            or (report.strict_reduction_records, report.orbit_fibre_records,
                report.nested_kernel_records) != (34, 87, 73)
            or (report.XA_deck_controls, report.XA_pinch_controls) != (77, 77)
            or (report.ETP_complexes, report.EML_jet_records) != (944, 1100)
            or (report.Gram_rows, report.Gram_matrices,
                report.split_Gram_fibres) != (510, 15024, 34)
            or (report.affine_actions, report.nontrivial_affine_H1,
                report.CRT_patterns) != (117, 51, 62)
            or (report.candidate_free_families,
                report.candidate_free_records) != (11, 11119)
            or (report.qualified_relations,
                report.rejected_or_open_relations) != (5, 3)
            or (report.r7_subjects, report.r7_constructors,
                report.r7_external_constructors, report.r7_candidate_constructors,
                report.r7_promotions) != (16, 18, 15, 3, 13)
            or (report.r7_routes, report.r7_candidate_routes) != (72, 27)
            or report.hostile_mutations_rejected != 33
            or (report.theorem_parts, report.forbidden_extensions) != (20, 20)
            or report.attacks_passed != 120 or report.cleanroom_checks != 33
            or not report.cleanroom_stdlib_only or report.campaign_imports
            or report.old_work_replays or report.anchor_failures):
        raise AssertionError("Work 641 secondary fibre campaign capstone")
    if report.digest != digest(replace(report, digest="")):
        raise AssertionError("Work 641 report digest")
    if freeze and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 641 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
