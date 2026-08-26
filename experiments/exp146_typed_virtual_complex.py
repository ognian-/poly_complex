#!/usr/bin/env python3
"""Work-131 release gate for the TV0 typed evidence import."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp146 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP146_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP146_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python), str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import typed_virtual_complex as tv  # noqa: E402


PYTHON_SHA256 = "d8c187b4d219251fc6e9d5c0472067ba7390cc18e4bc739d6c9218c9a07fb0aa"
LEAN_SHA256 = "9eebeae98a50142af743dc15d79f4fb860aacb66c8b0290f386acbbf76913808"
REPORT_DIGEST = "cfacc5c0e36655a3b902c883fb9164155de8786188146205df58517ed6cc4c1b"

python_source = ROOT / "apoly/typed_virtual_complex.py"
lean_source = ROOT / "env-lean/EnvLean/TypedVirtualComplex.lean"

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS, FAIL
    if condition:
        PASS += 1
        print(f"  [PASS] {label}", flush=True)
    else:
        FAIL += 1
        print(f"  [FAIL] {label} -- {detail}", flush=True)


def attack(label: str, condition: bool, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition:
        ATTACK_PASS += 1


print("Experiment 146 -- Work-131 typed virtual-complex import", flush=True)
report = tv.build_typed_virtual_complex_report()
registry = report.registry

section("A. Frozen identity and byte sources")
check("A1 production SHA retained",
      hashlib.sha256(python_source.read_bytes()).hexdigest() == PYTHON_SHA256)
check("A2 formal SHA retained",
      hashlib.sha256(lean_source.read_bytes()).hexdigest() == LEAN_SHA256)
check("A3 exact report digest retained", report.digest == REPORT_DIGEST)
check("A4 aggregate verifier replays all sources",
      tv.verify_typed_virtual_complex_report(report, replay_sources=True))
check("A5 module self-check passes", tv.self_check())
check("A6 13 local and 50 git-object pins are exact",
      (registry.audit.local_source_count, registry.audit.work2_source_count)
      == (13, 50) and all(row.verifies() for row in registry.source_refs))
check("A7 all 42 ordered child seals are frozen",
      tv.EXPECTED_CHILD_DIGESTS == (
          registry.digest, registry.audit.digest,
          *(row.digest for row in registry.evidence),
          *(row.digest for row in registry.views),
          *(row.digest for row in registry.comparisons),
      ) and len(tv.EXPECTED_CHILD_DIGESTS) == 42)

section("B. Literal evidence import")
check("B1 exact registry cardinalities retained",
      (registry.audit.evidence_count, registry.audit.view_count,
       registry.audit.comparison_count) == (23, 10, 7))
check("B2 evidence identifiers are unique",
      len({row.identifier for row in registry.evidence}) == 23)
check("B3 every evidence row retains at least one frozen source",
      all(row.source_ids for row in registry.evidence))
check("B4 all five rank namespaces occur literally",
      {row.rank.kind for row in registry.evidence if row.rank is not None}
      == set(tv.RankKind))
check("B5 all three Work2 components are represented",
      {row.component for row in registry.evidence}.issuperset({
          tv.Component.WORK2_TOPOLOGY,
          tv.Component.WORK2_INTEGRAL,
          tv.Component.WORK2_GRADED,
      }))
check("B6 refutations remain refutations",
      {row.identifier for row in registry.evidence
       if row.disposition is tv.Disposition.REFUTED} == {
          "primary/audit4-noninjective-frozen-cut",
          "work2/untwisted-state-sum-no-go",
          "work2/equality-clique-no-go",
          "work2/tested-section-naturality-failure",
      })
check("B7 Work2-17 five-crossing wording is retained from source",
      b'five **crossing** algebras' in subprocess.run(
          ["git", "show", f"{tv.WORK2_SOURCE_COMMIT}:work2-17.md"],
          cwd=ROOT, check=True, capture_output=True,
      ).stdout and registry.audit.work2_17_wording_anomaly_retained)

section("C. Comparisons and deliberate non-arrows")
views = {row.identifier: row for row in registry.views}
positive = tuple(row for row in registry.comparisons if row.is_positive_arrow)
check("C1 all positive arrows stay inside one literal component",
      all(views[row.source_view].component is views[row.target_view].component
          for row in positive))
check("C2 positive comparison set is exactly the three imported routes",
      {row.identifier for row in positive} == {
          "comparison/source-to-eml", "comparison/source-to-direct5",
          "comparison/chain-globular",
      })
check("C3 EML and direct-five form a cospan, not a target arrow",
      any(row.source_view == "view/safe-real-source"
          and row.target_view == "view/eml-target" for row in positive)
      and any(row.source_view == "view/safe-real-source"
              and row.target_view == "view/direct5-target" for row in positive)
      and not any(row.source_view == "view/eml-target"
                  and row.target_view == "view/direct5-target"
                  and row.is_positive_arrow for row in registry.comparisons))
check("C4 no primary-to-Work2 positive arrow is imported",
      registry.audit.primary_work2_realization_absent
      and registry.audit.positive_cross_component_arrows == 0)
check("C5 no integral-to-graded merger is imported",
      registry.audit.integral_graded_merger_absent)
check("C6 face-word displacement remains an obstruction record",
      next(row for row in registry.comparisons
           if row.identifier == "absence/faceword-carrier-lift").kind
      is tv.ComparisonKind.EXACT_OBSTRUCTION)

section("D. Fail-closed mutation attacks")
bad_audit = tv._seal(replace(registry.audit, digest="",
                             positive_cross_component_arrows=1))
bad_registry = tv._seal(replace(registry, digest="", audit=bad_audit))
bad_report = tv._seal(replace(report, digest="", registry=bad_registry))
attack("D1 resealed invented cross-component arrow is rejected",
       not tv.verify_typed_virtual_complex_report(
           bad_report, replay_sources=False, enforce_release_digest=False))

first = registry.evidence[0]
bad_first = tv._seal(replace(first, digest="", disposition=tv.Disposition.PROVED))
bad_registry2 = tv._seal(replace(
    registry, digest="", evidence=(bad_first, *registry.evidence[1:]),
))
bad_report2 = tv._seal(replace(report, digest="", registry=bad_registry2))
attack("D2 resealed promotion of a frozen refutation is rejected",
       not tv.verify_typed_virtual_complex_report(
           bad_report2, replay_sources=False, enforce_release_digest=False))

absence_index = next(
    index for index, row in enumerate(registry.comparisons)
    if row.identifier == "absence/eml-direct5-syntax"
)
absence = registry.comparisons[absence_index]
bad_absence = tv._seal(replace(
    absence, digest="", kind=tv.ComparisonKind.COMMON_SOURCE_AGREEMENT,
    disposition=tv.Disposition.PROVED,
))
bad_comparisons = tuple(
    bad_absence if index == absence_index else row
    for index, row in enumerate(registry.comparisons)
)
bad_registry3 = tv._seal(replace(registry, digest="", comparisons=bad_comparisons))
bad_report3 = tv._seal(replace(report, digest="", registry=bad_registry3))
attack("D3 resealed target-to-target arrow is rejected",
       not tv.verify_typed_virtual_complex_report(
           bad_report3, replay_sources=False, enforce_release_digest=False))

source0 = registry.source_refs[0]
bad_source = replace(source0, sha256="0" * 64)
bad_registry4 = tv._seal(replace(
    registry, digest="", source_refs=(bad_source, *registry.source_refs[1:]),
))
bad_report4 = tv._seal(replace(report, digest="", registry=bad_registry4))
attack("D4 forged source pin is rejected even after aggregate reseal",
       not tv.verify_typed_virtual_complex_report(
           bad_report4, replay_sources=False, enforce_release_digest=False))

attack("D5 a merely well-formed unfrozen report digest is rejected",
       tv.verify_typed_virtual_complex_report(
           report, replay_sources=False, enforce_release_digest=False)
       and not tv.verify_typed_virtual_complex_report(
           tv._seal(replace(report, digest="", next_lanes=("invented",))),
           replay_sources=False, enforce_release_digest=True))

section("E. Formal replay")
lean_text = lean_source.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("E1 Lean source contains no proof escape", not escape.search(lean_text))
check("E2 all four absent-evidence theorems are present",
      all(name in lean_text for name in (
          "eml_direct5_syntax_arrow_uninhabited",
          "primary_work2_realization_uninhabited",
          "integral_graded_chain_map_uninhabited",
          "face_word_carrier_lift_uninhabited",
      )))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work131-lean-") as temporary:
    isolated_root = Path(temporary)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in (
            isolated_root, lean_root / "lib/lean", *package_paths,
        )),
    }
    completed = subprocess.run(
        [
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
                str(lean_root / "lib/lean"),
            )),
            str(lean_bin / "lean"), "-DwarningAsError=true",
            "-o", str(isolated_root / "TypedVirtualComplex.olean"),
            str(lean_source),
        ],
        cwd=ROOT, env=environment, text=True, capture_output=True, check=False,
    )
    check("E3 Lean module rebuilds with warnings as errors",
          completed.returncode == 0, completed.stdout + completed.stderr)

section("F. Verdict")
check("F1 all five attacks fired", ATTACK_PASS == 5, ATTACK_PASS)
print(f"\nResult: {PASS} passed, {FAIL} failed ({ATTACK_PASS} attacks).", flush=True)
if FAIL:
    raise SystemExit(1)
