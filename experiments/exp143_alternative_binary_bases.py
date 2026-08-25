#!/usr/bin/env python3
"""Work-128 release gate for the alternative binary-basis bake-off."""

from __future__ import annotations

import ast
from dataclasses import replace
from enum import Enum
from fractions import Fraction
import hashlib
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp143 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP143_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP143_REEXEC"] = "1"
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

from apoly import alternative_binary_bases as ab  # noqa: E402
from apoly import dimensional_equational as de  # noqa: E402


PYTHON_SHA256 = "397ce2e404604ee97c19033732959c025eb2707acd522e8335f1d7521439032a"
LEAN_SHA256 = "723a22d97f036a73219303f996fddcec4854469c04974ab7982924230b6186bf"
SEARCH_DIGEST = "2c47c5c9c90f1ec0dd788b5cf82de5ea2ce9cd0f326590a425d221c363beecc8"
REPORT_DIGEST = "86a6b3db1e2ba95dbe3dcb6f84ff62ce74209d15ca48d65824e6a387f2cf8aa6"
CHILD_DIGESTS = (
    "ac8d8f90f7e02c9bce64c741d0a710271ac04e0e5452f0bf6f674409d85a3d79",
    "c6abb99588f702f9fe44dfd0870a0df29dd78022100149ab9ab65f74b183250f",
    "1f8ed8ea7285451bcebaa8bf946e410a2d9172c2dd8588412af1332619e71c44",
    "dc05558d99ff08863bb616d23b6432186720b26647ba928a53b3f2a9d643189e",
    "2c47c5c9c90f1ec0dd788b5cf82de5ea2ce9cd0f326590a425d221c363beecc8",
    "056466bd823bee7cf836f51b13d413f0df4a8ce5ff14bc82326c5a488f747fdc",
    "ed6cdc390587feb75bf475b25652b31813e175fc9e8e2ecada97fcc54ff1b7fe",
    "ff7792dcffeec14aeba2391a95e0bb39f6b465d1812d2ea0f7146a42da8f802d",
    "938e4c3f53932507847b071bc5e5ba6e63b456eb72560bb7b0e1a3ccfc56d00d",
    "5cdb8f979119eca783442bec83c1d772894e87ad50b81a0b001bf7f2327e3873",
    "04e80d0a1f72a4c98f9676c60ae687e25bb6200ca55861d38730e4eacd0f1d9a",
)

PASS = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if type(condition) is not bool or not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def attack(label: str, condition: bool) -> None:
    global ATTACK_PASS
    ATTACK_PASS += 1
    check(f"F{ATTACK_PASS} {label}", condition)


def reseal(value):
    return ab._seal(value)


def tuple_item(rows: tuple, index: int, value) -> tuple:
    materialized = list(rows)
    materialized[index] = value
    return tuple(materialized)


def string_alias(value: str) -> str:
    return Enum("Work128StringAlias", {"VALUE": value}, type=str).VALUE


def rejects(action) -> bool:
    try:
        action()
        return False
    except (
        ArithmeticError,
        AssertionError,
        AttributeError,
        IndexError,
        KeyError,
        OSError,
        TypeError,
        ValueError,
        ZeroDivisionError,
    ):
        return True


print("Experiment 143 -- Work-128 alternative binary bases", flush=True)

python_source = ROOT / "apoly/alternative_binary_bases.py"
lean_source = ROOT / "env-lean/EnvLean/AlternativeBinaryBases.lean"
work_source = ROOT / "work-128.md"

check(
    "A1 exact production SHA retained",
    hashlib.sha256(python_source.read_bytes()).hexdigest() == PYTHON_SHA256,
)
check(
    "A2 exact formal SHA retained",
    hashlib.sha256(lean_source.read_bytes()).hexdigest() == LEAN_SHA256,
)

report = ab.build_alternative_binary_basis_report()

section("A. Release identity and transitive pins")

check("A3 aggregate report verifies", ab.verify_alternative_binary_basis_report(report))
check("A4 complete module self-check passes", ab.self_check())
check(
    "A5 exact identifier/root/predecessor retained",
    report.identifier == "Coh_poly/work128-alternative-binary-bases/v1"
    and report.immutable_campaign_root == "94f3f619047176746d0155f31ec6dce429e13dbd"
    and report.predecessor_commit == "8c0d473ae51bbc03a74db2a7f41cb755be714535",
)
check("A6 report and search digests retained", report.digest == REPORT_DIGEST and ab._sha256(report.searches) == SEARCH_DIGEST)
check("A7 eleven ordered child digests retained", report.child_digests == CHILD_DIGESTS == ab.EXPECTED_CHILD_DIGESTS)
expected_pins = (
    ("magma-per-dimension.md", "45c7c30693b89effb06554f93ed06037387140211865e60c7b63125676a5dc87"),
    ("apoly/dimensional_equational.py", "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf"),
    ("env-lean/EnvLean/DimensionalEquational.lean", "62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374"),
    ("apoly/eml_safe_compiler.py", "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"),
    ("env-lean/EnvLean/SafeEMLCompiler.lean", "09f2afad8e67e256e63b5d3d62174dc398c3b16908c74dccced2ef8106d3de9c"),
    ("work-127.md", "f0f92e56304130fb8ef53b326d2dd8d6fabae618b436b04aec18cfc2ee8b7576"),
    ("env-lean/EnvLean/AlternativeBinaryBases.lean", LEAN_SHA256),
)
check("A8 seven exact ordered local pins retained", report.source_pins == expected_pins)
check(
    "A9 every local pin replays from live bytes",
    all(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest for path, digest in expected_pins),
)
primary_hashes = tuple(row.sha256 for row in report.primary_sources)
check(
    "A10 six exact contextual source hashes retained",
    primary_hashes == (
        "2f1e98a42eb6afc5fce0c9a56cab0876945e27afe80dc8e5d235a2c10b38defd",
        "bc04aff021afaea894645d03b6bff139ba79e1bb760d495e1603055deb25e6f4",
        "1c80ecbb3c01f5bea541e5b6b999e69aa18ef8287cf1ac671afa9ac9fe27d8cf",
        "83ac08ea2a761fc6f13c18278901a342464cc36f6bcab10ed2d96c9b0bc78186",
        "4714a1cc1c5c2b2dc0399a4c89bcb7fd316378dc8927e55fc49b89abe610b063",
        "4acb4b9903675d08dbe07a853ba5fa12f4a6c3ee8fa160ba5f1e7624a892e047",
    ),
)

section("B. Five bases and 25 typed compiler rows")

spec_profile = tuple(
    (row.basis.value, row.binary_formula_kind_count, row.typed_operation_symbol_count, len(row.constants))
    for row in report.basis_specifications
)
check(
    "B1 exact basis metadata retained",
    spec_profile == (
        ("direct5", 5, 5, 1),
        ("difference", 1, 1, 1),
        ("division", 1, 1, 1),
        ("log-coordinate", 2, 3, 2),
        ("mobius", 1, 1, 4),
    ),
)
check("B2 every primitive is genuinely binary", all(row.every_operation_is_binary for row in report.basis_specifications))
check("B3 both primitive inputs are semantically essential", all(row.every_input_is_semantically_essential for row in report.basis_specifications))
check("B4 no basis specification invents carrier geometry", all(row.carrier_geometry is None for row in report.basis_specifications))

expected_compilers = (
    ("direct5", "id", "exact", 0, 0, 0),
    ("direct5", "exp", "exact", 2, 0, 0),
    ("direct5", "log", "exact", 2, 1, 0),
    ("direct5", "neg", "exact", 2, 0, 0),
    ("direct5", "add", "exact", 3, 0, 0),
    ("direct5", "mul", "exact", 1, 0, 0),
    ("direct5", "inv", "exact", 1, 1, 0),
    ("difference", "id", "exact", 0, 0, 0),
    ("difference", "neg", "exact", 2, 0, 0),
    ("difference", "add", "exact", 3, 0, 0),
    ("division", "unit-id", "restricted", 0, 1, 0),
    ("division", "unit-mul", "restricted", 2, 2, 0),
    ("division", "unit-inv", "restricted", 1, 1, 0),
    ("log-coordinate", "real-id", "exact", 0, 0, 0),
    ("log-coordinate", "real-neg", "exact", 1, 0, 0),
    ("log-coordinate", "real-add", "exact", 2, 0, 0),
    ("log-coordinate", "exp-wire", "exact", 0, 0, 1),
    ("log-coordinate", "log-wire", "exact", 0, 1, 1),
    ("log-coordinate", "positive-add", "restricted", 1, 2, 3),
    ("log-coordinate", "positive-mul", "restricted", 2, 2, 3),
    ("log-coordinate", "positive-inv", "restricted", 1, 1, 2),
    ("mobius", "id", "exact", 0, 0, 0),
    ("mobius", "neg", "exact", 0, 0, 0),
    ("mobius", "inv", "exact", 0, 1, 0),
    ("mobius", "translate-one", "restricted", 0, 0, 0),
)
actual_compilers = tuple(
    (
        row.basis.value,
        row.source_operation,
        row.coverage.value,
        row.cost.binary_gates,
        row.cost.guard_atoms,
        row.cost.representation_bridges,
    )
    for row in report.compilations
)
check("B5 exact 25-row coverage/cost table retained", actual_compilers == expected_compilers, actual_compilers)
check("B6 all selected domains and values are exact at their literal scopes", all(row.domains_exactly_equal and row.values_exactly_equal for row in report.compilations))
check("B7 all compilers have literal representation rank one", all(row.representation_rank == de.RankRef(de.RankKind.REPRESENTATION, 1) for row in report.compilations))
check(
    "B8 all compiler geometric quantities are absent",
    all(
        row.active_face_count is None
        and row.phantom_count is None
        and row.carrier_geometric_cost is None
        and row.cost.active_face_count is None
        and row.cost.phantom_count is None
        and row.cost.carrier_geometric_cost is None
        for row in report.compilations
    ),
)
check(
    "B9 binary tree identity tokens=2*gates+1",
    all(row.cost.tree_tokens == 2 * row.cost.binary_gates + 1 for row in report.compilations),
)

direct_terms = ab._direct_selected_terms()
diagnostics = (
    ("id", {"x": -2.0, "y": 3.0}, -2.0),
    ("exp", {"x": 0.0, "y": 3.0}, 1.0),
    ("log", {"x": math.e, "y": 3.0}, 1.0),
    ("neg", {"x": -2.0, "y": 3.0}, 2.0),
    ("add", {"x": -2.0, "y": 3.0}, 1.0),
    ("mul", {"x": -2.0, "y": 3.0}, -6.0),
    ("inv", {"x": -2.0, "y": 3.0}, -0.5),
)
check(
    "B10 direct5 evaluator diagnostics independently agree",
    all(math.isclose(ab._eval_direct(direct_terms[name], env), expected, rel_tol=0.0, abs_tol=1e-12) for name, env, expected in diagnostics),
)
check("B11 direct5 log and reciprocal retain sharp undefined controls", ab._eval_direct(direct_terms["log"], {"x": 0.0}) is None and ab._eval_direct(direct_terms["inv"], {"x": 0.0}) is None)

section("C. Independent bounded census and proof normal forms")


def catalan(n: int) -> int:
    return math.comb(2 * n, n) // (n + 1)


def binary_counts(leaves: int, operations: int, bound: int) -> tuple[int, ...]:
    return tuple(catalan(n) * operations**n * leaves ** (n + 1) for n in range(bound + 1))


expected_counts = (
    binary_counts(3, 5, 3),
    binary_counts(3, 1, 5),
    binary_counts(3, 1, 5),
    binary_counts(4, 1, 4),
    binary_counts(3, 2, 4),
    tuple(3**n for n in range(7)),
)
check("C1 independent Catalan/word recount matches all six lanes", tuple(row.enumerated_counts_by_size for row in report.searches) == expected_counts)
check("C2 exact raw totals retained", tuple(row.raw_syntax_total for row in report.searches) == (52023, 34491, 34491, 15764, 57909, 1093))
check("C3 production and independent size counts agree", all(row.enumerated_counts_by_size == row.independent_counts_by_size for row in report.searches))
expected_hits = (
    ("id", 0), ("exp", 2), ("log", 2), ("neg", 2), ("add", 3), ("mul", 1), ("inv", 1),
    ("id", 0), ("neg", 2), ("add", 3),
    ("unit-id", 0), ("unit-mul", 2), ("unit-inv", 1),
    ("heap-x-y-inverse-z", 3),
    ("positive-add", 1), ("positive-mul", 2), ("positive-inv", 1),
    ("id", 0), ("neg", 1), ("inv", 1), ("translate-one", 1),
)
check("C4 exact first-hit minima retained", tuple((hit.target, hit.minimum_size) for row in report.searches for hit in row.hits) == expected_hits)
check("C5 every analytic miss remains explicitly open", all(row.analytic_misses_are_open for row in report.searches))

xu = ab.term_variable(ab.BasisId.DIVISION, ab.SortId.UNIT_REAL, "x")
yu = ab.term_variable(ab.BasisId.DIVISION, ab.SortId.UNIT_REAL, "y")
zu = ab.term_variable(ab.BasisId.DIVISION, ab.SortId.UNIT_REAL, "z")
heap_term = ab._division_heap(xu, yu, zu)
check("C6 independent heap word is x*y^-1*z", ab.free_group_normal_form(heap_term) == ab.FreeGroupNormalForm((ab.WordLetter("x", 1), ab.WordLetter("y", -1), ab.WordLetter("z", 1))))
check("C7 heap laws and charged-basepoint discipline retained", report.heap.malcev_left_holds and report.heap.malcev_right_holds and report.heap.para_associativity_holds and report.heap.basepoint_is_charged and report.heap.ternary_heap_not_misreported_as_binary_basis)

affine = tuple((row.operation, row.affine_normal_form.coefficients, row.affine_normal_form.bias, (row.diagram_copy_nodes, row.diagram_add_nodes, row.diagram_scalar_nodes, row.diagram_unit_nodes)) for row in report.affine_diagrams)
check("C8 exact affine rows and diagram costs retained", affine == (("id", (1, 0), 0, (0, 0, 0, 0)), ("neg", (-1, 0), 0, (0, 0, 1, 0)), ("add", (1, 1), 0, (0, 1, 0, 0))))
check("C9 affine evidence does not claim completeness or carrier realization", all(row.evaluator_square_holds and not row.interacting_hopf_completeness_claimed and not row.carrier_realization_claimed for row in report.affine_diagrams))

section("D. Homeomorphism bridge and Möbius domain control")

bridge = report.bridge
check("D1 positive log/division square retained", bridge.positive_square_holds)
check("D2 sign-log maps are two-sided inverses", bridge.left_inverse_holds and bridge.right_inverse_holds)
check("D3 all four sign cases give XOR", bridge.all_four_sign_cases_hold and all(((-1 if a else 1) * (-1 if b else 1)) == (-1 if (a ^ b) else 1) for a in (0, 1) for b in (0, 1)))
check(
    "D4 independent sign/log division diagnostics agree",
    all(
        ab._encode_sign_log(ab._decode_sign_log(a, u) / ab._decode_sign_log(b, v))[0] == (a ^ b)
        and math.isclose(ab._encode_sign_log(ab._decode_sign_log(a, u) / ab._decode_sign_log(b, v))[1], u - v, rel_tol=0.0, abs_tol=1e-10)
        for a in (0, 1) for b in (0, 1) for u, v in ((-2.0, 3.0), (0.0, 0.0), (1.5, -0.5))
    ),
)
check("D5 bridge is representation/topology but not carrier geometry", bridge.representation_rank == de.RankRef(de.RankKind.REPRESENTATION, 1) and bridge.geometric_rank is None and not bridge.is_boundary_map and not bridge.is_carrier_realization)
check("D6 bridge phantom and active-face quantities are absent", bridge.active_face_count is None and bridge.phantom_count is None)

mobius = report.mobius_control
check("D7 R-after-R matrix is identity", mobius.matrix_equal and mobius.normalized_matrix == mobius.identity_matrix == ab.Matrix2(1, 0, 0, 1))
check("D8 R-after-R strong domain differs from identity", mobius.operational_guards == (ab.LinearGuard(1, 0),) and mobius.identity_guards == () and not mobius.strong_domains_equal)
check("D9 projective totalization remains unpromoted", not mobius.projective_totalization_promoted)
check("D10 aggregate geometry/rank-skip costs remain absent", report.rank_skip_cost is None and report.active_face_count is None and report.phantom_count is None and report.carrier_geometric_cost is None)
check("D11 exact scoped openings retained", len(report.open_questions) == 6 and all(row.versioned_successor_remains_open for row in report.open_questions))
check("D12 eleven exact retained nonclaims remain", len(report.nonclaims) == 11 and any("Work-97" in row for row in report.nonclaims))

section("E. Fail-closed mutation campaign")

attack("string-enum alias cannot impersonate aggregate identifier", not ab.verify_alternative_binary_basis_report(reseal(replace(report, identifier=string_alias(report.identifier)))))
attack("child reordering is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, child_digests=tuple(reversed(report.child_digests))))))
attack("representation rank zero is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, representation_rank=de.RankRef(de.RankKind.REPRESENTATION, 0)))))
attack("rank-skip zero cannot impersonate absence", not ab.verify_alternative_binary_basis_report(reseal(replace(report, rank_skip_cost=0))))
attack("active-face zero cannot impersonate absence", not ab.verify_alternative_binary_basis_report(reseal(replace(report, active_face_count=0))))
attack("phantom zero cannot impersonate absence", not ab.verify_alternative_binary_basis_report(reseal(replace(report, phantom_count=0))))
attack("carrier-cost zero cannot impersonate absence", not ab.verify_alternative_binary_basis_report(reseal(replace(report, carrier_geometric_cost=0))))

bad_bridge = reseal(replace(bridge, geometric_rank=de.RankRef(de.RankKind.GEOMETRIC, 0)))
attack("fake geometric rank on topology bridge is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, bridge=bad_bridge, child_digests=tuple_item(report.child_digests, 6, bad_bridge.digest)))))
bad_bridge = reseal(replace(bridge, is_boundary_map=True))
attack("boundary-map promotion is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, bridge=bad_bridge, child_digests=tuple_item(report.child_digests, 6, bad_bridge.digest)))))

positive_add_index = next(index for index, row in enumerate(report.compilations) if row.source_operation == "positive-add")
positive_add = report.compilations[positive_add_index]
bad_compiler = reseal(replace(positive_add, cost=replace(positive_add.cost, representation_bridges=0)))
bad_compilers = tuple_item(report.compilations, positive_add_index, bad_compiler)
attack("coordinate-bridge ablation is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, compilations=bad_compilers, child_digests=tuple_item(report.child_digests, 3, ab._sha256(bad_compilers))))))
bad_compiler = reseal(replace(positive_add, target_domain=()))
bad_compilers = tuple_item(report.compilations, positive_add_index, bad_compiler)
attack("positive-domain weakening is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, compilations=bad_compilers, child_digests=tuple_item(report.child_digests, 3, ab._sha256(bad_compilers))))))
bad_compiler = reseal(replace(positive_add, values_exactly_equal=False))
bad_compilers = tuple_item(report.compilations, positive_add_index, bad_compiler)
attack("compiler equality-flag mutation is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, compilations=bad_compilers, child_digests=tuple_item(report.child_digests, 3, ab._sha256(bad_compilers))))))
bad_compiler = reseal(replace(positive_add, representation_rank=de.RankRef(de.RankKind.GEOMETRIC, 1)))
bad_compilers = tuple_item(report.compilations, positive_add_index, bad_compiler)
attack("compiler rank-kind mutation is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, compilations=bad_compilers, child_digests=tuple_item(report.child_digests, 3, ab._sha256(bad_compilers))))))

direct_spec = report.basis_specifications[0]
bad_spec = reseal(replace(direct_spec, every_input_is_semantically_essential=False))
bad_specs = tuple_item(report.basis_specifications, 0, bad_spec)
attack("ignored binary input is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, basis_specifications=bad_specs, child_digests=tuple_item(report.child_digests, 2, ab._sha256(bad_specs))))))
attack("foreign hidden constant constructor is rejected", rejects(lambda: ab.term_constant(ab.BasisId.DIRECT5, ab.ConstantId.ADD_ZERO)))
attack("mixed log-coordinate sorts are rejected", rejects(lambda: ab.term_apply(ab.PrimitiveId.LOG_SUM_EXP, ab.term_variable(ab.BasisId.LOG_COORDINATE, ab.SortId.ADD_COORD, "x"), ab.term_variable(ab.BasisId.LOG_COORDINATE, ab.SortId.LOG_COORD, "y"))))
attack("cross-basis children are rejected", rejects(lambda: ab.term_apply(ab.PrimitiveId.DIRECT_SUB, ab.term_variable(ab.BasisId.DIRECT5, ab.SortId.REAL, "x"), ab.term_variable(ab.BasisId.DIFFERENCE, ab.SortId.REAL, "y"))))
attack("zero is rejected by the unit evaluator", rejects(lambda: ab._eval_fraction_term(ab._division_selected_terms()["unit-inv"], {"x": Fraction(0)})))

first_search = report.searches[0]
bad_search = reseal(replace(first_search, raw_syntax_total=first_search.raw_syntax_total - 1))
bad_searches = tuple_item(report.searches, 0, bad_search)
attack("raw census drift is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, searches=bad_searches, child_digests=tuple_item(report.child_digests, 4, ab._sha256(bad_searches))))))
bad_hit = replace(first_search.hits[1], minimum_size=1)
bad_search = reseal(replace(first_search, hits=tuple_item(first_search.hits, 1, bad_hit)))
bad_searches = tuple_item(report.searches, 0, bad_search)
attack("false first-hit minimum is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, searches=bad_searches, child_digests=tuple_item(report.child_digests, 4, ab._sha256(bad_searches))))))
bad_search = reseal(replace(first_search, analytic_misses_are_open=False))
bad_searches = tuple_item(report.searches, 0, bad_search)
attack("analytic completeness promotion is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, searches=bad_searches, child_digests=tuple_item(report.child_digests, 4, ab._sha256(bad_searches))))))

bad_heap = reseal(replace(report.heap, basepoint_is_charged=False))
attack("uncharged heap basepoint is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, heap=bad_heap, child_digests=tuple_item(report.child_digests, 5, bad_heap.digest)))))
bad_diagram = reseal(replace(report.affine_diagrams[0], interacting_hopf_completeness_claimed=True))
bad_diagrams = tuple_item(report.affine_diagrams, 0, bad_diagram)
attack("diagram completeness promotion is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, affine_diagrams=bad_diagrams, child_digests=tuple_item(report.child_digests, 7, ab._sha256(bad_diagrams))))))
bad_mobius = reseal(replace(mobius, strong_domains_equal=True))
attack("matrix/domain conflation is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, mobius_control=bad_mobius, child_digests=tuple_item(report.child_digests, 8, bad_mobius.digest)))))
bad_mobius = reseal(replace(mobius, projective_totalization_promoted=True))
attack("projective successor promotion is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, mobius_control=bad_mobius, child_digests=tuple_item(report.child_digests, 8, bad_mobius.digest)))))
attack("retained-nonclaim deletion is rejected", not ab.verify_alternative_binary_basis_report(reseal(replace(report, nonclaims=report.nonclaims[:-1]))))
attack("arbitrary object fails closed", not ab.verify_alternative_binary_basis_report(object()))

with patch.object(ab, "FROZEN_SOURCE_PINS", tuple(reversed(ab.FROZEN_SOURCE_PINS))):
    attack("source-pin ordering drift is rejected", not ab.verify_alternative_binary_basis_report(report))
with patch.object(Path, "read_bytes", side_effect=OSError("pin I/O attack")):
    attack("source-pin I/O failure closes verification", not ab.verify_alternative_binary_basis_report(report))
with patch.object(ab, "EXPECTED_REPORT_DIGEST", "7" * 64):
    attack("aggregate release-pin mutation is rejected", not ab.verify_alternative_binary_basis_report(report))
with patch.object(ab, "EXPECTED_CHILD_DIGESTS", tuple(reversed(ab.EXPECTED_CHILD_DIGESTS))):
    attack("child release-pin mutation is rejected", not ab.verify_alternative_binary_basis_report(report))

saved_cache = ab._SEARCH_CACHE
try:
    ab._SEARCH_CACHE = tuple(reversed(report.searches))
    attack("poisoned search cache is ignored", ab.build_search_certificates() == report.searches)
finally:
    ab._SEARCH_CACHE = saved_cache

section("F. Hygiene, documentation, and isolated formal replay")

python_text = python_source.read_text()
lean_text = lean_source.read_text()
work_text = work_source.read_text()
tree = ast.parse(python_text)
imports: set[str] = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        imports.update(alias.name.split(".")[0] for alias in node.names)
    elif isinstance(node, ast.ImportFrom) and node.module:
        imports.add(node.module.split(".")[0])
check("F1 production imports no network client", not imports.intersection({"requests", "urllib", "http", "socket", "ftplib"}))
check("F2 production performs no runtime URL fetch", "urlopen(" not in python_text and "requests.get(" not in python_text and "httpx." not in python_text)
check("F3 the sole search cache is digest-checked before reuse", "_sha256(_SEARCH_CACHE) == EXPECTED_SEARCH_DIGEST" in python_text and "all(_seal_valid(row, SearchCertificate)" in python_text)
check(
    "F4 work note records the exact bridge and rank boundary",
    "division becomes" in work_text
    and "bit_x XOR bit_y" in work_text
    and "`geometric_rank`, active-face count" in work_text,
)
check("F5 work note records repaired bridge charges", "charge three bridges" in work_text and "positive reciprocal charges two" in work_text)
check("F6 work note retains gate freeze seam", "TO_FREEZE_WORK128_GATE_SHA256" in work_text or "Experiment 143" in work_text)
check(
    "F7 formal module imports exactly Work127",
    tuple(re.findall(r"^import ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE)) == ("EnvLean.SafeEMLCompiler",),
)
escape_pattern = re.compile(r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx", re.MULTILINE)
check("F8 no formal proof escape occurs", escape_pattern.search(lean_text) is None)
expected_queries = (
    "direct5_primitive_depends_on_left",
    "direct5_primitive_depends_on_right",
    "direct5_compiler_domain_square",
    "direct5_compiler_evaluator_square",
    "normalizeDifferenceMatrix_sound",
    "groupHeap_malcev_left",
    "groupHeap_para_associative",
    "positive_log_division_square",
    "positiveLogHomeomorph",
    "signBit_multiplication_xor",
    "signLog_division_square",
    "signLogHomeomorph",
    "logAddJ_exp_square",
    "MobiusMatrix.compose_evaluator_square",
    "MobiusMatrix.reciprocal_compose_reciprocal_matrix",
    "MobiusMatrix.reciprocal_squared_not_affine_identity_domain",
    "direct5CompilerRank_is_representation",
    "direct5CompilerRank_not_geometric",
    "carrierRealization_is_absent",
    "phantomCount_is_absent",
    "geometricRealization_is_absent",
    "rankSkipCost_is_absent",
)
check("F9 exactly 22 ordered axiom queries retained", tuple(re.findall(r"^#print axioms ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE)) == expected_queries)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work128-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    isolated_module.mkdir()
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in (isolated_root, lean_root / "lib/lean", *package_paths)),
    }
    common = [
        str(loader),
        "--library-path",
        ":".join((str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"), str(lean_root / "lib/lean"))),
        str(lean_bin / "lean"),
        "-DwarningAsError=true",
    ]
    build_rows = (
        ("Work124", ROOT / "env-lean/EnvLean/DimensionalEquational.lean", isolated_module / "DimensionalEquational.olean"),
        ("Work127", ROOT / "env-lean/EnvLean/SafeEMLCompiler.lean", isolated_module / "SafeEMLCompiler.olean"),
        ("Work128", lean_source, isolated_module / "AlternativeBinaryBases.olean"),
    )
    check("F10 Work124/127/128 outputs begin initially absent", all(not output.exists() for _, _, output in build_rows))
    outputs: list[str] = []
    for name, source, output in build_rows:
        completed = subprocess.run(
            [*common, "-o", str(output), str(source)],
            cwd=ROOT,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )
        formal_output = completed.stdout + completed.stderr
        outputs.append(formal_output)
        check(f"F{10 + len(outputs)} {name} rebuilds with warnings as errors", completed.returncode == 0 and output.is_file(), formal_output)
    final_output = outputs[-1]
    check("F14 isolated output contains no proof escape", "sorryAx" not in "".join(outputs) and "native_decide" not in "".join(outputs), "".join(outputs))
    normalized = re.sub(r"'[^']+' does not depend on any axioms", "depends on axioms: []", final_output)
    axiom_sets = tuple(
        tuple(item.strip() for item in block.split(",")) if block.strip() else ()
        for block in re.findall(r"depends on axioms:\s*\[([^]]*)\]", normalized)
    )
    full = ("propext", "Classical.choice", "Quot.sound")
    propext = ("propext",)
    check("F15 exact ordered axiom sets retained", axiom_sets == (full,) * 5 + (propext,) * 2 + (full,) * 9 + ((),) * 6, final_output)

print(f"\nDigests: children={report.child_digests} report={report.digest}", flush=True)
print(f"Experiment 143 complete: {PASS} PASS, 0 FAIL ({ATTACK_PASS} adversarial checks)", flush=True)
