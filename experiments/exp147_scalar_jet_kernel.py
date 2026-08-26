#!/usr/bin/env python3
"""Work-132 release gate for scalar/domain/directional-jet TV1."""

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
    raise SystemExit("exp147 accepts no arguments")

try:
    import sympy as sp
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP147_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP147_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python), str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import alternative_binary_bases as direct  # noqa: E402
from apoly import eml_safe_compiler as eml  # noqa: E402
from apoly import scalar_jet_kernel as sj  # noqa: E402


PYTHON_SHA256 = "799898c20f7babf79ec49ad3405f07c9ad897231d797c9f6dab0add9ae32417f"
LEAN_SHA256 = "a77c7202903d4ba17f4b3009b3096d7028ce5e85a29267efb9c4a5344d1fb8cd"
REPORT_DIGEST = "92ca400cd56cbb10e97993c26a39cd735b6e92460387040d5f9b9da16bca4f08"

python_source = ROOT / "apoly/scalar_jet_kernel.py"
lean_source = ROOT / "env-lean/EnvLean/ScalarJetKernel.lean"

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


def eml_jet(term: eml.EmlTerm, values: dict[str, sp.Expr],
            tangents: dict[str, sp.Expr]) -> tuple[sp.Expr, sp.Expr]:
    if type(term) is eml.EmlOne:
        return sp.Integer(1), sp.Integer(0)
    if type(term) is eml.EmlVariable:
        return values[term.name], tangents[term.name]
    if type(term) is not eml.EmlNode:
        raise TypeError("foreign EML node")
    av, ad = eml_jet(term.left, values, tangents)
    bv, bd = eml_jet(term.right, values, tangents)
    return sp.exp(av) - sp.log(bv), sp.exp(av) * ad - bd / bv


def direct_jet(term: direct.TypedTerm, values: dict[str, sp.Expr],
               tangents: dict[str, sp.Expr]) -> tuple[sp.Expr, sp.Expr]:
    if term.primitive is None:
        if term.variable_name is not None:
            return values[term.variable_name], tangents[term.variable_name]
        return sp.Integer(1), sp.Integer(0)
    av, ad = direct_jet(term.arguments[0], values, tangents)
    bv, bd = direct_jet(term.arguments[1], values, tangents)
    if term.primitive is direct.PrimitiveId.DIRECT_SUB:
        return av - bv, ad - bd
    if term.primitive is direct.PrimitiveId.DIRECT_MUL:
        return av * bv, ad * bv + av * bd
    if term.primitive is direct.PrimitiveId.DIRECT_DIV:
        return av / bv, (ad * bv - av * bd) / bv ** 2
    if term.primitive is direct.PrimitiveId.DIRECT_EXP_ACC:
        return av + sp.exp(bv), ad + sp.exp(bv) * bd
    if term.primitive is direct.PrimitiveId.DIRECT_LOG_ACC:
        return av + sp.log(bv), ad + bd / bv
    raise ValueError("foreign direct-five primitive")


def report_with(report: sj.Work132ScalarJetReport, field: str,
                child: object) -> sj.Work132ScalarJetReport:
    return sj._seal(replace(report, digest="", **{field: child}))


print("Experiment 147 -- Work-132 scalar/domain/jet kernel", flush=True)
report = sj.build_scalar_jet_report()
square = report.square

section("A. Release identity")
check("A1 production SHA retained",
      hashlib.sha256(python_source.read_bytes()).hexdigest() == PYTHON_SHA256)
check("A2 formal SHA retained",
      hashlib.sha256(lean_source.read_bytes()).hexdigest() == LEAN_SHA256)
check("A3 exact report digest retained", report.digest == REPORT_DIGEST)
check("A4 aggregate verifier passes", sj.verify_scalar_jet_report(report))
check("A5 complete module self-check passes", sj.self_check())
check("A6 exact 13 child seals retained",
      sj.EXPECTED_CHILD_DIGESTS == (
          *(row.digest for row in report.relation_cells),
          report.square.digest, report.cospan.digest,
          report.reciprocal_control.digest,
          report.elimination_control.digest,
          report.tangent_control.digest,
          report.branch_control.digest,
          report.dual_probe.digest, report.size.digest,
      ) and len(sj.EXPECTED_CHILD_DIGESTS) == 13)

section("B. Independent value/domain/JVP square")
x = sp.Symbol("x", positive=True)
y = sp.Symbol("y", real=True)
dx = sp.Symbol("dx", real=True)
dy = sp.Symbol("dy", real=True)
values = {"x": x, "y": y}
tangents = {"x": dx, "y": dy}
expected_value = sp.exp(sp.log(x) + y)
expected_tangent = expected_value * (dx / x + dy)
eml_value, eml_tangent = eml_jet(sj.compile_eml(sj.build_named_pilot()), values, tangents)
direct_value, direct_tangent = direct_jet(
    sj.compile_direct5(sj.build_named_pilot()), values, tangents,
)
check("B1 nontrivial source is exp(log(x)+y) on x>0",
      square.source_term == "exp((log(x)+y))" and square.chart[0] == "x>0")
check("B2 independent EML value normalizes exactly",
      sp.simplify(eml_value - expected_value) == 0)
check("B3 independent EML universal directional JVP normalizes exactly",
      sp.simplify(eml_tangent - expected_tangent) == 0)
check("B4 independent direct-five value normalizes exactly",
      sp.simplify(direct_value - expected_value) == 0)
check("B5 independent direct-five universal directional JVP normalizes exactly",
      sp.simplify(direct_tangent - expected_tangent) == 0)
check("B6 source/EML/direct-five domains are exactly x-positive",
      square.source_domain == square.eml_simplified_domain
      == square.direct5_domain
      == (sj.DomainGuard(sj.GuardRelation.POSITIVE, "x"),))
check("B7 cospan has no target or geometric arrow",
      report.cospan.value_domain_jvp_agree
      and report.cospan.target_syntax_arrow is None
      and report.cospan.target_representation_arrow is None
      and report.cospan.geometric_carrier is None)

section("C. Constraints, constants, copying, and macro size")
check("C1 five relation cells substitute locally to zero",
      tuple(row.kind for row in report.relation_cells) == tuple(sj.RelationKind)
      and all(row.local_substitution_zero for row in report.relation_cells))
for integer in (-2, 0, 2):
    constant = sj.scalar_constant(integer)
    ev, et = eml_jet(sj.compile_eml(constant), {}, {})
    dv, dt = direct_jet(sj.compile_direct5(constant), {}, {})
    check(f"C{2 + (-2, 0, 2).index(integer)} charged constant {integer} compiles exactly",
          all(sp.simplify(value - integer) == 0 for value in (ev, dv))
          and et == dt == 0)
check("C5 explicit source sharing compresses tree to DAG",
      (report.size.shared_source_tree_nodes, report.size.shared_source_dag_nodes,
       report.size.explicit_copy_cells) == (9, 5, 1))
check("C6 pilot stays lazy as one macro beside measured lowerings",
      (report.size.pilot_macro_cells, report.size.pilot_eml_gates,
       report.size.pilot_direct5_gates) == (1, 27, 7))
check("C7 known Work-127 multiplication/reciprocal blow-ups replay",
      (report.size.multiplication_eml_gates,
       report.size.reciprocal_eml_gates) == (361, 2296)
      and report.size.lazy_macro_avoids_materialization)

section("D. Required negative and deformation controls")
reciprocal = report.reciprocal_control
check("D1 Z/6 nonzero does not imply a unit relation",
      reciprocal.element == 2 and reciprocal.nonzero
      and not reciprocal.unit_relation_has_solution
      and all(2 * candidate % 6 != 1 for candidate in range(6)))
xg, internal = sp.symbols("x internal")
gb = sp.groebner([xg * internal - 1], internal, xg, order="lex")
check("D2 elimination ideal has no x-only generator",
      not any(not poly.as_expr().has(internal) for poly in gb.polys)
      and report.elimination_control.eliminated_x_only_generators == ())
check("D3 elimination closure is not the constructible domain",
      report.elimination_control.actual_projection_domain == "x!=0"
      and report.elimination_control.zariski_closure == "all affine x"
      and report.elimination_control.closure_adds_zero)
check("D4 equal sampled values do not imply equal tangents",
      report.tangent_control.sampled_values_equal
      and (report.tangent_control.left_tangent,
           report.tangent_control.right_tangent) == (1, 0)
      and not report.tangent_control.tangents_equal)
check("D5 log zero and negative one fail the safe-real chart",
      (report.branch_control.log_zero_status,
       report.branch_control.log_negative_one_status)
      == ("domain-undefined", "domain-undefined"))
check("D6 the principal branch-cut jump is recorded, not crossed",
      report.branch_control.principal_jump == "2*pi*i"
      and not report.branch_control.safe_real_crossing_admitted
      and not report.branch_control.global_log_claimed)

# Independent truncated-polynomial calculation: retain terms of degree < 2.
z_poly = sp.Poly(sp.Symbol("epsilon"), sp.Symbol("epsilon"))
epsilon = z_poly.gens[0]
raw = 4 * epsilon ** 3 - 2 * epsilon - 2 * epsilon ** 2
truncated = sp.rem(sp.Poly(raw, epsilon), sp.Poly(epsilon ** 2, epsilon)).as_expr()
check("D7 Work-130 universal-label probe is exactly -2 epsilon",
      sp.expand(truncated) == -2 * epsilon
      and (report.dual_probe.constant_part, report.dual_probe.epsilon_part)
      == (0, -2))
check("D8 probe is deformation evidence, not a carrier invariant",
      report.dual_probe.first_order_nonzero_over_z
      and report.dual_probe.characteristic_two_kills_probe
      and not report.dual_probe.carrier_invariant_claimed)

section("E. Fail-closed mutation attacks")
bad_square = sj._seal(replace(
    square, digest="", eml_tangent_difference="invented-zero",
))
attack("E1 forged EML tangent equality is rejected",
       not sj.verify_scalar_jet_report(
           report_with(report, "square", bad_square),
           enforce_release_digest=False))
bad_reciprocal = sj._seal(replace(
    reciprocal, digest="", unit_relation_has_solution=True,
))
attack("E2 forged nonunit inverse is rejected",
       not sj.verify_scalar_jet_report(
           report_with(report, "reciprocal_control", bad_reciprocal),
           enforce_release_digest=False))
bad_elimination = sj._seal(replace(
    report.elimination_control, digest="", closure_adds_zero=False,
))
attack("E3 collapsed elimination/domain distinction is rejected",
       not sj.verify_scalar_jet_report(
           report_with(report, "elimination_control", bad_elimination),
           enforce_release_digest=False))
bad_branch = sj._seal(replace(
    report.branch_control, digest="", safe_real_crossing_admitted=True,
))
attack("E4 invented branch crossing is rejected",
       not sj.verify_scalar_jet_report(
           report_with(report, "branch_control", bad_branch),
           enforce_release_digest=False))
bad_dual = sj._seal(replace(
    report.dual_probe, digest="", carrier_invariant_claimed=True,
))
attack("E5 deformation evidence cannot impersonate a carrier invariant",
       not sj.verify_scalar_jet_report(
           report_with(report, "dual_probe", bad_dual),
           enforce_release_digest=False))
bad_cospan = sj._seal(replace(
    report.cospan, digest="", target_syntax_arrow="invented",
))
attack("E6 invented target syntax arrow is rejected",
       not sj.verify_scalar_jet_report(
           report_with(report, "cospan", bad_cospan),
           enforce_release_digest=False))

section("F. Formal replay")
lean_text = lean_source.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("F1 Lean source contains no proof escape", not escape.search(lean_text))
check("F2 named source, EML, direct-five, dual, and nonunit theorems occur",
      all(name in lean_text for name in (
          "pilot_eml_jet_square", "pilot_direct5_jet_square",
          "pilot_domain_cospan", "face_word_delta_dual_exact",
          "two_has_no_inverse_mod_six",
      )))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work132-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    isolated_module.mkdir()
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in (
            isolated_root, lean_root / "lib/lean", *package_paths,
        )),
    }
    common = [
        str(loader), "--library-path",
        ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"), "-DwarningAsError=true",
    ]
    builds = (
        (ROOT / "env-lean/EnvLean/DimensionalEquational.lean",
         isolated_module / "DimensionalEquational.olean"),
        (ROOT / "env-lean/EnvLean/SafeEMLCompiler.lean",
         isolated_module / "SafeEMLCompiler.olean"),
        (ROOT / "env-lean/EnvLean/AlternativeBinaryBases.lean",
         isolated_module / "AlternativeBinaryBases.olean"),
        (lean_source, isolated_module / "ScalarJetKernel.olean"),
    )
    outputs: list[str] = []
    success = True
    for source, output in builds:
        completed = subprocess.run(
            [*common, "-o", str(output), str(source)], cwd=ROOT,
            env=environment, text=True, capture_output=True, check=False,
        )
        outputs.append(completed.stdout + completed.stderr)
        success = success and completed.returncode == 0 and output.is_file()
    check("F3 Work124/127/128/132 rebuild in isolation with warnings as errors",
          success, "\n".join(outputs))

section("G. Verdict")
check("G1 all six mutation attacks fired", ATTACK_PASS == 6, ATTACK_PASS)
print(f"\nResult: {PASS} passed, {FAIL} failed ({ATTACK_PASS} attacks).", flush=True)
if FAIL:
    raise SystemExit(1)

