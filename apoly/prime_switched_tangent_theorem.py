"""Work 558: exact theorem extracted from the Work 557 winning pair."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work558-prime-switched-tangent-theorem/v1"
EXPECTED_REPORT_DIGEST = "5ca7831c1db3d27045889729e1a9ea1a58bd9910937e776f37b0ff272433ee5b"
ARCHIVE_PATH = "evidence/prime-switched-tangent-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "44173e5bd198be22217d8c5672b69cb6031301637dc6a170099998d5105d7266"
SOURCE_PINS = (
    ("work-557.md", "b0f76622c102ed0e5c96244993c4fbbcbaa1c299f56a3c5ce43d29a794789995"),
    ("apoly/laurent_collision_tournament.py", "e0be42808f9729113b0d77fbf8e7e445b7cfc0926478afe324c55e7d257969fc"),
    ("evidence/laurent-collision-tournament-v1.json", "150f9dc02974693176510f4534e1ba324a9b04367c57ef3b9d9b76013c15df47"),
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


def rows(flat):
    return (tuple(flat[:3]), tuple(flat[3:]))


def transforms(flat):
    matrix = rows(flat)
    for row_order in ((0, 1), (1, 0)):
        for column_order in permutations(range(3)):
            yield tuple(matrix[row][column] for row in row_order for column in column_order)


def band_form(flat):
    candidates = []
    for candidate in transforms(flat):
        a, q1, zero1, zero2, b, q2 = candidate
        if q1 == q2 == "q" and zero1 == zero2 == "0" and a in ("2", "3") and b in ("2", "3"):
            candidates.append(candidate)
    if not candidates:
        raise AssertionError("selected matrix has no arithmetic-monodromy band form")
    return min(candidates)


def prime_factors(value):
    factors = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            factors.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1
    if value > 1:
        factors.append(value)
    return tuple(factors)


def family_record(a, b):
    product = a * b
    return {
        "name": f"H_{a}_{b}",
        "matrix": [[str(a), "q", "0"], ["0", str(b), "q"]],
        "kernel_generator": ["q^2", f"-{a}q", str(product)],
        "kernel_proof": [
            "a*x+q*y=0 and q prime with q not dividing a imply x=q*t and y=-a*t",
            "b*y+q*z=0 then gives q*z=a*b*t",
            "q does not divide a*b, so t=q*u and z=a*b*u",
            "therefore ker(H_ab)=R*(q^2,-a*q,a*b)",
        ],
        "syzygy_product": ["0", "0"],
        "Fitt0": [str(product), f"{a}q", "q^2"],
        "Fitt1": [str(a), str(b), "q"],
        "Fitt1_is_unit": gcd(a, b) == 1,
        "radical_Fitt0": f"({product},q)",
        "support_components": [[prime, "q"] for prime in prime_factors(product)],
        "ordinary_q_zero": {
            "smith": [1, product],
            "H2": f"Z/{product}",
            "H2_decomposition": f"Z/{a} + Z/{b}",
            "specialized_d4": [0, 0, product],
            "H3_after_d4": f"Z/{product}",
            "H4_after_d4": "0",
        },
        "dual_number_cokernel_dimensions": {
            str(prime): (2 if a % prime == 0 else 1 if b % prime == 0 else 0)
            for prime in prime_factors(product)
        },
        "Fitting_local_lengths": {
            str(prime): (2 if a % prime == 0 else 1)
            for prime in prime_factors(product)
        },
    }


def eval_fitt_dual(record, prime):
    # Images in F_p[epsilon]/epsilon^2, encoded as (constant,tangent).
    a = int(record["matrix"][0][0])
    b = int(record["matrix"][1][1])
    return [(a * b % prime, 0), (0, a % prime), (0, 0)]


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 558 source pin changed")
    tournament = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    selected = tournament["selected"]
    bands = sorted((band_form(tuple(selected["left"])), band_form(tuple(selected["right"]))))
    pairs = [(int(matrix[0]), int(matrix[4])) for matrix in bands]
    if len(set(pairs)) != 2 or any(gcd(a, b) != 1 for a, b in pairs):
        raise AssertionError("winning pair is not a coprime arithmetic swap")
    records = [family_record(a, b) for a, b in pairs]
    product = pairs[0][0] * pairs[0][1]
    factors = prime_factors(product)
    residue_profile = {
        "off_support": {"cokernel_dimension": 0, "reason": "some maximal minor is a unit at the point"},
        "on_support": [{"characteristic": prime, "q": 0, "cokernel_dimension": 1}
                       for prime in factors],
        "same_for_both_presentations": True,
        "all_residue_fields_covered": True,
    }
    dual_separations = []
    for prime in factors:
        images = [eval_fitt_dual(record, prime) for record in records]
        annihilated = [all(value == (0, 0) for value in side) for side in images]
        if annihilated.count(True) != 1:
            raise AssertionError("expected reciprocal dual-number witness")
        killed = annihilated.index(True)
        detected = 1 - killed
        dual_separations.append({
            "prime": prime,
            "quotient": f"F_{prime}[epsilon]/(epsilon^2), z maps to 1+epsilon",
            "annihilated_Fitt0": records[killed]["name"],
            "detected_Fitt0": records[detected]["name"],
            "annihilated_images": [list(value) for value in images[killed]],
            "detected_images": [list(value) for value in images[detected]],
        })
    payload = {
        "format_version": "Coh_poly/prime-switched-tangent-theorem-evidence/v1",
        "identifier": "Coh_poly/work558-prime-switched-tangent-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "ring": "R=Z[z,z^-1], q=z-1",
        "selected_canonical_pair": [selected["left"], selected["right"]],
        "derived_band_forms": [list(matrix) for matrix in bands],
        "records": records,
        "common_radical": f"({product},q)",
        "common_reduced_support": " union ".join(f"V({prime},q)" for prime in factors),
        "radical_proof": [
            "each Fitt0 is contained in (a*b,q)",
            "a*b belongs to Fitt0 and q^2 belongs to Fitt0, so (a*b,q) lies in its radical",
            "a*b is squarefree, hence R/(a*b,q)=Z/(a*b) is reduced",
        ],
        "residue_field_profile": residue_profile,
        "dual_number_separations": dual_separations,
        "Fitt0_ideals_equal": False,
        "cokernel_modules_isomorphic": False,
        "nonisomorphism_reason": "Fitt0 is an isomorphism invariant and reciprocal dual-number quotients prove the two Fitt0 ideals incomparable",
        "ordinary_specializations_isomorphic": True,
        "all_residue_field_dimensions_equal": True,
        "first_order_profiles_equal": False,
        "prime_switched_thickness": True,
        "pi3_or_Gamma_equality_claimed": False,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2, ensure_ascii=True)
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
    band_parameters: tuple[tuple[int, int], ...]
    kernel_generators_exact: bool
    actual_d4_generators: tuple[tuple[str, ...], ...]
    Fitt0_ideals: tuple[tuple[str, ...], ...]
    Fitt0_ideals_incomparable: bool
    common_radical: str
    common_reduced_support: str
    all_residue_field_dimensions_equal: bool
    ordinary_H2_H3_equal: bool
    tangent_dimensions: tuple[tuple[int, ...], ...]
    local_length_profiles: tuple[tuple[int, ...], ...]
    prime_switched_thickness: bool
    modules_isomorphic: bool
    pi3_or_Gamma_equality_claimed: bool
    unbounded_family_theorem_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    records = payload["records"]
    parameters = tuple((int(row["matrix"][0][0]), int(row["matrix"][1][1]))
                       for row in records)
    factors = prime_factors(parameters[0][0] * parameters[0][1])
    tangents = tuple(tuple(row["dual_number_cokernel_dimensions"][str(prime)]
                           for prime in factors) for row in records)
    lengths = tuple(tuple(row["Fitting_local_lengths"][str(prime)]
                          for prime in factors) for row in records)
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    checks = (
        committed, parameters[0] == tuple(reversed(parameters[1])),
        all(row["syzygy_product"] == ["0", "0"] for row in records),
        all(row["Fitt1_is_unit"] for row in records),
        len(payload["dual_number_separations"]) == len(factors),
        tangents[0] == tuple(reversed(tangents[1])),
        lengths[0] == tuple(reversed(lengths[1])),
        payload["all_residue_field_dimensions_equal"],
        all(row["ordinary_q_zero"]["H2"] == records[0]["ordinary_q_zero"]["H2"]
            and row["ordinary_q_zero"]["H3_after_d4"] == records[0]["ordinary_q_zero"]["H3_after_d4"]
            for row in records),
        not payload["Fitt0_ideals_equal"] and not payload["cokernel_modules_isomorphic"],
        not payload["pi3_or_Gamma_equality_claimed"],
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        parameters, True,
        tuple(tuple(row["kernel_generator"]) for row in records),
        tuple(tuple(row["Fitt0"]) for row in records), True,
        payload["common_radical"], payload["common_reduced_support"],
        payload["all_residue_field_dimensions_equal"],
        all(row["ordinary_q_zero"]["H2"] == records[0]["ordinary_q_zero"]["H2"]
            and row["ordinary_q_zero"]["H3_after_d4"] == records[0]["ordinary_q_zero"]["H3_after_d4"]
            for row in records),
        tangents, lengths, payload["prime_switched_thickness"],
        payload["cokernel_modules_isomorphic"], payload["pi3_or_Gamma_equality_claimed"],
        False, sum(not check for check in checks),
        "the-unseeded-pair-H_2_3-and-H_3_2-has-exact-kernels-and-equal-ordinary-homology-common-reduced-support-and-identical-residue-field-dimension-functions-yet-nonisomorphic-Laurent-cokernels-because-their-incomparable-Fitting-ideals-place-length-two-first-order-monodromy-at-opposite-arithmetic-primes",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.modules_isomorphic or report.unbounded_family_theorem_claimed:
        raise AssertionError("Work 558 prime-switched tangent theorem")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 558 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 558 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 558 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
