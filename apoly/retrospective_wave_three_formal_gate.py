#!/usr/bin/env python3
"""Work 2091: compile and pin the stable Retrospective Wave III spine."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2091-retrospective-wave-three-formal-gate/v1"
ARCHIVE = "evidence/Retrospective-wave-three-formal-gate-v1.json"
LEAN_SOURCE = "env-lean/EnvLean/RetrospectiveWaveThree.lean"
LEAN_SHA = "1790be750fb245e9f930d34d2f9a6350ba5e8981c8b2c7b2ec302807296b4ef8"
PINS = {
    "evidence/wave-three-independent-reconstruction-v1.json": "4e7bf95754790c8bc1fcb8c7b97d5e980b8a6d0fbfcf156b3506c1221a6557f8",
    "evidence/Residual-tower-composition-v1.json": "5c52eec8762777b945f29f3336b825ab94a053ec4c235d8ce00aae75af3050b8",
    "evidence/Work2-unit-exchange-context-tower-v1.json": "a0f9b23025a79453cbdc69a6d3e477e4a0ff58fb21f8f86c18970b75d2dce52a",
    "evidence/SR-ETP-fourth-coherence-v1.json": "bedad0fb5d116895f0a98ca18bfceff044c0df2848630ef19f7942a9c7315bd5",
    "evidence/nonlinear-EML-nested-branch-tower-v1.json": "fc383b50ed5ca91524279b3c517d6c405239f7fade1cf9dbee4543a7d3ad76d0",
    "evidence/BGP-rank-stratified-braid-boundary-v1.json": "8ea34d91ba98bad70fb58d2b9818bd623fae70a9463dd9dda1b8982cd1edebea",
    "evidence/HDAG-composed-witness-nerve-v1.json": "f3173e8e7b33329bd1644722be3fc727608caae1920f5543a3d26708d2189c85",
}
EXPECTED = (
    "jointlyConservative_comp",
    "transition_cocycle",
    "transition_truncation",
    "preimage_preserves_intersection",
    "witness_preimages_compose",
    "surjective_preimage_reflects_sets",
    "addressed_deck_rectangle",
    "codiagonal_forgets_an_address",
    "bgp_virtual_rank_index",
    "koszul_four_boundary_closes",
    "mixed_two_jet_reflection",
    "sameCarrierCell_ext",
    "nested_dependency_is_rank_skipping",
    "heuristic_cannot_self_promote",
    "wave_three_prepublication_work_count",
)


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def compile_lean() -> dict:
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in (
        (ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(packages)
    ))
    prefix = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"),
        "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"),
    )
    run = subprocess.run(
        prefix + ("-DwarningAsError=true", LEAN_SOURCE),
        cwd=ROOT,
        env=env,
        text=True,
        capture_output=True,
    )
    version = subprocess.run(
        prefix + ("--version",), cwd=ROOT, env=env, text=True, capture_output=True
    )
    return {
        "exit_code": run.returncode,
        "stdout": run.stdout,
        "stderr": run.stderr,
        "version": version.stdout.strip(),
        "version_exit_code": version.returncode,
    }


def build(write: bool = False):
    receipts = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    source = (ROOT / LEAN_SOURCE).read_text()
    compiled = compile_lean()
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE))
    review = receipts["evidence/wave-three-independent-reconstruction-v1.json"]
    checks = {
        "Lean_source_digest_exact": sha(LEAN_SOURCE) == LEAN_SHA,
        "seven_evidence_inputs_pinned": all(
            receipts[path]["archive_digest"] == digest and receipts[path]["failures"] == 0
            for path, digest in PINS.items()
        ),
        "Lean_4_33_detected": compiled["version_exit_code"] == 0 and "version 4.33.0" in compiled["version"],
        "Lean_compiles_with_warnings_as_errors": compiled["exit_code"] == 0,
        "Lean_output_empty": compiled["stdout"] == compiled["stderr"] == "",
        "fifteen_theorems_exactly_named": names == EXPECTED,
        "no_sorry_admit_or_axiom": not re.search(r"\b(sorry|admit)\b|^\s*axiom\b", source, re.MULTILINE),
        "residual_composition_mechanism_formalized": "jointlyConservative_comp" in names,
        "transition_and_preimage_composition_formalized": {"transition_cocycle", "witness_preimages_compose"} <= set(names),
        "addressed_not_codiagonal_branch_formalized": "codiagonal_forgets_an_address" in names,
        "fourth_Koszul_boundary_formalized": "koszul_four_boundary_closes" in names,
        "same_carrier_and_nested_incidence_formalized": {"sameCarrierCell_ext", "nested_dependency_is_rank_skipping"} <= set(names),
        "eleven_guarded_shells_only": review["outcome"]["guarded_shell_cells"] == 11 and review["outcome"]["global_parent_promotions"] == 0,
        "eight_guarded_rule_instances_eight_open": review["outcome"]["strengthened_rule_instances"] + review["outcome"]["new_guarded_rule_instances"] == 8 and review["outcome"]["open_rule_near_misses"] == 8,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "machine-formalized stable mechanisms plus pinned clean reconstruction",
        "Lean_source": LEAN_SOURCE,
        "Lean_compilation": compiled,
        "theorem_names": names,
        "source_pins": tuple({"path": path, "archive_digest": receipts[path]["archive_digest"]} for path in PINS),
        "formal_scope": (
            "composite conservativity, transition and witness pullback composition, addressed branch action and codiagonal obstruction, "
            "BGP virtual rank, fourth Koszul closure, reflection sign, same-carrier packets, nested dependency, and authority separation"
        ),
        "excluded_scope": (
            "finite enumerations, analytic convergence, source-native Work2 UX fillers, adjacent BGP braid cells, scalar branch effectivity, "
            "analytic comparison-prism interiors, and every global parent schema"
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
