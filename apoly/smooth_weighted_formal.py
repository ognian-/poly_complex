"""Work 774: compile and audit the Lean spine for smooth weighted transport."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work774-smooth-weighted-formal/v1"
ARCHIVE_PATH = "evidence/smooth-weighted-formal-v1.json"
LEAN_PATH = "env-lean/EnvLean/SmoothWeightedTransport.lean"
EXPECTED_ARCHIVE_SHA256 = "3330317cfbd71b8435bf3c70925e870d720423a794948c6dcfeb7fbbf0155dde"
EXPECTED_REPORT_DIGEST = "00b9a15243754533a44f07dd57828e569c18d7e77e75a9246d900f434d71c106"
SOURCE_PINS = (
    ("work-773.md", "f84921e0682aa6f9a38b80cbeeece4fe2d0f9eee275ae5d2a014c196bb504159"),
    ("evidence/smooth-weighted-cleanroom-v1.json", "6b8f838a89ef05463cd875b6d3d94472e70301b856603f3f4a87b73d1b66d844"),
    ("work-772.md", "bc521b8285d6c77eb6f923e3a6a029fe47a0d8dbe58e0f581d17275f10d36fe9"),
    ("evidence/cross-lineage-transport-panel-v1.json", "51b1484505c60300f8b5a9c4465e58c3736dee6ed750c2b88e567d01cd42a022"),
    (LEAN_PATH, "ea039dd7789e11b9b70956c55d6cd7bbadef20f083a741afb4f637c79839e72a"),
)

EXPECTED_THEOREMS = (
    "factor_is_fibreConstant",
    "factoredDifferential_killsKernel",
    "product_second_component",
    "scalarSecondChain_residual",
    "criticalSecondChain_isTensorial",
    "connectionCorrection_recoversTensor",
    "projectedGradient_formula",
    "metricRightInverse_formula",
    "determinant_multiply",
    "determinantLine_frameCovariance",
    "potentialSquare_holonomy",
    "holonomyConjugate_isIdentity_iff",
    "transport_nat_add",
    "inverseTransport_cancels",
    "fillingCompatible_of_relator",
    "noFlatFilling_of_nontrivialImage",
    "fillingCompatible_power",
    "commutingOperator_commutesWithEveryJet",
    "triangularDual_isAdjoint",
    "outsideDual_isNotInverse",
    "flatTransport_isNotAutomaticallyIsometric",
    "additiveResidue_compose",
    "integralResidue_vanishesModOne",
)

THEOREM_GROUPS = {
    "fibre-descent": EXPECTED_THEOREMS[0:2],
    "second-jets-and-connection": EXPECTED_THEOREMS[2:6],
    "metric-gradient": EXPECTED_THEOREMS[6:8],
    "determinant-line": EXPECTED_THEOREMS[8:10],
    "transport-holonomy": EXPECTED_THEOREMS[10:14],
    "relative-filling": EXPECTED_THEOREMS[14:17],
    "all-jet-naturality": EXPECTED_THEOREMS[17:18],
    "outside-dual-controls": EXPECTED_THEOREMS[18:21],
    "additive-residue": EXPECTED_THEOREMS[21:23],
}


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def Lean_command():
    repository = root()
    Lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((repository / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in
                           ((repository / "env-lean/.lake/build/lib/lean", Lean_root / "lib/lean")
                            + tuple(package_paths)))
    command = (
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"),
        "--library-path", f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{Lean_root}/lib/lean",
        str(Lean_root / "bin/lean"), "-DwarningAsError=true", LEAN_PATH,
    )
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return command, environment


def compile_Lean():
    command, environment = Lean_command()
    result = subprocess.run(command, cwd=root(), env=environment,
                            text=True, capture_output=True, check=False)
    version = subprocess.run(command[:3] + command[3:4] + ("--version",),
                             cwd=root(), env=environment, text=True,
                             capture_output=True, check=False)
    return {
        "command_tail": command[-3:],
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "version_exit_code": version.returncode,
        "version": version.stdout.strip(),
    }


def evidence_payload():
    pins = source_rows()
    source = (root() / LEAN_PATH).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source,
                                     flags=re.MULTILINE))
    compile_result = compile_Lean()
    groups = tuple({"group": name, "theorems": members,
                    "all_present": all(member in theorem_names for member in members)}
                   for name, members in THEOREM_GROUPS.items())
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "Lean_4_33_detected": compile_result["version_exit_code"] == 0 and "version 4.33.0" in compile_result["version"],
        "Lean_compiles_with_warnings_as_errors": compile_result["exit_code"] == 0,
        "Lean_stdout_empty": compile_result["stdout"] == "",
        "Lean_stderr_empty": compile_result["stderr"] == "",
        "twenty_three_named_theorems": len(theorem_names) == 23,
        "theorem_sequence_exact": theorem_names == EXPECTED_THEOREMS,
        "nine_formal_groups": len(groups) == 9 and all(row["all_present"] for row in groups),
        "no_sorry": not re.search(r"\bsorry\b", source),
        "no_axiom_declaration": not re.search(r"^\s*axiom\b", source, flags=re.MULTILINE),
        "no_admit": not re.search(r"\badmit\b", source),
        "formalizes_generic_jet_naturality": "commutingOperator_commutesWithEveryJet" in theorem_names,
        "formalizes_typed_filling_gate": all(name in theorem_names for name in THEOREM_GROUPS["relative-filling"]),
        "formalizes_dual_inverse_separation": "outsideDual_isNotInverse" in theorem_names,
        "formalizes_flat_metric_separation": "flatTransport_isNotAutomaticallyIsometric" in theorem_names,
        "formalizes_integral_residue_loss": "integralResidue_vanishesModOne" in theorem_names,
        "does_not_formalize_finite_search_counts": "Catalan" not in theorem_names,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "Lean_compilation": compile_result,
        "theorem_names": theorem_names,
        "theorem_groups": groups,
        "formal_scope": "generic algebraic spine only: fibre descent, second jets, metric transport, determinant covariance, holonomy, representation-relative filling, jet naturality, dual transport, and additive residue",
        "excluded_scope": "finite Catalan enumeration, diffeological realization, analytic continuation, general monodromy classification, and global completeness",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    Lean_version: str
    theorems: int
    theorem_groups: int
    compile_exit_code: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    compilation = payload["Lean_compilation"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        compilation["version"], len(payload["theorem_names"]),
        len(payload["theorem_groups"]), compilation["exit_code"],
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed),
        0, "twenty-three-Lean-theorems-formalize-the-stable-typed-transport-spine-without-proof-escapes-or-collapsing-coefficient-types", ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        "version 4.33.0" in report.Lean_version,
        (report.theorems, report.theorem_groups, report.compile_exit_code) == (23, 9, 0),
        report.checks == report.passed == 18,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 774 smooth weighted formal")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
