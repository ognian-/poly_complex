#!/usr/bin/env python3
"""Experiment 152: Work-137 conditional path self-witnessing gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp152 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP152_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP152_REEXEC"] = "1"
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

from apoly import operation_fold as core  # noqa: E402
from apoly import path_self_witness as path  # noqa: E402
from apoly import path_self_witness_review as review  # noqa: E402
from apoly import path_self_witness_work137 as work  # noqa: E402


EXPECTED_HASHES = {
    "apoly/path_self_witness.py": "a24f7ef829a226b35923cebcdf0026d5cd3c84b0fc6350a7d4fb904b56420438",
    "apoly/path_self_witness_work137.py": "14bc436793fe058021a8b2e25afb65e9d6b415a78f4f02e47850a12275d694cf",
    "apoly/path_self_witness_review.py": "34b03c881e945e8cb215bc71fbfd769d840dd967863ef60cabfc0fc5ef6c8f1a",
    "env-lean/EnvLean/ConditionalSelfWitnessing.lean": "0c0da4c90a906060624e8fffd5a50fad324e203f89ac81e72bb004651faeae21",
}
EXPECTED_REPORT_DIGEST = work.EXPECTED_REPORT_DIGEST
EXPECTED_REVIEW_DIGEST = review.EXPECTED_REVIEW_DIGEST

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}", flush=True)
    else:
        FAIL += 1
        suffix = f" -- {detail}" if detail != "" else ""
        print(f"  [FAIL] {label}{suffix}", flush=True)


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(pathname: str) -> str:
    return hashlib.sha256((ROOT / pathname).read_bytes()).hexdigest()


section("A. Frozen Work-137 cut")

for pathname, expected in EXPECTED_HASHES.items():
    check(f"A hash {pathname}", bool(expected) and file_sha(pathname) == expected,
          file_sha(pathname))

report = work.build_work137_path_self_witnessing_report()
check("A release report validates", work.verify_work137_path_self_witnessing_report(report))
check("A exact report digest", report.digest == EXPECTED_REPORT_DIGEST, report.digest)
check("A strict self-check closes", work.self_check())
check("A upstream reports are referenced, not broadly replayed",
      bool(report.work135_report_digest) and bool(report.work136_report_digest))
check("A no cross-component arrow promoted", report.positive_cross_component_arrows == 0)


section("B. Exact Work-126 source-interval language")

positive = report.positive_scope
check("B generic path scope validates", path.path_scope_valid(positive))
check("B scope kind is unambiguously path-specific",
      positive.scope_kind == path.PATH_SCOPE_KIND)
check("B internal collar cut has four classes and three edges",
      len(positive.vertices) == 4 and len(positive.edges) == 3)
check("B source histories generate nine interval records",
      len(positive.source_paths) == 9)
check("B source and quotient supports are the same eight path words",
      len(positive.source_support) == 8
      and positive.source_support == positive.terminal_support)
check("B set exactness holds while multiset exactness fails",
      positive.path_set_exact and not positive.path_multiset_exact)
check("B source incidence image is directed and enumerator complete",
      positive.source_image_valid and positive.acyclic
      and positive.terminal_enumerator_complete)
check("B ordered source-before equals strict reachability",
      positive.ordered_self_witnessing
      and positive.source_before_pairs == positive.reachable_ordered_pairs
      and len(positive.reachable_ordered_pairs) == 4)
check("B unordered source display equals comparability",
      positive.unordered_self_witnessing
      and positive.source_codisplay_pairs
          == positive.terminal_comparability_pairs
      and len(positive.source_codisplay_pairs) == 4)
check("B all six pairs share a descendant but only four compare",
      len(positive.common_descendant_pairs) == 6
      and len(positive.terminal_comparability_pairs) == 4)
false_rows = tuple(row for row in positive.pair_rows if not row.terminal_comparable)
check("B exact two shared-sink false positives",
      tuple((row.left, row.right) for row in false_rows) == (
          ("etp/short-0", "etp/long-0"),
          ("etp/short-0", "etp/long-1"),
      ) and all(row.common_descendant for row in false_rows))
check("B conditional certificate validates",
      path.self_witnessing_certificate_valid(report.certificate, positive))
check("B certificate recovers boolean ordered/unordered support only",
      report.certificate.recovered_information == path.SELF_WITNESSING_RECOVERED
      and not report.certificate.path_multiset_required)


section("C. Hypotheses are load-bearing")

multi = report.multiplicity_control
check("C natural duplicate is exactly the shared-final singleton",
      multi.repeated_source_intervals == (("etp/common-final",),)
      and (multi.source_interval_records, multi.source_interval_support,
           multi.terminal_path_records, multi.terminal_path_support)
          == (9, 8, 8, 8))
check("C natural support theorem does not require multiplicity equality",
      multi.path_set_exact and not multi.path_multiset_exact
      and multi.certificate_digest == report.certificate.digest)
check("C nondegenerate duplicate changes a pair count two versus one",
      path.path_scope_valid(multi.amplified_scope)
      and multi.amplified_pair_source_count == 2
      and multi.amplified_pair_terminal_count == 1)
check("C nondegenerate duplicate preserves the boolean theorem",
      multi.amplified_boolean_support_unchanged
      and multi.amplified_scope.path_set_exact
      and not multi.amplified_scope.path_multiset_exact
      and multi.amplified_scope.unordered_self_witnessing)

failure = report.exactness_failure
check("C hypothetical edge remains outside the admitted fold",
      failure.hypothetical_added_edges
          == (("etp/short-0", "etp/long-1"),)
      and not failure.admitted_fold_mutation)
check("C incidence image survives but support exactness fails",
      failure.source_image_valid and not failure.path_set_exact)
check("C edge manufactures exactly two path words and one pair",
      failure.extra_terminal_paths == (
          ("etp/short-0", "etp/long-1"),
          ("etp/short-0", "etp/long-1", "etp/common-final"),
      ) and failure.reach_only_pairs
          == (("etp/short-0", "etp/long-1"),))
check("C certificate derivation rejects failed exactness",
      failure.certificate_rejected)

branch = report.branching_control
check("C literal Work-132 corolla was selected",
      branch.source_history_id == "work132/named-pilot-source-tree"
      and branch.edges == (("log", "add"), ("y", "add")))
check("C tree patch displays three pairs while paths compare two",
      len(branch.whole_tree_display_pairs) == 3
      and len(branch.path_comparability_pairs) == 2)
check("C sibling mismatch is exactly log/y",
      branch.sibling_only_pairs == (("log", "y"),)
      and not branch.path_certificate_applicable)
check("C common-descendant surrogate also includes the sibling",
      len(branch.common_descendant_pairs) == 3)

converse = report.converse_control
check("C parity spine has four selected and eight possible complete paths",
      (converse.source_complete_path_count,
       converse.terminal_complete_path_count) == (4, 8))
check("C parity interval support misses sixteen words",
      (len(converse.scope.source_support), len(converse.scope.terminal_support),
       len(converse.added_terminal_paths)) == (44, 60, 16))
check("C exactly four missing words are complete paths",
      len(converse.added_complete_paths) == 4
      and all(len(word) == 5 for word in converse.added_complete_paths))
check("C internal and collar-aware pair shadows agree",
      converse.internal_pair_count == 12
      and converse.internal_pair_support_equal
      and converse.pair_support_equal
      and len(converse.scope.source_codisplay_pairs) == 25)
check("C pair equality does not imply path-set exactness",
      converse.converse_refuted and not converse.path_set_exact)


section("D. Work-44 exact-edge control")

w44 = report.work44_control
check("D Work-44 path scope validates", path.path_scope_valid(w44.scope))
check("D 166 arms induce 71 direct pair seams",
      w44.source_arm_count == 166 and w44.direct_pair_count == 71)
check("D exact old path census is recovered without old replay",
      len(w44.scope.source_support) == 188
      and len(w44.scope.terminal_support) == 236
      and len(set(w44.scope.terminal_support) - set(w44.scope.source_support)) == 48
      and not set(w44.scope.source_support) - set(w44.scope.terminal_support))
check("D exact pair mismatch is 77 versus 124",
      w44.source_codisplay_pair_count == 77
      and w44.terminal_comparability_pair_count == 124)
check("D all 47 pair errors are reach-only",
      len(w44.reach_only_pairs) == 47 and not w44.source_only_pairs)
check("D 48 path extensions remain lineage-only, not semantic phantoms",
      w44.lineage_phantom_paths == 48
      and w44.semantic_native_replay_phantoms == 0)
check("D Work-44 is explicitly not promoted to self-witnessing",
      not w44.scope.path_set_exact and not w44.scope.unordered_self_witnessing)


section("E. Independent reconstruction")

clean = review.build_path_self_witness_review()
check("E independent review validates", review.verify_path_self_witness_review(clean))
check("E exact independent digest", clean.digest == EXPECTED_REVIEW_DIGEST,
      clean.digest)
check("E reviewer does not import either Work-137 implementation",
      clean.forbidden_modules_imported == ())
check("E reviewer agrees on E4 9/8/8",
      clean.multiplicity.source_record_count == 9
      and clean.multiplicity.source_support_count == 8
      and clean.multiplicity.terminal_support_count == 8)
check("E reviewer agrees on common-sink false positives",
      len(clean.e4.common_sink_false_positives) == 2)
check("E reviewer agrees on exactness mutation",
      len(clean.added_edge.terminal_only_words) == 2
      and len(clean.added_edge.new_reachability_pairs) == 1)
check("E reviewer agrees on branching failure",
      clean.corolla.path_carrier_equivalence
      and not clean.corolla.whole_tree_equivalence)
check("E reviewer agrees on parity nonconverse",
      clean.parity_pair_shadow_equal
      and all(len(row.terminal_only_paths) == 16
              for row in (clean.parity_even, clean.parity_odd)))
check("E reviewer agrees on Work-44 188/236 and 77/124",
      (clean.work44.source_path_support_count,
       clean.work44.terminal_path_support_count,
       clean.work44.source_co_display_pair_count,
       clean.work44.terminal_comparability_pair_count) == (188, 236, 77, 124))
check("E all six independent attacks reject",
      clean.all_attacks_rejected and len(clean.attacks_rejected) == 6)


section("F. Fail-closed adversarial mutations")

bad_scope = core._seal(replace(positive, acyclic="certified", digest=""))
attack("F non-boolean acyclic flag rejected", not path.path_scope_valid(bad_scope))

bad_scope = core._seal(replace(positive, path_set_exact=1, digest=""))
attack("F integer exactness flag rejected", not path.path_scope_valid(bad_scope))

bad_scope = core._seal(replace(
    positive, scope_kind="tree-and-circuit-language", digest="",
))
attack("F broadened carrier kind rejected", not path.path_scope_valid(bad_scope))

bad_scope = core._seal(replace(
    positive, terminal_paths=positive.terminal_paths[:-1], digest="",
))
attack("F incomplete terminal enumeration rejected", not path.path_scope_valid(bad_scope))

bad_row = core._seal(replace(
    positive.pair_rows[0], terminal_comparable=True, digest="",
))
bad_scope = core._seal(replace(
    positive, pair_rows=(bad_row,) + positive.pair_rows[1:], digest="",
))
attack("F fabricated pair witness rejected", not path.path_scope_valid(bad_scope))

bad_scope = core._seal(replace(
    positive, common_descendant_pairs=positive.common_descendant_pairs[:-1],
    digest="",
))
attack("F missing common-descendant row rejected", not path.path_scope_valid(bad_scope))

bad_cert = core._seal(replace(
    report.certificate, theorem="all trees self-witness globally", digest="",
))
attack("F theorem broadening rejected",
       not path.self_witnessing_certificate_valid(bad_cert, positive))

bad_cert = core._seal(replace(
    report.certificate,
    assumptions=tuple("false" for _ in report.certificate.assumptions), digest="",
))
attack("F assumption substitution rejected",
       not path.self_witnessing_certificate_valid(bad_cert, positive))

bad_cert = core._seal(replace(
    report.certificate,
    retained_nonclaims=tuple("promoted" for _ in report.certificate.retained_nonclaims),
    digest="",
))
attack("F nonclaim erasure rejected",
       not path.self_witnessing_certificate_valid(bad_cert, positive))

bad_cert = core._seal(replace(
    report.certificate, ordered_relation_equal="yes", digest="",
))
attack("F non-boolean certificate flag rejected",
       not path.self_witnessing_certificate_valid(bad_cert, positive))

bad_failure = core._seal(replace(
    failure, admitted_fold_mutation=True, digest="",
))
bad_report = core._seal(replace(
    report, exactness_failure=bad_failure, digest="",
))
attack("F hypothetical edge cannot become admitted",
       not work.verify_work137_path_self_witnessing_report(
           bad_report, enforce_release_digest=False))

bad_branch = core._seal(replace(
    branch, path_certificate_applicable=True, digest="",
))
bad_report = core._seal(replace(
    report, branching_control=bad_branch, digest="",
))
attack("F branching scope promotion rejected",
       not work.verify_work137_path_self_witnessing_report(
           bad_report, enforce_release_digest=False))

bad_converse = core._seal(replace(
    converse, pair_support_equal=False, digest="",
))
bad_report = core._seal(replace(
    report, converse_control=bad_converse, digest="",
))
attack("F parity pair-shadow corruption rejected",
       not work.verify_work137_path_self_witnessing_report(
           bad_report, enforce_release_digest=False))

bad_work44 = core._seal(replace(
    w44, lineage_phantom_paths=47, digest="",
))
bad_report = core._seal(replace(report, work44_control=bad_work44, digest=""))
attack("F Work-44 lineage count corruption rejected",
       not work.verify_work137_path_self_witnessing_report(
           bad_report, enforce_release_digest=False))

bad_report = core._seal(replace(
    report, positive_cross_component_arrows=1, digest="",
))
attack("F cross-component promotion rejected",
       not work.verify_work137_path_self_witnessing_report(
           bad_report, enforce_release_digest=False))


section("G. Formal transport theorem")

lean_path = ROOT / "env-lean/EnvLean/ConditionalSelfWitnessing.lean"
lean_text = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("G Lean source contains no proof escape", not escape.search(lean_text))
check("G ordered and unordered canonical transport theorems are named",
      all(name in lean_text for name in (
          "conditional_ordered_self_witnessing_on_canonical_paths",
          "conditional_self_witnessing_on_canonical_paths",
          "fork_siblings_control",
          "pair_shadow_does_not_force_pathSetExact",
      )))
axiom_queries = re.findall(
    r"^#print axioms ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE,
)
check("G five axiom queries are retained", len(axiom_queries) == 5,
      axiom_queries)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work137-lean-") as temporary:
    isolated_root = Path(temporary)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            isolated_root, lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path",
        ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"), "-DwarningAsError=true", str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
check("G isolated Lean compilation succeeds", compiled.returncode == 0,
      compiled.stdout[-2000:])
check("G all printed theorems are axiom-free",
      compiled.stdout.count("does not depend on any axioms") == 5
      and "sorryAx" not in compiled.stdout,
      compiled.stdout[-1500:])
check("G formal boundary is explicit",
      "ReadsReachability" in lean_text and "canonical path words" in lean_text)


section("H. Gate")

check("H exact negative outcomes remain counted",
      len(failure.extra_terminal_paths) == 2
      and len(branch.sibling_only_pairs) == 1
      and len(converse.added_terminal_paths) == 16
      and len(w44.reach_only_pairs) == 47
      and w44.lineage_phantom_paths == 48)
check("H retained nonclaims remain explicit",
      len(report.retained_nonclaims) == 6
      and any("trees" in item for item in report.retained_nonclaims)
      and any("cross-component" in item for item in report.retained_nonclaims))
check("H all adversarial mutations rejected", ATTACK_PASS == 15, ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
