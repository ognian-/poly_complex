"""Work 545: ordinary, field, and action specializations of the resolutions."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work545-resolution-specialization/v1"
EXPECTED_REPORT_DIGEST = "a5c93910831a303dad7ede68d31ea0d36f63b537e043373c13fd03dd26da91a8"
ARCHIVE_PATH = "evidence/resolution-specialization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e25b135b769dfa4b3e0dbf59c3c6c21c64393977206cff24e19b617171f440f1"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "7b9972c4c88de3050b86c8b7650c44411b25641f823f303bf534a15c704e4e4b"
SOURCE_PINS = (
    ("work-544.md", "c050485eb33cafc7994cd67d7fcdaa99656d3583aee0f4b4621b2300b7dc06de"),
    ("apoly/mixed_hilbert_burch_resolution.py", "5bcabb399fe2e47fed4e62b93d56cca61d4d1a2497af4e76646b7b7a9a8f0eac"),
    ("evidence/mixed-hilbert-burch-resolution-v1.json", "efa3f7418904ac8b57ec6c79f3e7dc64a3a0ef54c8d992f11e8b6d3735044ba3"),
)


def _root():
    return Path(__file__).resolve().parents[1]


MIXED = runpy.run_path(str(Path(__file__).with_name("mixed_hilbert_burch_resolution.py")))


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


def rank_rational(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        divisor = rows[rank][column]
        rows[rank] = [value / divisor for value in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [a - scale * b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def rank_mod(matrix, prime):
    rows = [[value % prime for value in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, prime)
        rows[rank] = [(value * inverse) % prime for value in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [(a - scale * b) % prime
                           for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def block_principal(A):
    n = len(A)
    zero = [[0] * n for _ in range(n)]
    blocks = ((A, zero, A), (zero, A, A))
    return [[blocks[block_row][block_col][i][j]
             for block_col in range(3) for j in range(n)]
            for block_row in range(2) for i in range(n)]


def block_d4(n):
    return [[(-1 if block < 2 else 1) if i == j else 0
             for j in range(n)] for block in range(3) for i in range(n)]


def principal_dimensions(A):
    n = len(A)
    rank_a = rank_rational(A)
    P = block_principal(A)
    d4 = block_d4(n)
    rank_p, rank_four = rank_rational(P), rank_rational(d4)
    return {
        "n": n, "rank_pT": rank_a, "nullity_pT": n - rank_a,
        "rank_P": rank_p, "rank_d4": rank_four,
        "pre_d4_H3_dimension": 3 * n - rank_p,
        "post_d4_H4_dimension": n - rank_four,
        "post_d4_H3_dimension": 3 * n - rank_p - rank_four,
        "H2_dimension": 2 * n - rank_p,
        "formula_post_H3": 2 * (n - rank_a),
        "formula_H2": 2 * (n - rank_a),
    }


def mixed_field_dimensions(characteristic, eigenvalue):
    q = (eigenvalue - 1) % characteristic
    H = [[2, q, 0], [0, 2, q]]
    d4 = [[q * q], [-2 * q], [4]]
    product = [[sum(H[i][k] * d4[k][0] for k in range(3)) % characteristic]
               for i in range(2)]
    rank_h = rank_mod(H, characteristic)
    rank_four = rank_mod(d4, characteristic)
    return {
        "characteristic": characteristic, "eigenvalue": eigenvalue,
        "q": q, "rank_H": rank_h, "rank_d4": rank_four,
        "Hd4_zero": product == [[0], [0]],
        "H4_dimension": 1 - rank_four,
        "H3_dimension": 3 - rank_h - rank_four,
        "H2_dimension": 2 - rank_h,
    }


def evidence_payload():
    jordan3_nilpotent = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
    jordan3_nilpotent_squared = [[0, 0, 1], [0, 0, 0], [0, 0, 0]]
    principal_rows = [
        {"name": "p=1 on dimension two", **principal_dimensions([[1, 0], [0, 1]])},
        {"name": "p=z-1 on a size-three Jordan block at one",
         **principal_dimensions(jordan3_nilpotent)},
        {"name": "p=(z-1)^2 on the same block",
         **principal_dimensions(jordan3_nilpotent_squared)},
    ]
    field_rows = [mixed_field_dimensions(prime, eigenvalue)
                  for prime in (2, 3, 5) for eigenvalue in range(1, prime)]
    return {
        "format_version": "Coh_poly/resolution-specialization-evidence/v1",
        "identifier": "Coh_poly/work545-resolution-specialization-evidence/v1",
        "principal_action_formula": {
            "specialization": "z acts by an invertible operator T on n-dimensional V",
            "A": "p(T)",
            "pre_d4_H3_dimension": "n+2 dim ker A",
            "post_d4_H4_dimension": "0",
            "post_d4_H3": "(ker A)^2",
            "H2": "(coker A)^2",
            "square_operator_dimension_identity": "dim ker A = dim coker A",
            "interpretation": "the resolved complex detects the p-primary deck-action sector twice",
        },
        "principal_samples": principal_rows,
        "principal_ordinary": {
            "p_two_minus_z_at_one": 1,
            "H4_H3_H2": ["0", "0", "0"],
            "p_z_minus_one_at_one": 0,
            "H4_H3_H2_for_zero_coefficient": ["0", "Z^2", "Z^2"],
        },
        "mixed_over_R_after_d4": {"H4": "0", "H3": "0",
                                    "H2": "coker H supported at (2,z-1)"},
        "mixed_ordinary_augmentation": {
            "H": [[2, 0, 0], [0, 2, 0]], "d4": [[0], [0], [4]],
            "kernel_H": "Z*e3", "image_d4": "4Z*e3",
            "H4": "0", "H3": "Z/4", "H2": "(Z/2)^2",
        },
        "mixed_field_rows": field_rows,
        "mixed_field_classification": {
            "outside_support": "H4=H3=H2=0",
            "on_support_char2_lambda1": "H4=k, H3=k^3, H2=k^2",
            "support_condition": "characteristic 2 and eigenvalue lambda=1",
        },
        "base_change_defects": [
            "post-d4 H3 is zero over R but becomes Z/4 after nonflat augmentation",
            "at R/(2,z-1), both H and d4 vanish, creating H4=k, H3=k^3, H2=k^2",
            "for the principal family, singular p(T) creates two copies of ker p(T) in H3",
        ],
        "flatness_assumed": False,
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
    principal_samples: int
    principal_formula_failures: int
    principal_post_h3_formula: str
    principal_h2_formula: str
    ordinary_mixed_h4_h3_h2: tuple[str, str, str]
    field_fibers: int
    field_chain_failures: int
    supported_field_fibers: int
    supported_field_h4_h3_h2: tuple[int, int, int]
    generic_field_failures: int
    base_change_defects: int
    flatness_assumed: bool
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
    principal_failures = sum(
        row["pre_d4_H3_dimension"] != row["n"] + 2 * row["nullity_pT"]
        or row["post_d4_H4_dimension"] != 0
        or row["post_d4_H3_dimension"] != row["formula_post_H3"]
        or row["H2_dimension"] != row["formula_H2"]
        for row in evidence["principal_samples"])
    field_failures = sum(not row["Hd4_zero"] for row in evidence["mixed_field_rows"])
    supported = [row for row in evidence["mixed_field_rows"]
                 if row["characteristic"] == 2 and row["eigenvalue"] == 1]
    generic = [row for row in evidence["mixed_field_rows"] if row not in supported]
    generic_failures = sum((row["H4_dimension"], row["H3_dimension"], row["H2_dimension"])
                           != (0, 0, 0) for row in generic)
    checks = (
        principal_failures == 0 and len(evidence["principal_samples"]) == 3,
        evidence["mixed_ordinary_augmentation"]["H3"] == "Z/4",
        evidence["mixed_ordinary_augmentation"]["H2"] == "(Z/2)^2",
        field_failures == 0, len(supported) == 1,
        (supported[0]["H4_dimension"], supported[0]["H3_dimension"],
         supported[0]["H2_dimension"]) == (1, 3, 2),
        generic_failures == 0, len(evidence["base_change_defects"]) == 3,
        not evidence["flatness_assumed"], committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], len(evidence["principal_samples"]), principal_failures,
        "(ker p(T))^2", "(coker p(T))^2", ("0", "Z/4", "(Z/2)^2"),
        len(evidence["mixed_field_rows"]), field_failures, len(supported), (1, 3, 2),
        generic_failures, len(evidence["base_change_defects"]),
        evidence["flatness_assumed"], sum(not check for check in checks),
        "specializing-the-principal-resolution-along-a-deck-action-T-leaves-two-copies-of-kernel-p-of-T-in-H3-and-two-copies-of-cokernel-p-of-T-in-H2-while-the-mixed-resolution-is-exact-on-every-tested-field-fiber-except-characteristic-two-at-deck-eigenvalue-one-the-nonflat-ordinary-augmentation-creates-Z-mod-four-in-H3-and-the-residue-fiber-makes-both-boundaries-zero-demonstrating-that-attached-cells-persist-while-their-boundaries-and-homology-can-change-under-base-change",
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
        and report.principal_samples == 3 and report.principal_formula_failures == 0
        and report.principal_post_h3_formula == "(ker p(T))^2"
        and report.principal_h2_formula == "(coker p(T))^2"
        and report.ordinary_mixed_h4_h3_h2 == ("0", "Z/4", "(Z/2)^2")
        and report.field_fibers == 7 and report.field_chain_failures == 0
        and report.supported_field_fibers == 1
        and report.supported_field_h4_h3_h2 == (1, 3, 2)
        and report.generic_field_failures == 0 and report.base_change_defects == 3
        and not report.flatness_assumed
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 545 resolution specialization")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
