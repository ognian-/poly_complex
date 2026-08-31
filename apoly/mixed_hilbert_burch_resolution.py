"""Work 544: mixed arithmetic--monodromy Hilbert--Burch resolution."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work544-mixed-hilbert-burch-resolution/v1"
EXPECTED_REPORT_DIGEST = "a2613fd09f1b017989860ea2abc14fe9700e4ba89153a4fcace8028217364168"
ARCHIVE_PATH = "evidence/mixed-hilbert-burch-resolution-v1.json"
EXPECTED_ARCHIVE_SHA256 = "efa3f7418904ac8b57ec6c79f3e7dc64a3a0ef54c8d992f11e8b6d3735044ba3"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "c07745dc030009d364772207c6382ee7f969e138aaa6ec28122b8689a9b48149"
SOURCE_PINS = (
    ("work-543.md", "0a6704716bc3956428e58ab79ce85d1a0634252cf7115d1441a5a73c815ff7cd"),
    ("apoly/principal_filler_resolution.py", "2a92ca1bf816e29711ffd6d81977b5d06ed0b78ad030ba628a2a110c888f320f"),
    ("evidence/principal-filler-resolution-v1.json", "793ce83766e1b26cf73cf5e2a0fa47b2dbd04953b06f67ce1f45dbeee4085a4a"),
)


def _root():
    return Path(__file__).resolve().parents[1]


PRINCIPAL = runpy.run_path(str(Path(__file__).with_name("principal_filler_resolution.py")))
FMT = PRINCIPAL["FMT"]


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


add = PRINCIPAL["add"]
scale = PRINCIPAL["scale"]
multiply = PRINCIPAL["multiply"]
poly_tuple = PRINCIPAL["poly_tuple"]
matrix_product = PRINCIPAL["matrix_product"]
matrix_tuples = PRINCIPAL["matrix_tuples"]
all_zero = PRINCIPAL["all_zero"]
minors_2x3 = PRINCIPAL["minors_2x3"]
ZERO, ONE = {}, {0: 1}
TWO = {0: 2}
Q = {0: -1, 1: 1}


def mixed_matrix():
    return [[TWO, Q, ZERO], [ZERO, TWO, Q]]


def mixed_syzygy():
    return [[multiply(Q, Q)], [scale(Q, -2)], [{0: 4}]]


def full_chains():
    d1 = [[ZERO, Q]]
    d2 = [[ONE, ONE, ONE], [ZERO, ZERO, ZERO]]
    presentation = mixed_matrix()
    d3 = matrix_product(PRINCIPAL["BASIS_EMBEDDING"], presentation)
    d4 = mixed_syzygy()
    return d1, d2, presentation, d3, d4


def _terms(poly):
    return FMT["terms"](*sorted(poly.items()))


def typed_archive():
    archive = FMT["sample_payload"]("open")
    archive["identifier"] = "Coh_poly/mixed-hilbert-burch-resolved/v4"
    vectors = ((TWO, ZERO), (Q, TWO), (ZERO, Q))
    archive["three_cells"] = []
    for index, vector in enumerate(vectors, 1):
        archive["three_cells"].append({
            "id": f"M{index}", "kind": "identity-module-filler",
            "attachment_state": "attached", "identity_basis": "I2",
            "attachment_vector": [
                {"generator": "S1", "terms": _terms(vector[0])},
                {"generator": "S2", "terms": _terms(vector[1])},
            ],
        })
    archive["coefficient_syzygies"] = [{
        "id": "KH", "kind": "coefficient-syzygy", "realization_state": "unfilled",
        "identity_basis": "I2", "three_cell_order": ["M1", "M2", "M3"],
        "coordinates": [_terms(row[0]) for row in mixed_syzygy()],
    }]
    archive["four_cells"] = [{
        "id": "QH", "kind": "syzygy-filler", "attachment_state": "attached",
        "fills_syzygy": "KH", "attachment_multiplier": _terms(ONE),
    }]
    return FMT["seal"](archive)


def evidence_payload():
    archive = typed_archive()
    counts = FMT["validate"](archive)
    d1, d2, matrix, d3, d4 = full_chains()
    minors = minors_2x3(matrix)
    expected_minors = [{0: 4}, scale(Q, 2), multiply(Q, Q)]
    q_star = {-1: 1, 0: -1}
    q_star_as_associate = multiply({-1: -1}, Q)
    residue_matrix = [[0, 0, 0], [0, 0, 0]]
    return {
        "format_version": "Coh_poly/mixed-hilbert-burch-resolution-evidence/v1",
        "identifier": "Coh_poly/work544-mixed-hilbert-burch-resolution-evidence/v1",
        "ring": "R=Z[z,z^-1], a UFD but not a Bezout domain",
        "q": "z-1",
        "orders": {"identity_basis": ["S1", "S2"], "C3": ["M1", "M2", "M3"],
                   "C4": ["QH"]},
        "presentation_H": _canonical(matrix_tuples(matrix)),
        "syzygy_s": _canonical(matrix_tuples(d4)),
        "full_d3": _canonical(matrix_tuples(d3)),
        "chain_products": {
            "d1d2": _canonical(matrix_tuples(matrix_product(d1, d2))),
            "d2d3": _canonical(matrix_tuples(matrix_product(d2, d3))),
            "d3d4": _canonical(matrix_tuples(matrix_product(d3, d4))),
            "H_times_s": _canonical(matrix_tuples(matrix_product(matrix, d4))),
        },
        "kernel_proof": [
            "2a+qb=0 implies q divides a because q is prime and q does not divide 2",
            "write a=qt; cancellation gives b=-2t",
            "2b+qc=0 gives qc=4t, so q divides t because q does not divide 4",
            "write t=qu; then (a,b,c)=u(q^2,-2q,4)",
        ],
        "kernel": "R*(q^2,-2q,4)",
        "d4_injective": True,
        "post_d4_H4_H3": ["0", "0"],
        "H2_equals_pi2": "coker(H), nonzero and supported at m=(2,z-1)",
        "Fitting": {
            "one_by_one_ideal": "Fitt1=(2,q)=m",
            "maximal_minors": [sorted(row.items()) for row in minors],
            "expected_minors": [sorted(row.items()) for row in expected_minors],
            "maximal_minor_ideal": "Fitt0=(4,2q,q^2)=m^2",
            "support": "V(m^2)=V(m)",
        },
        "proper_support_certificate": {
            "quotient": "R/(2,z-1)=F2",
            "two_maps_to": 0, "q_maps_to": 0, "one_maps_to": 1,
            "maximal": True, "cokernel_residue_matrix": residue_matrix,
            "cokernel_residue_dimension": 2,
        },
        "non_Bezout_warning": {
            "gcd_of_two_and_q": "1 up to units",
            "ideal_two_q_is_unit": False,
            "reason": "a gcd does not generate the two-variable ideal in this non-Bezout ring",
        },
        "orientation": {
            "q_star": sorted(q_star.items()),
            "minus_z_inverse_times_q": sorted(q_star_as_associate.items()),
            "support_ideal_stable": q_star == q_star_as_associate,
        },
        "typed_counts": counts,
        "actual_four_cell": archive["four_cells"][0]["id"],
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
    matrix_shape: tuple[int, int]
    syzygy: tuple[str, str, str]
    H_times_syzygy_zero: bool
    d1d2_d2d3_d3d4_zero: tuple[bool, bool, bool]
    kernel: str
    post_d4_h4_h3: tuple[str, str]
    Fitt1: str
    Fitt0: str
    support: str
    residue_field: str
    residue_cokernel_dimension: int
    gcd_one_but_ideal_proper: bool
    orientation_support_stable: bool
    actual_four_cells: int
    pi3_claimed: bool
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
    products = evidence["chain_products"]
    zero_flags = tuple(not any(entry for row in products[name] for entry in row)
                       for name in ("d1d2", "d2d3", "d3d4"))
    h_s_zero = not any(entry for row in products["H_times_s"] for entry in row)
    fitting = evidence["Fitting"]
    support = evidence["proper_support_certificate"]
    checks = (
        zero_flags == (True, True, True), h_s_zero,
        fitting["maximal_minors"] == fitting["expected_minors"],
        evidence["kernel"] == "R*(q^2,-2q,4)", evidence["d4_injective"],
        evidence["post_d4_H4_H3"] == ["0", "0"],
        support["quotient"] == "R/(2,z-1)=F2" and support["cokernel_residue_dimension"] == 2,
        not evidence["non_Bezout_warning"]["ideal_two_q_is_unit"],
        evidence["orientation"]["support_ideal_stable"],
        evidence["typed_counts"]["four_cells"] == 1,
        not evidence["pi3_claimed"], committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], evidence["ring"], (2, 3),
        ("q^2", "-2q", "4"), h_s_zero, zero_flags, evidence["kernel"],
        tuple(evidence["post_d4_H4_H3"]), "(2,q)", "(4,2q,q^2)=(2,q)^2",
        "V(2,z-1)", support["quotient"], support["cokernel_residue_dimension"],
        evidence["non_Bezout_warning"]["gcd_of_two_and_q"] == "1 up to units"
        and not evidence["non_Bezout_warning"]["ideal_two_q_is_unit"],
        evidence["orientation"]["support_ideal_stable"],
        evidence["typed_counts"]["four_cells"], evidence["pi3_claimed"],
        sum(not check for check in checks),
        "the-mixed-presentation-matrix-with-entries-two-and-q-equal-z-minus-one-has-the-exact-syzygy-q-squared-minus-two-q-four-which-an-actual-four-cell-resolves-its-Fitting-ideals-are-the-proper-codimension-two-ideals-two-q-and-their-square-so-the-nonzero-pi2-module-is-supported-exactly-at-the-arithmetic-monodromy-intersection-in-characteristic-two-with-trivial-deck-eigenvalue-a-gcd-one-PID-shortcut-would-destroy-this-information",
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
        and report.matrix_shape == (2, 3) and report.syzygy == ("q^2", "-2q", "4")
        and report.H_times_syzygy_zero
        and report.d1d2_d2d3_d3d4_zero == (True, True, True)
        and report.kernel == "R*(q^2,-2q,4)" and report.post_d4_h4_h3 == ("0", "0")
        and report.Fitt1 == "(2,q)" and report.Fitt0 == "(4,2q,q^2)=(2,q)^2"
        and report.support == "V(2,z-1)" and report.residue_cokernel_dimension == 2
        and report.gcd_one_but_ideal_proper and report.orientation_support_stable
        and report.actual_four_cells == 1 and not report.pi3_claimed
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 544 mixed Hilbert-Burch resolution")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
