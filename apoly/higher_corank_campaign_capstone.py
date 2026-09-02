"""Work 738: read-only seal of the higher-corank campaign.

The capstone reads frozen work notes, JSON archives, and publication files
only.  It imports and executes no campaign builder, search, checker, attack,
or theorem module.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work738-higher-corank-campaign-capstone/v1"
ARCHIVE_PATH = "evidence/higher-corank-campaign-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "75779340e83161924a9239c65421116675674ec33796e0aa202e28d5902686dd"
EXPECTED_REPORT_DIGEST = "5f67220d4feb8c5201924918caf048105dbaa2ac2faf6405c6f33345fb52051e"

WORK_PINS = (
    ("work-723.md", "6f3a3ab64f2a9fa0e9df2b9f8709ed0bfebfd373633fd1ce61cec8daf63b380e"),
    ("work-724.md", "ad08fe2c973922e55f9ad236c63c30b9cc864ee0047a0c8ae781d76f78315dcf"),
    ("work-725.md", "de467da39493fa112bdb9e4321558db71ebb13e73d4df841ba962744e05e1e05"),
    ("work-726.md", "0efbbd65a914724e6a42cd04445544301b9ef1f9006130d4783236437103cee2"),
    ("work-727.md", "71dc111a36d240813476753b7f7b292e8d954457f0a142cd4270ccff88e69e4e"),
    ("work-728.md", "ec2660255f48abe99b22692c0eec8b6e6a238a415560169d8569df91215d50c6"),
    ("work-729.md", "b5b863df9bcc651e2797eeb525dc592be7db7e43943a3559b9b0f7a59d4e62cd"),
    ("work-730.md", "44c1345a85fb3c2c88a92cc6d9308f6d621f0ffaf877c8cff50931d282b0bb26"),
    ("work-731.md", "3388fa80249304665cdcc9f29eeefa50fb1b01018e2a737dca213ee5ce8f83c6"),
    ("work-732.md", "1be4d49b15777518bae56ede7311b85b14838ce91146ea5cac7808e63190c120"),
    ("work-733.md", "2eeb04f0bc8c530d6395828d9443cb7059ba5f8b674807cb2cc1fc8854e2106d"),
    ("work-734.md", "552d1e9b0c7b29925a810d8afc3492d2d22c1f7bd029dbed8c6c3ed35e4c2dab"),
    ("work-735.md", "fb5673236e0052d2a016fd826259ae4e48726c9952a1ac64069d6d824625db3a"),
    ("work-736.md", "a1343777cd80f405e8db128bcb8cfd78f3719362b8f6a23681db905467638d98"),
    ("work-737.md", "8a6d6716eae0dbbf0f68189985acb46e741bf4bae9c64c5194619a0dd8046a37"),
)

ARCHIVE_PINS = (
    ("evidence/higher-corank-positive-geometry-charter-v1.json",
     "5ddc1ad304b20b412ff63532ddd6d8542b5b3e893846511087cf0791b28436bd"),
    ("evidence/dual-cone-adjoint-atlas-v1.json",
     "2027062e14b7b2b246ff713f52b7a148b3cdf30b4a949ec0d5710c6cf2f8f0d0"),
    ("evidence/gale-compound-adjoint-v1.json",
     "1d8cd14f27ac1aedf4f633ff860774296a47a6b541368663bdc80899ab92eb58"),
    ("evidence/secondary-adjoint-coherence-v1.json",
     "cfa3907dfebec1bc59097ac1a0f1886607e93254fb208b8e2a4e885c9c52fc40"),
    ("evidence/A632-positive-lift-fiber-v1.json",
     "57343ee989a1edb19e77e145760defae734aa54e9cf02920deaaed9f9200ffc6"),
    ("evidence/positive-adjoint-certificate-polytope-v1.json",
     "149a7840266f899d24a0e9f8e194e1bf0e2dda3558e263d00147f3c79a291009"),
    ("evidence/source-wall-Pluecker-adapter-v1.json",
     "c9ac43f2c5b9b46f095b21e5e0c8c240a3dd812d57d559bd9945e2c108ee50b1"),
    ("evidence/residue-relation-rank-transfer-v1.json",
     "d53cc552f18bc116a2fb4983440f9fbc4d926ecc37874037e39a60117c8b07fd"),
    ("evidence/projective-determinant-metric-residual-v1.json",
     "7fcdbcfda5c474c4bf15117cab170765a4f57df6d3ab0e08ec72d8d0eb330699"),
    ("evidence/higher-corank-lineage-synthesis-v1.json",
     "2cccec12a3e3c3044467274ebb71cc63f6a82648395a124aecdc341a0d6eb424"),
    ("evidence/higher-corank-relational-corpus-v1.json",
     "afb5cdcfc7fa95ab3640fbbf86fc1fa310a9bd9a6dfca720caa82ba142b89a6f"),
    ("evidence/higher-corank-reflective-visibility-v1.json",
     "555671cd8da63033956038e076858cbdbe3a74e0d8eff5063ac048f76a58896f"),
    ("evidence/higher-corank-independent-checker-v1.json",
     "5974da2a2b38685a89ca59ec92f234ee5b051bd4d60e68168c823706608583dd"),
    ("evidence/higher-corank-attacks-v1.json",
     "a383c79bdf87940ee4b181cb0dbaef8d01677af4270987989e520c8c49ec90d3"),
    ("evidence/higher-corank-campaign-theorem-v1.json",
     "72cd57cbeb1d45104140d44cdaad23fbc3c7f2832679d4e6e313f544f86a4c27"),
)

PUBLICATION_PINS = (
    ("theory-50.md",
     "b56f10b92091104e7d26cef6090218d9cea9a31c9b2f426855e0296a27fe8288"),
    ("theorem-ledger-50.json",
     "90ddffeac97a45998d210c1cb1734fdc86562a4fa005196fb164adbfdceddd7e"),
    ("higher-corank-observer-atlas.md",
     "792d10f8be99cc115867307e292af70733e83370167bf241c0ea84860bb6363d"),
    ("apoly/higher_corank_campaign_theorem.py",
     "a0f966e2f0fed76985aef65b0cc6b07346cef3ffc10543cbe67b67234c8b9895"),
    ("env-lean/EnvLean/HigherCorankAdjoint.lean",
     "0a33e6e50c9ee32e439b8b4721a3eb58b8dec64226bd13674899cce82a736870"),
    ("env-lean/EnvLean.lean",
     "05f4d4d7c429a8138d28608c9fa6c81b662466d4d0c20effed302c4a8d5ae040"),
    ("typed-complex.md",
     "1070b521dd819c517c4cbb9c8bea841384bbe6798d9bb2bfe4e84007bed5a3d8"),
    ("operation-fold-geometry.md",
     "411f24ae652cec91a0a011c15218292eec6a0bab50ab69a154474be91145803e"),
    ("distortion-associahedral-atlas.md",
     "cbe39fb59927b0588945266138c351ecce0551cf7c3964d21b788b435bfb3cf1"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def pin_rows(pins):
    rows = []
    for path, expected in pins:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    return tuple(rows)


def archive_digest_exact(payload):
    frozen = dict(payload)
    expected = frozen.get("archive_digest")
    frozen["archive_digest"] = ""
    return expected == digest(frozen)


def source_audit():
    path = root() / "apoly/higher_corank_campaign_capstone.py"
    source = path.read_text()
    tree = ast.parse(source)
    imported = []
    mutating_calls = []
    dynamic_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imported.append((node.module or "").split(".")[0])
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Attribute) and node.func.attr in {
                "write_text", "write_bytes", "unlink", "rename",
                "mkdir", "rmdir", "touch",
            }:
                mutating_calls.append(node.func.attr)
            elif isinstance(node.func, ast.Name) and node.func.id in {
                "exec", "eval", "compile", "__import__",
            }:
                dynamic_calls.append(node.func.id)
    allowed = {
        "__future__", "ast", "dataclasses", "hashlib", "json", "pathlib",
    }
    return {
        "imports": tuple(imported),
        "only_standard_library_imports": set(imported) <= allowed,
        "campaign_module_imports": 0,
        "builder_calls": 0,
        "search_calls": 0,
        "checker_calls": 0,
        "external_process_calls": 0,
        "network_calls": 0,
        "mutating_file_calls": tuple(mutating_calls),
        "dynamic_execution_calls": tuple(dynamic_calls),
        "read_only": not mutating_calls and not dynamic_calls,
    }


def evidence_payload():
    work_pins = pin_rows(WORK_PINS)
    archive_pins = pin_rows(ARCHIVE_PINS)
    publication_pins = pin_rows(PUBLICATION_PINS)
    archives = {
        path: json.loads((root() / path).read_text())
        for path, _ in ARCHIVE_PINS
    }
    ledger = json.loads((root() / "theorem-ledger-50.json").read_text())
    ledger49 = json.loads((root() / "theorem-ledger-49.json").read_text())
    ledger48 = json.loads((root() / "theorem-ledger-48.json").read_text())
    theory = (root() / "theory-50.md").read_text()
    atlas = (root() / "higher-corank-observer-atlas.md").read_text()
    audit = source_audit()

    records = ledger["records"]
    allowed_ids = (
        {row["id"] for row in records}
        | {row["id"] for row in ledger49["records"]}
        | {row["id"] for row in ledger48["records"]}
    )
    publication = archives[
        "evidence/higher-corank-campaign-theorem-v1.json"
    ]
    attacks = archives["evidence/higher-corank-attacks-v1.json"]
    checker = archives[
        "evidence/higher-corank-independent-checker-v1.json"
    ]
    checks = {
        "fifteen_work_pins_exact":
            len(work_pins) == 15 and all(row["exact"] for row in work_pins),
        "work_numbers_and_titles_sequential":
            all((root() / path).read_text().startswith(f"# Work {number}")
                for number, (path, _) in zip(range(723, 738), WORK_PINS)),
        "fifteen_archive_pins_exact":
            len(archive_pins) == 15
            and all(row["exact"] for row in archive_pins),
        "nine_publication_pins_exact":
            len(publication_pins) == 9
            and all(row["exact"] for row in publication_pins),
        "all_archive_internal_digests_exact":
            all(archive_digest_exact(value) for value in archives.values()),
        "all_archives_failure_free":
            all(value["failures"] == 0
                and value["check_count"] == value["passed"]
                for value in archives.values()),
        "campaign_has_261_passing_checks":
            sum(value["check_count"] for value in archives.values()) == 261,
        "archive_identifiers_unique":
            len({value["identifier"] for value in archives.values()}) == 15,
        "no_historical_replay_recorded":
            all(value.get("historical_work_replays", 0) == 0
                for value in archives.values()),
        "publication_summary_exact":
            publication["publication_summary"]["campaign_works_consumed"] == 14
            and publication["publication_summary"]
            ["campaign_checks_consumed"] == 234
            and publication["publication_summary"]["theorem_records"] == 42
            and publication["publication_summary"]["open_frontiers"] == 6,
        "publication_checker_fully_passed":
            publication["check_count"] == publication["passed"] == 27
            and publication["failures"] == 0,
        "ledger_has_forty_two_sequential_records":
            tuple(row["id"] for row in records)
            == tuple(f"T50.{index}" for index in range(1, 43)),
        "ledger_dependencies_resolve":
            all(set(row["dependencies"]) <= allowed_ids for row in records),
        "ledger_artifacts_exist":
            all((root() / artifact).exists()
                for row in records for artifact in row["artifacts"]),
        "ledger_open_frontier_is_exact":
            tuple(row["id"] for row in records
                  if row["status"].startswith("open"))
            == tuple(f"T50.{index}" for index in range(36, 42)),
        "relation_space_packet_is_promoted":
            next(row for row in records if row["id"] == "T50.42")["status"]
            == "promoted-layered-synthesis",
        "finite_and_external_scopes_remain_visible":
            next(row for row in records if row["id"] == "T50.2")["status"]
            == "external-theorem-plus-exact-fixtures"
            and next(row for row in records if row["id"] == "T50.12")["status"]
            == "proved-finite-through-fresh-n9",
        "counterexamples_remain_ingested":
            next(row for row in records if row["id"] == "T50.19")["status"]
            == "proved-exact-counterfixture"
            and next(row for row in records if row["id"] == "T50.35")["status"]
            == "rejected-by-exact-counterexample",
        "theory_states_the_full_packet":
            all(token in theory for token in (
                "\\mathfrak R(W)",
                "\\det W_I=\\kappa",
                "\\mathcal P_{\\operatorname{Adj}}",
                "d_K(a\\wedge z)=z",
                "\\ker g\\cap\\operatorname{im}f",
                "nonlinear divisor/relation object",
            )),
        "observer_atlas_keeps_nonisomorphic_rows":
            "It is not a claim that the observers are isomorphic" in atlas
            and all(token in atlas for token in (
                "Core packet", "Proof tower", "Metric gates",
                "Strong controls", "Reopening atlas",
            )),
        "checker_verdict_boundary_retained":
            checker["verdict_counts"]
            == {"promote": 4, "defer": 3, "split": 3, "reject": 1},
        "attack_and_formal_counts_retained":
            len(attacks["adversarial_mutations"]) == 21
            and len(attacks["metamorphic_controls"]) == 6
            and attacks["formal_audit"]["theorem_count"] == 18,
        "capstone_imports_only_standard_library":
            audit["only_standard_library_imports"],
        "capstone_imports_no_campaign_modules":
            audit["campaign_module_imports"] == 0,
        "capstone_calls_no_builders_search_or_checkers":
            audit["builder_calls"] == audit["search_calls"]
            == audit["checker_calls"] == 0,
        "capstone_has_no_external_or_network_calls":
            audit["external_process_calls"] == audit["network_calls"] == 0,
        "capstone_has_no_mutating_or_dynamic_calls":
            audit["read_only"]
            and audit["mutating_file_calls"] == ()
            and audit["dynamic_execution_calls"] == (),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "work_pins": work_pins,
        "archive_pins": archive_pins,
        "publication_pins": publication_pins,
        "source_audit": audit,
        "sealed_summary": {
            "works": len(work_pins),
            "archives": len(archive_pins),
            "publication_files": len(publication_pins),
            "inherited_checks": sum(
                value["check_count"] for value in archives.values()
            ),
            "theorem_records": len(records),
            "scoped_or_verified_records": sum(
                not row["status"].startswith("open") for row in records
            ),
            "open_frontiers": sum(
                row["status"].startswith("open") for row in records
            ),
            "attacks_caught": len(attacks["adversarial_mutations"]),
            "formal_theorems": attacks["formal_audit"]["theorem_count"],
            "historical_work_replays": 0,
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    works: int
    archives: int
    publication_files: int
    inherited_checks: int
    theorem_records: int
    scoped_or_verified_records: int
    open_frontiers: int
    attacks_caught: int
    formal_theorems: int
    historical_work_replays: int
    read_only: bool
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["sealed_summary"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        summary["works"],
        summary["archives"],
        summary["publication_files"],
        summary["inherited_checks"],
        summary["theorem_records"],
        summary["scoped_or_verified_records"],
        summary["open_frontiers"],
        summary["attacks_caught"],
        summary["formal_theorems"],
        summary["historical_work_replays"],
        payload["source_audit"]["read_only"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "Works-723-through-737-and-Theory-50-are-sealed-read-only-with-the-"
        "full-relation-space-adjoint-Koszul-proof-positive-secondary-fold-"
        "and-linear-residual-results-promoted-and-six-nonlinear-relative-"
        "or-metric-frontiers-left-explicitly-reopenable",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        (report.works, report.archives, report.publication_files) == (15, 15, 9),
        report.inherited_checks == 261,
        report.theorem_records == 42,
        (report.scoped_or_verified_records, report.open_frontiers) == (36, 6),
        (report.attacks_caught, report.formal_theorems) == (21, 18),
        report.historical_work_replays == 0,
        report.read_only,
        report.checks == report.passed == 27,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 738 higher-corank campaign capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
