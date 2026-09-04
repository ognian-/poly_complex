"""Work 1088: read-only publication audit for Theory 68.

The ordinary invocation reads frozen JSON/Markdown and uses subprocess only
for a read-only git lineage query.  It does not import campaign builders,
replay experiments, rerun search, invoke a formal compiler, or contact the
network.  ``--write`` is the one-time mechanical archive publisher.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import subprocess
from dataclasses import asdict, dataclass
from pathlib import Path


IDENTIFIER = "Coh_poly/work1088-determinant-overlap-arithmetic-capstone/v1"
ARCHIVE_PATH = "evidence/determinant-overlap-arithmetic-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e43e85e54400880c031ef3863da9e5ef8ab1124d3e9c7fa026da7eaca178b0e9"
EXPECTED_REPORT_DIGEST = "4f65a813351a65403c14d3c5b136a745e7c9af7cc05f74058771d04b663edfb2"

PUBLICATION_PINS = (
    ("apoly/determinant_overlap_arithmetic_theorem.py", "b561a7ab1953a5a1bc800cf21312945a67db94a3c389122ed53950c7d08c0ee5"),
    ("theory-68.md", "e522135dd69a5fb9f8cdf145418256c6359e0ae2793e7b66d869d9a6f805ec4f"),
    ("theorem-ledger-68.json", "2547b976ae7bf554d89f0c71d7a19ad56bd1073af07b0d79013748e4f1aa915b"),
    ("determinant-overlap-arithmetic-atlas.md", "c86f0bbce324509924e644a95bfaab9b3beeb38d69a90369bb12930d7cc111f9"),
    ("evidence/determinant-overlap-arithmetic-promotion-overlay-v1.json", "873c67fa045d24546e9756899ced10391da29449ee986ef41cc5947547d7662e"),
    ("evidence/determinant-overlap-arithmetic-theorem-v1.json", "41852f05987ce6fa143233b1c81ed7fb7fca374d8d16aba1f8436ed777893b92"),
    ("typed-complex.md", "6d05a64a310f5c51d498bb466306ee088d2dcc8ae4572faf4a46b1f024085499"),
    ("global-relation-complex-roadmap.md", "bb85a881ac5790b459c874a4f069c5db51cbfac7a2cbaf8905b244e4302ba88d"),
    ("work-1088.md", "d0c53206b1d6a7fd5392abb6860fc9d3898c4bad24e0c51418574e9dbf283e52"),
)

EXPECTED_COMMITS = (
    ("b40820f6e93a6a7d7f2f7f7927644e1ece6266cd", "Work 1067"),
    ("dce5be9543b71f20d5e0b5573aaf2e4a101f4406", "Work 1068"),
    ("912b950957e3e22d7a5f3fac48aa2fa37c52de12", "Work 1069"),
    ("d9735cf466dca326c6b03e31446b6366ce63594b", "Work 1070"),
    ("0d3309e2d1adf50264e7d14bb607fc0bde47e361", "Work 1071"),
    ("e638f66200e71b824b29a76edaf919870ba29dd3", "Work 1072"),
    ("9e1d6b1807a98cb1095339f98d7481036eebaa6d", "Work 1073"),
    ("9757eb64c29330972c6f31bb379ad413c4003bb8", "Work 1074"),
    ("225e008f7bb10bc3affe26c97ee3e5cfa662f864", "Work 1075"),
    ("63f0d4b0393b06b0a0ef4b4105e87ad93594a3f2", "Work 1076"),
    ("03ea3586a9142a9199e0c54072990b38bf7753d8", "Work 1077"),
    ("4827be3a6d557d4b7df0bee5331455fd6b4564ff", "Work 1078"),
    ("124ed58ca99df14d167994ebed34e8bb794a5524", "Work 1079"),
    ("38c78d9c7e688415390907d4c0d3791765295f37", "Work 1080"),
    ("6554eafc88841b7c9d098fe154f4787f3a232f77", "Work 1081"),
    ("27e340dcf0e789aadf64c1bab3f05414e549a9a9", "Work 1082"),
    ("9afa6de5c112d4d536546e2cbb41baaa9d619277", "Work 1083"),
    ("0ab644d49b06d8285e4cf643bc824852f7b76221", "Work 1084"),
    ("569dc0a295c53c213598b530634a319a4867d114", "Work 1085"),
    ("f20438b92000904c231a99d05b3da1ec5ed621ab", "Work 1086"),
    ("e9e51253ae090f48bd9f3cc48cf743a9b8071ffc", "Work 1087"),
)

THEORY_MARKERS = (
    "# Theory 68",
    "Central theorem",
    "determinant coefficient is a section",
    "derived zero retains",
    "Pullback and descent",
    "Fold multiplies sections",
    "Classical and metric discriminants",
    "Factor overlap is homological higher incidence",
    "ETP and Work2",
    "EML folding becomes quadratic",
    "Frobenius--Witt arithmetic",
    "Arithmetic cotangent supplies fold",
    "Perfectoid and prismatic zeros",
    "Kähler tree discriminant",
    "Residual cohomology is the common shape",
    "Reflectivity has completed",
    "Mature conclusion and frontier",
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return canonical(asdict(value))
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    return value


def json_bytes(value):
    return (json.dumps(canonical(value), indent=2, sort_keys=True) + "\n").encode()


def sha256_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def sha256_path(path):
    return sha256_bytes((root() / path).read_bytes())


def seal_payload(value):
    result = dict(value)
    result.pop("archive_digest", None)
    result["archive_digest"] = sha256_bytes(json_bytes(result))
    return result


def seal_report(report):
    values = asdict(report)
    values["digest"] = ""
    return type(report)(**{**values, "digest": sha256_bytes(json_bytes(values))})


def pin_rows(pins):
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in pins)


def git_campaign_commits():
    result = subprocess.run(
        ("git", "log", "--reverse", "--format=%H%x00%s"),
        cwd=root(), text=True, capture_output=True, check=True,
    )
    subjects = {subject for _, subject in EXPECTED_COMMITS}
    rows = []
    for line in result.stdout.splitlines():
        commit, subject = line.split("\x00", 1)
        if subject in subjects:
            rows.append((commit, subject))
    return tuple(rows)


def code_audit():
    source = Path(__file__).read_text()
    tree = ast.parse(source)
    imports = tuple(sorted({
        alias.name.split(".")[0]
        for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names
    } | {
        node.module.split(".")[0]
        for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module
    }))
    subprocess_calls = []
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "subprocess"):
            command = None
            if (node.args and isinstance(node.args[0], (ast.Tuple, ast.List))
                    and node.args[0].elts and isinstance(node.args[0].elts[0], ast.Constant)):
                command = node.args[0].elts[0].value
            subprocess_calls.append(command)
    forbidden_runtime_calls = (
        "compile" + "_lean(",
        "blind" + "_search(",
        "requests" + ".get(",
        "urllib" + ".request(",
    )
    return {
        "imports": imports,
        "subprocess_calls": tuple(subprocess_calls),
        "subprocess_is_git_only": subprocess_calls == ["git"],
        "no_campaign_import": not any(name.startswith(("apoly", "determinant_", "cotangent_")) for name in imports),
        "no_network_import": not any(name in {"requests", "urllib", "socket", "httpx"} for name in imports),
        "no_builder_search_formal_or_network_call": not any(token in source for token in forbidden_runtime_calls),
    }


def payload():
    publication_pins = pin_rows(PUBLICATION_PINS)
    theorem = json.loads((root() / "evidence/determinant-overlap-arithmetic-theorem-v1.json").read_text())
    campaign_pins = tuple({
        **row,
        "actual_sha256": sha256_path(row["path"]),
        "exact": sha256_path(row["path"]) == row["expected_sha256"],
    } for row in theorem["source_pins"])
    archives = tuple(json.loads((root() / "evidence" / name).read_text()) for name in theorem["campaign_archives"])
    checked_archives = tuple(row for row in archives if "check_count" in row)
    corpus = next(row for row in archives if row["identifier"].endswith("reflection-corpus/v1"))
    attacks = next(row for row in archives if row["identifier"].endswith("heldout-attacks/v1"))
    base_atlas = next(row for row in archives if "relation-atlas/v1" in row["identifier"])
    queries = next(row for row in archives if "queries-evidence/v1" in row["identifier"])
    search = next(row for row in archives if "blind-search-evidence/v1" in row["identifier"])
    reconstruction = next(row for row in archives if "reconstruction-evidence/v1" in row["identifier"])
    ledger = json.loads((root() / "theorem-ledger-68.json").read_text())
    overlay = json.loads((root() / "evidence/determinant-overlap-arithmetic-promotion-overlay-v1.json").read_text())
    theory = (root() / "theory-68.md").read_text()
    atlas_text = (root() / "determinant-overlap-arithmetic-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    roadmap = (root() / "global-relation-complex-roadmap.md").read_text()
    work = (root() / "work-1088.md").read_text()
    commits = git_campaign_commits()
    audit = code_audit()
    route_count = sum(len(row["routes"]) for row in queries["queries"])
    proof_paths = sum(len(row["proof_paths"]) for row in search["review_requests"])
    dependencies_precede = all(
        int(dependency.split(".")[1]) < int(record["id"].split(".")[1])
        for record in ledger["records"] for dependency in record["dependencies"]
    )
    checks = {
        "nine_publication_pins_exact": len(publication_pins) == 9 and all(row["exact"] for row in publication_pins),
        "forty_eight_campaign_source_pins_exact": len(campaign_pins) == 48 and all(row["exact"] for row in campaign_pins),
        "twenty_five_campaign_archives_loaded": len(archives) == 25,
        "twenty_three_checked_archives_pass": len(checked_archives) == 23 and all(row["failures"] == 0 and row["passed"] == row["check_count"] for row in checked_archives),
        "three_hundred_fifty_two_checks_inherited": sum(row["check_count"] for row in checked_archives) == 352,
        "theorem_archive_passes": theorem["failures"] == 0 and theorem["passed"] == theorem["check_count"] == 26,
        "nineteen_success_layers_earned": theorem["success_layers_earned"] == 19,
        "base_atlas_immutable_shape": (len(base_atlas["nodes"]),len(base_atlas["edges"]),len(base_atlas["higher_cells"]),len(base_atlas["grammar"]),len(base_atlas["failed_guards"])) == (19,23,10,10,14),
        "twelve_queries_fifteen_routes": len(queries["queries"]) == 12 and route_count == 15,
        "fifty_seven_anonymous_rows": len(corpus["rows"]) == 57,
        "blind_search_promoted_zero": search["promotion_count"] == 0,
        "eighteen_requests_ninety_paths": len(search["review_requests"]) == 18 and proof_paths == 90,
        "six_overclaims_rejected": len(search["data_rejections"]) == 6,
        "fourteen_attacks_were_held_out": not attacks["visible_to_blind_search"] and len(attacks["rows"]) == 14,
        "selection_preceded_reveal": reconstruction["checks"]["top_candidate_selected_before_reveal"],
        "all_attacks_reviewed": reconstruction["hostile_review"]["all_rows_reviewed"] and len(reconstruction["hostile_review"]["reviewed"]) == 14,
        "formal_certificate_frozen": reconstruction["formal_verification"]["theorem_count"] == 14 and reconstruction["formal_verification"]["exit_code"] == 0 and reconstruction["formal_verification"]["source_sha256"] == "84caaf05065f8d83e0fdf6d32f7b31c3621f252d63da960d2e6399d2e35e92da",
        "integral_nonsplit_boundary_retained": reconstruction["hostile_review"]["integral_gauge_attack"]["corrected_additive_group_has_order_four_element"],
        "sixty_eight_ordered_ledger_records": len(ledger["records"]) == 68 and tuple(row["id"] for row in ledger["records"]) == tuple(f"T68.{index}" for index in range(1,69)),
        "ledger_dependencies_precede": dependencies_precede,
        "ledger_summary_sixty_four_closed_four_open": ledger["summary"]["closed"] == 64 and ledger["summary"]["open"] == 4 and ledger["summary"]["candidate"] == 0,
        "overlay_adds_exactly_one_each": all(len(overlay[key]) == 1 for key in ("node_additions","edge_additions","higher_cell_additions","grammar_additions")),
        "overlay_preserves_base_paths_and_attacks": not overlay["base_atlas"]["rewritten"] and overlay["preservation"]["proof_paths_retained"] == 90 and overlay["preservation"]["attacks_retained"] == 14,
        "seventeen_theory_markers": len(THEORY_MARKERS) == 17 and all(marker in theory for marker in THEORY_MARKERS),
        "publication_atlas_has_promotion_and_ports": "The reflective promotion" in atlas_text and "Current open ports" in atlas_text,
        "typed_complex_integrates_Theory_68": "Theory 68 determinant sections and residual cohomology" in typed and "TC.68.6" in typed,
        "roadmap_integrates_third_slice": "Feedback from the third vertical slice" in roadmap and "branch-sensitive coefficiented" in roadmap,
        "work_states_read_only_boundary": "ordinary invocation is read-only" in work and "not replay historical work" in work,
        "twenty_one_commit_lineage_exact": commits == EXPECTED_COMMITS,
        "capstone_subprocess_is_git_only": audit["subprocess_is_git_only"],
        "capstone_has_no_campaign_or_network_import": audit["no_campaign_import"] and audit["no_network_import"],
        "capstone_runs_no_builder_search_formal_or_network_call": audit["no_builder_search_formal_or_network_call"],
        "historical_work_replays_zero": all(row.get("historical_work_replays",0) == 0 for row in archives),
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "publication_pins": publication_pins,
        "campaign_source_pins": campaign_pins,
        "campaign_commit_lineage": tuple({"commit": commit, "subject": subject} for commit, subject in commits),
        "campaign_archives": tuple(theorem["campaign_archives"]),
        "success_layers_earned": 19,
        "ledger_summary": ledger["summary"],
        "atlas_summary": {
            "base": {"nodes":19,"edges":23,"higher_cells":10,"grammar":10,"failed_guards":14},
            "publication_overlay": {"nodes":1,"edges":1,"higher_cells":1,"grammar":1},
        },
        "reflective_round_trip": {
            "search_promotions": 0,
            "publication_promotions": 1,
            "review_requests": 18,
            "proof_paths_retained": 90,
            "withheld_attacks_reviewed": 14,
            "formal_theorems": 14,
        },
        "code_audit": audit,
        "publication_contract": "ordinary capstone execution reads frozen artifacts and exact git lineage only; it runs no historical experiment, reflective search, formal compiler, or network call",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
        "conclusion": "the-third-roadmap-slice-is-complete-with-Theory-68-a-typed-residual-cohomology-atlas-and-one-independently-formalized-self-catalytic-grammar-extension",
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    works: int
    campaign_archives: int
    inherited_checks: int
    success_layers: int
    ledger_records: int
    closed_records: int
    open_frontiers: int
    base_nodes: int
    base_edges: int
    base_higher_cells: int
    formal_theorems: int
    proof_paths_retained: int
    search_promotions: int
    publication_promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def report_from(data, committed):
    raw = json_bytes(data)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 22,
        len(data["campaign_archives"]), 352, data["success_layers_earned"],
        data["ledger_summary"]["records"], data["ledger_summary"]["closed"],
        data["ledger_summary"]["open"], data["atlas_summary"]["base"]["nodes"],
        data["atlas_summary"]["base"]["edges"], data["atlas_summary"]["base"]["higher_cells"],
        data["reflective_round_trip"]["formal_theorems"],
        data["reflective_round_trip"]["proof_paths_retained"],
        data["reflective_round_trip"]["search_promotions"],
        data["reflective_round_trip"]["publication_promotions"],
        data["check_count"]+1, data["passed"]+int(committed),
        data["failures"]+int(not committed), 0,
        "Theory-68-closes-all-nineteen-charter-layers-and-adds-one-formally-certified-correction-cocycle-production-without-replaying-history-or-collapsing-residual-species",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    data = payload()
    raw = json_bytes(data)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(raw)
    committed = (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    report = report_from(data, committed)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
