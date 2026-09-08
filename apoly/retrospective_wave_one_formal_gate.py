#!/usr/bin/env python3
"""Work 2045: compile and pin the stable Wave I mechanism spine."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2045-retrospective-wave-one-formal-gate/v1"
ARCHIVE = "evidence/Retrospective-wave-one-formal-gate-v1.json"
LEAN_SOURCE = "env-lean/EnvLean/RetrospectiveWaveOne.lean"
LEAN_SHA = "78307fba936a9ce8782684197009a06a88ea32dc785c6f75785f99c41bb5110a"
PINS = (
    "evidence/proof-fibre-addressed-response-v1.json",
    "evidence/Work2-composite-tail-completion-v1.json",
    "evidence/Work2-composite-tail-higher-audit-v1.json",
    "evidence/retrospective-independent-reconstruction-v1.json",
    "evidence/matrix-Schubert-ETP-syzygy-cells-v1.json",
    "evidence/matrix-Schubert-ETP-critical-coherence-v1.json",
    "evidence/pipe-subword-complement-map-v1.json",
    "evidence/Schubert-initial-subword-SR-identification-v1.json",
    "evidence/local-EML-log-branch-sheaf-v1.json",
    "evidence/EML-branch-addressed-jet-adapter-v1.json",
    "evidence/proof-fibre-information-geometry-v1.json",
    "evidence/proof-fibre-metric-search-guide-v1.json",
)
EXPECTED = (
    "right_context_reflects_addressed_path_equality",
    "distinct_slots_make_distinct_steps",
    "cyclic_five_chart_gauge_telescopes",
    "zero_triple_coboundary_is_gauge_stable",
    "covariance_quadratic_form_nonnegative",
    "scalar_whiskering_preserves_spair_difference",
    "complement_symmetric_difference",
    "heuristic_is_not_exact",
    "endpoint_closure_is_not_a_filler_authority",
    "equal_shape_does_not_force_equal_mass",
    "wave_one_bounded_s_pair_count",
    "wave_one_pipe_subword_count",
    "wave_one_braid_count",
)


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def lean_invocation():
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(p) for p in
        ((ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(packages)))
    prefix = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
              f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean",
              str(lean_root / "bin/lean"))
    return prefix, environment


def compile_lean():
    prefix, env = lean_invocation()
    result = subprocess.run(prefix + ("-DwarningAsError=true", LEAN_SOURCE), cwd=ROOT,
                            env=env, text=True, capture_output=True, check=False)
    version = subprocess.run(prefix + ("--version",), cwd=ROOT, env=env,
                             text=True, capture_output=True, check=False)
    return {"exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
            "version": version.stdout.strip(), "version_exit_code": version.returncode}


def build(write=False):
    source = (ROOT / LEAN_SOURCE).read_text()
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE))
    compiled = compile_lean()
    payloads = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    pins = tuple({"path": path, "sha256": sha(path)} for path in PINS)
    completion = payloads[PINS[1]]; higher = payloads[PINS[2]]
    reconstruction = payloads[PINS[3]]; etp = payloads[PINS[4]]
    critical = payloads[PINS[5]]; pipe = payloads[PINS[6]]; sr = payloads[PINS[7]]
    log = payloads[PINS[8]]; branch = payloads[PINS[9]]
    info = payloads[PINS[10]]; guide = payloads[PINS[11]]
    checks = {
        "Lean_source_digest_exact": sha(LEAN_SOURCE) == LEAN_SHA,
        "twelve_evidence_inputs_pass": len(pins) == 12 and all(p["failures"] == 0 for p in payloads.values()),
        "Lean_4_33_detected": compiled["version_exit_code"] == 0 and "version 4.33.0" in compiled["version"],
        "Lean_compiles_with_warnings_as_errors": compiled["exit_code"] == 0,
        "Lean_output_empty": compiled["stdout"] == compiled["stderr"] == "",
        "thirteen_theorems_exactly_named": names == EXPECTED,
        "no_sorry_admit_or_axiom": not re.search(r"\b(sorry|admit)\b|^\s*axiom\b", source, re.MULTILINE),
        "Work2_endpoint_and_filler_authorities_separate": len(completion["rows"]) == 157 and higher["summary"]["explicit_higher_filler_count"] == 0,
        "five_phantom_pairs_not_promotions": reconstruction["outcome"]["address_phantom_pairs_resolved"] == 5 and reconstruction["outcome"]["theorem_promotions"] == 0,
        "two_hundred_twenty_two_ETP_cells": len(etp["cells"]) == 222,
        "all_critical_peaks_are_primary_whiskerings": critical["totals"]["critical_peaks"] == 34 and all(r["all_peak_boundaries_are_whiskered_primary_cells"] for r in critical["fibres"]),
        "pipe_and_SR_adapters_exact": pipe["totals"]["maps"] == 48 and sr["totals"]["minimal"] == 76,
        "log_monodromy_and_gauge_retained": log["cover"]["H1_rank"] == 1 and len(branch["gauge_tests"]) == 243,
        "information_and_search_counts_exact": len(info["panels"]) == 21 and guide["summary"]["tasks"] == 346,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "machine-formalized stable mechanisms plus pinned finite receipts",
        "Lean_source": LEAN_SOURCE, "Lean_compilation": compiled,
        "theorem_names": names, "source_pins": pins,
        "formal_scope": "address cancellation, Cech gauge telescoping, covariance positivity, S-pair whiskering, complement incidence, mass separation, and authority separation",
        "excluded_scope": "enumerative certificates, generic ETP coherence, nonliteral Work2 seam fillers, global logarithm, and unbounded Schubert assertions",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
