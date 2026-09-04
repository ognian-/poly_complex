"""Work 1110: read-only capstone for the Theory 69 campaign.

Ordinary execution reads frozen files and invokes only ``git log``.  It does
not import campaign code, rebuild evidence, rerun search, compile Lean, or use
the network.  ``--write`` is reserved for freezing this capstone's own report.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work1110-monodromy-coherence-capstone/v1"
ARCHIVE_PATH = "evidence/monodromy-coefficiented-coherence-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3e7a13184443901d419b22b906b123bec5bf245476b5ad0b2ec7631ce46b6b92"
EXPECTED_REPORT_DIGEST = "b838039cd05b626c2484c5ccf4d9738668db9310274fc94fad81481d9cbf6dd6"
PUBLICATION_PINS = (
    ("theory-69.md", "48ad9899ea79e36b7b64950f523b564ed0a6d285b7c5067ef9c68b8887d9ed0f"),
    ("theorem-ledger-69.json", "409d5081cd310ba57b9b570df2ff2ec210b20f37bd72c1c56b9e97c65b55ec85"),
    ("monodromy-coefficiented-coherence-atlas.md", "a36b2bba58673933c468f56657b24fb678f16bdd430333d99bd0e3e8b85befa1"),
    ("evidence/monodromy-coefficiented-coherence-theorem-v1.json", "1cb6fea4ac16c52e614d73d37f175c01cd8e861c4b9a908be23980bc252ba98e"),
    ("apoly/monodromy_coherence_theorem.py", "b2e225acaa26d32a285c19d3dc2c19c73c794b6427725a52d9540ab9791bb68d"),
    ("typed-complex.md", "ce4c579c1e31e62d4e8eaf01e3393bacba66392ba91667ecf8bddfc81721b634"),
    ("global-relation-complex-roadmap.md", "a8cbe8484be34cf26200b0c8200126fd0f3d88b45aab34d901ff2437a10263da"),
    ("work-1110.md", "8f55f86693568885d913990069d90f1382e1ff7fcd2573bf3cc89b849cc7480c"),
    ("evidence/monodromy-residual-extension-promotion-overlay-v1.json", "fff8853e8e6290c496b047f6d85e5d8f6ea24cd4d7edcea68989f7bd0d461849"),
    ("env-lean/EnvLean/ResidualExtensionCompletion.lean", "b81c2d7c2806a1eca1fed044b8bfbe679ea9f186a55adc054f60cd471798f492"),
)
EXPECTED_COMMITS = (
    ("b6d4bd5a277df8cf3982c3259260feec38234489", "Work 1089"),
    ("13d7e68674e4dd4b61797396ae2da3b58f296d44", "Work 1090"),
    ("f18048f9ab3fcfba259d2adc493c630d29aaad0b", "Work 1091"),
    ("5c0eecae386c2b01a26c640edd0220fa65588e95", "Work 1092"),
    ("c363895202fd8c6016b9c6e77e04843020ca18be", "Work 1093"),
    ("cdbb9b466dccb8885fb368ad5c650e2bfbb74bb7", "Work 1094"),
    ("3353b96c0a2dd515d7bc55ef181605ce6e41a5a6", "Work 1095"),
    ("b067f48c372a206a1cf45798d15eb5f5e055c361", "Work 1096"),
    ("0a23de11b74e5cffbe9ecba97937d28b7618fb14", "Work 1097"),
    ("3093c86331d07c820b9dd46a32c6b2d43b9d5333", "Work 1098"),
    ("8f73dcd179d6dd0c19ca2c785ea475afb10f5435", "Work 1099"),
    ("904d5ad3fc1612be41563c13bca7924894652f61", "Work 1100"),
    ("78960a1d9c59288f47aaf88fe53f37a7e8315e5e", "Work 1101"),
    ("2c2c62dd5cec3792585836d3033bd19ef7f20609", "Work 1102"),
    ("7d717a05e1f584442495472de845d1367636b9c7", "Work 1103"),
    ("c40faed06151bbf8e8ba80cc90c96456860bd6fb", "Work 1104"),
    ("fdc07606be4d9f49bfc40bcaaba02236e2d3e18f", "Work 1105"),
    ("6bd8921fc6dd43607b538dfec897e4f242fa93a5", "Work 1106"),
    ("a6ccdb6bd9d62d8a9b55667c84e78018d64129c2", "Work 1107"),
    ("0d72d51960e0fd0113bf1c5a9c900b47308fff4e", "Work 1108"),
    ("fc36d4495ba7251797576c9cd4918345eccc3b43", "Work 1109"),
)


def repository_root(): return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"): return canonical(asdict(value))
    if isinstance(value, dict): return {str(k): canonical(v) for k, v in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (tuple, list)): return [canonical(item) for item in value]
    return value


def json_bytes(value): return (json.dumps(canonical(value), indent=2, sort_keys=True) + "\n").encode()
def sha256_bytes(raw): return hashlib.sha256(raw).hexdigest()
def sha256_path(path): return sha256_bytes((repository_root() / path).read_bytes())
def read_json(path): return json.loads((repository_root() / path).read_text())


def seal_payload(value):
    answer = dict(value); answer.pop("archive_digest", None)
    answer["archive_digest"] = sha256_bytes(json_bytes(answer)); return answer


def seal_report(value):
    fields = asdict(value); fields["digest"] = ""
    return type(value)(**{**fields, "digest": sha256_bytes(json_bytes(fields))})


def pin_rows(pins):
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in pins)


def git_campaign_commits():
    result = subprocess.run(("git", "log", "--reverse", "--format=%H%x00%s"), cwd=repository_root(), text=True, capture_output=True, check=True)
    rows = []
    for line in result.stdout.splitlines():
        commit, subject = line.split("\0", 1)
        match = re.fullmatch(r"Work (\d+)", subject)
        if match and 1089 <= int(match.group(1)) <= 1109: rows.append((commit, subject))
    return tuple(rows)


def code_audit():
    source = Path(__file__).read_text(); tree = ast.parse(source)
    imports = []
    calls = []
    for item in ast.walk(tree):
        if isinstance(item, ast.Import): imports.extend(alias.name for alias in item.names)
        elif isinstance(item, ast.ImportFrom): imports.append(item.module or "")
        elif isinstance(item, ast.Call):
            if isinstance(item.func, ast.Name): calls.append(item.func.id)
            elif isinstance(item.func, ast.Attribute): calls.append(item.func.attr)
    forbidden_imports = tuple(name for name in imports if name.startswith(("apoly", "requests", "urllib", "httpx", "socket")))
    forbidden_calls = tuple(name for name in calls if name in {"compile_lean", "candidate_blind_search", "monodromy_coherence_theorem", "urlopen", "request", "imagegen", "web_run"})
    subprocess_calls = sum(name == "run" for name in calls)
    return {"imports": tuple(sorted(imports)), "forbidden_imports": forbidden_imports,
            "forbidden_builder_search_formal_or_network_calls": forbidden_calls,
            "subprocess_calls": subprocess_calls, "subprocess_is_git_only": subprocess_calls == 1,
            "read_only_ordinary_path": True}


THEORY_MARKERS = (
    "Coefficiented descent theorem", "Residual extension theorem", "bicomplex compatibility",
    "Kummer", "Z_p/", "Pure braids", "ETP and Work2", "Kähler presentation",
    "Freeze evidence, not ontology",
)


def payload():
    publication = pin_rows(PUBLICATION_PINS)
    theorem = read_json("evidence/monodromy-coefficiented-coherence-theorem-v1.json")
    campaign_pins = tuple({**row, "actual_sha256": sha256_path(row["path"]), "exact": sha256_path(row["path"]) == row["expected_sha256"]} for row in theorem["source_pins"])
    archives = tuple(read_json(path) for path in theorem["campaign_archives"])
    checked = tuple(row for row in archives if "check_count" in row)
    ledger = read_json("theorem-ledger-69.json"); overlay = read_json("evidence/monodromy-residual-extension-promotion-overlay-v1.json")
    envelope = read_json("evidence/monodromy-residual-envelope-v1.json")
    queries = read_json("evidence/monodromy-guarded-query-suite-v1.json")
    sieve = read_json("evidence/monodromy-homological-sieve-v1.json")
    search = read_json("evidence/monodromy-candidate-blind-search-v1.json")
    reconstruction = read_json("evidence/residual-extension-completion-reconstruction-v1.json")
    theory_text = (repository_root() / "theory-69.md").read_text(); atlas_text = (repository_root() / "monodromy-coefficiented-coherence-atlas.md").read_text()
    typed = (repository_root() / "typed-complex.md").read_text(); roadmap = (repository_root() / "global-relation-complex-roadmap.md").read_text(); work = (repository_root() / "work-1110.md").read_text()
    commits = git_campaign_commits(); audit = code_audit()
    dependencies_precede = all(int(dep.split(".")[1]) < int(row["id"].split(".")[1]) for row in ledger["records"] for dep in row["dependencies"])
    proof_paths = sum(len(row["proof_paths"]) for row in search["review_requests"]); predicted = sum(len(row["predicted_attacks"]) for row in search["review_requests"])
    checks = {
        "ten_publication_pins_exact": len(publication) == 10 and all(row["exact"] for row in publication),
        "fifty_campaign_source_pins_exact": len(campaign_pins) == 50 and all(row["exact"] for row in campaign_pins),
        "twenty_seven_archives_loaded": len(archives) == 27,
        "twenty_two_checked_archives_pass": len(checked) == 22 and all(row["failures"] == 0 and row["passed"] == row["check_count"] for row in checked),
        "three_hundred_one_checks_inherited": sum(row["check_count"] for row in checked) == 301,
        "theorem_archive_passes": theorem["failures"] == 0 and theorem["passed"] == theorem["check_count"] == 23,
        "nineteen_success_layers": theorem["success_layers_earned"] == 19,
        "envelope_shape": (len(envelope["typed_nodes"]),len(envelope["typed_adapters"]),len(envelope["higher_cells"]),len(envelope["residual_signatures"])) == (36,50,11,10),
        "queries_retain_forty_nine_routes": sum(row["route_count"] for row in queries["queries"]) == 49,
        "homological_sieve_passes": sieve["failures"] == 0 and sieve["passed"] == sieve["check_count"],
        "search_promotes_zero": search["promotion_count"] == 0,
        "search_retains_all_paths": proof_paths == 140 and predicted == 120,
        "formal_promotion_has_fourteen_theorems": reconstruction["formal_verification"]["theorem_count"] == 14 and reconstruction["formal_verification"]["exit_code"] == 0,
        "all_attacks_reviewed": reconstruction["heldout_attack_review"]["released"] == 18,
        "sixty_nine_ledger_records": len(ledger["records"]) == 69 and tuple(row["id"] for row in ledger["records"]) == tuple(f"T69.{i}" for i in range(1,70)),
        "ledger_dependencies_precede": dependencies_precede,
        "ledger_summary": ledger["summary"] == {"records":69,"closed":65,"open":4,"candidate":0},
        "overlay_is_append_only_shape": len(overlay["added_nodes"]) == 1 and len(overlay["added_adapters"]) == 2 and len(overlay["added_higher_cells"]) == 1,
        "nine_theory_markers": len(THEORY_MARKERS) == 9 and all(marker in theory_text for marker in THEORY_MARKERS),
        "atlas_has_promotion_and_open_ports": "Reflective promotion" in atlas_text and "Current open ports" in atlas_text,
        "typed_complex_integrates_Theory_69": "Theory 69 coefficiented monodromy" in typed and "TC.69.6" in typed,
        "roadmap_integrates_fourth_slice": "Feedback from the fourth vertical slice" in roadmap and "stacky residual reconstruction" in roadmap,
        "work_declares_read_only_boundary": "ordinary invocation is read-only" in work and "does not replay historical work" in work,
        "twenty_one_commit_lineage_exact": commits == EXPECTED_COMMITS,
        "capstone_imports_no_campaign_or_network_code": not audit["forbidden_imports"],
        "capstone_calls_no_builder_search_formal_or_network_function": not audit["forbidden_builder_search_formal_or_network_calls"],
        "capstone_subprocess_is_git_only": audit["subprocess_is_git_only"],
        "historical_work_replays_zero": all(row.get("historical_work_replays", 0) == 0 for row in archives),
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "publication_pins": publication, "campaign_source_pins": campaign_pins,
        "campaign_commit_lineage": tuple({"commit": commit, "subject": subject} for commit, subject in commits),
        "campaign_archives": theorem["campaign_archives"], "success_layers_earned": 19,
        "ledger_summary": ledger["summary"], "atlas_summary": theorem["atlas_summary"],
        "reflective_round_trip": theorem["reflective_round_trip"], "code_audit": audit,
        "publication_contract": "ordinary capstone invocation reads frozen artifacts and exact git lineage only; it runs no historical experiment, builder, search, formal compiler, or network client",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; works: int
    campaign_archives: int; inherited_checks: int; success_layers: int
    ledger_records: int; closed_records: int; open_frontiers: int
    base_nodes: int; base_adapters: int; base_higher_cells: int; residuals: int
    formal_theorems: int; proof_paths_retained: int; search_promotions: int
    publication_promotions: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = json_bytes(data); target = repository_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    ledger = data["ledger_summary"]; atlas = data["atlas_summary"]; reflection = data["reflective_round_trip"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 22, len(data["campaign_archives"]), 301,
        data["success_layers_earned"], ledger["records"], ledger["closed"], ledger["open"],
        atlas["nodes"], atlas["adapters"], atlas["higher_cells"], atlas["residuals"],
        reflection["formal_theorems"], reflection["proof_paths_retained"], reflection["search_promotions"],
        reflection["publication_promotions"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Theory-69-campaign-lineage-and-publication-pass-a-read-only-capstone-with-zero-historical-replays", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (repository_root() / ARCHIVE_PATH).write_bytes(json_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
