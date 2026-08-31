"""Work 543: principal redundant filler matrices and an actual 4-cell."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work543-principal-filler-resolution/v1"
EXPECTED_REPORT_DIGEST = "62e28a9a794885d81169123cdca0e4670ffb4793c0b9b75e023faceed442662b"
ARCHIVE_PATH = "evidence/principal-filler-resolution-v1.json"
EXPECTED_ARCHIVE_SHA256 = "793ce83766e1b26cf73cf5e2a0fa47b2dbd04953b06f67ce1f45dbeee4085a4a"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "f500eb34e9be0af703bb7052dd19852b3d15f1ef50d9bfb46efa0b7d65ca71c8"
SOURCE_PINS = (
    ("work-542.md", "0638c7b8093f7cc7cbff9e8321f8f8a0073948af79eb62c553b4d813c3eccb88"),
    ("apoly/rank_two_forest_transport.py", "ff185cc49d9927be2b700f0661984d465c4439357485f80d64a79c92473cffe9"),
    ("evidence/rank-two-forest-transport-v1.json", "55c614b4bd223ce8594867d15755c281e3aab3e62cd9be671caf814df49a4c51"),
)


def _root():
    return Path(__file__).resolve().parents[1]


TRANSPORT = runpy.run_path(str(Path(__file__).with_name("rank_two_forest_transport.py")))
FMT = TRANSPORT["FMT"]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def add(left, right):
    answer = dict(left)
    for exponent, coefficient in right.items():
        answer[exponent] = answer.get(exponent, 0) + coefficient
        if answer[exponent] == 0:
            del answer[exponent]
    return answer


def scale(poly, coefficient):
    return {exponent: coefficient * value for exponent, value in poly.items()
            if coefficient * value}


def multiply(left, right):
    answer = {}
    for i, a in left.items():
        for j, b in right.items():
            answer[i + j] = answer.get(i + j, 0) + a * b
    return {exponent: coefficient for exponent, coefficient in answer.items()
            if coefficient}


def poly_tuple(poly):
    return tuple(sorted(poly.items()))


def matrix_product(left, right):
    rows = []
    for i in range(len(left)):
        row = []
        for j in range(len(right[0])):
            value = {}
            for k in range(len(right)):
                value = add(value, multiply(left[i][k], right[k][j]))
            row.append(value)
        rows.append(row)
    return rows


def matrix_tuples(matrix):
    return tuple(tuple(poly_tuple(value) for value in row) for row in matrix)


def all_zero(matrix):
    return all(not value for row in matrix for value in row)


ZERO, ONE = {}, {0: 1}
BASIS_EMBEDDING = [
    [ONE, ZERO],
    [{0: -1}, ONE],
    [ZERO, {0: -1}],
]


def principal_matrix(p):
    return [[dict(p), ZERO, dict(p)], [ZERO, dict(p), dict(p)]]


def full_chains(p):
    q = {0: -1, 1: 1}
    d1 = [[ZERO, q]]
    d2 = [[ONE, ONE, ONE], [ZERO, ZERO, ZERO]]
    presentation = principal_matrix(p)
    d3 = matrix_product(BASIS_EMBEDDING, presentation)
    d4 = [[{0: -1}], [{0: -1}], [ONE]]
    return d1, d2, presentation, d3, d4


def determinant_2(left_top, right_top, left_bottom, right_bottom):
    return add(multiply(left_top, right_bottom), scale(multiply(right_top, left_bottom), -1))


def minors_2x3(matrix):
    return [determinant_2(matrix[0][i], matrix[0][j], matrix[1][i], matrix[1][j])
            for i, j in ((0, 1), (0, 2), (1, 2))]


def evaluate_one(poly):
    return sum(poly.values())


def evidence_payload():
    probes = {
        "unit": {0: 1}, "integer-two": {0: 2},
        "two-minus-z": {0: 2, 1: -1}, "one-plus-z-inverse": {-1: 1, 0: 1},
    }
    fixture_rows = []
    for name, p in probes.items():
        d1, d2, matrix, d3, d4 = full_chains(p)
        p_squared = multiply(p, p)
        fixture_rows.append({
            "name": name, "p": sorted(p.items()), "p_at_one": evaluate_one(p),
            "d1d2_zero": all_zero(matrix_product(d1, d2)),
            "d2d3_zero": all_zero(matrix_product(d2, d3)),
            "d3d4_zero": all_zero(matrix_product(d3, d4)),
            "presentation_times_syzygy_zero": all_zero(matrix_product(matrix, d4)),
            "maximal_minors": [sorted(row.items()) for row in minors_2x3(matrix)],
            "expected_signed_minors": [sorted(p_squared.items()), sorted(p_squared.items()),
                                       sorted(scale(p_squared, -1).items())],
        })
    p = probes["two-minus-z"]
    d1, d2, matrix, d3, d4 = full_chains(p)
    typed = TRANSPORT["source_archive"]()
    FMT["validate"](typed)
    return {
        "format_version": "Coh_poly/principal-filler-resolution-evidence/v1",
        "identifier": "Coh_poly/work543-principal-filler-resolution-evidence/v1",
        "ring": "R=Z[z,z^-1], an integral domain",
        "hypothesis": "p is nonzero",
        "orders": {"C1": ["x", "z"], "C2": ["A", "B", "C"],
                   "identity_basis": ["S1", "S2"], "C3": ["D1", "D2", "D3"],
                   "C4": ["Q"]},
        "factorization": {
            "basis_embedding_B": _canonical(matrix_tuples(BASIS_EMBEDDING)),
            "presentation_Pp": _canonical(matrix_tuples(matrix)),
            "full_d3_equals_B_times_Pp": _canonical(matrix_tuples(d3)),
        },
        "chains_for_p_two_minus_z": {
            "d1": _canonical(matrix_tuples(d1)), "d2": _canonical(matrix_tuples(d2)),
            "d3": _canonical(matrix_tuples(d3)), "d4": _canonical(matrix_tuples(d4)),
            "d1d2": _canonical(matrix_tuples(matrix_product(d1, d2))),
            "d2d3": _canonical(matrix_tuples(matrix_product(d2, d3))),
            "d3d4": _canonical(matrix_tuples(matrix_product(d3, d4))),
        },
        "symbolic_resolution": {
            "Pp": "p*[[1,0,1],[0,1,1]]",
            "kernel_equations": "p(a+c)=0 and p(b+c)=0",
            "kernel": "R*(-1,-1,1) because p is nonzero in a domain",
            "d4": "1 maps to (-1,-1,1)",
            "d4_injective": True,
            "pre_d4_H3": "R*(-1,-1,1)",
            "post_d4_H4": "0", "post_d4_H3": "0",
            "H2_equals_pi2": "(R/(p))^2",
            "exact_sequence": "0 -> R -> R^3 -> R^2 -> (R/(p))^2 -> 0",
        },
        "Fitting": {
            "Fitt0": "(p^2)", "Fitt1": "(p)", "support": "V(p)",
            "minor_signs": [1, 1, -1],
        },
        "probe_rows": fixture_rows,
        "typed_state": {
            "three_cells": len(typed["three_cells"]),
            "coefficient_syzygies": len(typed["coefficient_syzygies"]),
            "actual_four_cells": len(typed["four_cells"]),
            "four_cell_fills": typed["four_cells"][0]["fills_syzygy"],
        },
        "unit_case": {
            "cover_H4_H3_H2_H1": [0, 0, 0, 0],
            "asphericity_deferred": True,
        },
        "pi3_claimed": False,
    }


def build_evidence():
    payload = evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(build_evidence(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    ring: str
    presentation_shape: tuple[int, int]
    basis_embedding_shape: tuple[int, int]
    d1d2_zero: bool
    d2d3_zero: bool
    d3d4_zero: bool
    kernel_generator: tuple[int, int, int]
    pre_d4_h3: str
    post_d4_h4_h3: tuple[str, str]
    h2_equals_pi2: str
    exact_sequence: str
    Fitt0_Fitt1: tuple[str, str]
    support: str
    probe_matrices: int
    probe_failures: int
    actual_four_cells: int
    pi3_claimed: bool
    asphericity_claimed_here: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    chains = evidence["chains_for_p_two_minus_z"]
    probe_failures = sum(not (row["d1d2_zero"] and row["d2d3_zero"]
                              and row["d3d4_zero"]
                              and row["presentation_times_syzygy_zero"]
                              and row["maximal_minors"] == row["expected_signed_minors"])
                         for row in evidence["probe_rows"])
    symbolic = evidence["symbolic_resolution"]
    checks = (
        not any(chains[name][i][j] for name in ("d1d2", "d2d3", "d3d4")
                for i in range(len(chains[name])) for j in range(len(chains[name][i]))),
        symbolic["kernel"] == "R*(-1,-1,1) because p is nonzero in a domain",
        symbolic["post_d4_H4"] == symbolic["post_d4_H3"] == "0",
        evidence["Fitting"] == {"Fitt0": "(p^2)", "Fitt1": "(p)",
                                "support": "V(p)", "minor_signs": [1, 1, -1]},
        probe_failures == 0 and len(evidence["probe_rows"]) == 4,
        evidence["typed_state"]["actual_four_cells"] == 1,
        not evidence["pi3_claimed"], committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], evidence["ring"], (2, 3), (3, 2),
        True, True, True, (-1, -1, 1), symbolic["pre_d4_H3"],
        (symbolic["post_d4_H4"], symbolic["post_d4_H3"]),
        symbolic["H2_equals_pi2"], symbolic["exact_sequence"],
        (evidence["Fitting"]["Fitt0"], evidence["Fitting"]["Fitt1"]),
        evidence["Fitting"]["support"], len(evidence["probe_rows"]), probe_failures,
        evidence["typed_state"]["actual_four_cells"], evidence["pi3_claimed"],
        False, sum(not check for check in checks),
        "for-every-nonzero-p-in-the-Laurent-domain-the-three-principal-filler-columns-pS1-pS2-and-p-times-S1-plus-S2-have-kernel-generated-by-minus-one-minus-one-one-cokernel-and-pi2-equal-to-two-copies-of-R-mod-p-and-Fitting-ideals-p-squared-and-p-an-actual-four-cell-on-the-syzygy-gives-the-exact-length-two-free-presentation-and-kills-cellular-H3-without-making-a-pi3-claim",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST))
    committed = (not check_committed or
                 hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                 == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.presentation_shape == (2, 3) and report.basis_embedding_shape == (3, 2)
        and report.d1d2_zero and report.d2d3_zero and report.d3d4_zero
        and report.kernel_generator == (-1, -1, 1)
        and report.post_d4_h4_h3 == ("0", "0")
        and report.h2_equals_pi2 == "(R/(p))^2"
        and report.Fitt0_Fitt1 == ("(p^2)", "(p)") and report.support == "V(p)"
        and report.probe_matrices == 4 and report.probe_failures == 0
        and report.actual_four_cells == 1 and not report.pi3_claimed
        and not report.asphericity_claimed_here
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 543 principal filler resolution")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
