#!/usr/bin/env python3
"""Work-127 release gate for the strict-real EML compiler."""

from __future__ import annotations

import ast
import cmath
from dataclasses import replace
from enum import Enum
import hashlib
import json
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
    raise SystemExit("exp142 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP142_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP142_REEXEC"] = "1"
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

from apoly import dimensional_equational as de  # noqa: E402
from apoly import eml_safe_compiler as ec  # noqa: E402


WORK127_SOURCE_SHA256 = (
    "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"
)
WORK127_LEAN_SHA256 = (
    "09f2afad8e67e256e63b5d3d62174dc398c3b16908c74dccced2ef8106d3de9c"
)
WORK127_REPORT_SHA256 = (
    "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581"
)
EXPECTED_CHILD_DIGESTS = (
    "c3b4303e5840a95f571cbbc83bdd2cbd120172fe94adde3f2a65a78b8d5dfe90",
    "af862bb37ea4307298317906a74425d8a2d633ac030ef1d6193d569d428dfc79",
    "26530baec2672106e1824b4e7096845424be795fbab25aca9898a64ee8cd4002",
    "00ccb9aa010afe4a47ade15c6d679e37553bbab745fa1a571c47c574a189cef9",
    "916431a6841934c180f5d75daeccf5c4255772fee70fcc8c65ed747301eb60bf",
    "b8345add1895c6d40b410f79419ca9fdb15ae4242480812e4fabeb21bd687f2a",
    "fdf124fc524f6a8769b53d60f24f03c285c9876467f5afa95f86532457dc3aef",
    "5905ae9aa03b02875109591d2957e2d5364aec994af5460ac273027f24430877",
)
EXPECTED_COST_PROFILE = (
    ("id", (0, 1, 0, 0)),
    ("X", (1, 3, 1, 1)),
    ("L", (3, 7, 3, 3)),
    ("S", (5, 11, 4, 5)),
    ("G", (6, 13, 5, 5)),
    ("N", (12, 25, 9, 10)),
    ("A", (17, 35, 11, 12)),
    ("P", (30, 61, 15, 19)),
    ("M_base", (1097, 2195, 40, 96)),
    ("M_opt", (361, 723, 31, 79)),
    ("Sq", (361, 723, 31, 69)),
    ("R", (22, 45, 13, 14)),
    ("Q", (86, 173, 22, 41)),
    ("Inv_base", (120365, 240731, 90, 172)),
    ("Inv_opt", (2296, 4593, 56, 100)),
    ("negative_branch", (186, 373, 31, 34)),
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
    return ec._seal(value)


def tuple_item(rows: tuple, index: int, value) -> tuple:
    materialized = list(rows)
    materialized[index] = value
    return tuple(materialized)


def string_alias(value: str) -> str:
    if type(value) is not str:
        raise TypeError("string_alias expects one exact string")
    return Enum("Work127StringAlias", {"VALUE": value}, type=str).VALUE


def literal_equal(left, right) -> bool:
    """Independent literal EML syntax comparison."""

    pending = [(left, right)]
    while pending:
        a, b = pending.pop()
        if type(a) is not type(b):
            return False
        if type(a) is ec.EmlOne:
            continue
        if type(a) is ec.EmlVariable:
            if type(a.name) is not str or a.name != b.name:
                return False
            continue
        if type(a) is not ec.EmlNode:
            return False
        pending.extend(((a.left, b.left), (a.right, b.right)))
    return True


def independent_cost(term) -> tuple[int, int, int, int]:
    """Independent tree cost and structural hash-cons count."""

    metrics: dict[int, tuple[int, int, int, bytes]] = {}
    roots: set[bytes] = set()

    def visit(node) -> tuple[int, int, int, bytes]:
        identity = id(node)
        if identity in metrics:
            return metrics[identity]
        if type(node) is ec.EmlOne:
            result = (0, 1, 0, hashlib.sha256(b"one").digest())
        elif type(node) is ec.EmlVariable:
            result = (
                0,
                1,
                0,
                hashlib.sha256(b"variable\0" + node.name.encode()).digest(),
            )
        elif type(node) is ec.EmlNode:
            lg, ll, ld, lh = visit(node.left)
            rg, rl, rd, rh = visit(node.right)
            digest = hashlib.sha256(b"E\0" + lh + rh).digest()
            result = (1 + lg + rg, ll + rl, 1 + max(ld, rd), digest)
            roots.add(digest)
        else:
            raise TypeError("hidden target constructor")
        metrics[identity] = result
        return result

    gates, leaves, depth, _digest = visit(term)
    if leaves != gates + 1:
        raise AssertionError("non-binary target syntax")
    return gates, gates + leaves, depth, len(roots)


def domain_signature(domain: ec.DomainFormula) -> tuple[tuple[str, str, str | None], ...]:
    return tuple(
        (atom.relation.value, atom.expression.kind.value, atom.expression.name)
        for atom in domain.atoms
    )


print("Experiment 142 -- Work-127 safe-real EML compiler", flush=True)

python_source = ROOT / "apoly/eml_safe_compiler.py"
lean_source = ROOT / "env-lean/EnvLean/SafeEMLCompiler.lean"
work_source = ROOT / "work-127.md"

if hashlib.sha256(python_source.read_bytes()).hexdigest() != WORK127_SOURCE_SHA256:
    raise AssertionError("the Work127 production source changed before replay")
if hashlib.sha256(lean_source.read_bytes()).hexdigest() != WORK127_LEAN_SHA256:
    raise AssertionError("the Work127 Lean source changed before replay")

report = ec.build_safe_eml_compiler_report()
definitions = {row.kind: row for row in report.helper_definitions}
helpers = {row.kind: row for row in report.helper_certificates}
selected = {row.operation: row for row in report.selected_compilations}
controls = report.representation_controls
negative = {row.identifier: row for row in report.negative_controls}


section("A. Release identity, lineage, and sealed aggregate")

check("A1 aggregate report verifies", ec.verify_safe_eml_compiler_report(report))
check("A2 complete module self-check passes", ec.self_check())
check(
    "A3 exact release identifier retained",
    report.identifier == ec.WORK127_IDENTIFIER
    == "Coh_poly/work127-safe-real-eml-compiler/v1",
)
check(
    "A4 immutable campaign root retained",
    report.immutable_campaign_root == ec.IMMUTABLE_CAMPAIGN_ROOT
    == "94f3f619047176746d0155f31ec6dce429e13dbd",
)
check(
    "A5 exact Work126 predecessor retained",
    report.frozen_predecessor_commit == ec.WORK126_COMMIT
    == "b327f2c313636d10e1d61fb0316582e644473f42",
)
check("A6 seven exact local source pins replay", len(report.source_pins) == 7 and ec._pins_verify())
check(
    "A7 production and formal bytes match external pins",
    hashlib.sha256(python_source.read_bytes()).hexdigest() == WORK127_SOURCE_SHA256
    and hashlib.sha256(lean_source.read_bytes()).hexdigest() == WORK127_LEAN_SHA256,
)
check(
    "A8 exact ordered child tuple retained",
    report.selected_child_digests == ec.EXPECTED_SELECTED_CHILD_DIGESTS
    == EXPECTED_CHILD_DIGESTS,
)
check(
    "A9 child tuple replays from eight live payloads",
    report.selected_child_digests
    == (
        ec._sha256(ec.FROZEN_SOURCE_PINS),
        ec._sha256(report.upstream_commitments),
        ec._sha256(report.helper_definitions),
        ec._sha256(report.helper_certificates),
        ec._sha256(report.selected_compilations),
        ec._sha256(report.representation_controls),
        ec._sha256(report.negative_controls),
        ec._sha256(report.selected_cost_profile),
    ),
)
check(
    "A10 exact aggregate digest retained",
    report.digest == ec.EXPECTED_REPORT_DIGEST == WORK127_REPORT_SHA256,
)
check(
    "A11 exact released target convention retained",
    report.target_operation == "E(a,b)=exp(a)-log(b)"
    and report.target_branch_convention
    == "ordinary real exp; partial real log on b>0"
    and report.target_strong_domain_rule
    == "Dom(E(a,b)) iff Dom(a) and Dom(b) and value(b)>0",
)
check(
    "A12 exact R0/R1/R2 representation layers retained",
    report.representation_layers
    == (
        ec.RepresentationLayer.R0_SOURCE,
        ec.RepresentationLayer.R1_GUARDED,
        ec.RepresentationLayer.R2_EML,
    ),
)
check(
    "A13 rank is literal representation rank one",
    type(report.representation_rank) is de.RankRef
    and report.representation_rank.verifies()
    and report.representation_rank.kind is de.RankKind.REPRESENTATION
    and report.representation_rank.level == 1
    and report.representation_rank == ec.COMPILER_REPRESENTATION_RANK,
)
check(
    "A14 non-geometric quantities are literally absent",
    (
        report.rank_skip_cost,
        report.phantom_count,
        report.active_face_count,
        report.chain_cost,
        report.geometric_cost,
    ) == (None,) * 5,
)
check(
    "A15 aggregate component cardinalities are exact",
    (
        len(report.upstream_commitments),
        len(report.helper_definitions),
        len(report.helper_certificates),
        len(report.selected_compilations),
        len(report.representation_controls),
        len(report.negative_controls),
        len(report.nonclaims),
    ) == (5, 17, 17, 7, 4, 6, 9),
)


section("B. Exact source/helper vocabularies and guarded domains")

check(
    "B1 exact source operation vocabulary retained",
    tuple(kind.value for kind in ec.SourceKind)
    == ("variable", "one", "id", "exp", "log", "neg", "add", "mul", "inv"),
)
check(
    "B2 exact helper vocabulary retained",
    tuple(kind.value for kind in ec.HelperKind)
    == (
        "variable", "one", "id", "X", "L", "S", "G", "N", "A", "P",
        "M_base", "M_opt", "Sq", "R", "Q", "Inv_base", "Inv_opt",
        "reciprocal_positive", "reciprocal_negative",
    ),
)
check(
    "B3 exact symbolic vocabulary retained",
    tuple(kind.value for kind in ec.SymbolicKind)
    == ("variable", "one", "exp", "log", "neg", "add", "sub", "mul", "inv", "square"),
)
check(
    "B4 selected source panel is ordered and typed",
    tuple(term.kind for term in ec.build_selected_source_panel())
    == (
        ec.SourceKind.ID,
        ec.SourceKind.EXP,
        ec.SourceKind.LOG,
        ec.SourceKind.NEG,
        ec.SourceKind.ADD,
        ec.SourceKind.MUL,
        ec.SourceKind.INV,
    )
    and tuple(selected) == tuple(term.kind for term in ec.build_selected_source_panel()),
)
check(
    "B5 selected R0 roots lower to exact R1 helpers",
    tuple((kind, selected[kind].guarded.kind) for kind in selected)
    == (
        (ec.SourceKind.ID, ec.HelperKind.ID),
        (ec.SourceKind.EXP, ec.HelperKind.X),
        (ec.SourceKind.LOG, ec.HelperKind.L),
        (ec.SourceKind.NEG, ec.HelperKind.N),
        (ec.SourceKind.ADD, ec.HelperKind.A),
        (ec.SourceKind.MUL, ec.HelperKind.M_OPT),
        (ec.SourceKind.INV, ec.HelperKind.INV_OPT),
    ),
)
check(
    "B6 exact source arities retained",
    ec._SOURCE_ARITY
    == {
        ec.SourceKind.VARIABLE: 0,
        ec.SourceKind.ONE: 0,
        ec.SourceKind.ID: 1,
        ec.SourceKind.EXP: 1,
        ec.SourceKind.LOG: 1,
        ec.SourceKind.NEG: 1,
        ec.SourceKind.ADD: 2,
        ec.SourceKind.MUL: 2,
        ec.SourceKind.INV: 1,
    },
)

expected_metadata = {
    ec.HelperKind.ID: (1, "ID(x)=x", "x", "true", ec.RangeFact.ANY_REAL),
    ec.HelperKind.X: (1, "X(x)=E(x,1)", "exp(x)", "true", ec.RangeFact.STRICTLY_POSITIVE),
    ec.HelperKind.L: (1, "L(x)=E(1,X(E(1,x)))", "log(x)", "x>0", ec.RangeFact.ANY_REAL),
    ec.HelperKind.S: (2, "S(a,b)=E(L(a),X(b))", "a-b", "a>0", ec.RangeFact.ANY_REAL),
    ec.HelperKind.G: (1, "G(x)=S(X(x),x)", "exp(x)-x", "true", ec.RangeFact.STRICTLY_POSITIVE),
    ec.HelperKind.N: (1, "N(x)=S(G(x),X(x))", "-x", "true", ec.RangeFact.ANY_REAL),
    ec.HelperKind.A: (2, "A(x,y)=S(X(x),S(G(x),y))", "x+y", "true", ec.RangeFact.ANY_REAL),
    ec.HelperKind.P: (2, "P(u,v)=X(A(L(u),L(v)))", "u*v", "u>0 and v>0", ec.RangeFact.STRICTLY_POSITIVE),
    ec.HelperKind.M_BASE: (2, "M_base=A(A(pxx,pgg),N(A(pxg,pgx)))", "x*y", "true", ec.RangeFact.ANY_REAL),
    ec.HelperKind.M_OPT: (2, "M_opt=S(A(pxx,pgg),A(pxg,pgx))", "x*y", "true", ec.RangeFact.ANY_REAL),
    ec.HelperKind.SQ: (1, "Sq(x)=M_opt(x,x)", "x^2", "true", ec.RangeFact.NONNEGATIVE),
    ec.HelperKind.R: (1, "R(u)=X(N(L(u)))", "1/u", "u>0", ec.RangeFact.STRICTLY_POSITIVE),
    ec.HelperKind.Q: (2, "Q(x,u)=S(P(X(x),u),P(G(x),u))", "x*u", "u>0", ec.RangeFact.ANY_REAL),
    ec.HelperKind.INV_BASE: (1, "Inv_base(x)=M_base(x,R(M_base(x,x)))", "1/x", "x!=0", ec.RangeFact.ANY_REAL),
    ec.HelperKind.INV_OPT: (1, "Inv_opt(x)=Q(x,R(Sq(x)))", "1/x", "x!=0", ec.RangeFact.ANY_REAL),
    ec.HelperKind.RECIPROCAL_POSITIVE: (1, "reciprocal_positive(x)=R(x)", "1/x", "x>0", ec.RangeFact.STRICTLY_POSITIVE),
    ec.HelperKind.RECIPROCAL_NEGATIVE: (1, "reciprocal_negative(x)=N(R(N(x)))", "1/x", "x<0", ec.RangeFact.STRICTLY_NEGATIVE),
}
check(
    "B7 all seventeen formulas/domains/ranges are exact",
    tuple(
        (
            definition.arity,
            definition.formula,
            definition.meaning,
            definition.exact_domain,
            definition.range_fact,
        )
        for definition in report.helper_definitions
    ) == tuple(expected_metadata[kind] for kind in definitions),
)
check(
    "B8 every helper definition is independently sealed",
    all(ec._seal_valid(row, ec.HelperDefinition) for row in report.helper_definitions),
)

expected_domains = {
    ec.HelperKind.ID: (),
    ec.HelperKind.X: (),
    ec.HelperKind.L: (("positive", "variable", "x"),),
    ec.HelperKind.S: (("positive", "variable", "a"),),
    ec.HelperKind.G: (),
    ec.HelperKind.N: (),
    ec.HelperKind.A: (),
    ec.HelperKind.P: (("positive", "variable", "u"), ("positive", "variable", "v")),
    ec.HelperKind.M_BASE: (),
    ec.HelperKind.M_OPT: (),
    ec.HelperKind.SQ: (),
    ec.HelperKind.R: (("positive", "variable", "u"),),
    ec.HelperKind.Q: (("positive", "variable", "u"),),
    ec.HelperKind.INV_BASE: (("nonzero", "variable", "x"),),
    ec.HelperKind.INV_OPT: (("nonzero", "variable", "x"),),
    ec.HelperKind.RECIPROCAL_POSITIVE: (("positive", "variable", "x"),),
    ec.HelperKind.RECIPROCAL_NEGATIVE: (("negative", "variable", "x"),),
}
check(
    "B9 all helper maximal domains are exact",
    all(domain_signature(helpers[kind].exact_domain) == expected for kind, expected in expected_domains.items()),
)
check(
    "B10 all helper normal-form root operations are exact",
    tuple(helpers[kind].normal_form.kind for kind in helpers)
    == (
        ec.SymbolicKind.VARIABLE,
        ec.SymbolicKind.EXP,
        ec.SymbolicKind.LOG,
        ec.SymbolicKind.SUB,
        ec.SymbolicKind.SUB,
        ec.SymbolicKind.NEG,
        ec.SymbolicKind.ADD,
        ec.SymbolicKind.MUL,
        ec.SymbolicKind.MUL,
        ec.SymbolicKind.MUL,
        ec.SymbolicKind.SQUARE,
        ec.SymbolicKind.INV,
        ec.SymbolicKind.MUL,
        ec.SymbolicKind.INV,
        ec.SymbolicKind.INV,
        ec.SymbolicKind.INV,
        ec.SymbolicKind.INV,
    ),
)
check(
    "B11 helper traces close exactly over direct dependencies",
    all(
        helper.dependency_trace == ec._dependency_trace_for_kinds((helper.kind,))
        and helper.kind is helper.dependency_trace[-1]
        for helper in report.helper_certificates
    ),
)
check(
    "B12 helper proof identifiers are exact Lean theorem tuples",
    all(
        helper.evaluator_square.formal_theorems == ec._FORMAL_HELPER_THEOREMS[helper.kind]
        and all(type(name) is str and name for name in helper.evaluator_square.formal_theorems)
        for helper in report.helper_certificates
    ),
)
check(
    "B13 every helper square is formal-theorem-normalized",
    all(
        helper.evaluator_square.evidence_kind
        is ec.SquareEvidenceKind.FORMAL_THEOREM_NORMALIZED
        and helper.evaluator_square.domains_exactly_equal is True
        and helper.evaluator_square.values_exactly_equal is True
        for helper in report.helper_certificates
    ),
)


section("C. Literal formulas, factorization, evaluator squares, and costs")

x, y, u = ec.eml_variable("x"), ec.eml_variable("y"), ec.eml_variable("u")
a, b, v = ec.eml_variable("a"), ec.eml_variable("b"), ec.eml_variable("v")
pxx, pxg, pgx, pgg = ec._positive_products(x, y)
expected_terms = {
    ec.HelperKind.ID: x,
    ec.HelperKind.X: ec.eml(x, ec.eml_one()),
    ec.HelperKind.L: ec.eml(ec.eml_one(), ec.X(ec.eml(ec.eml_one(), x))),
    ec.HelperKind.S: ec.eml(ec.L(a), ec.X(b)),
    ec.HelperKind.G: ec.S(ec.X(x), x),
    ec.HelperKind.N: ec.S(ec.G(x), ec.X(x)),
    ec.HelperKind.A: ec.S(ec.X(x), ec.S(ec.G(x), y)),
    ec.HelperKind.P: ec.X(ec.A(ec.L(u), ec.L(v))),
    ec.HelperKind.M_BASE: ec.A(ec.A(pxx, pgg), ec.N(ec.A(pxg, pgx))),
    ec.HelperKind.M_OPT: ec.S(ec.A(pxx, pgg), ec.A(pxg, pgx)),
    ec.HelperKind.SQ: ec.M_opt(x, x),
    ec.HelperKind.R: ec.X(ec.N(ec.L(u))),
    ec.HelperKind.Q: ec.S(ec.P(ec.X(x), u), ec.P(ec.G(x), u)),
    ec.HelperKind.INV_BASE: ec.M_base(x, ec.R(ec.M_base(x, x))),
    ec.HelperKind.INV_OPT: ec.Q(x, ec.R(ec.Sq(x))),
    ec.HelperKind.RECIPROCAL_POSITIVE: ec.R(x),
    ec.HelperKind.RECIPROCAL_NEGATIVE: ec.N(ec.R(ec.N(x))),
}
live_terms = {
    kind: ec.expand_guarded(ec._helper_guarded_fixture(kind))
    for kind in helpers
}
check(
    "C1 every expanded helper has the exact literal target formula",
    all(literal_equal(live_terms[kind], expected_terms[kind]) for kind in helpers),
)
check(
    "C2 baseline multiplication uses the frozen 1,097-gate association",
    literal_equal(ec.M_base(x, y), ec.A(ec.A(pxx, pgg), ec.N(ec.A(pxg, pgx))))
    and not literal_equal(
        ec.M_base(x, y),
        ec.A(ec.A(pxx, ec.N(pxg)), ec.A(ec.N(pgx), pgg)),
    ),
)
check(
    "C3 optimized multiplication is the direct positive-sums subtraction",
    literal_equal(ec.M_opt(x, y), ec.S(ec.A(pxx, pgg), ec.A(pxg, pgx))),
)
check(
    "C4 Q is the direct positive-product subtraction",
    literal_equal(ec.Q(x, u), ec.S(ec.P(ec.X(x), u), ec.P(ec.G(x), u))),
)
check(
    "C5 baseline and optimized reciprocal routes are exact",
    literal_equal(ec.Inv_base(x), ec.M_base(x, ec.R(ec.M_base(x, x))))
    and literal_equal(ec.Inv_opt(x), ec.Q(x, ec.R(ec.Sq(x)))),
)
check(
    "C6 sign-branch reciprocal routes are exact",
    literal_equal(ec.reciprocal_positive(x), ec.R(x))
    and literal_equal(ec.reciprocal_negative(x), ec.N(ec.R(ec.N(x)))),
)
check(
    "C7 target syntax has only variable, one, and E constructors",
    all(
        type(term) in (ec.EmlVariable, ec.EmlOne, ec.EmlNode)
        for term in live_terms.values()
    ),
)

# The preceding constructor check is deliberately complemented by a complete
# traversal; its small comprehension checks roots, while this loop checks all
# descendants without relying on the production validator.
for live_term in live_terms.values():
    pending = [live_term]
    while pending:
        current = pending.pop()
        if type(current) not in (ec.EmlVariable, ec.EmlOne, ec.EmlNode):
            raise AssertionError("hidden target constructor")
        if type(current) is ec.EmlNode:
            pending.extend((current.left, current.right))
check("C8 complete target traversal finds no hidden constant", True)

independent_profile = tuple(
    (name, independent_cost(live_terms[kind]))
    for name, kind in ec._COST_PROFILE_KINDS
)
check(
    "C9 exact live structural cost profile is externally frozen",
    report.selected_cost_profile == ec.EXPECTED_COST_PROFILE
    == EXPECTED_COST_PROFILE == independent_profile,
)
check(
    "C10 raw guard counts equal literal E gates",
    all(
        helper.cost.raw_domain_guards == helper.cost.eml_gates
        == helper.evaluator_square.raw_target_guard_count
        for helper in report.helper_certificates
    ),
)
check(
    "C11 simplified guard counts equal exact domain atom counts",
    all(
        helper.cost.simplified_domain_guards == len(helper.exact_domain.atoms)
        for helper in report.helper_certificates
    ),
)
check(
    "C12 target operation-kind count is zero only for identity",
    helpers[ec.HelperKind.ID].cost.operation_kind_count == 0
    and all(
        helper.cost.operation_kind_count == 1
        for kind, helper in helpers.items()
        if kind is not ec.HelperKind.ID
    ),
)
check(
    "C13 optimized multiplication and reciprocal are strictly smaller controls",
    helpers[ec.HelperKind.M_OPT].cost.eml_gates
    < helpers[ec.HelperKind.M_BASE].cost.eml_gates
    and helpers[ec.HelperKind.INV_OPT].cost.eml_gates
    < helpers[ec.HelperKind.INV_BASE].cost.eml_gates,
)
check(
    "C14 tree and DAG metrics remain explicitly distinct",
    helpers[ec.HelperKind.M_OPT].cost.eml_gates == 361
    and helpers[ec.HelperKind.M_OPT].cost.hash_consed_eml_roots == 79
    and helpers[ec.HelperKind.SQ].cost.eml_gates == 361
    and helpers[ec.HelperKind.SQ].cost.hash_consed_eml_roots == 69,
)

expected_compiler_theorems = (
    "compileDirect_eq_compileExpanded",
    "compiler_domain_square",
    "compiler_evaluator_square",
)
expected_source_roots = {
    ec.SourceKind.ID: ec.SymbolicKind.VARIABLE,
    ec.SourceKind.EXP: ec.SymbolicKind.EXP,
    ec.SourceKind.LOG: ec.SymbolicKind.LOG,
    ec.SourceKind.NEG: ec.SymbolicKind.NEG,
    ec.SourceKind.ADD: ec.SymbolicKind.ADD,
    ec.SourceKind.MUL: ec.SymbolicKind.MUL,
    ec.SourceKind.INV: ec.SymbolicKind.INV,
}
check(
    "C15 every R0/R1/R2 route agrees as literal syntax",
    all(
        literal_equal(
            ec.compile_source_direct(certificate.source),
            ec.expand_guarded(ec.factor_source(certificate.source)),
        )
        and certificate.expansion.direct_equals_factorized_syntactically is True
        and certificate.expansion.direct_r2_digest
        == certificate.expansion.factorized_r2_digest
        == certificate.target_digest
        for certificate in report.selected_compilations
    ),
)
check(
    "C16 expansion certificates name exact representation layers and theorem",
    all(
        certificate.expansion.source_layer is ec.RepresentationLayer.R0_SOURCE
        and certificate.expansion.guarded_layer is ec.RepresentationLayer.R1_GUARDED
        and certificate.expansion.target_layer is ec.RepresentationLayer.R2_EML
        and certificate.expansion.formal_syntax_theorem
        == "compileDirect_eq_compileExpanded"
        for certificate in report.selected_compilations
    ),
)
check(
    "C17 selected evaluator domains and values commute exactly",
    all(
        certificate.evaluator_square.source_domain
        == certificate.evaluator_square.target_domain
        and certificate.evaluator_square.source_normal_form
        == certificate.evaluator_square.target_normal_form
        and certificate.evaluator_square.source_normal_form.kind
        is expected_source_roots[certificate.operation]
        for certificate in report.selected_compilations
    ),
)
check(
    "C18 compilation squares cite exact formal theorem tuple",
    all(
        certificate.evaluator_square.evidence_kind
        is ec.SquareEvidenceKind.FORMAL_THEOREM_NORMALIZED
        and certificate.evaluator_square.formal_theorems
        == expected_compiler_theorems
        for certificate in report.selected_compilations
    ),
)
check(
    "C19 all compiler and helper certificates independently verify",
    all(ec.verify_compilation_certificate(row) for row in report.selected_compilations)
    and all(ec.verify_helper_certificate(row) for row in report.helper_certificates),
)
check(
    "C20 representation rank is present while five geometric fields stay absent",
    all(
        certificate.representation_rank == ec.COMPILER_REPRESENTATION_RANK
        and (
            certificate.rank_skip_cost,
            certificate.phantom_count,
            certificate.active_face_count,
            certificate.chain_cost,
            certificate.geometric_cost,
        ) == (None,) * 5
        and (
            certificate.cost.rank_skip_cost,
            certificate.cost.phantom_count,
            certificate.cost.active_face_count,
            certificate.cost.chain_cost,
            certificate.cost.geometric_cost,
        ) == (None,) * 5
        for certificate in (
            *report.helper_certificates,
            *report.selected_compilations,
        )
    ),
)


section("D. Representation comparisons and semantic controls")

check(
    "D1 exact four comparison pairs retained",
    tuple((row.left_helper, row.right_helper) for row in controls)
    == (
        (ec.HelperKind.M_BASE, ec.HelperKind.M_OPT),
        (ec.HelperKind.INV_BASE, ec.HelperKind.INV_OPT),
        (ec.HelperKind.RECIPROCAL_POSITIVE, ec.HelperKind.RECIPROCAL_NEGATIVE),
        (ec.HelperKind.RECIPROCAL_POSITIVE, ec.HelperKind.INV_OPT),
    ),
)
check(
    "D2 base/optimized controls have equal domain/value and distinct syntax",
    all(
        row.same_exact_domain is True
        and row.same_normal_form is True
        and row.syntactically_distinct is True
        for row in controls[:2]
    ),
)
check(
    "D3 branch comparisons preserve domain distinction",
    all(
        row.same_exact_domain is False
        and row.same_normal_form is True
        and row.syntactically_distinct is True
        for row in controls[2:]
    ),
)
check(
    "D4 comparison costs are live helper costs",
    all(
        row.left_cost == helpers[row.left_helper].cost
        and row.right_cost == helpers[row.right_helper].cost
        and ec._seal_valid(row, ec.RepresentationControl)
        for row in controls
    ),
)

one, zero = ec.eml_one(), ec.eml_variable("z")
right_zero = ec.evaluate_eml(ec.eml(one, zero), {"z": 0})
unsafe_negation = ec.S(ec.L(one), x)
strict_unsafe = ec.evaluate_eml(unsafe_negation, {"x": 2})
totalized_unsafe = ec._evaluate_totalized_log_zero(unsafe_negation, {"x": 2})
real_l_negative = ec.evaluate_eml(ec.L(x), {"x": -1})
real_r_zero = ec.evaluate_eml(ec.R(x), {"x": 0})
positive_branch = ec.evaluate_eml(ec.reciprocal_positive(x), {"x": 2})
negative_branch = ec.evaluate_eml(ec.reciprocal_negative(x), {"x": -2})

check(
    "D5 strict E semantics reject a nonpositive right value",
    right_zero.status is ec.RealEvaluationStatus.DOMAIN_UNDEFINED
    and right_zero.value is None
    and right_zero.failure_path == ("right",),
)
check(
    "D6 upstream S(0,x) negation route is undefined",
    strict_unsafe.status is ec.RealEvaluationStatus.DOMAIN_UNDEFINED,
)
check(
    "D7 totalized-log-zero mutant computes 1-x, not negation",
    abs(totalized_unsafe - (-1.0)) < 1.0e-12
    and abs(totalized_unsafe - (-2.0)) > 0.5,
)
check(
    "D8 strict real L(-1) and R(0) controls are undefined",
    real_l_negative.status is ec.RealEvaluationStatus.DOMAIN_UNDEFINED
    and real_r_zero.status is ec.RealEvaluationStatus.DOMAIN_UNDEFINED,
)
check(
    "D9 positive and negative reciprocal branches evaluate diagnostically",
    positive_branch.status is ec.RealEvaluationStatus.DEFINED
    and negative_branch.status is ec.RealEvaluationStatus.DEFINED
    and abs(positive_branch.value - 0.5) < 1.0e-10
    and abs(negative_branch.value + 0.5) < 1.0e-10,
)


def principal_complex_eml(term, environment: dict[str, complex]) -> complex:
    memo: dict[int, complex] = {}

    def visit(node) -> complex:
        identity = id(node)
        if identity in memo:
            return memo[identity]
        if type(node) is ec.EmlOne:
            value = 1 + 0j
        elif type(node) is ec.EmlVariable:
            value = environment[node.name]
        elif type(node) is ec.EmlNode:
            value = cmath.exp(visit(node.left)) - cmath.log(visit(node.right))
        else:
            raise TypeError("unexpected complex target node")
        memo[identity] = value
        return value

    return visit(term)


# Evaluate the branch-cut point symbolically.  A floating ``cmath.exp`` of
# ``e-i*pi`` may land infinitesimally above or below the cut and is therefore
# intentionally not allowed to decide this control.
exact_x_chain = -math.exp(math.e) + 0j
exact_x_chain_principal_log = math.e + 1j * math.pi
complex_l_negative = math.e - exact_x_chain_principal_log
principal_log_negative = cmath.log(-1 + 0j)
check(
    "D10 principal-complex branch mismatch is exactly the signed 2*pi*i control",
    exact_x_chain.real < 0.0 and exact_x_chain.imag == 0.0
    and abs(complex_l_negative + 1j * math.pi) < 1.0e-10
    and abs(principal_log_negative - 1j * math.pi) < 1.0e-10
    and abs((complex_l_negative - principal_log_negative) + 2j * math.pi)
    < 1.0e-10,
)
expected_negative_ids = (
    "work127/negative/eml-right-zero",
    "work127/negative/upstream-negation-through-L0",
    "work127/negative/L-minus-one-real",
    "work127/negative/R-zero",
    "work127/negative/Inv-zero",
    "work127/negative/principal-complex-L-minus-one",
)
check(
    "D11 exact six negative controls are ordered and accepted",
    tuple(negative) == expected_negative_ids
    and all(
        row.accepted is True and ec._seal_valid(row, ec.NegativeControl)
        for row in report.negative_controls
    ),
)
check(
    "D12 totalized and complex observations are explicitly quarantined",
    negative[expected_negative_ids[1]].mutant_observation
    == "with totalized log(0)=0 the expression is 1-x (sample -1)"
    and negative[expected_negative_ids[5]].principal_complex_observation
    == "derived minus principal is -2*pi*i (a 2*pi*i branch mismatch)",
)
check(
    "D13 machine overflow is diagnostic, not a semantic domain verdict",
    ec.evaluate_eml(ec.Inv_opt(x), {"x": 2}).status
    is ec.RealEvaluationStatus.NUMERIC_OVERFLOW,
)
sample_left = ec.evaluate_eml(ec.X(x), {"x": 0})
sample_right = ec.evaluate_eml(one, {"x": 0})
check(
    "D14 one equal numerical sample does not establish syntax or identity",
    sample_left.status is ec.RealEvaluationStatus.DEFINED
    and sample_right.status is ec.RealEvaluationStatus.DEFINED
    and sample_left.value == sample_right.value == 1.0
    and not literal_equal(ec.X(x), one),
)


section("E. Primary-source commitments and local-only provenance")

expected_upstream = (
    (
        "odrzywolek-arxiv-v2-pdf",
        "https://arxiv.org/pdf/2603.21852v2",
        "arXiv:2603.21852v2 (2026-04-04)",
        None,
        None,
        "3e0393a77ec2378797f62fa3c9242a7724ca4319a2b9b7b6db2cdb502516b7df",
    ),
    (
        "odrzywolek-arxiv-v2-eprint",
        "https://export.arxiv.org/e-print/2603.21852v2",
        "arXiv:2603.21852v2 source tar",
        None,
        None,
        "2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db",
    ),
    (
        "author-v1.0-eml-compiler",
        (
            "https://raw.githubusercontent.com/VA00/SymbolicRegressionPackage/"
            "db31d58ef97e53284efe1da9f22ae2213417079e/"
            "EML_toolkit/EmL_compiler/eml_compiler_v4.py"
        ),
        "v1.0",
        "db31d58ef97e53284efe1da9f22ae2213417079e",
        "EML_toolkit/EmL_compiler/eml_compiler_v4.py",
        "1d7733b575a05b7b4160788e265d4297e6064c6e9f6ef68ac89473b89a3a0633",
    ),
    (
        "author-v1.0-eml-readme",
        (
            "https://raw.githubusercontent.com/VA00/SymbolicRegressionPackage/"
            "db31d58ef97e53284efe1da9f22ae2213417079e/"
            "EML_toolkit/EmL_compiler/README.md"
        ),
        "v1.0",
        "db31d58ef97e53284efe1da9f22ae2213417079e",
        "EML_toolkit/EmL_compiler/README.md",
        "6bd1c25489a90becd7e5dc5d37d8cea75df8cea1b4e22dcb9fb70bf01fbf14d5",
    ),
    (
        "author-v1.0-zenodo-archive",
        "https://doi.org/10.5281/zenodo.19183008",
        "v1.0 PNAS submission snapshot",
        "db31d58ef97e53284efe1da9f22ae2213417079e",
        "VA00-SymbolicRegressionPackage-v1.0.zip",
        "2dc58ef1db5fd85673e3e0c6cb1aa3d1e16624ded1e2bacb2db53cfb23c1ea37",
    ),
)
check(
    "E1 exact five upstream source/version/hash commitments retained",
    tuple(
        (
            row.identifier,
            row.canonical_url,
            row.version,
            row.git_commit,
            row.path,
            row.sha256,
        )
        for row in report.upstream_commitments
    ) == expected_upstream,
)
check(
    "E2 every upstream row is independently sealed with caveat and role",
    all(
        ec._seal_valid(row, ec.UpstreamSourceCommitment)
        and type(row.role) is str and bool(row.role)
        and type(row.caveat) is str and bool(row.caveat)
        for row in report.upstream_commitments
    ),
)
check(
    "E3 local pins include Work124 rank API and formal surface",
    report.source_pins[1:3]
    == (
        (
            "apoly/dimensional_equational.py",
            "265fc7491d53f25268059171a99be827cc69dc7e1e6e16635dc545a274bcc4bf",
        ),
        (
            "env-lean/EnvLean/DimensionalEquational.lean",
            "62e1388bb0f47b79da3650d14fdfa6d56c460c816908dc129c7778f746c2e374",
        ),
    ),
)
check(
    "E4 local pins include exact Work126 contextual predecessor artifacts",
    report.source_pins[3:6]
    == (
        (
            "work-126.md",
            "59b79c7c128cf4a2c52e9c2041454ec61373564fc94f1dae106bcf4008b7ecff",
        ),
        (
            "apoly/proof_relevant_derivations.py",
            "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75",
        ),
        (
            "env-lean/EnvLean/ProofRelevantDerivations.lean",
            "c50d822d5b79aeda07b47bb76ffaf5c882968d2a3501dd3ada77fcb79d8160d4",
        ),
    ),
)
check(
    "E5 formal Work127 file is the final exact local pin",
    report.source_pins[-1]
    == ("env-lean/EnvLean/SafeEMLCompiler.lean", WORK127_LEAN_SHA256),
)
second_report = ec.build_safe_eml_compiler_report()
check(
    "E6 independent replay is value-identical without object caching",
    ec._exact(report, second_report)
    and report is not second_report
    and report.helper_certificates is not second_report.helper_certificates
    and report.helper_certificates[0] is not second_report.helper_certificates[0],
)


section("F. Adversarial certificate and semantic mutations")

log_helper = helpers[ec.HelperKind.L]
mul_helper = helpers[ec.HelperKind.M_OPT]
q_helper = helpers[ec.HelperKind.Q]
inv_base_helper = helpers[ec.HelperKind.INV_BASE]
inv_helper = helpers[ec.HelperKind.INV_OPT]
mul_compiler = selected[ec.SourceKind.MUL]
inv_compiler = selected[ec.SourceKind.INV]
empty_domain = ec.DomainFormula(())
one_symbol = ec.SymbolicExpr(ec.SymbolicKind.ONE, None, ())

attack(
    "helper digest substitution is rejected",
    not ec.verify_helper_certificate(replace(log_helper, digest="0" * 64)),
)
attack(
    "aggregate digest substitution is rejected",
    not ec.verify_safe_eml_compiler_report(replace(report, digest="1" * 64)),
)
attack(
    "unsealed nested evaluator mutation is rejected",
    not ec.verify_helper_certificate(
        reseal(replace(
            log_helper,
            evaluator_square=replace(
                log_helper.evaluator_square,
                domains_exactly_equal=False,
            ),
        ))
    ),
)

weakened_square = reseal(replace(
    log_helper.evaluator_square,
    source_domain=empty_domain,
    target_domain=empty_domain,
    domains_exactly_equal=True,
))
weakened_log = reseal(replace(
    log_helper,
    exact_domain=empty_domain,
    cost=replace(log_helper.cost, simplified_domain_guards=0),
    evaluator_square=weakened_square,
))
attack(
    "fully resealed logarithm domain weakening is rejected",
    not ec.verify_helper_certificate(weakened_log),
)

false_identity_square = reseal(replace(
    mul_helper.evaluator_square,
    source_normal_form=one_symbol,
    target_normal_form=one_symbol,
    values_exactly_equal=True,
))
false_identity_helper = reseal(replace(
    mul_helper,
    normal_form=one_symbol,
    evaluator_square=false_identity_square,
))
attack(
    "fully resealed false numerical-identity certificate is rejected",
    not ec.verify_helper_certificate(false_identity_helper),
)
attack(
    "declaring a false square flag is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        evaluator_square=reseal(replace(
            mul_helper.evaluator_square,
            values_exactly_equal=False,
        )),
    ))),
)
attack(
    "square evidence-kind string alias is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        evaluator_square=reseal(replace(
            mul_helper.evaluator_square,
            evidence_kind=string_alias(
                ec.SquareEvidenceKind.FORMAL_THEOREM_NORMALIZED.value
            ),
        )),
    ))),
)
attack(
    "formal theorem deletion is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        evaluator_square=reseal(replace(
            mul_helper.evaluator_square,
            formal_theorems=mul_helper.evaluator_square.formal_theorems[:-1],
        )),
    ))),
)
attack(
    "formal theorem reordering is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        evaluator_square=reseal(replace(
            mul_helper.evaluator_square,
            formal_theorems=tuple(reversed(
                mul_helper.evaluator_square.formal_theorems
            )),
        )),
    ))),
)
attack(
    "raw target-domain digest mutation is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        evaluator_square=reseal(replace(
            mul_helper.evaluator_square,
            raw_target_domain_digest="2" * 64,
        )),
    ))),
)
attack(
    "raw target guard-count mutation is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        evaluator_square=reseal(replace(
            mul_helper.evaluator_square,
            raw_target_guard_count=mul_helper.evaluator_square.raw_target_guard_count + 1,
        )),
    ))),
)
attack(
    "helper target digest mutation is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper, target_digest="3" * 64,
    ))),
)
attack(
    "helper dependency-trace reordering is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        dependency_trace=tuple(reversed(mul_helper.dependency_trace)),
    ))),
)
attack(
    "helper input list cannot impersonate tuple",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper, inputs=list(mul_helper.inputs),
    ))),
)
attack(
    "helper string-enum kind cannot impersonate exact enum",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper, kind=string_alias(mul_helper.kind.value),
    ))),
)
attack(
    "helper range substitution is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper, range_fact=ec.RangeFact.STRICTLY_POSITIVE,
    ))),
)

for label, field in (
    ("rank-skip zero", "rank_skip_cost"),
    ("phantom zero", "phantom_count"),
    ("active-face zero", "active_face_count"),
    ("chain zero", "chain_cost"),
    ("synthetic geometric cost", "geometric_cost"),
):
    attack(
        f"{label} cannot replace literal absence",
        not ec.verify_helper_certificate(reseal(replace(
            mul_helper, **{field: 0},
        ))),
    )
attack(
    "representation rank zero is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        representation_rank=de.RankRef(de.RankKind.REPRESENTATION, 0),
    ))),
)
attack(
    "geometric rank substitution is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        representation_rank=de.RankRef(de.RankKind.GEOMETRIC, 1),
    ))),
)
attack(
    "bool cannot impersonate representation rank level",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        representation_rank=de.RankRef(de.RankKind.REPRESENTATION, True),
    ))),
)
attack(
    "synthetic geometric cost inside cost record is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        cost=replace(mul_helper.cost, geometric_cost=0),
    ))),
)
attack(
    "bool cannot impersonate E-gate count",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        cost=replace(mul_helper.cost, eml_gates=True),
    ))),
)
attack(
    "tree-token count drift is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        cost=replace(mul_helper.cost, rpn_tokens=mul_helper.cost.rpn_tokens + 2),
    ))),
)
attack(
    "DAG-root count drift is rejected",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        cost=replace(
            mul_helper.cost,
            hash_consed_eml_roots=mul_helper.cost.hash_consed_eml_roots + 1,
        ),
    ))),
)
attack(
    "operation-kind count zero is rejected for nontrivial EML",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        cost=replace(mul_helper.cost, operation_kind_count=0),
    ))),
)
attack(
    "operation-kind count two is rejected for one-constructor EML",
    not ec.verify_helper_certificate(reseal(replace(
        mul_helper,
        cost=replace(mul_helper.cost, operation_kind_count=2),
    ))),
)

attack(
    "compiler operation string-enum alias is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        mul_compiler, operation=string_alias(mul_compiler.operation.value),
    ))),
)
attack(
    "compiler guarded formula substitution is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        mul_compiler,
        guarded=ec._guarded_call(
            ec.HelperKind.M_BASE,
            *mul_compiler.guarded.arguments,
        ),
    ))),
)
attack(
    "direct/factorized equality flag mutation is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        mul_compiler,
        expansion=reseal(replace(
            mul_compiler.expansion,
            direct_equals_factorized_syntactically=False,
        )),
    ))),
)
attack(
    "R0/R1 layer transposition is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        mul_compiler,
        expansion=reseal(replace(
            mul_compiler.expansion,
            source_layer=ec.RepresentationLayer.R1_GUARDED,
            guarded_layer=ec.RepresentationLayer.R0_SOURCE,
        )),
    ))),
)
attack(
    "compiler syntax theorem route drift is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        mul_compiler,
        expansion=reseal(replace(
            mul_compiler.expansion,
            formal_syntax_theorem="compiler_evaluator_square",
        )),
    ))),
)
attack(
    "direct R2 digest drift is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        mul_compiler,
        expansion=reseal(replace(
            mul_compiler.expansion,
            direct_r2_digest="4" * 64,
        )),
    ))),
)
attack(
    "R0 source digest drift is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        mul_compiler,
        expansion=reseal(replace(
            mul_compiler.expansion,
            r0_source_digest="5" * 64,
        )),
    ))),
)
attack(
    "R1 guarded digest drift is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        mul_compiler,
        expansion=reseal(replace(
            mul_compiler.expansion,
            r1_guarded_digest="6" * 64,
        )),
    ))),
)
attack(
    "compiler theorem deletion is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        mul_compiler,
        evaluator_square=reseal(replace(
            mul_compiler.evaluator_square,
            formal_theorems=("compiler_domain_square",),
        )),
    ))),
)
attack(
    "compiler maximal-domain weakening is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        inv_compiler,
        evaluator_square=reseal(replace(
            inv_compiler.evaluator_square,
            source_domain=empty_domain,
            target_domain=empty_domain,
            domains_exactly_equal=True,
        )),
        cost=replace(inv_compiler.cost, simplified_domain_guards=0),
    ))),
)
attack(
    "compiler tree-depth drift is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        inv_compiler,
        cost=replace(inv_compiler.cost, tree_depth=inv_compiler.cost.tree_depth - 1),
    ))),
)
attack(
    "compiler operation-kind drift is rejected",
    not ec.verify_compilation_certificate(reseal(replace(
        inv_compiler,
        cost=replace(inv_compiler.cost, operation_kind_count=0),
    ))),
)

with patch.dict(
    ec._SOURCE_TO_HELPER,
    {ec.SourceKind.MUL: ec.HelperKind.M_BASE},
):
    attack(
        "compiler R0-to-R1 multiplication route poisoning is rejected",
        not ec.verify_compilation_certificate(mul_compiler),
    )
with patch.object(ec, "M_opt", lambda left, right: ec.M_base(left, right)):
    attack(
        "M_opt formula substitution by M_base is rejected",
        not ec.verify_compilation_certificate(mul_compiler),
    )
with patch.object(ec, "Q", lambda left, right: ec.A(left, right)):
    attack(
        "Q formula substitution by addition is rejected",
        not ec.verify_helper_certificate(q_helper),
    )
with patch.object(ec, "Inv_base", lambda value: ec.Inv_opt(value)):
    attack(
        "Inv_base substitution by optimized reciprocal is rejected",
        not ec.verify_helper_certificate(inv_base_helper),
    )
with patch.object(ec, "Inv_opt", lambda value: ec.R(ec.Sq(value))):
    attack(
        "Inv_opt missing-Q substitution is rejected",
        not ec.verify_helper_certificate(inv_helper),
    )

attack(
    "comparison equality flag mutation is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report,
        representation_controls=tuple_item(
            controls,
            0,
            reseal(replace(controls[0], same_exact_domain=False)),
        ),
    ))),
)
attack(
    "comparison verdict substitution is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report,
        representation_controls=tuple_item(
            controls,
            1,
            reseal(replace(controls[1], verdict="globally optimal")),
        ),
    ))),
)
attack(
    "comparison reordering is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report,
        representation_controls=tuple(reversed(controls)),
    ))),
)

first_negative = report.negative_controls[0]
attack(
    "negative-control acceptance false is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report,
        negative_controls=tuple_item(
            report.negative_controls,
            0,
            reseal(replace(first_negative, accepted=False)),
        ),
    ))),
)
attack(
    "strict-real branch-convention mutation is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report,
        negative_controls=tuple_item(
            report.negative_controls,
            0,
            reseal(replace(first_negative, branch_convention="totalized log")),
        ),
    ))),
)
complex_control = report.negative_controls[-1]
attack(
    "principal-complex sign mutation is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report,
        negative_controls=tuple_item(
            report.negative_controls,
            -1,
            reseal(replace(
                complex_control,
                principal_complex_observation=(
                    "derived minus principal is +2*pi*i"
                ),
            )),
        ),
    ))),
)

# Reseal every affected level and recompute the corresponding child digest.
# The external release pin must still reject this internally consistent fraud.
forged_helpers = tuple_item(
    report.helper_certificates,
    tuple(row.kind for row in report.helper_certificates).index(ec.HelperKind.L),
    weakened_log,
)
forged_children = tuple_item(
    report.selected_child_digests,
    3,
    ec._sha256(forged_helpers),
)
fully_resealed_report = reseal(replace(
    report,
    helper_certificates=forged_helpers,
    selected_child_digests=forged_children,
))
attack(
    "fully nested-resealed domain fraud is rejected by release pin",
    not ec.verify_safe_eml_compiler_report(fully_resealed_report),
)
attack(
    "aggregate identifier string alias is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report, identifier=string_alias(report.identifier),
    ))),
)
attack(
    "aggregate child list cannot impersonate tuple",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report, selected_child_digests=list(report.selected_child_digests),
    ))),
)
attack(
    "aggregate child reordering is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report,
        selected_child_digests=tuple(reversed(report.selected_child_digests)),
    ))),
)
attack(
    "cost-profile row transposition is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report,
        selected_cost_profile=tuple(reversed(report.selected_cost_profile)),
    ))),
)
attack(
    "aggregate representation rank zero is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report,
        representation_rank=de.RankRef(de.RankKind.REPRESENTATION, 0),
    ))),
)
attack(
    "aggregate rank-skip zero is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report, rank_skip_cost=0,
    ))),
)
attack(
    "aggregate phantom zero is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report, phantom_count=0,
    ))),
)
attack(
    "aggregate active-face zero is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report, active_face_count=0,
    ))),
)
attack(
    "aggregate chain zero is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report, chain_cost=0,
    ))),
)
attack(
    "aggregate synthetic geometric cost is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report, geometric_cost=0,
    ))),
)
attack(
    "nonclaim deletion is rejected",
    not ec.verify_safe_eml_compiler_report(reseal(replace(
        report, nonclaims=report.nonclaims[:-1],
    ))),
)
attack(
    "arbitrary object fails closed as report",
    not ec.verify_safe_eml_compiler_report(object()),
)
attack(
    "arbitrary object fails closed as helper certificate",
    not ec.verify_helper_certificate(object()),
)
attack(
    "arbitrary object fails closed as compilation certificate",
    not ec.verify_compilation_certificate(object()),
)

with patch.object(ec, "FROZEN_SOURCE_PINS", tuple(reversed(ec.FROZEN_SOURCE_PINS))):
    attack(
        "source-pin order mutation is rejected",
        not ec.verify_safe_eml_compiler_report(report),
    )
with patch.object(Path, "read_bytes", side_effect=OSError("pin I/O attack")):
    attack(
        "source-pin I/O failure closes report verification",
        not ec.verify_safe_eml_compiler_report(report),
    )
with patch.object(ec, "EXPECTED_REPORT_DIGEST", "7" * 64):
    attack(
        "aggregate release digest pin mutation is rejected",
        not ec.verify_safe_eml_compiler_report(report),
    )
with patch.object(
    ec,
    "EXPECTED_SELECTED_CHILD_DIGESTS",
    tuple(reversed(ec.EXPECTED_SELECTED_CHILD_DIGESTS)),
):
    attack(
        "selected-child release pin mutation is rejected",
        not ec.verify_safe_eml_compiler_report(report),
    )
with patch.object(
    ec,
    "EXPECTED_COST_PROFILE",
    tuple(reversed(ec.EXPECTED_COST_PROFILE)),
):
    attack(
        "cost-profile release pin mutation is rejected",
        not ec.verify_safe_eml_compiler_report(report),
    )


section("G. Source hygiene, documentation, and isolated formal replay")

python_text = python_source.read_text()
lean_text = lean_source.read_text()
work_text = work_source.read_text()
tree = ast.parse(python_text)
imports: set[str] = set()
cache_symbols: set[str] = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        imports.update(alias.name.split(".")[0] for alias in node.names)
    elif isinstance(node, ast.ImportFrom) and node.module:
        imports.add(node.module.split(".")[0])
    elif isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else (node.target,)
        for target in targets:
            if isinstance(target, ast.Name) and "CACHE" in target.id.upper():
                cache_symbols.add(target.id)

check(
    "G1 production imports no network client",
    not imports.intersection({"requests", "urllib", "http", "socket", "ftplib"}),
)
check(
    "G2 release builders expose no mutable module cache",
    cache_symbols == set() and "lru_cache" not in python_text,
)
check(
    "G3 production source contains no runtime URL fetch",
    "urlopen(" not in python_text
    and "requests.get(" not in python_text
    and "httpx." not in python_text,
)
check(
    "G4 work note records strong real semantics and exact refactors",
    "The target operation is partial over the reals" in work_text
    and "M_opt(x,y) = S(A(a,d),A(b,c))" in work_text
    and "Inv_opt  = Q(x,R(Sq(x)))" in work_text,
)
check(
    "G5 work note separates representation rank from absent geometry",
    "This is a literal `representation:1` compiler factorization" in work_text
    and "fields and are all `None`, not numerical zero" in work_text,
)
check(
    "G6 work note is append-friendly before or after release freeze",
    "## 8. Formal/release freeze" in work_text
    and ("TO_FREEZE_" in work_text or "Experiment 142" in work_text),
)
check(
    "G7 formal module imports exactly the pinned Work124 surface",
    tuple(re.findall(r"^import ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE))
    == ("EnvLean.DimensionalEquational",),
)
escape_pattern = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check(
    "G8 no formal proof escape occurs",
    escape_pattern.search(lean_text) is None,
)
expected_queries = (
    "dom_L_iff",
    "one_le_eval_G",
    "eval_M_opt",
    "reciprocal_chains_strongly_agree",
    "branch_guards_exhaust",
    "upstreamNeg_uses_undefined_L_zero",
    "upstreamNeg_totalized_wrong_at_two",
    "compileDirect_eq_compileExpanded",
    "compiler_domain_square",
    "compiler_evaluator_square",
    "compiler_strong_square",
    "compilerRank_is_representation",
    "compilerRank_not_geometric",
    "rankSkipCost_is_absent",
    "phantomCount_is_absent",
    "activeFaceCount_is_absent",
    "chainCost_is_absent",
    "geometricCost_is_absent",
)
check(
    "G9 exactly eighteen ordered formal axiom queries retained",
    tuple(re.findall(
        r"^#print axioms ([A-Za-z0-9_.]+)$",
        lean_text,
        re.MULTILINE,
    )) == expected_queries,
)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)
with tempfile.TemporaryDirectory(prefix="work127-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    isolated_module.mkdir()
    lean_paths = [isolated_root, lean_root / "lib/lean", *package_paths]
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in lean_paths),
    }
    common = [
        str(loader),
        "--library-path",
        ":".join((
            str(glibc_root / "lib64"),
            str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"),
        "-DwarningAsError=true",
    ]
    build_rows = (
        (
            "Work124",
            ROOT / "env-lean/EnvLean/DimensionalEquational.lean",
            isolated_module / "DimensionalEquational.olean",
        ),
        (
            "Work127",
            lean_source,
            isolated_module / "SafeEMLCompiler.olean",
        ),
    )
    check(
        "G10 Work124/127 targets begin initially absent",
        all(not output.exists() for _name, _source, output in build_rows),
    )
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
        check(
            f"G{10 + len(outputs)} {name} rebuilds with warnings as errors",
            completed.returncode == 0 and output.is_file(),
            formal_output,
        )
    final_output = outputs[-1]
    check(
        "G13 isolated formal output contains no proof escape",
        "sorryAx" not in "".join(outputs)
        and "native_decide" not in "".join(outputs),
        "".join(outputs),
    )
    normalized = re.sub(
        r"'[^']+' does not depend on any axioms",
        "depends on axioms: []",
        final_output,
    )
    axiom_sets = tuple(
        tuple(item.strip() for item in block.split(",")) if block.strip() else ()
        for block in re.findall(r"depends on axioms:\s*\[([^]]*)\]", normalized)
    )
    propext = ("propext",)
    full = ("propext", "Classical.choice", "Quot.sound")
    check(
        "G14 eighteen exact ordered formal axiom sets retained",
        axiom_sets == (full,) * 7 + (propext,) + (full,) * 3 + ((),) * 7,
        final_output,
    )

print(
    "\nDigests: "
    f"children={report.selected_child_digests} report={report.digest}",
    flush=True,
)
print(
    f"Experiment 142 complete: {PASS} PASS, 0 FAIL "
    f"({ATTACK_PASS} adversarial checks)",
    flush=True,
)
