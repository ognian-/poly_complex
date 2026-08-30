"""One-shot emitter for the frozen Work2-50 history-incidence evidence.

The script materializes the pinned Git tree in a temporary directory, installs
a minimal namespace package so ``apoly.__init__`` is never executed, builds
Works2-48/49/50 once along one in-memory parent chain, transforms the three
certificates through Work 479's canonical exporter, validates the result, and
writes an immutable JSON archive plus an execution-provenance sidecar.

An existing output is a hard stop.  Downstream work consumes the archive.
"""
from __future__ import annotations

import argparse
import importlib
import importlib.util
import io
import json
from pathlib import Path
import platform
import subprocess
import sys
import tarfile
import tempfile
import time
import types


WORK2_TIP = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
EXPECTED = {
    "work48": "f5414dc2a53c4972c0ab276ec21aff2d5f5ff0c7d77085b614e21d0838171cdd",
    "work49": "a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1",
    "work50": "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b",
}


def _root():
    return Path(__file__).resolve().parents[1]


def _git(*arguments, binary=False):
    result = subprocess.check_output(("git",) + arguments, cwd=_root())
    return result if binary else result.decode("utf-8").strip()


def _load_exporter():
    path = _root() / "apoly/work2_incidence_archive.py"
    spec = importlib.util.spec_from_file_location("_work479_archive", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _install_frozen_package(directory):
    package = types.ModuleType("apoly")
    package.__path__ = [str(Path(directory) / "apoly")]
    package.__package__ = "apoly"
    sys.modules["apoly"] = package


def _progress(message):
    print(json.dumps({"elapsed_seconds": round(time.monotonic() - _progress.start, 3),
                      "progress": message}), flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="evidence/work2-history-incidence-v1.json")
    parser.add_argument("--provenance",
                        default="evidence/work2-history-incidence-v1.provenance.json")
    parser.add_argument("--workers", type=int, default=12)
    arguments = parser.parse_args(argv)
    output = (_root() / arguments.output).resolve()
    provenance = (_root() / arguments.provenance).resolve()
    if output.exists() or provenance.exists():
        raise SystemExit("refusing to overwrite an existing Work2 evidence emission")
    if not 1 <= arguments.workers <= 16:
        raise SystemExit("workers must lie between 1 and 16")
    if _git("rev-parse", WORK2_TIP) != WORK2_TIP:
        raise SystemExit("the frozen Work2 commit is unavailable")

    exporter = _load_exporter()
    exporter.self_check()
    archive_tar = _git("archive", WORK2_TIP, binary=True)
    tree = _git("show", "-s", "--format=%T", WORK2_TIP)
    started_wall = time.time()
    _progress.start = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="frozen-work2-50-") as directory:
        with tarfile.open(fileobj=io.BytesIO(archive_tar)) as handle:
            handle.extractall(directory, filter="data")
        _install_frozen_package(directory)
        history_module = importlib.import_module("apoly.graded_hard_overlap_history")
        transport_module = importlib.import_module("apoly.graded_stellar_transport_coherence")
        endpoint_module = importlib.import_module("apoly.graded_endpoint_gap_completion")

        _progress("begin Work2-48 certificate")
        work48 = history_module._build_certificate(
            progress=lambda value: _progress("Work2-48 " + value),
            worker_count=arguments.workers,
        )
        if work48.digest != EXPECTED["work48"] or not work48.verifies():
            raise RuntimeError("Work2-48 certificate mismatch")
        _progress("Work2-48 certificate complete")

        work49 = transport_module._build_certificate(
            progress=lambda value: _progress("Work2-49 " + value),
            worker_count=arguments.workers, parent_certificate=work48,
        )
        if work49.digest != EXPECTED["work49"] or not work49.verifies():
            raise RuntimeError("Work2-49 certificate mismatch")
        _progress("Work2-49 certificate complete")

        work50 = endpoint_module._build_certificate(
            progress=lambda value: _progress("Work2-50 " + value),
            worker_count=arguments.workers, parent_certificate=work49,
        )
        if work50.digest != EXPECTED["work50"] or not work50.verifies():
            raise RuntimeError("Work2-50 certificate mismatch")
        _progress("Work2-50 certificate complete")

        archive = exporter.archive_from_certificates(
            work48, work49, work50, WORK2_TIP, include_audit=True,
        )
        failures = exporter.validate_archive(
            archive, exporter.WORK2_PROFILE, require_work2_pins=True,
            require_audit=True,
        )
        if failures:
            raise RuntimeError("archive validation failed: " + ",".join(failures))
        output.parent.mkdir(parents=True, exist_ok=True)
        file_sha = exporter.write_archive(output, archive)
        loaded = json.loads(output.read_text())
        failures = exporter.validate_archive(
            loaded, exporter.WORK2_PROFILE, require_work2_pins=True,
            require_audit=True,
        )
        if failures:
            output.unlink(missing_ok=True)
            raise RuntimeError("written archive validation failed: " + ",".join(failures))

    elapsed = time.monotonic() - _progress.start
    provenance_payload = {
        "format_version": "work2-history-incidence-emission/v1",
        "successful_builder_executions": 1,
        "source_commit": WORK2_TIP,
        "source_tree": tree,
        "certificate_digests": EXPECTED,
        "archive_digest": archive["archive_digest"],
        "archive_file_sha256": file_sha,
        "archive_bytes": output.stat().st_size,
        "worker_count": arguments.workers,
        "elapsed_seconds": round(elapsed, 6),
        "started_unix_seconds": round(started_wall, 6),
        "python": sys.version,
        "platform": platform.platform(),
        "recurring_replay_required": False,
    }
    provenance.parent.mkdir(parents=True, exist_ok=True)
    provenance.write_text(json.dumps(
        provenance_payload, sort_keys=True, indent=2, ensure_ascii=True,
    ) + "\n")
    print(json.dumps({
        "status": "success", "archive": str(output),
        "archive_digest": archive["archive_digest"],
        "archive_file_sha256": file_sha, "archive_bytes": output.stat().st_size,
        "elapsed_seconds": round(elapsed, 3),
    }, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
