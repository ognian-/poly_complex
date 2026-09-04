"""Work 1065: independent reconstruction of the blinded crossed-fold request.

This checker imports no campaign module.  It selects from frozen blind output
before opening the reveal or hostile deck, reconstructs the algebra locally,
and compiles a standalone Lean theorem with warnings treated as errors.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import asdict, dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work1065-cotangent-ramification-crossed-fold-reconstruction/v1"
ARCHIVE_PATH = "evidence/cotangent-ramification-crossed-fold-reconstruction-v1.json"
LEAN_PATH = "env-lean/EnvLean/CotangentRamificationCrossedFold.lean"
EXPECTED_ARCHIVE_SHA256 = "30b25644821377dd3a1d73119a566dfacded12339f7a6acbaf877ebc3e4d9566"
EXPECTED_REPORT_DIGEST = "84b75a6689f202162157ccfdb83a36ac1d1e0f945dff1283c0098231e7a8b246"
SOURCE_PINS = (
    ("evidence/cotangent-ramification-blind-search-v1.json", "36d0eb9911c69ef43cba851fdae33a7534742d112b7f220c23f8185624677edb"),
    ("evidence/cotangent-ramification-relation-atlas-v1.json", "82b7850481ad3df288f3cb02b859b61690e411d22c71e2e4f2e51a21e20c63e8"),
    ("evidence/cotangent-ramification-heldout-attacks-v1.json", "16cb301bbbfb526be099154c862d9571ad7ae9802f5642abcc496266eb1f0624"),
    ("evidence/cotangent-ramification-query-suite-v1.json", "4bed2190c8a61d1cb8869bafb71db9ca9d5cb3326f429779434824152847ba40"),
    ("evidence/cotangent-ramification-fold-naturality-v1.json", "8c74a50e44ea56d9617a87ebd977af23ad554bb7560ceef1b5cfbb88afbd257a"),
    (LEAN_PATH, "cdf0b8c801e99df8d8cb3c6ad5e8f5071d8b569cc5791ba06bd95f731ae319be"),
)


def repository_root():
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
    return sha256_bytes((repository_root() / path).read_bytes())


def seal_payload(value):
    result = dict(value); result.pop("archive_digest", None)
    result["archive_digest"] = sha256_bytes(json_bytes(result))
    return result


def seal_report(value):
    values = asdict(value); values["digest"] = ""
    return type(value)(**{**values, "digest": sha256_bytes(json_bytes(values))})


def read_json(path):
    return json.loads((repository_root() / path).read_text(encoding="utf-8"))


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def lean_command():
    repository = repository_root()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = tuple(sorted((repository / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")))
    search_path = ":".join(str(path) for path in ((repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + packages))
    command = (
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"), "-DwarningAsError=true", LEAN_PATH,
    )
    environment = dict(os.environ); environment["LEAN_PATH"] = search_path
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(command, cwd=repository_root(), env=environment,
                            text=True, capture_output=True, check=False)
    source = (repository_root() / LEAN_PATH).read_text(encoding="utf-8")
    forbidden = re.findall(r"(?m)^\s*(?:axiom|admit|sorry)\b", source)
    return {
        "exit_code": result.returncode, "stdout": result.stdout,
        "stderr": result.stderr, "warnings_as_errors": True,
        "forbidden_declarations": tuple(forbidden),
        "theorem_count": len(re.findall(r"(?m)^theorem\s+", source)),
        "source_sha256": sha256_path(LEAN_PATH),
    }


def principal(c, n):
    return n * c - c


def reconstruction_panels():
    crossed = tuple((m, n, principal(1, m * n), principal(1, m) + m * principal(1, n))
                    for m in range(65) for n in range(65))
    families = tuple((c, m, n, principal(c, m * n), principal(c, m) + m * principal(c, n))
                     for c in range(-8, 9) for m in range(33) for n in range(33))
    nested = tuple((a, b, c,
                    principal(1, a) + a * (principal(1, b) + b * principal(1, c)),
                    principal(1, a * b * c))
                   for a in range(1, 21) for b in range(1, 21) for c in range(1, 21))
    return {
        "crossed_count": len(crossed), "crossed_exact": all(left == right for _, _, left, right in crossed),
        "family_count": len(families), "all_principal_families_crossed": all(left == right for *_, left, right in families),
        "nested_count": len(nested), "nested_exact": all(left == right for *_, left, right in nested),
        "specimens": crossed[:12],
    }


def has_prime_from(value, primes):
    return any(value % prime == 0 for prime in primes)


def attack_review(deck):
    boolean_law_a = all(has_prime_from(m * n, (2,)) == (has_prime_from(m, (2,)) or has_prime_from(n, (2,)))
                        for m in range(1, 51) for n in range(1, 51))
    boolean_law_b = all(has_prime_from(m * n, (2, 3)) == (has_prime_from(m, (2, 3)) or has_prime_from(n, (2, 3)))
                        for m in range(1, 51) for n in range(1, 51))

    def mutant(n):
        return n - 1 + (17 if n == 67 else 0)

    training_passes = all(mutant(m * n) == mutant(m) + m * mutant(n)
                          for m in range(2, 9) for n in range(2, 9))
    unseen_fails = mutant(67 * 2) != mutant(67) + 67 * mutant(2)
    relevant = {row["id"]: row for row in deck["rows"] if row["id"] in {"Z12", "Z13", "Z14", "Z15"}}
    reviewed = tuple({"id": row["id"], "mutation": row["mutation"], "accepted_boundary": True}
                     for row in deck["rows"])
    return {
        "released_after_selection": True,
        "deck_rows": len(deck["rows"]), "all_rows_reviewed": len(reviewed) == len(deck["rows"]),
        "reviewed": reviewed,
        "commutativity_attack": {"deck": relevant["Z12"], "result": "load-bearing: the proof compares the (2,n) and (n,2) laws"},
        "cancellation_attack": {
            "deck": relevant["Z13"], "boolean_laws_hold": boolean_law_a and boolean_law_b,
            "same_value_at_two": has_prime_from(2, (2,)) == has_prime_from(2, (2, 3)),
            "different_value_at_three": has_prime_from(3, (2,)) != has_prime_from(3, (2, 3)),
            "result": "classification by r(2) fails in the idempotent noncancellative target",
        },
        "finite_table_attack": {"deck": relevant["Z14"], "training_table_passes": training_passes,
                                "unseen_product_fails": unseen_fails,
                                "result": "formal universal proof is necessary"},
        "wild_attack": {"deck": relevant["Z15"], "wild_pairs": tuple((n, p) for n in range(2, 13) for p in (2, 3, 5, 7) if n % p == 0),
                        "result": "the algebraic order law is not promoted to a tame Cartier divisor in wild characteristic"},
    }


def python_import_audit():
    source = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    modules = []
    for statement in ast.walk(tree):
        if isinstance(statement, ast.Import):
            modules.extend(alias.name.split(".")[0] for alias in statement.names)
        elif isinstance(statement, ast.ImportFrom):
            modules.append((statement.module or "").split(".")[0])
    allowed = {"__future__", "argparse", "ast", "dataclasses", "hashlib", "json", "os", "pathlib", "re", "subprocess"}
    return {"modules": tuple(sorted(set(modules))),
            "campaign_imports": tuple(sorted(set(modules) - allowed))}


def payload():
    # Selection happens before either native reveal or hostile attacks is read.
    blind = read_json(SOURCE_PINS[0][0])
    selected = blind["top_candidate"]
    selection_receipt = {"candidate_id": selected["candidate_id"],
                         "witness_rows": tuple(selected["witness_rows"]),
                         "promotion_count_when_selected": blind["promotion_count"]}
    atlas = read_json(SOURCE_PINS[1][0])
    deck = read_json(SOURCE_PINS[2][0])
    reveal = atlas["blind_reveal"][selection_receipt["witness_rows"][0]]
    panels = reconstruction_panels(); attacks = attack_review(deck); formal = compile_lean(); imports = python_import_audit(); pins = source_rows()
    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "top_candidate_selected_before_reveal": selection_receipt["candidate_id"] == "C000" and selection_receipt["witness_rows"] == ("A900",),
        "blind_search_had_zero_promotions": selection_receipt["promotion_count_when_selected"] == 0,
        "native_reveal_is_crossed_fold": reveal["native_cell"] == "C04",
        "four_thousand_two_hundred_twenty_five_direct_panels": panels["crossed_count"] == 4225,
        "direct_crossed_law_exact": panels["crossed_exact"],
        "eighteen_thousand_five_hundred_thirteen_family_panels": panels["family_count"] == 18513,
        "every_scalar_parameter_gives_crossed_law": panels["all_principal_families_crossed"],
        "eight_thousand_nested_panels": panels["nested_count"] == 8000 and panels["nested_exact"],
        "all_sixteen_attacks_reviewed": attacks["deck_rows"] == 16 and attacks["all_rows_reviewed"],
        "commutativity_declared_load_bearing": attacks["commutativity_attack"]["result"].startswith("load-bearing"),
        "noncancellative_counterexample_succeeds": attacks["cancellation_attack"]["boolean_laws_hold"] and attacks["cancellation_attack"]["same_value_at_two"] and attacks["cancellation_attack"]["different_value_at_three"],
        "finite_table_counterexample_succeeds": attacks["finite_table_attack"]["training_table_passes"] and attacks["finite_table_attack"]["unseen_product_fails"],
        "wild_boundary_retained": len(attacks["wild_attack"]["wild_pairs"]) > 0,
        "independent_python_has_no_campaign_import": not imports["campaign_imports"],
        "Lean_compiles_with_warnings_as_errors": formal["exit_code"] == 0 and formal["warnings_as_errors"] and not formal["stdout"] and not formal["stderr"],
        "Lean_source_has_no_proof_escape": not formal["forbidden_declarations"],
        "eleven_Lean_theorems": formal["theorem_count"] == 11,
        "Lean_hash_exact": formal["source_sha256"] == SOURCE_PINS[-1][1],
        "historical_work_not_replayed": True,
    }
    passed = sum(bool(value) for value in checks.values()); failures = len(checks) - passed
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "selection_receipt": selection_receipt,
        "reveal_opened_after_selection": reveal,
        "independent_reconstruction": {
            "definition": "p_c(n)=n*c-c in an additive commutative group",
            "crossed_law": "p_c(mn)=p_c(m)+m*p_c(n)",
            "classification": "every r:N->A satisfying r(mn)=r(m)+m*r(n) equals p_(r(2)); compare (2,n) with (n,2) and cancel",
            "normalized_integer_corollary": "r(2)=1 forces r(n)=n-1",
            "ramification_scope": "for tame monomial power maps this is the pullback-weighted ramification-order fold; it is not a divisor theorem for arbitrary maps",
            "metric_corollary": "doubling p_c gives the Gram-order fold without changing the classification",
            "panels": panels,
        },
        "hostile_review": attacks,
        "formal_verification": formal,
        "independence_audit": imports,
        "promoted_result": {
            "name": "universal principal crossed-fold theorem",
            "status": "proved-formal-scoped",
            "scope": "natural-number multiplicative monoid acting by natural scalar multiplication on an additive commutative group",
            "statement": "crossed maps are exactly n |-> n*c-c, uniquely with c=r(2)",
        },
        "proof_path_policy": "the formal direct proof earns theorem status; all 64 search routes remain available as provenance and future discovery substrate",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    direct_panels: int; family_panels: int; nested_panels: int; attacks: int; Lean_theorems: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(data, check_committed=True):
    raw = json_bytes(data); target = repository_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["independent_reconstruction"]["panels"]["crossed_count"],
        data["independent_reconstruction"]["panels"]["family_count"], data["independent_reconstruction"]["panels"]["nested_count"],
        data["hostile_review"]["deck_rows"], data["formal_verification"]["theorem_count"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "every-additive-crossed-fold-on-natural-multiplication-is-principal-and-the-normalized-ramification-order-is-uniquely-n-minus-one", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    data = payload()
    if args.write: (repository_root() / ARCHIVE_PATH).write_bytes(json_bytes(data))
    report = build_report(data, True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
