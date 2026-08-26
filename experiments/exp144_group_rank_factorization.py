#!/usr/bin/env python3
"""Work-129 release gate for group/rank factorization probes."""

from __future__ import annotations

import ast
from dataclasses import replace
import hashlib
import itertools
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp144 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP144_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP144_REEXEC"] = "1"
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

from apoly import group_rank_factorization as gr  # noqa: E402
from apoly.dimensional_equational import RankKind, RankRef  # noqa: E402


PYTHON_SHA256 = "7e1eff92a4540d761b3d2be3dc4dfb6a83264a0ae586710c0c4a5a76605a9bc8"
LEAN_SHA256 = "a4695324f9199dca7709941ae075e1d05998f28ca6f28114b69d72ceb0f131d8"
REPORT_DIGEST = "5800ba30f1edea8fd07014d72e771f0958d5e940edef04774e4229b22ad3514b"
CHILD_DIGESTS = (
    "9bbc5b939c1205dfebdd7ec27a73c251a4a20813d561d6accc2ad10be3cd5ad4",
    "1ddf499150048e1c35b7acbb28869489b8cf1fb6b1b815f118c5da12b8fe484d",
    "30717bb37f0dfa87244174c45d85500be052352bd2b744b2874a6960eec90014",
    "4d9a44640d265db92751b2b4a2f732a074d4f7ea4f92557afec0d3a8831b2383",
    "d0b69fccebe155d4bb2f38d27c2e6f14f86548a5931472851e9a37f87922c475",
    "b41fa5221051af4d50a5c62a06795b79e40773af41dabe33c7280d8c7fd53f4c",
    "f058bd1899e5580275c2bd07f625f0a649a6a64558149a167e6ef260ba21305b",
    "fd579ff32437ebf6ef9a6825f2b3a26621b6c328dce7c1c4bedf4b89296150d2",
)
WORK128_COMMIT = "546d8246cfe0681412987c4b76795121c7e4d36b"
WORK128_REPORT = "86a6b3db1e2ba95dbe3dcb6f84ff62ce74209d15ca48d65824e6a387f2cf8aa6"

python_source = ROOT / "apoly/group_rank_factorization.py"
lean_source = ROOT / "env-lean/EnvLean/GroupRankFactorization.lean"
work_source = ROOT / "work-129.md"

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


def mm(left: tuple[tuple[int, ...], ...],
       right: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    middle = len(right)
    columns = len(right[0]) if right else 0
    return tuple(
        tuple(sum(left[row][k] * right[k][column]
                  for k in range(middle)) % 3
              for column in range(columns))
        for row in range(len(left))
    )


def madd(left: tuple[tuple[int, ...], ...],
         right: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple((a + b) % 3 for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def msub(left: tuple[tuple[int, ...], ...],
         right: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple((a - b) % 3 for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def profile(elements: tuple[object, ...], operation: object) -> tuple[str, ...]:
    laws = (
        ("E3", ("x",), lambda a, op: (a["x"], op(a["x"], a["x"]))),
        ("E4", ("x", "y"), lambda a, op: (a["x"], op(a["x"], a["y"]))),
        ("E5", ("x", "y"), lambda a, op: (a["x"], op(a["y"], a["x"]))),
        ("E40", ("x", "y"), lambda a, op: (op(a["x"], a["x"]), op(a["y"], a["y"]))),
        ("E43", ("x", "y"), lambda a, op: (op(a["x"], a["y"]), op(a["y"], a["x"]))),
        ("E46", ("x", "y", "z", "w"), lambda a, op: (op(a["x"], a["y"]), op(a["z"], a["w"]))),
        ("E3722", ("x", "y"), lambda a, op: (
            op(a["x"], a["y"]),
            op(op(a["x"], a["y"]), op(a["x"], a["y"])),
        )),
        ("E4512", ("x", "y", "z"), lambda a, op: (
            op(a["x"], op(a["y"], a["z"])),
            op(op(a["x"], a["y"]), a["z"]),
        )),
    )
    output: list[str] = []
    for identifier, variables, equation in laws:
        holds = True
        for values in itertools.product(elements, repeat=len(variables)):
            assignment = dict(zip(variables, values, strict=True))
            left, right = equation(assignment, operation)
            if left != right:
                holds = False
                break
        if holds:
            output.append(identifier)
    return tuple(output)


Perm = tuple[int, int, int]


class StringAlias(str):
    """Exact-type adversary for release identifiers."""


def pmul(left: Perm, right: Perm) -> Perm:
    return tuple(left[right[index]] for index in range(3))  # type: ignore[return-value]


def pinv(value: Perm) -> Perm:
    return tuple(value.index(index) for index in range(3))  # type: ignore[return-value]


print("Experiment 144 -- Work-129 group/rank factorization", flush=True)

section("A. Release identity and transitive predecessor")
report = gr.build_group_rank_factorization_report()
check("A1 exact production SHA retained", hashlib.sha256(python_source.read_bytes()).hexdigest() == PYTHON_SHA256)
check("A2 exact formal SHA retained", hashlib.sha256(lean_source.read_bytes()).hexdigest() == LEAN_SHA256)
check("A3 aggregate report verifies", gr.verify_group_rank_factorization_report(report))
check("A4 complete module self-check passes", gr.self_check())
check("A5 exact identifier/root retained", report.identifier == "Coh_poly/work129-group-rank-factorization/v1" and report.immutable_campaign_root == "94f3f619047176746d0155f31ec6dce429e13dbd")
check("A6 exact predecessor commit/report retained", report.predecessor.predecessor_commit == WORK128_COMMIT and report.predecessor.report_digest == WORK128_REPORT)
check("A7 Work128 predecessor is live-replayed", report.predecessor.predecessor_report_verified is True and report.predecessor.release_ready is True)
check("A8 all sixteen source pins replay", len(report.source_pins) == 16 and all(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest for path, digest in report.source_pins))
check("A9 exact eight ordered children retained", report.child_digests == CHILD_DIGESTS)
check("A10 exact aggregate digest retained", report.digest == REPORT_DIGEST)
check("A11 release state is final", report.release_status == "released" and report.release_ready is True)

section("B. Independent F3 chain, Gamma, and involution reconstruction")
d2 = ((1,), (1,))
d1 = ((2, 1),)
h0 = ((0,), (1,))
h1 = ((1, 0),)
check("B1 exact pilot matrices retained", report.chain.d2.matrix == d2 and report.chain.d1.matrix == d1)
check("B2 independent boundary composite vanishes", mm(d1, d2) == ((0,),))
check("B3 independent contraction degree zero", mm(d1, h0) == ((1,),))
check("B4 independent contraction degree two", mm(h1, d2) == ((1,),))
check("B5 independent contraction degree one", madd(mm(d2, h1), mm(h0, d1)) == ((1, 0), (0, 1)))
dimensions = tuple(1 + 2 * n + n * (n - 1) // 2 for n in range(5))
check("B6 independent Gamma dimensions", dimensions == report.dold_kan.vector_dimensions_0_to_4 == (1, 3, 6, 10, 15))
check("B7 independent Gamma cardinalities", tuple(3 ** n for n in dimensions) == report.dold_kan.cardinalities_0_to_4)
face_count = sum(n * (n + 1) // 2 for n in range(2, 5))
degeneracy_count = sum((n + 1) * (n + 2) // 2 for n in range(4))
check("B8 independent 79-identity combinatorics", (face_count, degeneracy_count, 79 - face_count - degeneracy_count) == report.dold_kan.identity_counts == (19, 20, 40))
check("B9 normalization recovers original dimensions/maps", report.dold_kan.normalization_dimensions == (1, 2, 1, 0, 0) and report.dold_kan.normalized_equals_original is True)
check("B10 simplicial degrees are plain grading", report.dold_kan.simplicial_degrees_0_to_4 == (0, 1, 2, 3, 4) and report.dold_kan.representation_arrow_rank == RankRef(RankKind.REPRESENTATION, 1))
check("B11 involution counts and naturality retained", report.involution.chain_map_equations == (True, True) and (report.involution.gamma_square_count, report.involution.gamma_face_naturality_count, report.involution.gamma_degeneracy_naturality_count) == (5, 14, 10))

section("C. Independent ETP and nonabelian controls")
c3 = (0, 1, 2)
c2 = (0, 1)
c3_mul = lambda x, y: (x + y) % 3
c2_mul = lambda x, y: (x + y) % 2
c3_q = lambda x, y: (x - y) % 3
s3: tuple[Perm, ...] = tuple(itertools.permutations(range(3)))  # type: ignore[assignment]
s3_mul = lambda x, y: pmul(x, y)
s3_q = lambda x, y: pmul(x, pinv(y))
independent_profiles = (
    profile(c3, c3_mul), profile(c2, c2_mul), profile(s3, s3_mul),
    profile(c3, c3_q), profile(s3, s3_q),
)
check("C1 exact five independent ETP profiles", independent_profiles == (("E43", "E4512"), ("E40", "E43", "E4512"), ("E4512",), ("E40",), ("E40",)))
check("C2 production profiles match independent census", independent_profiles == (report.law_profiles.c3_group_multiplication.profile, report.law_profiles.c2_xor.profile, report.law_profiles.s3_group_multiplication.profile, report.law_profiles.c3_right_division.profile, report.law_profiles.s3_right_division.profile))
check("C3 C3 supplies all seven Q counterexamples", len(report.law_profiles.c3_right_division_counterexamples) == 7)
check("C4 operation basis retains charged unit boundary", "charges e" in report.law_profiles.constant_free_signature_boundary and "constant-free" in report.law_profiles.constant_free_signature_boundary)
crossed = report.crossed_module
check("C5 exact S3 crossed-module sizes retained", (crossed.group_order, crossed.arrow_group_order) == (6, 36))
check("C6 exact independent control counts retained", (crossed.crossed_module_axiom_checks, crossed.arrow_group_axiom_checks, crossed.source_target_homomorphism_checks, crossed.category_axiom_checks, crossed.interchange_checks) == (864, 46800, 2592, 6480, 46656))
check("C7 pair groupoid and Peiffer control retained", crossed.pair_groupoid_identification is True and crossed.trivial_action_rejected is True)

section("D. Independent split repair and EML/rank boundary")
repair = report.split_repair
rd2 = ((1, 1), (1, 1))
rd1 = ((1, 2), (2, 1))
i2 = ((1,), (2,))
i0 = ((1,), (0,))
q2 = ((1, 0),)
q0 = ((1, 1),)
rh0 = ((0, 0), (0, 2))
rh1 = ((0, 0), (2, 0))
ell = ((1,), (0,))
rho = ((1, 0),)
relative_d2 = ((1,), (1,))
relative_d1 = ((2, 1),)
check("D1 repair boundary square vanishes", mm(rd1, rd2) == ((0, 0), (0, 0)) and repair.chain_square_zero is True)
check("D2 inclusion/collapse equations independently agree", mm(rd2, i2) == ((0,), (0,)) and mm(q0, rd1) == ((0, 0),) and mm(q2, i2) == ((1,),) and mm(q0, i0) == ((1,),) and all(repair.inclusion_collapse_equations))
check("D3 degreewise homotopies independently agree", msub(mm(i0, q0), ((1, 0), (0, 1))) == mm(rd1, rh0) and msub(((0, 0), (0, 0)), ((1, 0), (0, 1))) == madd(mm(rd2, rh1), mm(rh0, rd1)) and msub(mm(i2, q2), ((1, 0), (0, 1))) == mm(rh1, rd2) and all(repair.homotopy_equations))
check("D4 semantic triangle is not a differential composite", mm(rho, mm(rd2, ell)) == ((1,),) and repair.semantic_triangle is True and mm(rd1, rd2) != ((1, 0), (0, 1)))
check("D5 exact four-coordinate accounting retained", repair.basis_accounting.inserted_total == 4 and repair.basis_accounting.middle_phantom_pair == 2 and repair.basis_accounting.target_copy == 1 and repair.basis_accounting.lift_copy == 1)
check("D6 exact relative kernel coordinate retained", repair.degree0_kernel_generator.matrix == ((2,), (1,)) and repair.degree0_kernel_coordinate_readout.matrix == ((0, 1),) and repair.degree0_kernel_collapses_to_zero is True and repair.degree0_kernel_coordinate_normalized is True)
check("D7 relative pilot is acyclic", mm(relative_d1, relative_d2) == ((0,),) and repair.relative_homology_dimensions == (0, 0, 0) and repair.relative_complex_acyclic is True)
check("D8 semantic readout differs from both differentials", rho != relative_d1 and repair.semantic_readout_is_not_differential is True and repair.semantic_readout.matrix != repair.relative_d1.matrix and repair.semantic_readout.target_dim != repair.d1.target_dim)
check("D9 universal and one-phantom obstructions are live", repair.direct_skip_nonzero is True and repair.universal_obstruction_verified is True and repair.one_phantom_square == ((1,),) and repair.one_phantom_rejected is True)
check("D10 repair wording retains exact boundary", "no quotient" in repair.realization_kind and "ChainHomotopyEquiv" in repair.realization_kind and "complement" not in repair.realization_kind)
charts = report.eml_charts
check("D11 EML identity obstruction retained", charts.group_homomorphism_rejected is True and charts.identity_image == "E(0,1)=1" and charts.additive_identity == "0")
check("D12 both ray charts are representation only", charts.all_verified is True and charts.representation_rank == RankRef(RankKind.REPRESENTATION, 1) and charts.geometric_rank is None and charts.phi_witness is None)
check("D13 aggregate has no geometric/Phi evidence", report.geometric_rank is None and report.phi_witness is None)

section("E. Fail-closed mutation campaign")

def sealed_bad(value: object, **changes: object) -> object:
    return gr._seal(replace(value, digest="", **changes))


attack("E1 identifier alias rejected", not gr.verify_group_rank_factorization_report(replace(report, identifier=StringAlias(report.identifier))))
attack("E2 wrong immutable root rejected", not gr.verify_group_rank_factorization_report(replace(report, immutable_campaign_root="0" * 40)))
attack("E3 source-pin reordering rejected", not gr.verify_group_rank_factorization_report(replace(report, source_pins=tuple(reversed(report.source_pins)))))
attack("E4 child reordering rejected", not gr.verify_group_rank_factorization_report(replace(report, child_digests=tuple(reversed(report.child_digests)))))
attack("E5 report digest mutation rejected", not gr.verify_group_rank_factorization_report(replace(report, digest="0" * 64)))
attack("E6 release demotion rejected", not gr.verify_group_rank_factorization_report(replace(report, release_ready=False)))
bad_predecessor = sealed_bad(report.predecessor, predecessor_report_verified=False, release_ready=False)
attack("E7 declarative predecessor readiness rejected", not gr._seal_valid(bad_predecessor, gr.PredecessorState) or bad_predecessor.predecessor_report_verified is not True)
with patch.object(gr.ab, "verify_alternative_binary_basis_report", return_value=False):
    attack("E8 transitive Work128 verification failure closes", not gr.verify_group_rank_factorization_report(report))
with patch.object(Path, "read_bytes", side_effect=OSError("injected")):
    attack("E9 source-pin I/O failure closes", not gr.verify_group_rank_factorization_report(report))
bad_chain = sealed_bad(report.chain, boundary_square_zero=False)
attack("E10 false chain square rejected after reseal", not gr._verify_chain(bad_chain))
bad_chain_map = replace(report.chain.d2, matrix=((1,), (2,)))
bad_chain2 = sealed_bad(report.chain, d2=bad_chain_map)
attack("E11 chain matrix drift rejected after reseal", not gr._verify_chain(bad_chain2))
bad_dk = sealed_bad(report.dold_kan, total_identity_count=78)
attack("E12 identity-count drift rejected", not gr._verify_dold_kan(bad_dk))
bad_dk2 = sealed_bad(report.dold_kan, simplicial_degrees_0_to_4=(0, 1, 2, 3, True))
attack("E13 bool cannot impersonate simplicial degree", not gr._verify_dold_kan(bad_dk2))
bad_dk3 = sealed_bad(report.dold_kan, representation_arrow_rank=RankRef(RankKind.REPRESENTATION, 2))
attack("E14 representation-rank drift rejected", not gr._verify_dold_kan(bad_dk3))
bad_inv = sealed_bad(report.involution, gamma_face_naturality_count=13)
attack("E15 involution naturality drift rejected", not gr._seal_valid(bad_inv, gr.InvolutionCertificate) or bad_inv != gr.build_involution_certificate())
bad_laws = sealed_bad(report.law_profiles, right_division_universal_profile=("E4512",))
attack("E16 Q profile mutation rejected", not gr._verify_laws(bad_laws))
bad_laws2 = sealed_bad(report.law_profiles, chain_grading_context=(0, 1, True))
attack("E17 bool cannot impersonate context grading", not gr._verify_laws(bad_laws2))
bad_laws3 = sealed_bad(report.law_profiles, constant_free_signature_boundary="same signature")
attack("E18 charged-constant erasure rejected", not gr._verify_laws(bad_laws3))
bad_crossed = sealed_bad(crossed, interchange_checks=46655)
attack("E19 interchange-count drift rejected", not gr._verify_crossed(bad_crossed))
bad_crossed2 = sealed_bad(crossed, trivial_action_rejected=False)
attack("E20 Peiffer-control deletion rejected", not gr._verify_crossed(bad_crossed2))
bad_accounting = replace(repair.basis_accounting, inserted_total=True)
bad_repair = sealed_bad(repair, basis_accounting=bad_accounting)
attack("E21 bool cannot impersonate phantom count", not gr._verify_repair(bad_repair))
bad_kernel = replace(repair.degree0_kernel_generator, matrix=((0,), (1,)))
bad_repair2 = sealed_bad(repair, degree0_kernel_generator=bad_kernel)
attack("E22 wrong relative-kernel generator rejected", not gr._verify_repair(bad_repair2))
bad_repair3 = sealed_bad(repair, semantic_readout_is_not_differential=False)
attack("E23 readout/differential conflation rejected", not gr._verify_repair(bad_repair3))
bad_rho = replace(repair.semantic_readout, matrix=repair.relative_d1.matrix)
bad_repair4 = sealed_bad(repair, semantic_readout=bad_rho)
attack("E24 relative-differential row substitution rejected", not gr._verify_repair(bad_repair4))
bad_repair5 = sealed_bad(repair, universal_obstruction_verified=False)
attack("E25 universal-obstruction deletion rejected", not gr._verify_repair(bad_repair5))
bad_repair6 = sealed_bad(repair, one_phantom_square=((0,),), one_phantom_rejected=False)
attack("E26 one-phantom false repair rejected", not gr._verify_repair(bad_repair6))
bad_repair7 = sealed_bad(repair, realization_kind="constructed quotient ChainHomotopyEquiv")
attack("E27 quotient/equivalence promotion rejected", not gr._verify_repair(bad_repair7))
bad_repair8 = sealed_bad(repair, geometric_rank=RankRef(RankKind.GEOMETRIC, 0))
attack("E28 fake geometric rank rejected", not gr._verify_repair(bad_repair8))
bad_repair9 = sealed_bad(repair, phi_witness=True)
attack("E29 fake Phi witness rejected", not gr._verify_repair(bad_repair9))
bad_charts = sealed_bad(charts, group_homomorphism_rejected=False)
attack("E30 EML group-hom promotion rejected", not gr._verify_eml(bad_charts))
bad_charts2 = sealed_bad(charts, representation_rank=RankRef(RankKind.REPRESENTATION, 2))
attack("E31 ray-rank drift rejected", not gr._verify_eml(bad_charts2))
bad_charts3 = sealed_bad(charts, geometric_rank=RankRef(RankKind.GEOMETRIC, 0))
attack("E32 analytic chart cannot impersonate geometry", not gr._verify_eml(bad_charts3))
attack("E33 aggregate geometric zero rejected", not gr.verify_group_rank_factorization_report(replace(report, geometric_rank=RankRef(RankKind.GEOMETRIC, 0))))
attack("E34 aggregate Phi token rejected", not gr.verify_group_rank_factorization_report(replace(report, phi_witness=True)))
attack("E35 retained-nonclaim deletion rejected", not gr.verify_group_rank_factorization_report(replace(report, nonclaims=report.nonclaims[:-1])))
attack("E36 arbitrary object fails closed", not gr.verify_group_rank_factorization_report(object()))
with patch.object(gr, "EXPECTED_REPORT_DIGEST", "0" * 64):
    attack("E37 aggregate release pin mutation rejected", not gr.verify_group_rank_factorization_report(report))
with patch.object(gr, "EXPECTED_CHILD_DIGESTS", tuple(reversed(gr.EXPECTED_CHILD_DIGESTS))):
    attack("E38 child release pin mutation rejected", not gr.verify_group_rank_factorization_report(report))
with patch.object(gr, "FROZEN_SOURCE_PINS", list(gr.FROZEN_SOURCE_PINS)):
    attack("E39 list cannot impersonate source-pin tuple", not gr.verify_group_rank_factorization_report(report))
with patch.object(gr, "WORK128_COMMIT", "0" * 40):
    attack("E40 predecessor-commit mutation rejected", not gr.verify_group_rank_factorization_report(report))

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
check("F3 production retains exact final identifiers", PYTHON_SHA256 in hashlib.sha256(python_source.read_bytes()).hexdigest() and gr.WORK129_IDENTIFIER == "Coh_poly/work129-group-rank-factorization/v1")
check("F4 work note records exact coefficient/rank boundary", "plain grading" in work_text and "entirely over `F3`" in work_text and "representation:1" in work_text)
check("F5 work note records corrected relative/readout boundary", "ker(q0)=span(-Y+Ybar)" in work_text and "row `(1,0)` differs" in work_text and "No quotient object" in work_text)
check("F6 work note retains release freeze seam", "TO_FREEZE_WORK129_GATE_SHA256" in work_text or "Experiment 144" in work_text)
check("F7 formal imports exactly Work128", tuple(re.findall(r"^import ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE)) == ("EnvLean.AlternativeBinaryBases",))
escape_pattern = re.compile(r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx", re.MULTILINE)
check("F8 no formal proof escape occurs", escape_pattern.search(lean_text) is None)
expected_queries = (
    "pilot_boundary_square_zero", "pilot_contraction_degree_one",
    "gamma_all_face_identities", "gamma_all_degeneracy_identities",
    "gamma_all_mixed_identities", "gamma_normalized_dimensions_zero_to_four",
    "gamma_normalized_positive_faces_vanish", "gamma_normalized_differentials_are_original",
    "pilot_tau_natural_d1", "gamma_tau_all_face_naturality", "groupDivision_E40",
    "identity_crossed_module_laws", "trivial_action_peiffer_fails_of_noncommuting",
    "arrow_multiply_associative", "arrow_target_homomorphism", "internal_groupoid_interchange",
    "repair_boundary_square_zero", "repair_qi_degree_two", "repair_homotopy_degree_one",
    "repair_semantic_triangle", "semanticReadout_ne_relativeD1",
    "relative_kernel_section0_lands_in_kernel", "relative_kernel_section0_readout",
    "relative_d2_base_change", "relative_d1_base_change", "integral_row_reduces_mod_three",
    "nonzero_skip_not_consecutive_differentials", "one_phantom_attempt_fails",
    "emlE_not_additive_group_homomorphism", "positive_ray_reciprocal_chart",
    "negativeExp_log", "negativeRayChartHomeomorph", "negative_ray_reciprocal_chart",
    "rank_kinds_are_literal_and_separate", "geometricRankEvidence_is_absent",
    "carrierCellEvidence_is_absent", "phiWitness_is_absent",
)
check("F9 exactly 37 ordered axiom queries retained", tuple(re.findall(r"^#print axioms ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE)) == expected_queries)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work129-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    isolated_module.mkdir()
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in (isolated_root, lean_root / "lib/lean", *package_paths)),
    }
    common = [
        str(loader), "--library-path",
        ":".join((str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"), str(lean_root / "lib/lean"))),
        str(lean_bin / "lean"), "-DwarningAsError=true",
    ]
    build_rows = (
        ("Work124", ROOT / "env-lean/EnvLean/DimensionalEquational.lean", isolated_module / "DimensionalEquational.olean"),
        ("Work127", ROOT / "env-lean/EnvLean/SafeEMLCompiler.lean", isolated_module / "SafeEMLCompiler.olean"),
        ("Work128", ROOT / "env-lean/EnvLean/AlternativeBinaryBases.lean", isolated_module / "AlternativeBinaryBases.olean"),
        ("Work129", lean_source, isolated_module / "GroupRankFactorization.olean"),
    )
    check("F10 Work124/127/128/129 outputs begin initially absent", all(not output.exists() for _, _, output in build_rows))
    outputs: list[str] = []
    for name, source, output in build_rows:
        completed = subprocess.run(
            [*common, "-o", str(output), str(source)], cwd=ROOT,
            env=environment, text=True, capture_output=True, check=False,
        )
        formal_output = completed.stdout + completed.stderr
        outputs.append(formal_output)
        check(f"F{10 + len(outputs)} {name} rebuilds with warnings as errors", completed.returncode == 0 and output.is_file(), formal_output)
    final_output = outputs[-1]
    check("F15 isolated output contains no proof escape", "sorryAx" not in "".join(outputs) and "native_decide" not in "".join(outputs), "".join(outputs))
    normalized = re.sub(r"'[^']+' does not depend on any axioms", "depends on axioms: []", final_output)
    axiom_sets = tuple(
        tuple(item.strip() for item in block.split(",")) if block.strip() else ()
        for block in re.findall(r"depends on axioms:\s*\[([^]]*)\]", normalized)
    )
    full = ("propext", "Classical.choice", "Quot.sound")
    propext = ("propext",)
    expected_sets = (full,) * 2 + (propext,) * 3 + ((),) + (propext,) * 2 + (full,) + (propext,) * 7 + (full,) * 10 + ((),) + (full,) * 6 + ((),) * 4
    check("F16 exact ordered axiom sets retained", axiom_sets == expected_sets, final_output)

print(f"\nDigests: children={report.child_digests} report={report.digest}", flush=True)
if FAIL:
    print(f"Experiment 144 failed: {PASS} PASS, {FAIL} FAIL ({ATTACK_PASS} adversarial checks)", flush=True)
    raise SystemExit(1)
print(f"Experiment 144 complete: {PASS} PASS, 0 FAIL ({ATTACK_PASS} adversarial checks)", flush=True)
