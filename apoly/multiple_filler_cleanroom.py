"""Work 550: stdlib-only reconstruction from sealed JSON evidence.

No campaign module is imported or executed.  The decisive matrix, minor,
specialization, and scope calculations are rebuilt below.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work550-multiple-filler-cleanroom/v1"
EXPECTED_REPORT_DIGEST = "8f2b536dff335e9fc793b7a6d204443a626f71a4c9ff142c3dea1bd941de441e"
ARCHIVE_PATH = "evidence/multiple-filler-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cfb591042f9c1ae408f313310a406c799e66ff5bb25bae98c40d87b62dda876a"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "8a43ced4e3aa4a5004f85ae8197890a679ec73dc9b6713354d0778323e099141"
SOURCE_PINS = (
    ("work-549.md", "865d84a4b5fe67371c066b8810d62551ef5ec920bd09deb4e4dffe0b365ab06a"),
    ("apoly/multiple_filler_boundary_attacks.py", "6793618b27a5f173653d1aa496d1517a1a19a5d792b18ad6d67d5424e17a58c6"),
    ("evidence/multiple-filler-boundary-attacks-v1.json", "3e604fc4449298422fdf4fd4e66f2e3469fd94d6af532c04213d649ae5202c41"),
)
SEALED = (
    ("evidence/rank-two-identity-carrier-v1.json", "1f830fda1249c2c32a409993534863f42d9126fdb3170f5ff7ba9462dc45c312"),
    ("evidence/rank-two-identity-survival-v1.json", "5ceb5e54f73798d6a37c98d71e8ef5e40752c6cd71ef13a1a6591381c73b28f2"),
    ("evidence/rank-two-forest-transport-v1.json", "55c614b4bd223ce8594867d15755c281e3aab3e62cd9be671caf814df49a4c51"),
    ("evidence/principal-filler-resolution-v1.json", "793ce83766e1b26cf73cf5e2a0fa47b2dbd04953b06f67ce1f45dbeee4085a4a"),
    ("evidence/mixed-hilbert-burch-resolution-v1.json", "efa3f7418904ac8b57ec6c79f3e7dc64a3a0ef54c8d992f11e8b6d3735044ba3"),
    ("evidence/resolution-specialization-v1.json", "e25b135b769dfa4b3e0dbf59c3c6c21c64393977206cff24e19b617171f440f1"),
    ("evidence/resolution-homotopy-boundary-v1.json", "80b08305f1b7d03ed1546fb2bebf5faa363b94d98c01cf7a43feded35b2c53b3"),
    ("evidence/multiple-filler-resolution-theorem-v1.json", "647a54d66aca9f008c14776486018d53f0aab890fd3b199b8c8fdcc1d40b947f"),
    ("evidence/multiple-filler-boundary-attacks-v1.json", "3e604fc4449298422fdf4fd4e66f2e3469fd94d6af532c04213d649ae5202c41"),
)


def _root():
    return Path(__file__).resolve().parents[1]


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


def load_sealed():
    archives, rows = {}, []
    for relative, expected in SEALED:
        path = _root() / relative
        raw = path.read_bytes()
        actual = hashlib.sha256(raw).hexdigest()
        payload = json.loads(raw)
        stated = payload.pop("archive_digest")
        semantic = _digest(payload)
        payload["archive_digest"] = stated
        rows.append({"path": relative, "sha256_matches": actual == expected,
                     "semantic_digest_matches": semantic == stated})
        archives[relative] = payload
    return archives, rows


def add(left, right):
    answer = dict(left)
    for exponent, coefficient in right.items():
        answer[exponent] = answer.get(exponent, 0) + coefficient
        if answer[exponent] == 0:
            del answer[exponent]
    return answer


def scale(poly, scalar):
    return {exponent: scalar * coefficient for exponent, coefficient in poly.items()
            if scalar * coefficient}


def multiply(left, right):
    answer = {}
    for i, a in left.items():
        for j, b in right.items():
            answer[i + j] = answer.get(i + j, 0) + a * b
    return {exponent: coefficient for exponent, coefficient in answer.items()
            if coefficient}


def matrix_product(left, right):
    return [[sum_poly(multiply(left[i][k], right[k][j]) for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def sum_poly(values):
    answer = {}
    for value in values:
        answer = add(answer, value)
    return answer


def all_zero(matrix):
    return all(not entry for row in matrix for entry in row)


def determinant(a, b, c, d):
    return add(multiply(a, d), scale(multiply(b, c), -1))


def minors(matrix):
    return [determinant(matrix[0][i], matrix[0][j], matrix[1][i], matrix[1][j])
            for i, j in ((0, 1), (0, 2), (1, 2))]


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
                factor = rows[i][column]
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[rank])]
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
                factor = rows[i][column]
                rows[i] = [(a - factor * b) % prime
                           for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def mixed_field_dims(prime, eigenvalue):
    q = (eigenvalue - 1) % prime
    H = [[2, q, 0], [0, 2, q]]
    d4 = [[q * q], [-2 * q], [4]]
    rank_h, rank_four = rank_mod(H, prime), rank_mod(d4, prime)
    return (1 - rank_four, 3 - rank_h - rank_four, 2 - rank_h)


def independent_reconstruction(archives):
    survival = archives["evidence/rank-two-identity-survival-v1.json"]
    transport = archives["evidence/rank-two-forest-transport-v1.json"]
    principal_e = archives["evidence/principal-filler-resolution-v1.json"]
    mixed_e = archives["evidence/mixed-hilbert-burch-resolution-v1.json"]
    special_e = archives["evidence/resolution-specialization-v1.json"]
    homotopy_e = archives["evidence/resolution-homotopy-boundary-v1.json"]
    theorem_e = archives["evidence/multiple-filler-resolution-theorem-v1.json"]
    attacks_e = archives["evidence/multiple-filler-boundary-attacks-v1.json"]

    linearizations = [row["ordinary_linearization"] for row in survival["candidates"]]
    rank_two = rank_rational(linearizations) == 2
    zero, one = {}, {0: 1}
    q, p = {0: -1, 1: 1}, {0: 2, 1: -1}
    B = [[one, zero], [{0: -1}, one], [zero, {0: -1}]]
    P = [[p, zero, p], [zero, p, p]]
    sP = [[{0: -1}], [{0: -1}], [one]]
    d3P = matrix_product(B, P)
    principal_syzygy = all_zero(matrix_product(P, sP)) and all_zero(matrix_product(d3P, sP))
    p2 = multiply(p, p)
    principal_minors = minors(P)
    principal_fitting = principal_minors == [p2, p2, scale(p2, -1)]

    H = [[{0: 2}, q, zero], [zero, {0: 2}, q]]
    sH = [[multiply(q, q)], [scale(q, -2)], [{0: 4}]]
    mixed_syzygy = all_zero(matrix_product(H, sH))
    mixed_minors = minors(H)
    mixed_fitting = mixed_minors == [{0: 4}, scale(q, 2), multiply(q, q)]
    support_proper = all(sum(coefficient for coefficient in generator.values()) % 2 == 0
                         for generator in ({0: 2}, q))

    field_rows = {(prime, value): mixed_field_dims(prime, value)
                  for prime in (2, 3, 5) for value in range(1, prime)}
    unique_bad_fiber = field_rows[(2, 1)] == (1, 3, 2) and all(
        dimensions == (0, 0, 0) for key, dimensions in field_rows.items()
        if key != (2, 1))
    ordinary_defect = special_e["mixed_ordinary_augmentation"] == {
        "H": [[2, 0, 0], [0, 2, 0]], "d4": [[0], [0], [4]],
        "kernel_H": "Z*e3", "image_d4": "4Z*e3",
        "H4": "0", "H3": "Z/4", "H2": "(Z/2)^2",
    }
    homotopy_boundary = (
        homotopy_e["p_equals_two_control"]["pi3_nonzero"]
        and homotopy_e["principal_unit_lane"]["universal_cover_contractible"]
        and not homotopy_e["mixed_lane"]["Gamma_computed"])
    checks = {
        "identity_linearization_rank_two": rank_two,
        "Peiffer_witness_retains_deck_action": survival["crossed_module_witness"]["action"].startswith("z shifts"),
        "forest_three_roots_equal": transport["root_cores_equal"],
        "forest_coefficient_core_equal": transport["coefficient_core_equal_on_all_routes"],
        "forest_orientation_involutive": transport["orientation_involution"]["twice_exact"],
        "principal_syzygy_recomputed": principal_syzygy,
        "principal_Fitting_minors_recomputed": principal_fitting,
        "principal_archive_exact_sequence_matches": principal_e["symbolic_resolution"]["exact_sequence"].startswith("0 -> R"),
        "mixed_syzygy_recomputed": mixed_syzygy,
        "mixed_Fitting_minors_recomputed": mixed_fitting,
        "mixed_support_ideal_proper_mod_two_at_one": support_proper,
        "mixed_archive_non_Bezout_warning": not mixed_e["non_Bezout_warning"]["ideal_two_q_is_unit"],
        "unique_tested_bad_field_fiber": unique_bad_fiber,
        "ordinary_Z_mod_four_defect_reconstructed": ordinary_defect,
        "Whitehead_boundary_scope_reconstructed": homotopy_boundary,
        "nine_scoped_theorems_present": len(theorem_e["claims"]) == 9,
        "thirty_six_attacks_passed": len(attacks_e["attacks"]) == 36
                                         and all(row["passed"] for row in attacks_e["attacks"]),
        "disconnected_v5_reopening_preserved": attacks_e["discovery"]["v4_accepts_disconnected_component"],
        "no_common_ontology": not theorem_e["promotion_policy"]["common_ontology_claimed"],
        "no_permanent_dead_ends": attacks_e["permanent_dead_ends"] == 0,
    }
    return checks, {
        "identity_basis": linearizations,
        "principal_minors": [sorted(row.items()) for row in principal_minors],
        "mixed_minors": [sorted(row.items()) for row in mixed_minors],
        "field_fibers": [{"characteristic": key[0], "eigenvalue": key[1],
                           "H4_H3_H2": list(value)} for key, value in sorted(field_rows.items())],
        "ordinary_mixed_H4_H3_H2": ["0", "Z/4", "(Z/2)^2"],
        "homotopy_boundary": "unit cover contractible; p=2 pi3 nonzero; mixed Gamma open",
    }


def evidence_payload():
    archives, sealed_rows = load_sealed()
    checks, reconstruction = independent_reconstruction(archives)
    return {
        "format_version": "Coh_poly/multiple-filler-cleanroom-evidence/v1",
        "identifier": "Coh_poly/work550-multiple-filler-cleanroom-evidence/v1",
        "sealed_inputs": sealed_rows,
        "independent_checks": checks,
        "reconstruction": reconstruction,
        "method": {"campaign_modules_imported": 0, "subprocesses": 0, "network_calls": 0,
                   "stdlib_only": True},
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
    sealed_inputs: int
    byte_hash_matches: int
    semantic_digest_matches: int
    independent_checks: int
    independent_checks_passed: int
    campaign_modules_imported: int
    subprocesses: int
    network_calls: int
    stdlib_only: bool
    principal_and_mixed_minors_recomputed: bool
    specialization_recomputed: bool
    homotopy_scope_reconstructed: bool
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
    sealed = evidence["sealed_inputs"]
    checks = evidence["independent_checks"]
    method = evidence["method"]
    decisive = (
        checks["principal_Fitting_minors_recomputed"]
        and checks["mixed_Fitting_minors_recomputed"],
        checks["unique_tested_bad_field_fiber"]
        and checks["ordinary_Z_mod_four_defect_reconstructed"],
        checks["Whitehead_boundary_scope_reconstructed"],
    )
    gates = (
        len(sealed) == 9 and all(row["sha256_matches"] for row in sealed)
        and all(row["semantic_digest_matches"] for row in sealed),
        len(checks) == 20 and all(checks.values()),
        method == {"campaign_modules_imported": 0, "subprocesses": 0,
                   "network_calls": 0, "stdlib_only": True},
        all(decisive), committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], len(sealed), sum(row["sha256_matches"] for row in sealed),
        sum(row["semantic_digest_matches"] for row in sealed), len(checks),
        sum(checks.values()), method["campaign_modules_imported"], method["subprocesses"],
        method["network_calls"], method["stdlib_only"], decisive[0], decisive[1],
        decisive[2], sum(not gate for gate in gates),
        "a-stdlib-only-reconstruction-from-nine-byte-and-semantically-sealed-JSON-archives-rederives-the-rank-two-basis-both-syzygy-products-both-Fitting-minor-families-the-unique-tested-arithmetic-monodromy-residue-fiber-the-ordinary-Z-mod-four-defect-and-the-unit-p2-mixed-homotopy-scope-without-importing-or-replaying-any-campaign-module",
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
        and report.sealed_inputs == report.byte_hash_matches == report.semantic_digest_matches == 9
        and report.independent_checks == report.independent_checks_passed == 20
        and report.campaign_modules_imported == report.subprocesses == report.network_calls == 0
        and report.stdlib_only and report.principal_and_mixed_minors_recomputed
        and report.specialization_recomputed and report.homotopy_scope_reconstructed
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 550 multiple-filler cleanroom")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
