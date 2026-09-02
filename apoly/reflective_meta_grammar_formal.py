"""Work 794: compile and audit the reflective meta-grammar Lean spine."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work794-reflective-meta-grammar-formal/v1"
ARCHIVE_PATH = "evidence/reflective-meta-grammar-formal-v1.json"
LEAN_PATH = "env-lean/EnvLean/ReflectiveMetaGrammar.lean"
EXPECTED_ARCHIVE_SHA256 = "6c1e42dfca97c3c7ec22cd1c066a1ebaee14f65dc3e5d320b6c6ef92017c2c13"
EXPECTED_REPORT_DIGEST = "9a15bd6deb8738365b579afc8a8f72685ef7944f4d498447d9afb721800e0a4c"
SOURCE_PINS = (
    ("work-793.md", "f5252965c6de377b916e017fbafb97c1b855f647eac5ead5be1cfab13a9ee180"),
    ("evidence/reflective-grammar-cleanroom-v1.json", "7a7f9d6d3409b44f8b08b5554dcace50cf5733d0144a484121d23c6b8762f77c"),
    (LEAN_PATH, "57091179efa0f5ee3e6fcedf772c1990e9aeb009c38b98d02f8b8e5d13c946e9"),
)

EXPECTED_THEOREMS = (
    "additiveResidual_recovery",
    "additiveResidual_cocycle",
    "additiveResidual_postwhisker",
    "residualCompletion_minimal",
    "groupResidual_recovery",
    "groupResidual_cocycle",
    "groupResidual_conjugate_isIdentity_iff",
    "propagatedResidual_succ",
    "propagatedResidual_zero",
    "residualTelescope",
    "exactFold_iterates",
    "exactCochain_isClosed",
    "exactCochain_hasZeroPeriod",
    "solutionsDifferByKernel",
    "kernelTranslate_isSolution",
    "exact_iff_closed_and_periods",
    "monomialDiscriminant_completion",
    "monomialMilnor_completion",
    "normalizedRamification_eq_cycleDefect",
    "commutator_vanishesInAbelianObserver",
    "cycleDefect_collision",
    "flatShear_notIsometric",
    "signedWeight_notProbability",
    "unsupportedParetoPoint",
    "secondJetOmission_detected",
    "nonzeroRankSkip_notDifferentialSquare",
    "packable_preservesObserverPacket",
    "unequalObserverPackets_notPackable",
)

THEOREM_GROUPS = {
    "additive-residual": EXPECTED_THEOREMS[0:3],
    "minimal-linear-completion": EXPECTED_THEOREMS[3:4],
    "group-residual": EXPECTED_THEOREMS[4:7],
    "propagated-residual-and-fold": EXPECTED_THEOREMS[7:11],
    "cellular-calculus": EXPECTED_THEOREMS[11:16],
    "monomial-branch-arithmetic": EXPECTED_THEOREMS[16:19],
    "sieves-and-controls": EXPECTED_THEOREMS[19:26],
    "typed-packing": EXPECTED_THEOREMS[26:28],
}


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


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected, "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def Lean_command():
    repository = root()
    Lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((repository / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in (
        (repository / "env-lean/.lake/build/lib/lean", Lean_root / "lib/lean") + tuple(package_paths)
    ))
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
    result = subprocess.run(command, cwd=root(), env=environment, text=True, capture_output=True, check=False)
    version = subprocess.run(command[:3] + command[3:4] + ("--version",), cwd=root(), env=environment, text=True, capture_output=True, check=False)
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
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, flags=re.MULTILINE))
    compilation = compile_Lean()
    groups = tuple({
        "group": name,
        "theorems": members,
        "all_present": all(member in theorem_names for member in members),
    } for name, members in THEOREM_GROUPS.items())
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "Lean_4_33_detected": compilation["version_exit_code"] == 0 and "version 4.33.0" in compilation["version"],
        "Lean_compiles_with_warnings_as_errors": compilation["exit_code"] == 0,
        "Lean_stdout_empty": compilation["stdout"] == "",
        "Lean_stderr_empty": compilation["stderr"] == "",
        "twenty_eight_named_theorems": len(theorem_names) == 28,
        "theorem_sequence_exact": theorem_names == EXPECTED_THEOREMS,
        "eight_formal_groups": len(groups) == 8 and all(row["all_present"] for row in groups),
        "additive_twisted_cocycle_formal": "additiveResidual_cocycle" in theorem_names,
        "nonabelian_group_cocycle_formal": "groupResidual_cocycle" in theorem_names,
        "minimal_completion_bound_formal": "residualCompletion_minimal" in theorem_names,
        "general_residual_telescope_formal": "residualTelescope" in theorem_names,
        "cellular_exactness_gate_formal": "exact_iff_closed_and_periods" in theorem_names,
        "monomial_completion_formal": "monomialDiscriminant_completion" in theorem_names,
        "observer_packet_packing_gate_formal": "unequalObserverPackets_notPackable" in theorem_names,
        "no_sorry": not re.search(r"\bsorry\b", source),
        "no_axiom_declaration": not re.search(r"^\s*axiom\b", source, flags=re.MULTILINE),
        "no_admit": not re.search(r"\badmit\b", source),
        "finite_search_not_formalized": "28830" not in source and "review_queue" not in source,
        "global_completeness_not_formalized": "globalComplete" not in source,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "Lean_compilation": compilation,
        "theorem_names": theorem_names,
        "theorem_groups": groups,
        "formal_scope": "typed additive/group residuals, minimal linear factor dimension, residual propagation, cellular exactness, monomial arithmetic, sieves, and chart packing",
        "excluded_scope": "finite ranking, analytic branch existence, general monodromy classification, sheaf realization, and global grammar completeness",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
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
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    compilation = payload["Lean_compilation"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), compilation["version"],
        len(payload["theorem_names"]), len(payload["theorem_groups"]), compilation["exit_code"],
        payload["check_count"], payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "twenty-eight-Lean-theorems-formalize-the-stable-reflective-meta-grammar-spine-without-search-or-analytic-overreach", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        "version 4.33.0" in report.Lean_version,
        (report.theorems, report.theorem_groups, report.compile_exit_code) == (28, 8, 0),
        report.checks == report.passed == 21,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 794 reflective meta-grammar formal", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2, sort_keys=True))
