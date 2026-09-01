"""Work 626: read-only seal for Theory/Ledger/Atlas 43.

The seal trusts frozen evidence as evidence.  It verifies exact hashes and
publication contracts, but does not replay historical Works, invoke git,
import campaign modules, run a subprocess, or use a network.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work626-metric-realization-capstone/v1"
EXPECTED_REPORT_DIGEST = "791680582e582ded7e526af2a6c9dabcd7da66efe1eb62bfa5cd72726a563d99"

CHARTER_SOURCE = (
    ("apoly/metric_realization_charter.py", "07ab6d9f3d3d7195bbe0720b816d323f6eb3e7ac81797084c11506f061360ed9"),
)

FROZEN_EVIDENCE = (
    ("evidence/finite-cyclic-cover-v1.json", "78fb45d59362af5592156fa5452be557d176f32a4cc111a5a5115a04de335c3d"),
    ("evidence/cyclic-hodge-geometry-v1.json", "2c8b81612b56277be01ac848e2a4e778e0b7f8718da14827645c372fb83dfe07"),
    ("evidence/orientation-metric-distortion-v1.json", "368c9a2684c42ae89b5339d79ab6cb3ba0169c0bb70f7fd18a26fe22ff990cc0"),
    ("evidence/cyclic-metric-census-v1.json", "795331b55ec7d9fb57d468e0112f7d962578cd350cc74f61185ab74a32c6b698"),
    ("evidence/cyclic-metric-tournament-v1.json", "eb6dcd7915ee31fda178cd1d8baf26847e270ff14ea200614f7c5318536af884"),
    ("evidence/metric-observer-intersection-v1.json", "67c5a0365521b33a288a29a631341aefb98af8ef3cc28e58d4b1c355ed754b4a"),
    ("evidence/attaching-lift-visibility-v1.json", "ee6b522ac94f9a7e3c54c91d063e66e8e301060391cc5ed62efbed443faec83d"),
    ("evidence/typed-metric-adapters-v1.json", "ef745b922eef13592ecc1924d0c4dd4503ac3e6083184958d4da9384bbb31128"),
    ("evidence/reflective-metric-lift-r6.json", "cf99d37400ca8ef934c5b28ebc72ec5a97ceda57418b74becb9a219566514b8b"),
    ("evidence/metric-realization-theorem-v1.json", "ab81fb060beb59c944c2a38413f4769129e32469bb8bf5bd8c009b1680720531"),
    ("evidence/metric-realization-attacks-v1.json", "def68663450de4db4637b4cac85d70daa3687e32a459e969e2b1b7cd85e9c25c"),
    ("evidence/metric-realization-cleanroom-v1.json", "18a35e8ecc90d4ec3e37aadee4116c63a23624dc0e19a3a0a36e35ac395407eb"),
)

REVIEW_SOURCES = (
    ("apoly/finite_cyclic_cover.py", "8db7720da3ceece6144935263c7ec7bbf64296ef621973aad8f271ce5cc7c46c"),
    ("apoly/cyclic_hodge_geometry.py", "db849e4601bda047261d02d2de46f9aa3b1ce8643e8c07c2e46ef6cd4565484c"),
    ("apoly/orientation_metric_distortion.py", "243dab800157bc4bf352eebfcb134a23c1fbcc4d91c561662e396e7d46881e78"),
    ("apoly/cyclic_metric_census.py", "c63aa09d0fa865d1c6f1425fc849706718808841223c6058a2f3b346c1d06d32"),
    ("apoly/cyclic_metric_tournament.py", "d32d212fedff3b9e2ddd95a428ee440abda74480141e39fe12ab47d62d8e1760"),
    ("apoly/metric_observer_intersection.py", "693f70a42786bb43fcbc93c3620de586675cb8f2c488c006d0d6eddbbba712a0"),
    ("apoly/attaching_lift_visibility.py", "828bb567d78e966a17c99d6c7b85018469f9f1367fc276de4560594dc1075387"),
    ("apoly/typed_metric_adapters.py", "21f1b4c9bd841fa6e60e50cba2d8d1c78f64413cc9640c5de8f71bc259fe0af4"),
    ("apoly/reflective_metric_lift_r6.py", "fa1a640d7a9e7cdf6d403bf6fc0f00a071ffbeb7ccd8b614f384e44c400b918e"),
    ("apoly/metric_realization_theorem.py", "1585feed1020367cca55607f35c08debb0c581bf42c12cd5738cc9cb349671fa"),
    ("apoly/metric_realization_attacks.py", "39a903d9e5b11f896396d705590b207717b04a3e62d33f07e8db22d776f4be9a"),
    ("apoly/metric_realization_cleanroom.py", "6f1dfb80f50568711111f3e503099cee741911a95956df7db403e85bbcdb06c9"),
)

PUBLICATIONS = (
    ("theory-43.md", "1c88bbe6a9bb9fd2a8b51bc642bdd6b1807ae2df4a93088db516d00a1d1d321f"),
    ("theorem-ledger-43.json", "b37943074112ba466d7831e4b1630bbc67e3abf55b0334ac70208d16aa2d907a"),
    ("finite-cover-metric-atlas.md", "0962dcdc92694df00cbae74f8ca4cee56247c2438f1667c97ff5f2027bae3cdd"),
    ("work-626.md", "db337bba604597fd509a05a51be03ecf718cb1486533495270f2213dc9500f0a"),
)

PREDECESSOR_PUBLICATIONS = (
    ("theory-42.md", "9b9e5478c50a5896f8d951d26f0f863e9bb73cc1e6425f7425c23ac49ca5fa5d"),
    ("theorem-ledger-42.json", "88f41580474a6caa452ac99c3f9ccd501ba99bfe72a662c36ebe1b259a76fabb"),
    ("orientation-realization-atlas.md", "ae9f40ead10c3b724f46fd0183e3535aea3c8e24b75ed2d893e315e964db7bef"),
)

LIVING_DOCUMENTS = (
    ("typed-complex.md", "a46afe6b4bbe659e5999204d846bbd4208f73080c121f7500b983eda539e92f6"),
    ("operation-fold-geometry.md", "3983b550ad0163d4d2b134ca3bd50878c2972153f8cc8449fd13f39159f24be0"),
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
        "__future__", "ast", "collections", "dataclasses", "fractions",
        "hashlib", "itertools", "json", "math", "pathlib", "sys",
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
    ledger = load("theorem-ledger-43.json")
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
    finite_cover_controls: int
    Hodge_controls: int
    deck_reversal_controls: int
    sign_formula_controls: int
    lift_transport_controls: int
    discovery_records: int
    collapse_controls: int
    path_reversal_controls: int
    selected_eligible_pairs: int
    bounded_path_pairs: int
    metric_descent_controls: int
    metric_pair_separates_at_second_moment: bool
    metric_types: int
    metric_adapters: int
    attaching_torsor_controls: int
    Hopf_control_exact: bool
    r6_constructors: int
    r6_external_constructors: int
    r6_promotions: int
    r6_open_obligations: int
    hostile_mutations_rejected: int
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
    finite = load(FROZEN_EVIDENCE[0][0])
    hodge = load(FROZEN_EVIDENCE[1][0])
    reversal = load(FROZEN_EVIDENCE[2][0])
    census = load(FROZEN_EVIDENCE[3][0])
    tournament = load(FROZEN_EVIDENCE[4][0])
    intersection = load(FROZEN_EVIDENCE[5][0])
    lifts = load(FROZEN_EVIDENCE[6][0])
    adapters = load(FROZEN_EVIDENCE[7][0])
    r6 = load(FROZEN_EVIDENCE[8][0])
    theorem = load(FROZEN_EVIDENCE[9][0])
    attacks = load(FROZEN_EVIDENCE[10][0])
    clean = load(FROZEN_EVIDENCE[11][0])
    ledger, ids, dependencies, artifacts = ledger_contract()

    r6_archive = r6["archive"]
    r6_constructors = r6_archive["constructors"]
    open_obligations = [
        row for row in r6_archive["obligations"] if row["state"] == "open"
    ]
    external_constructors = [
        row for row in r6_constructors
        if row["status"] == "externally-discharged"
    ]
    rejected_mutations = sum(bool(row) for row in r6["mutation_results"])
    passed_attacks = sum(bool(row["passed"]) for row in attacks["attacks"])
    old_replays = clean["historical_work_replays"]

    theory_text = (root() / "theory-43.md").read_text()
    atlas_text = (root() / "finite-cover-metric-atlas.md").read_text()
    typed_text = (root() / "typed-complex.md").read_text()
    fold_text = (root() / "operation-fold-geometry.md").read_text()
    work_text = (root() / "work-626.md").read_text()
    anchors = (
        "Exact finite cyclic covers" in theory_text,
        "Factorization and Hodge meet by Cauchy–Binet" in theory_text,
        "The attaching-lift torsor" in theory_text,
        "Candidate-free census panel" in atlas_text,
        "Hopf control panel" in atlas_text,
        "Post–Work-626 finite-cover metrics" in typed_text,
        "Post–Work-626 metric descent" in fold_text,
        "Theory 43 publishes" in work_text,
    )

    finite_controls = len(finite["records"])
    hodge_controls = len(hodge["records"])
    deck_controls = len(reversal["deck_reversal_records"])
    sign_controls = len(reversal["normalized_sign_records"])
    transport_controls = len(reversal["lift_transport_records"])
    discovery_records = census["counts"]["discovery_records"]
    collapse_controls = census["counts"]["collapse_records"]
    path_controls = len(tournament["path_controls"])
    eligible_pairs = tournament["selected"]["eligible_pairs"]
    bounded_path_pairs = sum(tournament["persistent_path_pairs"].values())
    metric_descent_controls = len(intersection["metric_descent"])
    second_moment = intersection["selected_intersection"]["second_moment_separates"]
    metric_types = len(adapters["metric_types"])
    metric_adapters = len(adapters["adapters"])
    attaching_controls = len(lifts["controls"])
    Hopf_exact = (
        lifts["Hopf_control"]["same_chain_complex"]
        and lifts["Hopf_control"]["same_unit_Hodge"]
        and not lifts["Hopf_control"]["cohomology_rings_isomorphic"]
    )

    checks = (
        hashes_exact(CHARTER_SOURCE),
        hashes_exact(FROZEN_EVIDENCE),
        hashes_exact(REVIEW_SOURCES),
        hashes_exact(PUBLICATIONS),
        hashes_exact(PREDECESSOR_PUBLICATIONS),
        hashes_exact(LIVING_DOCUMENTS),
        ledger["schema_version"] == 43,
        len(ids) == 24,
        len(ids) == len(set(ids)),
        dependencies,
        artifacts,
        finite_controls == 60 and finite["failures"] == 0,
        hodge_controls == 40 and hodge["failures"] == 0,
        (deck_controls, sign_controls, transport_controls) == (30, 30, 16),
        (discovery_records, collapse_controls) == (1624, 232),
        path_controls == 75,
        tournament["persistent_path_pairs"] == {"2": 6, "3": 36},
        eligible_pairs == 4,
        metric_descent_controls == 2,
        bool(second_moment),
        (metric_types, metric_adapters) == (8, 13),
        attaching_controls == 40,
        Hopf_exact,
        len(r6_constructors) == 12,
        len(external_constructors) == 11,
        len(r6_archive["promotions"]) == 3,
        len(open_obligations) == 1,
        rejected_mutations == 27,
        (len(theorem["theorem_parts"]), len(theorem["forbidden_extensions"])) == (18, 18),
        len(attacks["attacks"]) == passed_attacks == 108,
        clean["check_count"] == clean["passed"] == 34,
        stdlib_only("apoly/metric_realization_cleanroom.py"),
        old_replays == 0,
        all(anchors),
    )
    failures = sum(not value for value in checks)
    return seal(Report(
        identifier=IDENTIFIER,
        charter_exact=checks[0],
        frozen_evidence_count=len(FROZEN_EVIDENCE),
        frozen_evidence_exact=checks[1],
        review_source_count=len(REVIEW_SOURCES),
        review_sources_exact=checks[2],
        publications_exact=checks[3],
        predecessor_exact=checks[4],
        living_documents_exact=checks[5],
        ledger_schema=ledger["schema_version"],
        ledger_records=len(ids),
        ledger_ids_unique=checks[8],
        ledger_dependencies_resolve=dependencies,
        ledger_artifacts_exist=artifacts,
        finite_cover_controls=finite_controls,
        Hodge_controls=hodge_controls,
        deck_reversal_controls=deck_controls,
        sign_formula_controls=sign_controls,
        lift_transport_controls=transport_controls,
        discovery_records=discovery_records,
        collapse_controls=collapse_controls,
        path_reversal_controls=path_controls,
        selected_eligible_pairs=eligible_pairs,
        bounded_path_pairs=bounded_path_pairs,
        metric_descent_controls=metric_descent_controls,
        metric_pair_separates_at_second_moment=bool(second_moment),
        metric_types=metric_types,
        metric_adapters=metric_adapters,
        attaching_torsor_controls=attaching_controls,
        Hopf_control_exact=Hopf_exact,
        r6_constructors=len(r6_constructors),
        r6_external_constructors=len(external_constructors),
        r6_promotions=len(r6_archive["promotions"]),
        r6_open_obligations=len(open_obligations),
        hostile_mutations_rejected=rejected_mutations,
        theorem_parts=len(theorem["theorem_parts"]),
        forbidden_extensions=len(theorem["forbidden_extensions"]),
        attacks_passed=passed_attacks,
        cleanroom_checks=clean["passed"],
        cleanroom_stdlib_only=checks[31],
        old_work_replays=old_replays,
        anchor_failures=sum(not value for value in anchors),
        failures=failures,
        conclusion=(
            "Theory-Ledger-and-Atlas-43-seal-finite-cyclic-metric-"
            "realization-as-a-typed-presentation-geometry-linked-to-"
            "factorization-by-Cauchy-Binet-and-bounded-exactly-by-the-"
            "Gamma-power-attaching-lift-fibre-where-secondary-topology-"
            "must-begin"
        ),
        digest="",
    ))


def self_check(freeze=True):
    report = build_report()
    if (report.failures or not report.charter_exact
            or report.frozen_evidence_count != 12
            or not report.frozen_evidence_exact
            or report.review_source_count != 12
            or not report.review_sources_exact
            or not report.publications_exact or not report.predecessor_exact
            or not report.living_documents_exact
            or report.ledger_schema != 43 or report.ledger_records != 24
            or not report.ledger_ids_unique
            or not report.ledger_dependencies_resolve
            or not report.ledger_artifacts_exist
            or report.finite_cover_controls != 60
            or report.Hodge_controls != 40
            or (report.deck_reversal_controls, report.sign_formula_controls,
                report.lift_transport_controls) != (30, 30, 16)
            or (report.discovery_records, report.collapse_controls) != (1624, 232)
            or report.path_reversal_controls != 75
            or report.selected_eligible_pairs != 4
            or report.bounded_path_pairs != 42
            or report.metric_descent_controls != 2
            or not report.metric_pair_separates_at_second_moment
            or (report.metric_types, report.metric_adapters) != (8, 13)
            or report.attaching_torsor_controls != 40
            or not report.Hopf_control_exact
            or (report.r6_constructors, report.r6_external_constructors,
                report.r6_promotions, report.r6_open_obligations) != (12, 11, 3, 1)
            or report.hostile_mutations_rejected != 27
            or (report.theorem_parts, report.forbidden_extensions) != (18, 18)
            or report.attacks_passed != 108 or report.cleanroom_checks != 34
            or not report.cleanroom_stdlib_only or report.old_work_replays
            or report.anchor_failures):
        raise AssertionError("Work 626 capstone")
    if report.digest != digest(replace(report, digest="")):
        raise AssertionError("Work 626 report digest")
    if freeze and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 626 frozen report")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(self_check(False)), indent=2, sort_keys=True))
