#!/usr/bin/env python3
"""Work-116 one-shot integration gate for the Audit-6 capstone.

The seven predecessor gates are each executed exactly once, sequentially,
under distinct cold cache roots.  A runner-owned transcript certificate binds
those live subprocesses to the deliberately weaker serialized lineage
certificate.  The final cold child replays only the lightweight aggregate; it
does not rebuild the Work-116 report or execute a predecessor gate again.
"""

from __future__ import annotations

# The host is musl while the pinned scientific environment is glibc.  Enter
# the same Sage interpreter used by the heavy predecessor gates before
# importing the Audit-6 production module.
import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp131 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
    from sage.all import ZZ  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP131_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP131_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader),
            "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python),
            str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from collections import Counter  # noqa: E402
from dataclasses import dataclass, fields, replace  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402
from types import SimpleNamespace  # noqa: E402

from apoly import audit6_capstone as cap  # noqa: E402


# Work-116 release commitments, filled only after production, Lean, report,
# and the four noncircular integration surfaces passed independent review.
CAPSTONE_SOURCE_SHA256 = (
    "d82d12b9b3b6437dbeb30b77746d6c557974dd23a21144eb09e35312a8f4da70"
)
CAPSTONE_LEAN_SHA256 = (
    "b84ff7ec2546f5365c57e58b5f4cdaa752b518b3770271c96da708cd08c97c8a"
)
CAPSTONE_REPORT_DIGEST = (
    "a2c6c0a6f50631999d20dc7c2c268bbd4968d2b262232c4020d8fb9c2c145532"
)
FINAL_SURFACE_PINS = (
    ("theory-3.md",
     "bda55659c7361cf226a36b54c84f466f84005b15de3863c57dafca6bddd0e4b5"),
    ("theorem-ledger-3.json",
     "0ab7ab49fbfed8d45115e49d215fb6df16df74c8f7c92627ca9977b9ec1fad5d"),
    ("audit-6.md",
     "81a4404115b877c7a303384a4d8fbac519b0e044a54f26a653502b89e754269c"),
    ("audit-6-coverage.md",
     "c38d7b2dcdeac64de44b8a60d1e2ba118c7169d98f2a7fdbd502e69643ae311a"),
)

CAPSTONE_SOURCE_PATH = "apoly/audit6_capstone.py"
CAPSTONE_LEAN_PATH = "env-lean/EnvLean/Audit6Capstone.lean"
SENTINEL_PREFIX = "work="

PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def _valid_digest(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _file_sha256(path: str | Path) -> str:
    target = Path(path)
    if not target.is_absolute():
        target = ROOT / target
    return hashlib.sha256(target.read_bytes()).hexdigest()


def _json_sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _reseal(value: object, digest_field: str, **changes: object) -> object:
    provisional = replace(value, **changes)
    return replace(
        provisional,
        **{digest_field: cap._sha256(provisional.canonical_payload)},
    )


def _dataclass_payload(value: object) -> dict[str, object]:
    return {field.name: getattr(value, field.name) for field in fields(value)}


def _scientific_python_prefix() -> tuple[str, ...]:
    scientific_root = Path.home() / ".local/sage-10.9"
    glibc_runner = Path.home() / ".local/bin/glibc-local-run"
    python = scientific_root / "bin/python3.12"
    return (
        str(glibc_runner),
        str(python),
    )


def _expected_summary(stage: cap.StageCommitment) -> str:
    return (
        f"Experiment {stage.experiment} complete: "
        f"{stage.expected_checks} PASS, 0 FAIL"
    )


def _expected_sentinel(
    stage: cap.StageCommitment, summary_sha256: str,
) -> str:
    return (
        f"work={stage.work};experiment={stage.experiment};"
        f"report={stage.report_digest};summary={summary_sha256}"
    )


def _cold_environment(base: Path) -> tuple[dict[str, str], bool, bool, bool]:
    python_cache = base / "python-cache"
    xdg_cache = base / "xdg-cache"
    temporary = base / "tmp"
    for path in (python_cache, xdg_cache, temporary):
        path.mkdir(parents=True, exist_ok=False)
    clean = tuple(not any(path.iterdir()) for path in (
        python_cache, xdg_cache, temporary,
    ))
    environment = dict(os.environ)
    environment.update({
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONHASHSEED": "0",
        "PYTHONPYCACHEPREFIX": str(python_cache),
        "XDG_CACHE_HOME": str(xdg_cache),
        "TMPDIR": str(temporary),
        "PYTHONPATH": str(ROOT),
    })
    return environment, clean[0], clean[1], clean[2]


_STAGE_RUNNER = r'''
import runpy
from pathlib import Path
import sys

gate = str(Path(sys.argv[1]).resolve())
work = int(sys.argv[2])
experiment = int(sys.argv[3])
summary_sha256 = sys.argv[4]
sys.argv = [gate]
namespace = runpy.run_path(gate, run_name="__main__")
report = namespace.get("report")
report_digest = getattr(report, "report_digest", None)
if type(report_digest) is not str or len(report_digest) != 64:
    raise AssertionError("the predecessor gate exposed no exact report digest")
print(
    f"work={work};experiment={experiment};report={report_digest};"
    f"summary={summary_sha256}",
    flush=True,
)
'''


@dataclass(frozen=True)
class LiveReplayEvidence:
    """Runner-owned evidence that a subprocess really produced one row.

    The serializable production certificate intentionally makes no such
    process-execution claim.  This object retains the captured transcript and
    the actual cold-root paths while the authoritative process is live.
    """

    observation: cap.LineageReplayObservation
    sentinel_line: str
    stdout: str
    stderr: str
    python_cache_root: str
    xdg_cache_root: str
    temporary_root: str
    live_subprocess_observed: bool
    evidence_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-live-replay-evidence-v1",
            self.observation.observation_digest,
            self.sentinel_line,
            hashlib.sha256(self.stdout.encode("utf-8")).hexdigest(),
            hashlib.sha256(self.stderr.encode("utf-8")).hexdigest(),
            self.python_cache_root,
            self.xdg_cache_root,
            self.temporary_root,
            self.live_subprocess_observed,
        )

    def verifies(
        self,
        stage: cap.StageCommitment,
        summary_sha256: str,
    ) -> bool:
        if (
            type(self.observation) is not cap.LineageReplayObservation
            or type(stage) is not cap.StageCommitment
        ):
            return False
        expected_summary = _expected_summary(stage)
        expected_sentinel = _expected_sentinel(stage, summary_sha256)
        stdout_lines = self.stdout.splitlines()
        pass_lines = tuple(
            line for line in stdout_lines
            if line.lstrip().startswith("[PASS] ")
        )
        return (
            self.observation.verifies(stage, summary_sha256)
            and self.sentinel_line == expected_sentinel
            and stdout_lines.count(expected_sentinel) == 1
            and stdout_lines[-1:] == [expected_sentinel]
            and stdout_lines.count(expected_summary) == 1
            and len(pass_lines) == stage.expected_checks
            and self.observation.stdout_sha256
                == hashlib.sha256(self.stdout.encode("utf-8")).hexdigest()
            and self.observation.stderr_sha256
                == hashlib.sha256(self.stderr.encode("utf-8")).hexdigest()
            and self.observation.sentinel_sha256
                == hashlib.sha256((self.sentinel_line + "\n").encode()).hexdigest()
            and type(self.python_cache_root) is str
            and type(self.xdg_cache_root) is str
            and type(self.temporary_root) is str
            and len({
                self.python_cache_root,
                self.xdg_cache_root,
                self.temporary_root,
            }) == 3
            and self.live_subprocess_observed is True
            and self.evidence_digest == cap._sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class LiveReplaySuiteEvidence:
    rows: tuple[LiveReplayEvidence, ...]
    live_process_count: int
    exact_sequential_order: bool
    distinct_physical_roots: bool
    suite_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-live-replay-suite-v1",
            tuple(row.evidence_digest for row in self.rows),
            self.live_process_count,
            self.exact_sequential_order,
            self.distinct_physical_roots,
        )

    def verifies(
        self,
        manifest: cap.Audit6StaticManifest,
        certificate: cap.LineageReplayCertificate,
    ) -> bool:
        if (
            type(manifest) is not cap.Audit6StaticManifest
            or type(certificate) is not cap.LineageReplayCertificate
            or type(self.rows) is not tuple
            or len(self.rows) != 7
            or any(type(row) is not LiveReplayEvidence for row in self.rows)
        ):
            return False
        physical_roots = tuple(
            root
            for row in self.rows
            for root in (
                row.python_cache_root,
                row.xdg_cache_root,
                row.temporary_root,
            )
        )
        return (
            certificate.verifies(manifest)
            and tuple(row.observation for row in self.rows)
                == certificate.observations
            and all(
                row.verifies(stage, summary_hash)
                for row, stage, summary_hash in zip(
                    self.rows, manifest.stages, cap._SUMMARY_HASHES
                )
            )
            and type(self.live_process_count) is int
            and self.live_process_count == 7
            and self.exact_sequential_order is True
            and tuple(row.observation.sequential_index for row in self.rows)
                == tuple(range(7))
            and self.distinct_physical_roots is True
            and len(set(physical_roots)) == 21
            and certificate.live_subprocess_claim is False
            and certificate.serialized_certificate_proves_process_execution
                is False
            and self.suite_digest == cap._sha256(self.canonical_payload)
        )


def _execute_stage_once(
    stage: cap.StageCommitment,
    sequential_index: int,
    root: Path,
) -> LiveReplayEvidence:
    token = f"work{stage.work}-exp{stage.experiment}-cold"
    stage_root = root / token
    stage_root.mkdir(parents=True, exist_ok=False)
    environment, clean_python, clean_xdg, clean_tmp = _cold_environment(
        stage_root
    )
    summary_sha256 = cap._SUMMARY_HASHES[sequential_index]
    print(
        f"  live replay {sequential_index + 1}/7: exp{stage.experiment} "
        f"in {token}",
        flush=True,
    )
    completed = subprocess.run(
        [
            *_scientific_python_prefix(),
            "-c",
            _STAGE_RUNNER,
            str(ROOT / stage.experiment_path),
            str(stage.work),
            str(stage.experiment),
            summary_sha256,
        ],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        check=False,
    )
    sentinel_lines = tuple(
        line for line in completed.stdout.splitlines()
        if line.startswith(SENTINEL_PREFIX)
    )
    if len(sentinel_lines) != 1:
        raise AssertionError(
            f"exp{stage.experiment} emitted {len(sentinel_lines)} sentinels: "
            f"{completed.stdout[-1000:]!r} {completed.stderr[-1000:]!r}"
        )
    sentinel = sentinel_lines[0]
    expected_sentinel = _expected_sentinel(stage, summary_sha256)
    if sentinel != expected_sentinel:
        raise AssertionError(
            f"exp{stage.experiment} report sentinel drifted: {sentinel!r}"
        )
    summary = _expected_summary(stage)
    pass_count = sum(
        line.lstrip().startswith("[PASS] ")
        for line in completed.stdout.splitlines()
    )
    provisional = cap.LineageReplayObservation(
        stage.work,
        stage.experiment,
        sequential_index,
        token,
        completed.returncode,
        pass_count,
        summary,
        summary_sha256,
        stage.report_digest,
        hashlib.sha256((sentinel + "\n").encode()).hexdigest(),
        hashlib.sha256(completed.stdout.encode()).hexdigest(),
        hashlib.sha256(completed.stderr.encode()).hexdigest(),
        clean_python,
        clean_xdg,
        clean_tmp,
        "",
    )
    observation = replace(
        provisional,
        observation_digest=cap._sha256(provisional.canonical_payload),
    )
    evidence_provisional = LiveReplayEvidence(
        observation,
        sentinel,
        completed.stdout,
        completed.stderr,
        str(stage_root / "python-cache"),
        str(stage_root / "xdg-cache"),
        str(stage_root / "tmp"),
        True,
        "",
    )
    evidence = replace(
        evidence_provisional,
        evidence_digest=cap._sha256(evidence_provisional.canonical_payload),
    )
    if not evidence.verifies(stage, summary_sha256):
        raise AssertionError(
            f"exp{stage.experiment} failed live evidence replay: "
            f"{completed.stdout[-1000:]!r} {completed.stderr[-1000:]!r}"
        )
    return evidence


def _execute_lineage_once(
    manifest: cap.Audit6StaticManifest,
    root: Path,
) -> tuple[cap.LineageReplayCertificate, LiveReplaySuiteEvidence]:
    rows = tuple(
        _execute_stage_once(stage, index, root)
        for index, stage in enumerate(manifest.stages)
    )
    observations = tuple(row.observation for row in rows)
    certificate = cap.build_lineage_replay_certificate(
        observations, manifest
    )
    physical_roots = tuple(
        path
        for row in rows
        for path in (
            row.python_cache_root,
            row.xdg_cache_root,
            row.temporary_root,
        )
    )
    suite_provisional = LiveReplaySuiteEvidence(
        rows,
        len(rows),
        tuple(row.observation.sequential_index for row in rows)
            == tuple(range(7)),
        len(set(physical_roots)) == 21,
        "",
    )
    suite = replace(
        suite_provisional,
        suite_digest=cap._sha256(suite_provisional.canonical_payload),
    )
    if not suite.verifies(manifest, certificate):
        raise AssertionError("the live lineage suite failed transcript replay")
    return certificate, suite


def _lean_specs(
    manifest: cap.Audit6StaticManifest,
) -> tuple[tuple[str, str, str, tuple[str, ...], tuple[str, ...]], ...]:
    predecessor = tuple(
        (
            Path(stage.lean_path).stem,
            stage.lean_path,
            stage.lean_sha256,
        )
        for stage in manifest.stages
    )
    return (
        (*predecessor[0], ("import Mathlib",), ()),
        (*predecessor[1], ("import Mathlib",), ()),
        (*predecessor[2],
         ("import EnvLean.GeometricKernelReduction",), ()),
        (*predecessor[3],
         ("import EnvLean.GeometricKernelReduction",), ()),
        (*predecessor[4],
         ("import EnvLean.GeometricKernelReduction",), ()),
        (*predecessor[5],
         ("import EnvLean.LiteralFibredDisposition",
          "import EnvLean.MorseLocalizedClassification"),
         ("LiteralFibredDisposition", "MorseLocalizedClassification")),
        (*predecessor[6],
         ("import EnvLean.ComponentModuliComparison",),
         ("ComponentModuliComparison",)),
        (
            "Audit6Capstone",
            CAPSTONE_LEAN_PATH,
            CAPSTONE_LEAN_SHA256,
            ("import EnvLean.ContextualCoherence",),
            ("ContextualCoherence",),
        ),
    )


@dataclass(frozen=True)
class LeanRebuildObservation:
    sequential_index: int
    module: str
    source_path: str
    source_sha256: str
    required_imports: tuple[str, ...]
    fresh_campaign_dependencies: tuple[str, ...]
    output_file: str
    output_sha256: str
    exit_code: int
    fresh_output_created: bool
    repository_build_path_excluded: bool
    no_sorry_ax: bool
    stdout_sha256: str
    stderr_sha256: str
    observation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-lean-rebuild-observation-v1",
            self.sequential_index,
            self.module,
            self.source_path,
            self.source_sha256,
            self.required_imports,
            self.fresh_campaign_dependencies,
            self.output_file,
            self.output_sha256,
            self.exit_code,
            self.fresh_output_created,
            self.repository_build_path_excluded,
            self.no_sorry_ax,
            self.stdout_sha256,
            self.stderr_sha256,
        )

    def verifies(
        self,
        spec: tuple[str, str, str, tuple[str, ...], tuple[str, ...]],
        index: int,
    ) -> bool:
        if type(spec) is not tuple or len(spec) != 5:
            return False
        module, source_path, source_sha, imports, dependencies = spec
        try:
            source_text = (ROOT / source_path).read_text()
            output_sha = _file_sha256(self.output_file)
        except OSError:
            return False
        return (
            type(self.sequential_index) is int
            and self.sequential_index == index
            and self.module == module
            and self.source_path == source_path
            and self.source_sha256 == source_sha == _file_sha256(source_path)
            and type(self.required_imports) is tuple
            and self.required_imports == imports
            and all(marker in source_text for marker in imports)
            and type(self.fresh_campaign_dependencies) is tuple
            and self.fresh_campaign_dependencies == dependencies
            and type(self.output_file) is str
            and Path(self.output_file).name == f"{module}.olean"
            and self.output_sha256 == output_sha
            and _valid_digest(self.output_sha256)
            and type(self.exit_code) is int
            and self.exit_code == 0
            and self.fresh_output_created is True
            and self.repository_build_path_excluded is True
            and self.no_sorry_ax is True
            and _valid_digest(self.stdout_sha256)
            and _valid_digest(self.stderr_sha256)
            and self.observation_digest == cap._sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class LeanOverlayCertificate:
    overlay_root: str
    observations: tuple[LeanRebuildObservation, ...]
    module_order: tuple[str, ...]
    all_targets_absent_before_build: bool
    repository_build_path_excluded: bool
    overlay_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-lean-overlay-certificate-v1",
            self.overlay_root,
            tuple(row.observation_digest for row in self.observations),
            self.module_order,
            self.all_targets_absent_before_build,
            self.repository_build_path_excluded,
        )

    def verifies(self, manifest: cap.Audit6StaticManifest) -> bool:
        specs = _lean_specs(manifest)
        if (
            type(self.observations) is not tuple
            or len(self.observations) != 8
            or any(type(row) is not LeanRebuildObservation
                   for row in self.observations)
            or type(self.module_order) is not tuple
        ):
            return False
        return (
            type(self.overlay_root) is str
            and Path(self.overlay_root).is_dir()
            and all(
                row.verifies(spec, index)
                for index, (row, spec) in enumerate(
                    zip(self.observations, specs)
                )
            )
            and self.module_order == tuple(spec[0] for spec in specs)
            and self.module_order == tuple(
                row.module for row in self.observations
            )
            and len(set(self.module_order)) == 8
            and self.all_targets_absent_before_build is True
            and self.repository_build_path_excluded is True
            and self.overlay_digest == cap._sha256(self.canonical_payload)
        )


def _build_fresh_lean_overlay(
    manifest: cap.Audit6StaticManifest,
    root: Path,
) -> LeanOverlayCertificate:
    specs = _lean_specs(manifest)
    overlay = root / "lean-overlay"
    fresh_envlean = overlay / "EnvLean"
    built_envlean = ROOT / "env-lean/.lake/build/lib/lean/EnvLean"
    shutil.copytree(built_envlean, fresh_envlean)

    # Remove every possible stale product for the eight modules before any
    # compilation.  Only copied noncampaign dependencies remain available.
    for module, *_ in specs:
        for target in fresh_envlean.glob(f"{module}.*"):
            target.unlink()
    targets = tuple(fresh_envlean / f"{spec[0]}.olean" for spec in specs)
    all_absent = all(not target.exists() for target in targets)

    lean_bin = Path.home() / ".local/lean-4.33.0/bin"
    lean_root = lean_bin.parent
    glibc_root = Path.home() / ".local/glibc-chroot"
    dynamic_loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    package_paths = tuple(sorted(
        (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
    ))
    lean_paths = (
        overlay,
        lean_root / "lib/lean",
        *package_paths,
    )
    repository_build = ROOT / "env-lean/.lake/build/lib/lean"
    repository_excluded = repository_build not in lean_paths
    lean_prefix = (
        str(dynamic_loader),
        "--library-path",
        ":".join((
            str(glibc_root / "lib64"),
            str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"),
        "-R",
        str(ROOT / "env-lean"),
    )
    lean_cache = root / "lean-process-cold"
    lean_environment, _, _, _ = _cold_environment(lean_cache)
    lean_environment.update({
        "LEAN_PATH": ":".join(str(path) for path in lean_paths),
        "PATH": f"{lean_bin}:{os.environ.get('PATH', '')}",
    })

    observations: list[LeanRebuildObservation] = []
    built_modules: set[str] = set()
    for index, (spec, output) in enumerate(zip(specs, targets)):
        module, source_path, source_sha, imports, dependencies = spec
        if output.exists():
            raise AssertionError(f"stale Lean target survived removal: {output}")
        if not set(dependencies).issubset(built_modules):
            raise AssertionError(
                f"Lean dependency order is invalid for {module}: {dependencies}"
            )
        print(f"  fresh Lean build {index + 1}/8: {module}", flush=True)
        completed = subprocess.run(
            [
                *lean_prefix,
                "-o",
                str(output),
                str(ROOT / source_path),
            ],
            cwd=ROOT,
            env=lean_environment,
            text=True,
            capture_output=True,
            check=False,
        )
        created = output.is_file() and output.stat().st_size > 0
        combined = completed.stdout + completed.stderr
        provisional = LeanRebuildObservation(
            index,
            module,
            source_path,
            _file_sha256(source_path),
            imports,
            dependencies,
            str(output),
            _file_sha256(output) if created else "",
            completed.returncode,
            created,
            repository_excluded,
            "sorryAx" not in combined,
            hashlib.sha256(completed.stdout.encode()).hexdigest(),
            hashlib.sha256(completed.stderr.encode()).hexdigest(),
            "",
        )
        observation = replace(
            provisional,
            observation_digest=cap._sha256(provisional.canonical_payload),
        )
        if not observation.verifies(spec, index):
            raise AssertionError(
                f"fresh Lean build failed for {module}: "
                f"{completed.stdout[-2000:]!r} {completed.stderr[-2000:]!r}"
            )
        observations.append(observation)
        built_modules.add(module)

    provisional = LeanOverlayCertificate(
        str(overlay),
        tuple(observations),
        tuple(spec[0] for spec in specs),
        all_absent,
        repository_excluded,
        "",
    )
    result = replace(
        provisional,
        overlay_digest=cap._sha256(provisional.canonical_payload),
    )
    if not result.verifies(manifest):
        raise AssertionError("the fresh Audit-6 Lean overlay failed replay")
    return result


def _snapshot(paths: tuple[str, ...]) -> tuple[tuple[str, str], ...]:
    return tuple((path, _file_sha256(path)) for path in paths)


def _snapshot_verifies(
    snapshot: object, expected_paths: tuple[str, ...],
) -> bool:
    if (
        type(snapshot) is not tuple
        or len(snapshot) != len(expected_paths)
        or any(
            type(row) is not tuple
            or len(row) != 2
            or type(row[0]) is not str
            or not _valid_digest(row[1])
            for row in snapshot
        )
    ):
        return False
    return (
        tuple(row[0] for row in snapshot) == expected_paths
        and len({row[0] for row in snapshot}) == len(snapshot)
        and all(_file_sha256(path) == digest for path, digest in snapshot)
    )


def _aggregate_payload(
    report: cap.Audit6CapstoneReport,
    replay: cap.LineageReplayCertificate,
    live_suite: LiveReplaySuiteEvidence,
    lean: LeanOverlayCertificate,
    surfaces: tuple[tuple[str, str], ...],
    snapshot_digest: str,
) -> tuple[object, ...]:
    return (
        "work116-live-capstone-aggregate-v1",
        _file_sha256(CAPSTONE_SOURCE_PATH),
        _file_sha256(CAPSTONE_LEAN_PATH),
        report.report_digest,
        report.static_manifest.manifest_digest,
        replay.replay_digest,
        live_suite.suite_digest,
        lean.overlay_digest,
        surfaces,
        snapshot_digest,
    )


_AGGREGATE_REPLAY = r'''
import hashlib
import json
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root))
from apoly import audit6_capstone as cap

payload = json.load(sys.stdin)

def file_sha(path):
    target = Path(path)
    if not target.is_absolute():
        target = root / target
    return hashlib.sha256(target.read_bytes()).hexdigest()

def json_sha(value):
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()

manifest = cap.build_audit6_static_manifest()
observations = tuple(
    cap.LineageReplayObservation(**row) for row in payload["observations"]
)
replay = cap.build_lineage_replay_certificate(observations, manifest)
assert replay.verifies(manifest)
assert replay.replay_digest == payload["replay_digest"]
assert replay.live_subprocess_claim is False
assert replay.serialized_certificate_proves_process_execution is False

live_rows = payload["live_rows"]
assert len(live_rows) == 7
for row, observation in zip(live_rows, observations):
    assert row["observation_digest"] == observation.observation_digest
    live_payload = (
        "work116-live-replay-evidence-v1",
        row["observation_digest"],
        row["sentinel_line"],
        row["stdout_sha256"],
        row["stderr_sha256"],
        row["python_cache_root"],
        row["xdg_cache_root"],
        row["temporary_root"],
        row["live_subprocess_observed"],
    )
    assert cap._sha256(live_payload) == row["evidence_digest"]
live_suite_payload = (
    "work116-live-replay-suite-v1",
    tuple(row["evidence_digest"] for row in live_rows),
    7,
    True,
    True,
)
assert cap._sha256(live_suite_payload) == payload["live_suite_digest"]

assert file_sha("apoly/audit6_capstone.py") == payload["capstone_source_sha256"]
assert file_sha("env-lean/EnvLean/Audit6Capstone.lean") == payload["capstone_lean_sha256"]
assert len(payload["capstone_report_digest"]) == 64

surface_rows = tuple(tuple(row) for row in payload["surfaces"])
assert all(file_sha(path) == digest for path, digest in surface_rows)

snapshot_rows = tuple(tuple(row) for row in payload["snapshot"])
assert all(file_sha(path) == digest for path, digest in snapshot_rows)
assert json_sha(snapshot_rows) == payload["snapshot_digest"]

expected_modules = (
    "CollaredZeroPachner",
    "DefectWallet",
    "OccurrenceWalletObstruction",
    "LiteralFibredDisposition",
    "MorseLocalizedClassification",
    "ComponentModuliComparison",
    "ContextualCoherence",
    "Audit6Capstone",
)
lean_rows = payload["lean_rows"]
assert tuple(row["module"] for row in lean_rows) == expected_modules
assert tuple(row["sequential_index"] for row in lean_rows) == tuple(range(8))
assert all(
    file_sha(row["source_path"]) == row["source_sha256"]
    and file_sha(row["output_file"]) == row["output_sha256"]
    and row["fresh_output_created"] is True
    and row["repository_build_path_excluded"] is True
    for row in lean_rows
)
for row in lean_rows:
    lean_observation_payload = (
        "work116-lean-rebuild-observation-v1",
        row["sequential_index"],
        row["module"],
        row["source_path"],
        row["source_sha256"],
        tuple(row["required_imports"]),
        tuple(row["fresh_campaign_dependencies"]),
        row["output_file"],
        row["output_sha256"],
        row["exit_code"],
        row["fresh_output_created"],
        row["repository_build_path_excluded"],
        row["no_sorry_ax"],
        row["stdout_sha256"],
        row["stderr_sha256"],
    )
    assert cap._sha256(lean_observation_payload) == row["observation_digest"]
lean_overlay_payload = (
    "work116-lean-overlay-certificate-v1",
    payload["lean_overlay_root"],
    tuple(row["observation_digest"] for row in lean_rows),
    tuple(payload["lean_module_order"]),
    payload["lean_all_targets_absent"],
    payload["lean_repository_build_excluded"],
)
assert Path(payload["lean_overlay_root"]).is_dir()
assert payload["lean_all_targets_absent"] is True
assert payload["lean_repository_build_excluded"] is True
assert cap._sha256(lean_overlay_payload) == payload["lean_overlay_digest"]

aggregate_payload = (
    "work116-live-capstone-aggregate-v1",
    payload["capstone_source_sha256"],
    payload["capstone_lean_sha256"],
    payload["capstone_report_digest"],
    manifest.manifest_digest,
    replay.replay_digest,
    payload["live_suite_digest"],
    payload["lean_overlay_digest"],
    surface_rows,
    payload["snapshot_digest"],
)
aggregate_digest = json_sha(aggregate_payload)
print(
    "WORK116_AGGREGATE_REPLAY=" + json.dumps(
        {
            "aggregate_digest": aggregate_digest,
            "manifest_digest": manifest.manifest_digest,
            "replay_digest": replay.replay_digest,
            "predecessor_gate_executions": 0,
            "capstone_report_builds": 0,
        },
        sort_keys=True,
        separators=(",", ":"),
    ),
    flush=True,
)
'''


def _fresh_aggregate_replay(
    report: cap.Audit6CapstoneReport,
    replay: cap.LineageReplayCertificate,
    live_suite: LiveReplaySuiteEvidence,
    lean: LeanOverlayCertificate,
    surfaces: tuple[tuple[str, str], ...],
    snapshot: tuple[tuple[str, str], ...],
    root: Path,
) -> tuple[subprocess.CompletedProcess[str], dict[str, object], bool]:
    child_root = root / "aggregate-only-cold"
    child_root.mkdir(parents=True, exist_ok=False)
    environment, clean_python, clean_xdg, clean_tmp = _cold_environment(
        child_root
    )
    payload = {
        "observations": [
            _dataclass_payload(row) for row in replay.observations
        ],
        "replay_digest": replay.replay_digest,
        "capstone_source_sha256": _file_sha256(CAPSTONE_SOURCE_PATH),
        "capstone_lean_sha256": _file_sha256(CAPSTONE_LEAN_PATH),
        "capstone_report_digest": report.report_digest,
        "surfaces": surfaces,
        "snapshot": snapshot,
        "snapshot_digest": _json_sha256(snapshot),
        "lean_rows": [
            _dataclass_payload(row) for row in lean.observations
        ],
        "lean_overlay_root": lean.overlay_root,
        "lean_module_order": lean.module_order,
        "lean_all_targets_absent": lean.all_targets_absent_before_build,
        "lean_repository_build_excluded":
            lean.repository_build_path_excluded,
        "live_rows": [
            {
                "observation_digest": row.observation.observation_digest,
                "sentinel_line": row.sentinel_line,
                "stdout_sha256": hashlib.sha256(
                    row.stdout.encode("utf-8")
                ).hexdigest(),
                "stderr_sha256": hashlib.sha256(
                    row.stderr.encode("utf-8")
                ).hexdigest(),
                "python_cache_root": row.python_cache_root,
                "xdg_cache_root": row.xdg_cache_root,
                "temporary_root": row.temporary_root,
                "live_subprocess_observed": row.live_subprocess_observed,
                "evidence_digest": row.evidence_digest,
            }
            for row in live_suite.rows
        ],
        "live_suite_digest": live_suite.suite_digest,
        "lean_overlay_digest": lean.overlay_digest,
    }
    completed = subprocess.run(
        [*_scientific_python_prefix(), "-c", _AGGREGATE_REPLAY, str(ROOT)],
        cwd=ROOT,
        env=environment,
        input=json.dumps(payload, sort_keys=True, separators=(",", ":")),
        text=True,
        capture_output=True,
        check=False,
    )
    sentinels = tuple(
        line.removeprefix("WORK116_AGGREGATE_REPLAY=")
        for line in completed.stdout.splitlines()
        if line.startswith("WORK116_AGGREGATE_REPLAY=")
    )
    if len(sentinels) != 1:
        raise AssertionError(
            "the aggregate-only child emitted no unique sentinel: "
            f"{completed.stdout!r} {completed.stderr!r}"
        )
    result = json.loads(sentinels[0])
    return completed, result, clean_python and clean_xdg and clean_tmp


print("Experiment 131 -- Work-116 Audit-6 integration capstone", flush=True)

manifest = cap.build_audit6_static_manifest()
snapshot_paths = tuple(dict.fromkeys((
    CAPSTONE_SOURCE_PATH,
    CAPSTONE_LEAN_PATH,
    manifest.contract_source_pin[0],
    *(path for stage in manifest.stages for path in (
        stage.python_path,
        stage.lean_path,
        stage.experiment_path,
        stage.work_log_path,
    )),
    *(path for path, _ in FINAL_SURFACE_PINS),
)))
before_snapshot = _snapshot(snapshot_paths)

section("A. Final Work-116 release commitments")

check("A1 every internal Work-116 placeholder has been finalized",
      all(_valid_digest(value) for value in (
          CAPSTONE_SOURCE_SHA256,
          CAPSTONE_LEAN_SHA256,
          CAPSTONE_REPORT_DIGEST,
          *(digest for _, digest in FINAL_SURFACE_PINS),
      )))

# This is the sole Work-116 capstone construction in the authoritative parent.
# It occurs only after the conspicuous release placeholders fail closed.  The
# fresh child below reconstructs only the serialized aggregate.
CAPSTONE_BUILD_CALLS = 0
CAPSTONE_BUILD_CALLS += 1
report = cap.build_audit6_capstone_report()

check("A2 the production capstone source is externally byte-pinned",
      _file_sha256(CAPSTONE_SOURCE_PATH) == CAPSTONE_SOURCE_SHA256)
check("A3 the integration Lean source is externally byte-pinned",
      _file_sha256(CAPSTONE_LEAN_PATH) == CAPSTONE_LEAN_SHA256)
check("A4 the canonical Work-116 report digest is externally fixed",
      report.report_digest == CAPSTONE_REPORT_DIGEST)
check("A5 all four noncircular final surfaces are byte exact",
      len(FINAL_SURFACE_PINS) == 4
      and all(_file_sha256(path) == digest
              for path, digest in FINAL_SURFACE_PINS))
check("A6 the post-gate review bundle is outside the surface and snapshot "
      "hash cycles",
      "audit-6-reviews.json"
      not in {path for path, _ in FINAL_SURFACE_PINS}
      and "audit-6-reviews.json" not in snapshot_paths)
check("A7 the pre-execution artifact snapshot is exact and duplicate-free",
      _snapshot_verifies(before_snapshot, snapshot_paths)
      and len(snapshot_paths) == len(set(snapshot_paths)))


section("B. Frozen ancestry and exact stage manifest")

check("B1 the complete static Audit-6 manifest verifies", manifest.verifies())
check("B2 Work 108 remains the exact immutable predecessor",
      manifest.predecessor_commit == "ec17ef5"
      and manifest.predecessor_presentation
      == "M_total/post-audit4/tetra-zero/v2/candidate-0011"
      and manifest.predecessor_presentation_digest
      == "08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1"
      and manifest.predecessor_frontier_digest
      == "9771ac799cdadf2b3a11513301f3a5f47dfafeac9b415ed8c42da26ea0cd9d31")
check("B3 the governing Audit-6 contract remains source- and digest-exact",
      manifest.contract_source_pin
      == ("apoly/global_completion_contracts.py",
          "0344042b0c0cf893579b473c96810d08cc20867426562058e4c830938e663b47")
      and manifest.contract_digest
      == "4bc6f68266dd03e6087aeb73f42ef3085cd3a5670b2bb59d3db3e35c1491d6b4")
check("B4 the stage vector is exactly Work 109--115 / exp124--130",
      tuple(row.work for row in manifest.stages) == tuple(range(109, 116))
      and tuple(row.experiment for row in manifest.stages)
      == tuple(range(124, 131)))
check("B5 all seven stage commitments verify against exact source rows",
      len(manifest.stages) == 7
      and all(row.verifies(spec, subordinate)
              for row, spec, subordinate in zip(
                  manifest.stages, cap._STAGE_SPECS,
                  cap._SUBORDINATE_DIGESTS)))
check("B6 the manifest pins exactly 28 distinct predecessor artifacts",
      len({path for row in manifest.stages for path in (
          row.python_path, row.lean_path,
          row.experiment_path, row.work_log_path,
      )}) == 28)
check("B7 the exact predecessor suite total is 907 checks",
      type(manifest.total_predecessor_checks) is int
      and manifest.total_predecessor_checks == 907
      and sum(row.expected_checks for row in manifest.stages) == 907)
check("B8 the seven fixed summary hashes are exact",
      len(cap._SUMMARY_HASHES) == 7
      and all(
          digest == hashlib.sha256(
              (_expected_summary(stage) + "\n").encode()
          ).hexdigest()
          for stage, digest in zip(manifest.stages, cap._SUMMARY_HASHES)
      ))
check("B9 subordinate certificate vectors remain ordered and nonempty",
      tuple(row.work for row in manifest.stages)
      == tuple(row[0] for row in cap._SUBORDINATE_DIGESTS)
      and all(row.subordinate_digests
              == subordinate[1]
              for row, subordinate in zip(
                  manifest.stages, cap._SUBORDINATE_DIGESTS))
      and tuple(row.subordinate_digests for row in manifest.stages)
      == tuple(cap._actual_subordinate_digests(predecessor)
               for predecessor in cap._predecessor_reports()))
check("B10 the selected right branch is explicit rather than literal promotion",
      manifest.selected_branch
      is cap.Audit6Branch.RIGHT_GLOBAL_COMPONENT_BRANCH
      and manifest.selected_branch_statement.startswith(
          "not LiteralClass_v3.1"))
check("B11 all three coherent next-frontier directions remain visible",
      len(manifest.next_frontier) == 3
      and all(type(row) is str and row for row in manifest.next_frontier))
check("B12 all twelve global nonclaims remain exact",
      len(manifest.nonclaims) == 12
      and manifest.nonclaims == cap._CAPSTONE_NONCLAIMS)


section("C. Canonical Work-116 mathematical synthesis")

check("C1 the capstone was constructed exactly once in the parent",
      CAPSTONE_BUILD_CALLS == 1)
check("C2 the complete canonical capstone report verifies", report.verifies())
check("C3 the report embeds the exact static manifest",
      report.static_manifest == manifest
      and report.static_manifest.manifest_digest == manifest.manifest_digest)
check("C4 all seven predecessor report digests remain in exact order",
      report.predecessor_report_digests
      == tuple(row.report_digest for row in manifest.stages))
check("C5 Work109--111 support is retained without global extrapolation",
      report.supporting_geometry.verifies(*cap._predecessor_reports()[:3])
      and report.supporting_geometry
      .supporting_results_used_as_global_extrapolation is False
      and report.supporting_geometry
      .concrete_four_rule_wallet_lift_constructed is False)
check("C6 literal Phi-classification remains refuted",
      report.literal_preferred_branch_achieved is False
      and report.global_alternative.literal_phi_classification is False
      and report.global_alternative.comparison_injective is False)
check("C7 the generated-SDR object-component theorem is global",
      report.global_morse_component_branch_achieved is True
      and report.global_alternative.morse_component_classification_global
      is True)
check("C8 the original-category residual-moduli theorem is global",
      report.exact_original_moduli_branch_achieved is True
      and report.global_alternative.original_category_moduli_theorem_global
      is True
      and report.global_alternative.every_realized_fibre_has_nat is True)
check("C9 the exact quotient comparison is onto with equal-Phi kernel",
      report.global_alternative.comparison_surjective is True
      and report.global_alternative.exact_equal_phi_kernel is True
      and report.global_alternative.residual_sigma_equivalence is True)
check("C10 no category, functor, or reflection is silently introduced",
      report.global_alternative.generated_relation_is_category_or_groupoid
      is False
      and report.global_alternative.comparison_is_functor_or_reflection
      is False)
check("C11 bounded contextual thinness remains certificate-relative",
      report.contextual_boundary.executable_bounded_path_classes_thin is True
      and report.contextual_boundary
      .generic_lean_implication_from_supplied_certificate is True
      and report.contextual_boundary
      .concrete_python_certificate_is_lean_instance is False)
check("C12 the primitive two-shell remains unfilled",
      report.contextual_boundary.bounded_h2_is_z is True
      and report.contextual_boundary.attached_three_cell is False)
check("C13 the 649 budget is not promoted to an occurrence census",
      report.contextual_boundary.tagged_schema_cartesian_budget == 649
      and report.contextual_boundary
      .tagged_budget_is_realized_overlap_census is False
      and report.contextual_boundary
      .globally_admitted_occurrence_complete_fillers == 0)
check("C14 global double/globular coherence and FDT remain false",
      report.contextual_boundary.global_double_coherence is False
      and report.contextual_boundary.globular_coherence is False
      and report.contextual_boundary.finite_derivation_type is False
      and report.global_coherence_achieved is False)
check("C15 campaign completion is exactly the earned right branch",
      report.campaign_completion_boundary_satisfied is True
      and report.global_alternative.right_branch_proved is True
      and report.global_literal_path_theory_achieved is False)
check("C16 the formal seam pins all seven predecessor Lean sources",
      report.formal_seam.verifies()
      and report.formal_seam.dependency_pins
      == tuple((row.lean_path, row.lean_sha256)
               for row in manifest.stages))
check("C17 all expanded formal theorem names occur in the Lean source",
      len(report.formal_seam.theorem_names) == len(cap._FORMAL_THEOREMS) == 27
      and all(name in (ROOT / CAPSTONE_LEAN_PATH).read_text()
              for name in report.formal_seam.theorem_names))
check("C18 all three Python-to-Lean concrete instantiations stay false",
      report.formal_seam.concrete_literal_stabilization_is_lean_instance
      is False
      and report.formal_seam.concrete_contextual_tietze_is_lean_instance
      is False
      and report.formal_seam.concrete_shell_is_lean_term is False)


section("D. Theory, ledger, coverage, and review boundary")

theory = (ROOT / "theory-3.md").read_text()
ledger = json.loads((ROOT / "theorem-ledger-3.json").read_text())
audit = (ROOT / "audit-6.md").read_text()
coverage = (ROOT / "audit-6-coverage.md").read_text()
reviews = json.loads((ROOT / "audit-6-reviews.json").read_text())
statuses = Counter(row["status"] for row in ledger["records"])
review_records = reviews["records"]
predecessor_review_count = len(manifest.stages)
predecessor_reviews = tuple(review_records[:predecessor_review_count])
postgate_reviews = tuple(review_records[predecessor_review_count:])

check("D1 theorem-ledger-3 closes at Work 116",
      ledger["updated_after_work"] == 116)
check("D2 the ledger retains exactly thirteen scoped Audit-6 records",
      len(ledger["records"]) == 13
      and statuses == Counter({
          "proved": 5, "computed": 4, "refuted": 2,
          "open": 1, "definition": 1,
      }))
check("D3 the residual wallet-occurrence lifts remain the unique open record",
      tuple(row["id"] for row in ledger["records"]
            if row["status"] == "open")
      == ("geometry.wallet-occurrence-residual-lifts-v3",)
      and next(row for row in ledger["records"]
               if row["id"] == "geometry.wallet-occurrence-lifts-v3")
      ["status"] == "refuted")
check("D4 immutable Work-108 ancestry remains explicit in the ledger",
      ledger["ancestry"]["commit"] == "ec17ef5"
      and ledger["ancestry"]["mutation_permitted"] is False)
check("D5 theory-3 states the global Morse and residual-moduli result",
      "global `im(Phi)` classification" in theory
      and "global residual-moduli theorem" in theory)
check("D6 theory-3 retains the shell and higher-coherence nonclaims",
      "No three-cell is attached" in theory
      and "There is no globular coherence conclusion" in theory
      and "finite derivation type" in theory)
check("D7 Audit 6 is marked complete only at its exact boundary",
      "Status: complete" in audit
      and "Work 116" in audit
      and "exp131" in audit)
check("D8 coverage records exp131 as complete without global overclaim",
      "| 116 | `exp131` | complete" in coverage
      and "three-cell" in coverage
      and "globular coherence" in coverage)
check("D9 the review bundle has an exact predecessor prefix and optional "
      "post-gate capstone row",
      type(review_records) is list
      and tuple(row["work"] for row in predecessor_reviews)
      == tuple(range(109, 116))
      and tuple(row["experiment"] for row in predecessor_reviews)
      == tuple(range(124, 131))
      and tuple((row["work"], row["experiment"])
                for row in postgate_reviews)
      in ((), ((116, 131),)))
check("D10 every predecessor review binds exact stage artifacts and report",
      all(
          row["production"] == stage.python_path
          and row["production_sha256"] == stage.python_sha256
          and row["lean"] == stage.lean_path
          and row["lean_sha256"] == stage.lean_sha256
          and row["experiment_sha256"] == stage.experiment_sha256
          and row["work_log_sha256"] == stage.work_log_sha256
          and row["report_digest"] == stage.report_digest
          and row["summary"] == _expected_summary(stage)
          for row, stage in zip(predecessor_reviews, manifest.stages)
      ))
check("D11 every available review lane records a pass verdict",
      all(
          value.startswith("pass")
          for row in review_records
          for key, value in row.items()
          if key.endswith("_lane_verdict")
      ))
check("D12 no external-human independence is falsely asserted",
      reviews["review_model"]["external_human_signature_asserted"] is False)


section("E. One-shot lineage replay and fresh Lean dependency overlay")

with tempfile.TemporaryDirectory(prefix="work116-exp131-") as temporary_name:
    execution_root = Path(temporary_name)
    replay, live_suite = _execute_lineage_once(
        manifest, execution_root / "lineage"
    )

    check("E1 the serialized lineage certificate verifies", replay.verifies(manifest))
    check("E2 serialized hashes explicitly do not prove process execution",
          replay.live_subprocess_claim is False
          and replay.serialized_certificate_proves_process_execution is False)
    check("E3 runner-owned live transcript evidence verifies",
          live_suite.verifies(manifest, replay))
    check("E4 exactly seven live predecessor subprocesses were observed",
          live_suite.live_process_count == 7
          and len(live_suite.rows) == 7)
    check("E5 the live subprocess order is exactly exp124 through exp130",
          tuple(row.observation.experiment for row in live_suite.rows)
          == tuple(range(124, 131)))
    check("E6 all 21 physical cache roots are distinct",
          live_suite.distinct_physical_roots is True)
    check("E7 the predecessor replay contributes exactly 907 passes",
          replay.total_checks == 907
          and sum(row.pass_count for row in replay.observations) == 907)
    check("E8 every logical clean-root token is distinct",
          len({row.cache_root_token for row in replay.observations}) == 7)
    for index, (evidence, stage, summary_hash) in enumerate(zip(
            live_suite.rows, manifest.stages, cap._SUMMARY_HASHES), start=9):
        check(
            f"E{index} exp{stage.experiment} has exact live summary/report evidence",
            evidence.verifies(stage, summary_hash)
            and evidence.observation.pass_count == stage.expected_checks,
        )

    lean_overlay = _build_fresh_lean_overlay(
        manifest, execution_root / "formal"
    )
    check("E16 the complete isolated Lean overlay verifies",
          lean_overlay.verifies(manifest))
    check("E17 the exact dependency build order contains eight modules",
          lean_overlay.module_order == (
              "CollaredZeroPachner",
              "DefectWallet",
              "OccurrenceWalletObstruction",
              "LiteralFibredDisposition",
              "MorseLocalizedClassification",
              "ComponentModuliComparison",
              "ContextualCoherence",
              "Audit6Capstone",
          ))
    check("E18 every target was absent before its fresh build",
          lean_overlay.all_targets_absent_before_build is True
          and all(row.fresh_output_created
                  for row in lean_overlay.observations))
    check("E19 the repository olean directory was excluded from LEAN_PATH",
          lean_overlay.repository_build_path_excluded is True
          and all(row.repository_build_path_excluded
                  for row in lean_overlay.observations))
    for index, row in enumerate(lean_overlay.observations, start=20):
        check(f"E{index} {row.module} is a fresh exact-source Lean product",
              row.verifies(_lean_specs(manifest)[index - 20], index - 20))

    after_snapshot = _snapshot(snapshot_paths)
    surface_rows = tuple(
        (path, _file_sha256(path)) for path, _ in FINAL_SURFACE_PINS
    )
    snapshot_digest = _json_sha256(after_snapshot)
    expected_aggregate_digest = _json_sha256(_aggregate_payload(
        report,
        replay,
        live_suite,
        lean_overlay,
        surface_rows,
        snapshot_digest,
    ))
    aggregate_run, aggregate_result, aggregate_cold = _fresh_aggregate_replay(
        report,
        replay,
        live_suite,
        lean_overlay,
        surface_rows,
        after_snapshot,
        execution_root,
    )

    section("F. Lightweight aggregate-only cold replay")

    check("F1 no pinned artifact changed during the live suite",
          after_snapshot == before_snapshot
          and _snapshot_verifies(after_snapshot, snapshot_paths))
    check("F2 the aggregate child used a distinct initially empty cache root",
          aggregate_cold is True)
    check("F3 the aggregate-only child exits successfully",
          aggregate_run.returncode == 0,
          aggregate_run.stdout + aggregate_run.stderr)
    check("F4 the cold aggregate digest equals the live parent digest",
          aggregate_result["aggregate_digest"]
          == expected_aggregate_digest)
    check("F5 the cold child reconstructs the exact manifest and replay",
          aggregate_result["manifest_digest"] == manifest.manifest_digest
          and aggregate_result["replay_digest"] == replay.replay_digest)
    check("F6 the cold child executes no predecessor gate",
          aggregate_result["predecessor_gate_executions"] == 0)
    check("F7 the cold child does not rebuild the Work-116 report",
          aggregate_result["capstone_report_builds"] == 0)
    check("F8 no predecessor summary or PASS transcript occurs in the child",
          "Experiment 12" not in aggregate_run.stdout
          and "[PASS]" not in aggregate_run.stdout)

    section("G. Adversarial aggregate and replay closure")

    # Static-manifest attacks: all are re-sealed after mutation so failure is
    # semantic, not merely a stale outer digest.
    bad_manifest = _reseal(
        manifest, "manifest_digest", stages=manifest.stages[:-1]
    )
    check("G1 deleting one stage from a re-sealed manifest fails",
          not bad_manifest.verifies())
    bad_manifest = _reseal(
        manifest,
        "manifest_digest",
        stages=(manifest.stages[0], manifest.stages[0],
                *manifest.stages[2:]),
    )
    check("G2 duplicating one stage in a re-sealed manifest fails",
          not bad_manifest.verifies())
    bad_manifest = _reseal(
        manifest,
        "manifest_digest",
        stages=(manifest.stages[1], manifest.stages[0],
                *manifest.stages[2:]),
    )
    check("G3 reordering two stages in a re-sealed manifest fails",
          not bad_manifest.verifies())
    bad_manifest = _reseal(
        manifest, "manifest_digest", total_predecessor_checks=True
    )
    check("G4 Boolean-as-907 manifest counts fail exact typing",
          not bad_manifest.verifies())
    duck_stage = SimpleNamespace(**_dataclass_payload(manifest.stages[0]))
    bad_manifest = _reseal(
        manifest,
        "manifest_digest",
        stages=(duck_stage, *manifest.stages[1:]),
    )
    check("G5 a duck-typed stage with copied fields fails",
          not bad_manifest.verifies())
    hash_forged_manifests = []
    for hash_field in (
        "python_sha256", "lean_sha256",
        "experiment_sha256", "work_log_sha256",
    ):
        bad_stage = _reseal(
            manifest.stages[0],
            "stage_digest",
            **{hash_field: "0" * 64},
        )
        hash_forged_manifests.append(_reseal(
            manifest,
            "manifest_digest",
            stages=(bad_stage, *manifest.stages[1:]),
        ))
    check("G6 all four re-sealed predecessor artifact-hash attacks fail",
          all(not row.verifies() for row in hash_forged_manifests))
    bad_stage = _reseal(
        manifest.stages[1],
        "stage_digest",
        subordinate_digests=("0" * 64,
                             *manifest.stages[1].subordinate_digests[1:]),
    )
    bad_manifest = _reseal(
        manifest,
        "manifest_digest",
        stages=(manifest.stages[0], bad_stage, *manifest.stages[2:]),
    )
    check("G7 a re-sealed subordinate-certificate forgery fails",
          not bad_manifest.verifies())
    bad_manifest = _reseal(
        manifest, "manifest_digest", contract_digest="0" * 64
    )
    check("G8 a re-sealed campaign-contract hash forgery fails",
          not bad_manifest.verifies())
    bad_manifest = _reseal(
        manifest, "manifest_digest", nonclaims=manifest.nonclaims[:-1]
    )
    check("G9 deleting one capstone nonclaim fails",
          not bad_manifest.verifies())
    bad_manifest = _reseal(
        manifest,
        "manifest_digest",
        selected_branch_statement="literal and Morse components are equivalent",
    )
    check("G10 a literal-equivalence branch promotion fails",
          not bad_manifest.verifies())

    # Canonical capstone attacks.
    bad_report = _reseal(
        report,
        "report_digest",
        predecessor_report_digests=report.predecessor_report_digests[:-1],
    )
    check("G11 deleting a predecessor report from the capstone fails",
          not bad_report.verifies())
    bad_report = _reseal(
        report,
        "report_digest",
        predecessor_report_digests=(
            report.predecessor_report_digests[1],
            report.predecessor_report_digests[0],
            *report.predecessor_report_digests[2:],
        ),
    )
    check("G12 reordering predecessor report digests fails",
          not bad_report.verifies())
    duck_global = SimpleNamespace(
        **_dataclass_payload(report.global_alternative)
    )
    bad_report = _reseal(
        report, "report_digest", global_alternative=duck_global
    )
    check("G13 a duck-typed global result fails",
          not bad_report.verifies())
    bad_global = _reseal(
        report.global_alternative,
        "certificate_digest",
        literal_phi_classification=True,
    )
    bad_report = _reseal(
        report, "report_digest", global_alternative=bad_global
    )
    check("G14 promoting the refuted literal classification fails",
          not bad_report.verifies())
    bad_global = _reseal(
        report.global_alternative,
        "certificate_digest",
        comparison_is_functor_or_reflection=True,
    )
    bad_report = _reseal(
        report, "report_digest", global_alternative=bad_global
    )
    check("G15 promoting the quotient comparison to a functor fails",
          not bad_report.verifies())
    bad_support = _reseal(
        report.supporting_geometry,
        "certificate_digest",
        concrete_four_rule_wallet_lift_constructed=True,
    )
    bad_report = _reseal(
        report, "report_digest", supporting_geometry=bad_support
    )
    check("G16 promoting the absent concrete all-four wallet lift fails",
          not bad_report.verifies())
    bad_context = _reseal(
        report.contextual_boundary,
        "certificate_digest",
        global_double_coherence=True,
        globular_coherence=True,
        finite_derivation_type=True,
    )
    bad_report = _reseal(
        report, "report_digest", contextual_boundary=bad_context
    )
    check("G17 promoting bounded thinness to global/FDT claims fails",
          not bad_report.verifies())
    bad_context = _reseal(
        report.contextual_boundary,
        "certificate_digest",
        attached_three_cell=True,
    )
    bad_report = _reseal(
        report, "report_digest", contextual_boundary=bad_context
    )
    check("G18 attaching a nonexistent shell filler fails",
          not bad_report.verifies())
    bad_context = _reseal(
        report.contextual_boundary,
        "certificate_digest",
        tagged_budget_is_realized_overlap_census=True,
    )
    bad_report = _reseal(
        report, "report_digest", contextual_boundary=bad_context
    )
    check("G19 promoting the 649 budget to a realized census fails",
          not bad_report.verifies())
    bad_report = _reseal(
        report,
        "report_digest",
        global_literal_path_theory_achieved=True,
        global_coherence_achieved=True,
    )
    check("G20 top-level global path/coherence overclaims fail",
          not bad_report.verifies())
    bad_seam = _reseal(
        report.formal_seam,
        "seam_digest",
        capstone_lean_sha256="0" * 64,
    )
    bad_report = _reseal(
        report, "report_digest", formal_seam=bad_seam
    )
    check("G21 a stale capstone Lean source hash fails",
          not bad_report.verifies())
    bad_seam = _reseal(
        report.formal_seam,
        "seam_digest",
        concrete_contextual_tietze_is_lean_instance=True,
    )
    bad_report = _reseal(
        report, "report_digest", formal_seam=bad_seam
    )
    check("G22 a false concrete Python-to-Lean instantiation fails",
          not bad_report.verifies())
    bad_context = _reseal(
        report.contextual_boundary,
        "certificate_digest",
        nonabelian_eliminations=True,
    )
    bad_report = _reseal(
        report, "report_digest", contextual_boundary=bad_context
    )
    check("G23 a Boolean-for-integer contextual count fails",
          not bad_report.verifies())
    bad_report = _reseal(
        report,
        "report_digest",
        strongest_global_theorem="global literal normalization and coherence",
    )
    check("G24 an overclaimed strongest-theorem string fails",
          not bad_report.verifies())

    def replay_with_first(
        observation: object,
    ) -> cap.LineageReplayCertificate:
        return _reseal(
            replay,
            "replay_digest",
            observations=(observation, *replay.observations[1:]),
        )

    first = replay.observations[0]
    first_stage = manifest.stages[0]
    first_summary_hash = cap._SUMMARY_HASHES[0]
    bool_observations = tuple(
        _reseal(first, "observation_digest", **change)
        for change in (
            {"work": True},
            {"experiment": True},
            {"sequential_index": False},
            {"exit_code": False},
            {"pass_count": True},
            {"clean_python_cache": False},
            {"clean_xdg_cache": False},
            {"clean_tmp": False},
        )
    )
    check("G25 Boolean aliases and false clean-cache claims fail",
          all(not replay_with_first(row).verifies(manifest)
              for row in bool_observations))
    bad_observation = _reseal(
        first, "observation_digest", sentinel_sha256="0" * 64
    )
    check("G26 a forged deterministic sentinel hash fails",
          not replay_with_first(bad_observation).verifies(manifest))
    stale_summary = "Experiment 124 complete: 94 PASS, 0 FAIL"
    stale_summary_hash = hashlib.sha256(
        (stale_summary + "\n").encode()
    ).hexdigest()
    stale_sentinel = (
        f"work=109;experiment=124;report={first.report_digest};"
        f"summary={stale_summary_hash}\n"
    )
    bad_observation = _reseal(
        first,
        "observation_digest",
        summary_line=stale_summary,
        summary_sha256=stale_summary_hash,
        sentinel_sha256=hashlib.sha256(stale_sentinel.encode()).hexdigest(),
    )
    check("G27 a consistently rehashed stale summary still fails",
          not replay_with_first(bad_observation).verifies(manifest))
    forged_report_digest = "0" * 64
    forged_sentinel = (
        f"work=109;experiment=124;report={forged_report_digest};"
        f"summary={first.summary_sha256}\n"
    )
    bad_observation = _reseal(
        first,
        "observation_digest",
        report_digest=forged_report_digest,
        sentinel_sha256=hashlib.sha256(forged_sentinel.encode()).hexdigest(),
    )
    check("G28 a consistently rehashed wrong report digest fails",
          not replay_with_first(bad_observation).verifies(manifest))
    forged_observation = _reseal(
        first, "observation_digest", stdout_sha256="0" * 64
    )
    forged_evidence = _reseal(
        live_suite.rows[0],
        "evidence_digest",
        observation=forged_observation,
    )
    check("G29 a transcript-hash forgery fails runner-owned evidence",
          not forged_evidence.verifies(first_stage, first_summary_hash))
    forged_evidence = _reseal(
        live_suite.rows[0],
        "evidence_digest",
        stdout=live_suite.rows[0].stdout.replace(
            "  [PASS]", "  [OMITTED]", 1
        ),
    )
    check("G30 deleting one captured PASS line fails live evidence",
          not forged_evidence.verifies(first_stage, first_summary_hash))
    duck_observation = SimpleNamespace(**_dataclass_payload(first))
    check("G31 a duck-typed observation fails the certificate",
          not replay_with_first(duck_observation).verifies(manifest))
    bad_replay = _reseal(
        replay, "replay_digest", observations=replay.observations[:-1]
    )
    check("G32 deleting one replay observation fails",
          not bad_replay.verifies(manifest))
    bad_replay = _reseal(
        replay,
        "replay_digest",
        observations=(replay.observations[0], replay.observations[0],
                      *replay.observations[2:]),
    )
    check("G33 duplicating a replay observation fails",
          not bad_replay.verifies(manifest))
    bad_replay = _reseal(
        replay,
        "replay_digest",
        observations=(replay.observations[1], replay.observations[0],
                      *replay.observations[2:]),
    )
    check("G34 reordering replay observations fails",
          not bad_replay.verifies(manifest))
    bad_replay = _reseal(replay, "replay_digest", total_checks=True)
    check("G35 a Boolean-for-907 replay total fails",
          not bad_replay.verifies(manifest))
    bad_certificate_flags = tuple(
        _reseal(replay, "replay_digest", **change)
        for change in (
            {"each_stage_executed_once": False},
            {"sequential_execution": False},
            {"distinct_clean_roots": False},
            {"all_exit_zero": False},
            {"live_subprocess_claim": True},
            {"serialized_certificate_proves_process_execution": True},
        )
    )
    check("G36 all forged replay/execution-proof flags fail",
          all(not row.verifies(manifest) for row in bad_certificate_flags))
    bad_suite = _reseal(
        live_suite, "suite_digest", rows=live_suite.rows[:-1]
    )
    check("G37 deleting runner-owned live evidence fails",
          not bad_suite.verifies(manifest, replay))
    false_live = _reseal(
        live_suite.rows[0],
        "evidence_digest",
        live_subprocess_observed=False,
    )
    bad_suite = _reseal(
        live_suite,
        "suite_digest",
        rows=(false_live, *live_suite.rows[1:]),
    )
    check("G38 a false live-process flag fails runner evidence",
          not bad_suite.verifies(manifest, replay))
    duplicate_root = _reseal(
        live_suite.rows[1],
        "evidence_digest",
        python_cache_root=live_suite.rows[0].python_cache_root,
    )
    bad_suite = _reseal(
        live_suite,
        "suite_digest",
        rows=(live_suite.rows[0], duplicate_root, *live_suite.rows[2:]),
    )
    check("G39 duplicated physical cache roots fail",
          not bad_suite.verifies(manifest, replay))

    def lean_with_row(
        index: int, row: object,
    ) -> LeanOverlayCertificate:
        rows = list(lean_overlay.observations)
        rows[index] = row
        return _reseal(
            lean_overlay, "overlay_digest", observations=tuple(rows)
        )

    bad_lean = _reseal(
        lean_overlay,
        "overlay_digest",
        observations=lean_overlay.observations[:-1],
    )
    check("G40 deleting the capstone Lean build row fails",
          not bad_lean.verifies(manifest))
    bad_lean = _reseal(
        lean_overlay,
        "overlay_digest",
        observations=(lean_overlay.observations[1],
                      lean_overlay.observations[0],
                      *lean_overlay.observations[2:]),
    )
    check("G41 reordering independent Lean build rows still fails",
          not bad_lean.verifies(manifest))
    bad_row = _reseal(
        lean_overlay.observations[0],
        "observation_digest",
        fresh_output_created=False,
    )
    check("G42 a stale/nonfresh olean claim fails",
          not lean_with_row(0, bad_row).verifies(manifest))
    bad_row = _reseal(
        lean_overlay.observations[0],
        "observation_digest",
        source_sha256="0" * 64,
    )
    check("G43 a stale Lean source hash fails",
          not lean_with_row(0, bad_row).verifies(manifest))
    bad_row = _reseal(
        lean_overlay.observations[0],
        "observation_digest",
        output_sha256="0" * 64,
    )
    check("G44 a forged fresh olean hash fails",
          not lean_with_row(0, bad_row).verifies(manifest))
    bad_row = _reseal(
        lean_overlay.observations[5],
        "observation_digest",
        fresh_campaign_dependencies=(),
    )
    check("G45 deleting the Work114 fresh dependencies fails",
          not lean_with_row(5, bad_row).verifies(manifest))
    bad_lean = _reseal(
        lean_overlay,
        "overlay_digest",
        repository_build_path_excluded=False,
    )
    check("G46 admitting the repository olean fallback fails",
          not bad_lean.verifies(manifest))
    bad_row = _reseal(
        lean_overlay.observations[0],
        "observation_digest",
        sequential_index=False,
    )
    check("G47 a Boolean-for-Lean-index alias fails",
          not lean_with_row(0, bad_row).verifies(manifest))
    duck_lean = SimpleNamespace(
        **_dataclass_payload(lean_overlay.observations[0])
    )
    check("G48 a duck-typed fresh Lean row fails",
          not lean_with_row(0, duck_lean).verifies(manifest))

    check("G49 a deleted artifact snapshot row fails",
          not _snapshot_verifies(after_snapshot[:-1], snapshot_paths))
    duplicate_snapshot = (
        after_snapshot[0], after_snapshot[0], *after_snapshot[2:]
    )
    check("G50 a duplicated artifact snapshot row fails",
          not _snapshot_verifies(duplicate_snapshot, snapshot_paths))
    reordered_snapshot = (
        after_snapshot[1], after_snapshot[0], *after_snapshot[2:]
    )
    check("G51 a reordered artifact snapshot fails",
          not _snapshot_verifies(reordered_snapshot, snapshot_paths))
    forged_snapshot = (
        (after_snapshot[0][0], "0" * 64), *after_snapshot[1:]
    )
    check("G52 a forged artifact snapshot hash fails",
          not _snapshot_verifies(forged_snapshot, snapshot_paths))
    check("G53 a list-shaped snapshot fails exact typing",
          not _snapshot_verifies(list(after_snapshot), snapshot_paths))

    aggregate_payload = _aggregate_payload(
        report,
        replay,
        live_suite,
        lean_overlay,
        surface_rows,
        snapshot_digest,
    )
    changed = list(aggregate_payload)
    changed[3] = "0" * 64
    check("G54 changing the capstone report changes the aggregate digest",
          _json_sha256(tuple(changed)) != expected_aggregate_digest)
    changed = list(aggregate_payload)
    changed[5] = "0" * 64
    check("G55 changing lineage replay changes the aggregate digest",
          _json_sha256(tuple(changed)) != expected_aggregate_digest)
    changed = list(aggregate_payload)
    changed[7] = "0" * 64
    check("G56 changing the Lean overlay changes the aggregate digest",
          _json_sha256(tuple(changed)) != expected_aggregate_digest)
    changed = list(aggregate_payload)
    changed[8] = ((surface_rows[0][0], "0" * 64), *surface_rows[1:])
    check("G57 changing a final surface changes the aggregate digest",
          _json_sha256(tuple(changed)) != expected_aggregate_digest)
    changed = list(aggregate_payload)
    changed[9] = "0" * 64
    check("G58 changing the artifact snapshot changes the aggregate digest",
          _json_sha256(tuple(changed)) != expected_aggregate_digest)


# 7 release + 12 manifest + 18 synthesis + 12 surfaces +
# (8 replay + 7 stage rows + 4 overlay + 8 Lean rows) +
# 8 aggregate + 58 adversarial = 142.
EXPECTED = 142
if PASS != EXPECTED:
    raise AssertionError(
        f"FAIL: expected exactly {EXPECTED} checks, observed {PASS}"
    )

print(
    "\nDigests: "
    f"manifest={manifest.manifest_digest} "
    f"capstone={report.report_digest} "
    f"lineage={replay.replay_digest} "
    f"live={live_suite.suite_digest} "
    f"lean={lean_overlay.overlay_digest} "
    f"aggregate={expected_aggregate_digest}",
    flush=True,
)
print(f"Experiment 131 complete: {PASS} PASS, 0 FAIL", flush=True)
