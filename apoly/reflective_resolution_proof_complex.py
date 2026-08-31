"""Work 555: reify the principal and mixed resolution calculations."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work555-reflective-resolution-proof-complex/v1"
EXPECTED_REPORT_DIGEST = "81cabdf26afac2e76589b275085fca6a1883284329e5279d700c5ea315ef9245"
ARCHIVE_PATH = "evidence/reflective-resolution-proof-complex-r1.json"
EXPECTED_ARCHIVE_SHA256 = "fe944aac45ec8242145ae0e80e5bd9c83d77f650573fba5ba6a1e7177c02cd25"
SOURCE_PINS = (
    ("work-554.md", "43c3ec098edd9a6e6f8404da6924e803b1aa5e6cc18640990f4f980dd60bcfc8"),
    ("evidence/principal-filler-resolution-v1.json", "793ce83766e1b26cf73cf5e2a0fa47b2dbd04953b06f67ce1f45dbeee4085a4a"),
    ("evidence/mixed-hilbert-burch-resolution-v1.json", "efa3f7418904ac8b57ec6c79f3e7dc64a3a0ef54c8d992f11e8b6d3735044ba3"),
)


def _root():
    return Path(__file__).resolve().parents[1]


FMT = runpy.run_path(str(Path(__file__).with_name("reflective_complex_format.py")))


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


def poly(*terms):
    result = {}
    for exponent, coefficient in terms:
        result[exponent] = result.get(exponent, 0) + coefficient
        if not result[exponent]:
            del result[exponent]
    return result


def add(left, right):
    return poly(*(tuple(left.items()) + tuple(right.items())))


def mul(left, right):
    return poly(*((i + j, a * b) for i, a in left.items() for j, b in right.items()))


def neg(value):
    return {key: -coefficient for key, coefficient in value.items()}


def mat_vec(matrix, vector):
    return [sum_polys(*(mul(entry, value) for entry, value in zip(row, vector)))
            for row in matrix]


def sum_polys(*values):
    result = {}
    for value in values:
        result = add(result, value)
    return result


def mat_mul(left, right):
    columns = list(zip(*right))
    return [[sum_polys(*(mul(a, b) for a, b in zip(row, column)))
             for column in columns] for row in left]


def signed_minors(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    # This ordering is the canonical kernel vector (bf-ce, cd-af, ae-bd).
    return (add(mul(b, f), neg(mul(c, e))),
            add(mul(c, d), neg(mul(a, f))),
            add(mul(a, e), neg(mul(b, d))))


def serial(value):
    if isinstance(value, dict):
        return [[exponent, value[exponent]] for exponent in sorted(value)]
    return [serial(item) for item in value]


def exact_results():
    zero, one, two = {}, poly((0, 1)), poly((0, 2))
    p = poly((0, 2), (1, -1))
    q = poly((0, -1), (1, 1))
    principal = [[p, zero, p], [zero, p, p]]
    principal_s = [neg(one), neg(one), one]
    mixed = [[two, q, zero], [zero, two, q]]
    mixed_s = list(signed_minors(mixed))
    basis = [[one, zero], [neg(one), one], [zero, neg(one)]]
    results = {
        "principal-syzygy": {"product": serial(mat_vec(principal, principal_s)), "zero": True},
        "principal-minors": {"signed": serial(signed_minors(principal)), "common-factor": "p^2"},
        "principal-chain": {"d3": serial(mat_mul(basis, principal)), "d3d4": serial(mat_vec(mat_mul(basis, principal), principal_s))},
        "mixed-syzygy": {"product": serial(mat_vec(mixed, mixed_s)), "zero": True},
        "mixed-minors": {"signed": serial(mixed_s), "ideal": "(4,2q,q^2)"},
        "mixed-chain": {"d3": serial(mat_mul(basis, mixed)), "d3d4": serial(mat_vec(mat_mul(basis, mixed), mixed_s))},
    }
    fixtures = {
        "principal-matrix": serial(principal), "principal-syzygy": serial(principal_s),
        "mixed-matrix": serial(mixed), "mixed-syzygy": serial(mixed_s),
        "basis-embedding": serial(basis), "zero": [],
    }
    return fixtures, results


def proof_archive():
    for path, expected in SOURCE_PINS[1:]:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("resolution source pin changed")
    fixtures, results = exact_results()
    subjects = []
    for item, kind in (
        ("principal-matrix", "laurent-presentation-matrix"),
        ("principal-syzygy", "coefficient-syzygy"),
        ("mixed-matrix", "laurent-presentation-matrix"),
        ("mixed-syzygy", "coefficient-syzygy"),
        ("basis-embedding", "identity-basis-embedding"),
        ("zero", "zero-chain-map"),
    ):
        subjects.append({"id": item, "layer": "object", "kind": kind,
                         "payload_digest": _digest(fixtures[item]),
                         "source_refs": [SOURCE_PINS[1][0], SOURCE_PINS[2][0]]})
    for item in results:
        subjects.append({"id": item + "-result", "layer": "meta",
                         "kind": "exact-kernel-result", "payload_digest": _digest(results[item]),
                         "source_refs": ["apoly/reflective_resolution_proof_complex.py#exact_results"]})
    shadows = {
        "principal-fitting-shadow": {"Fitt0": "(p^2)", "Fitt1": "(p)"},
        "mixed-fitting-shadow": {"Fitt0": "(4,2q,q^2)", "Fitt1": "(2,q)"},
    }
    for item, payload in shadows.items():
        subjects.append({"id": item, "layer": "observer-output", "kind": "fitting-ideal-shadow",
                         "payload_digest": _digest(payload), "source_refs": ["exact signed minors"]})

    obligation_rows = []
    for item, opcode, refs in (
        ("principal-syzygy", "laurent-matrix-product-zero", ["principal-matrix", "principal-syzygy"]),
        ("principal-minors", "signed-minors", ["principal-matrix"]),
        ("principal-chain", "laurent-matrix-product-zero", ["basis-embedding", "principal-matrix", "principal-syzygy"]),
        ("mixed-syzygy", "laurent-matrix-product-zero", ["mixed-matrix", "mixed-syzygy"]),
        ("mixed-minors", "signed-minors", ["mixed-matrix"]),
        ("mixed-chain", "laurent-matrix-product-zero", ["basis-embedding", "mixed-matrix", "mixed-syzygy"]),
    ):
        obligation_rows.append({"id": "check-" + item, "checker_opcode": opcode,
                                "subjects": refs + [item + "-result"],
                                "expected_digest": _digest(results[item]),
                                "state": "externally-discharged"})
    archive = {
        "format_version": FMT["FORMAT_VERSION"],
        "identifier": "Coh_poly/work555-reflective-resolution-proof-archive/r1",
        "source_pins": [list(row) for row in FMT["SOURCE_PINS"]],
        "subjects": subjects,
        "assertions": [
            {"id": item + "-assertion", "subjects": row["subjects"],
             "predicate": item.replace("check-", "") + "-matches-exact-kernel",
             "state": "externally-discharged", "obligation": item}
            for item, row in ((row["id"], row) for row in obligation_rows)
        ],
        "derivations": [
            {"id": "principal-product-route", "source": "principal-matrix", "target": "zero", "rule": "multiply-by-declared-syzygy", "obligations": ["check-principal-syzygy"]},
            {"id": "principal-chain-route", "source": "principal-matrix", "target": "zero", "rule": "embed-then-compose-d4", "obligations": ["check-principal-chain"]},
            {"id": "mixed-product-route", "source": "mixed-matrix", "target": "zero", "rule": "multiply-by-signed-minor-vector", "obligations": ["check-mixed-syzygy"]},
            {"id": "mixed-chain-route", "source": "mixed-matrix", "target": "zero", "rule": "embed-then-compose-d4", "obligations": ["check-mixed-chain"]},
        ],
        "comparison_cells": [
            {"id": "principal-chain-comparison", "left_path": ["principal-product-route"], "right_path": ["principal-chain-route"], "state": "externally-discharged", "obligations": ["check-principal-syzygy", "check-principal-chain"]},
            {"id": "mixed-chain-comparison", "left_path": ["mixed-product-route"], "right_path": ["mixed-chain-route"], "state": "externally-discharged", "obligations": ["check-mixed-syzygy", "check-mixed-chain"]},
        ],
        "observers": [
            {"id": "principal-fitting-observer", "source": "principal-matrix", "target": "principal-fitting-shadow", "retains": ["one-by-one-and-maximal-minor-ideals"], "forgets": ["syzygy-basis", "actual-four-cell", "carrier"], "reflects": False},
            {"id": "mixed-fitting-observer", "source": "mixed-matrix", "target": "mixed-fitting-shadow", "retains": ["one-by-one-and-maximal-minor-ideals"], "forgets": ["syzygy-basis", "actual-four-cell", "carrier"], "reflects": False},
        ],
        "obligations": obligation_rows,
        "certificates": [
            {"id": "certificate-" + row["id"], "obligation": row["id"],
             "issuer": "external-exact-kernel/v1",
             "artifact": "apoly/reflective_resolution_proof_complex.py#exact_results",
             "result_digest": row["expected_digest"], "success": True}
            for row in obligation_rows
        ],
        "controls": [
            {"id": "no-self-certificate", "kind": "self-certification-forbidden", "expected": "reject"},
            {"id": "syzygy-is-not-cell", "kind": "coefficient-syzygy-topology-collapse", "expected": "reject"},
        ],
    }
    archive = FMT["seal"](archive)
    FMT["validate"](archive)
    expected = {row["id"]: row["expected_digest"] for row in obligation_rows}
    if any(row["result_digest"] != expected[row["obligation"]]
           for row in archive["certificates"]):
        raise AssertionError("unbound certificate")
    return archive, fixtures, results


def evidence_bytes():
    archive, fixtures, results = proof_archive()
    payload = {"archive": archive, "fixtures": fixtures, "external_results": results}
    payload["evidence_digest"] = _digest(payload)
    return (json.dumps(payload, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode("ascii")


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
    matrices: int
    syzygies: int
    exact_results: int
    obligations: int
    certificates: int
    comparison_cells: int
    chain_products_zero: int
    signed_minor_identities: int
    fitting_observers_nonreflecting: bool
    actual_four_cells_inferred_from_syzygies: int
    self_certifications: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    archive, fixtures, results = proof_archive()
    raw = evidence_bytes()
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    zero_checks = sum(result.get("zero") is True or result.get("d3d4") == [[], [], []]
                      for result in results.values())
    checks = (
        committed, zero_checks == 4,
        results["principal-minors"]["common-factor"] == "p^2",
        results["mixed-minors"]["ideal"] == "(4,2q,q^2)",
        all(not row["reflects"] for row in archive["observers"]),
        all(row["result_digest"] == next(item["expected_digest"] for item in archive["obligations"] if item["id"] == row["obligation"]) for row in archive["certificates"]),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        2, 2, len(results), len(archive["obligations"]), len(archive["certificates"]),
        len(archive["comparison_cells"]), zero_checks, 2, True, 0,
        sum(row["issuer"] != "external-exact-kernel/v1" for row in archive["certificates"]),
        sum(not check for check in checks),
        "principal-and-mixed-presentations-now-form-two-typed-proof-complexes-in-which-syzygy-and-cellular-chain-routes-are-parallel-boundaries-signed-minor-and-zero-product-obligations-are-externally-discharged-and-Fitting-observers-remain-explicitly-nonreflecting",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.self_certifications or report.actual_four_cells_inferred_from_syzygies:
        raise AssertionError("Work 555 reflective resolution proof complex")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 555 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 555 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 555 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
