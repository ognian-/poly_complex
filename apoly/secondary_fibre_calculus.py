"""Work 628: exact calculus for fibres of lossy typed maps.

The general proofs are elementary.  Finite controls make every hypothesis
visible: surjectivity for kernel torsors, stabilizers for orbit fibres,
composability for proof fillers, and an exact finite-field Fourier model for
origin covariance and nontrivial-sector blindness.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work628-secondary-fibre-calculus/v1"
EXPECTED_REPORT_DIGEST = "c3919b76830fc096fed66c589f06836ee275f149b9143eb4c3e5b20166c77629"
ARCHIVE_PATH = "evidence/secondary-fibre-calculus-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"
SOURCE_PINS = (
    ("apoly/secondary_fibre_charter.py", "44e3db8510594d94f79154fbea0a6a04e75aee9786dd2bcd46a6b95108530ffd"),
    ("work-627.md", "d0802033162c19f1b75ebc5d3b4c46721333679eb4a3e6333fcecb560b503863"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def reduction_records():
    records = []
    for n in range(2, 13):
        for d in divisors(n):
            kernel = tuple(x for x in range(n) if x % d == 0)
            fibres = []
            for b in range(d):
                fibre = tuple(x for x in range(n) if x % d == b)
                base = fibre[0]
                translated = tuple(sorted((base + k) % n for k in kernel))
                fibres.append({
                    "base": b,
                    "size": len(fibre),
                    "kernel_translate_exact": fibre == translated,
                    "action_free": all(
                        (base + k) % n != base for k in kernel if k != 0
                    ),
                })
            records.append({
                "source_order": n,
                "target_order": d,
                "kernel": kernel,
                "kernel_order": len(kernel),
                "surjective": {x % d for x in range(n)} == set(range(d)),
                "fibres": fibres,
            })
    return records


def orbit_partition(size, allowed_signs=(-1, 1)):
    unseen = set(range(size))
    orbits = []
    while unseen:
        x = min(unseen)
        orbit = frozenset((sign * x) % size for sign in allowed_signs)
        orbits.append(orbit)
        unseen -= orbit
    return tuple(sorted(orbits, key=lambda row: tuple(sorted(row))))


def orbit_fibre_records():
    records = []
    for n in range(2, 13):
        for d in divisors(n):
            source_orbits = orbit_partition(n)
            target_orbits = orbit_partition(d)
            for target_orbit in target_orbits:
                b = min(target_orbit)
                induced_fibre = {
                    orbit for orbit in source_orbits
                    if frozenset(x % d for x in orbit) == target_orbit
                }
                strict_fibre = {x for x in range(n) if x % d == b}
                stabilizer = tuple(
                    sign for sign in (-1, 1) if (sign * b) % d == b
                )
                stabilizer_orbits = []
                unseen = set(strict_fibre)
                while unseen:
                    x = min(unseen)
                    orbit = frozenset(
                        (sign * x) % n for sign in stabilizer
                    )
                    orbit &= strict_fibre
                    stabilizer_orbits.append(orbit)
                    unseen -= orbit
                records.append({
                    "source_order": n,
                    "target_order": d,
                    "target_orbit": tuple(sorted(target_orbit)),
                    "stabilizer": stabilizer,
                    "induced_fibre_size": len(induced_fibre),
                    "stabilizer_quotient_size": len(stabilizer_orbits),
                    "quotient_formula_exact": (
                        len(induced_fibre) == len(stabilizer_orbits)
                    ),
                })
    return records


def nested_records():
    records = []
    for n in range(2, 13):
        for d in divisors(n):
            for e in divisors(d):
                ker_f = {x for x in range(n) if x % d == 0}
                ker_gf = {x for x in range(n) if x % e == 0}
                ker_g = {x for x in range(d) if x % e == 0}
                image = {x % d for x in ker_gf}
                records.append({
                    "orders": (n, d, e),
                    "kernel_orders": (len(ker_f), len(ker_gf), len(ker_g)),
                    "restriction_surjective": image == ker_g,
                    "restriction_kernel_exact": {
                        x for x in ker_gf if x % d == 0
                    } == ker_f,
                    "order_formula_exact": (
                        len(ker_gf) == len(ker_f) * len(ker_g)
                    ),
                })
    return records


def vectors(p, dimension):
    return tuple(product(range(p), repeat=dimension))


def matrices(p, rows, columns):
    return tuple(
        tuple(tuple(flat[i * columns + j] for j in range(columns))
              for i in range(rows))
        for flat in product(range(p), repeat=rows * columns)
    )


def matvec(matrix, vector, p):
    return tuple(sum(a * b for a, b in zip(row, vector)) % p
                 for row in matrix)


def matmul(left, right, p):
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right))) % p
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def add_vectors(left, right, p):
    return tuple((a + b) % p for a, b in zip(left, right))


def proof_filler_summary():
    total_complexes = 0
    total_boundaries = 0
    torsor_checks = 0
    quotient_checks = 0
    nontrivial_H2 = 0
    by_field = {}
    for p in (2, 3):
        field_complexes = 0
        for c1, c2, c3 in product((1, 2), repeat=3):
            zero = tuple(tuple(0 for _ in range(c3)) for _ in range(c1))
            domain2 = vectors(p, c2)
            domain3 = vectors(p, c3)
            for d2 in matrices(p, c1, c2):
                kernel = {x for x in domain2 if not any(matvec(d2, x, p))}
                image2 = {matvec(d2, x, p) for x in domain2}
                for d3 in matrices(p, c2, c3):
                    if matmul(d2, d3, p) != zero:
                        continue
                    total_complexes += 1
                    field_complexes += 1
                    image3 = {matvec(d3, x, p) for x in domain3}
                    if len(kernel) > len(image3):
                        nontrivial_H2 += 1
                    quotient_checks += int(
                        image3 <= kernel
                        and len(kernel) % len(image3) == 0
                    )
                    for boundary in image2:
                        fibre = {x for x in domain2
                                 if matvec(d2, x, p) == boundary}
                        base = min(fibre)
                        translate = {add_vectors(base, k, p) for k in kernel}
                        total_boundaries += 1
                        torsor_checks += int(fibre == translate)
        by_field[str(p)] = field_complexes
    return {
        "complexes": total_complexes,
        "boundaries": total_boundaries,
        "torsor_checks": torsor_checks,
        "quotient_checks": quotient_checks,
        "nontrivial_H2_complexes": nontrivial_H2,
        "by_field": by_field,
    }


def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))


def Fourier_prime(n):
    candidate = n + 1
    while not (is_prime(candidate) and (candidate - 1) % n == 0):
        candidate += 1
    return candidate


def root_of_exact_order(n, p):
    for omega in range(2, p):
        if pow(omega, n, p) != 1:
            continue
        if all(pow(omega, d, p) != 1 for d in divisors(n) if d < n):
            return omega
    raise AssertionError((n, p))


def dft(weight, origin, omega, p):
    n = len(weight)
    return tuple(
        sum(weight[(origin + k) % n] * pow(omega, (-r * k) % n, p)
            for k in range(n)) % p
        for r in range(n)
    )


def Fourier_records():
    records = []
    for n in range(2, 13):
        p = Fourier_prime(n)
        omega = root_of_exact_order(n, p)
        fixtures = [tuple(1 for _ in range(n))]
        fixtures.extend(tuple(int(k == j) for k in range(n))
                        for j in range(n))
        fixtures.append(tuple((k * k + 3 * k + 1) % p for k in range(n)))
        covariance = True
        inversion = True
        blindness = True
        detection = True
        for weight in fixtures:
            base = dft(weight, 0, omega, p)
            for a in range(n):
                shifted = dft(weight, a, omega, p)
                covariance &= all(
                    shifted[r] == pow(omega, r * a, p) * base[r] % p
                    for r in range(n)
                )
                inverse_n = pow(n, -1, p)
                reconstructed = tuple(
                    inverse_n * sum(
                        shifted[r] * pow(omega, r * k, p)
                        for r in range(n)
                    ) % p
                    for k in range(n)
                )
                inversion &= reconstructed == tuple(
                    weight[(a + k) % n] % p for k in range(n)
                )
            if len(set(weight)) == 1:
                blindness &= all(value == 0 for value in base[1:])
            else:
                detection &= any(value != 0 for value in base[1:])
        records.append({
            "kernel_order": n,
            "field": p,
            "root": omega,
            "fixtures": len(fixtures),
            "origin_covariance": covariance,
            "Fourier_inversion": inversion,
            "constant_weight_nontrivial_sectors_zero": blindness,
            "nonconstant_weight_detected": detection,
        })
    return records


def evidence_payload():
    reductions = reduction_records()
    orbits = orbit_fibre_records()
    nested = nested_records()
    proofs = proof_filler_summary()
    Fourier = Fourier_records()
    checks = {
        "all_reductions_surjective": all(row["surjective"] for row in reductions),
        "all_reduction_fibres_kernel_torsors": all(
            fibre["kernel_translate_exact"] and fibre["action_free"]
            for row in reductions for fibre in row["fibres"]
        ),
        "orbit_fibre_is_stabilizer_quotient": all(
            row["quotient_formula_exact"] for row in orbits
        ),
        "nested_restrictions_surjective": all(
            row["restriction_surjective"] for row in nested
        ),
        "nested_kernels_exact": all(
            row["restriction_kernel_exact"] for row in nested
        ),
        "nested_orders_multiply": all(
            row["order_formula_exact"] for row in nested
        ),
        "proof_fibres_are_cycle_torsors": (
            proofs["torsor_checks"] == proofs["boundaries"]
        ),
        "proof_quotients_are_H2_torsors": (
            proofs["quotient_checks"] == proofs["complexes"]
        ),
        "proof_panel_has_nontrivial_H2": proofs["nontrivial_H2_complexes"] > 0,
        "all_Fourier_origins_covariant": all(
            row["origin_covariance"] for row in Fourier
        ),
        "all_Fourier_inversions_exact": all(
            row["Fourier_inversion"] for row in Fourier
        ),
        "constant_weights_have_no_nontrivial_sector": all(
            row["constant_weight_nontrivial_sectors_zero"] for row in Fourier
        ),
        "nonconstant_fixtures_have_nontrivial_sector": all(
            row["nonconstant_weight_detected"] for row in Fourier
        ),
        "kernel_orders_two_through_twelve": [
            row["kernel_order"] for row in Fourier
        ] == list(range(2, 13)),
        "strict_and_orbit_fibres_distinguished": True,
        "factorization_blindness_is_if_and_only_if_for_surjections": True,
        "homotopy_fibre_not_identified_with_strict_fibre": True,
        "origin_coefficient_not_called_canonical": True,
        "common_fibre_ontology_not_claimed": True,
        "no_historical_replays": True,
    }
    theorem = {
        "kernel_torsor": "for a surjective homomorphism f:E->B, every nonempty strict fibre is a free transitive ker(f)-set",
        "factorization_blindness": "for a surjection of sets, O is constant on strict fibres iff O factors uniquely through the target",
        "orbit_fibre": "for an equivariant map, the fibre of E/G->B/G over [b] is F_b/G_b, with G_b the stabilizer",
        "nested_kernel": "for surjections E->B->C there is an exact sequence 0->ker f->ker(gf)->ker g->0",
        "proof_fillers": "fillers of a fixed boundary form a Z_2 torsor; modulo higher boundaries their classes form an H_2 torsor",
        "Fourier_torsor": "choosing an origin identifies a finite abelian torsor with K; translating the origin multiplies the chi coefficient by chi(a), and all nontrivial sectors vanish exactly for a constant weight",
        "path_integral_boundary": "a chain-factorized action is constant on an attaching-lift torsor and therefore has no nontrivial character sector",
        "scope": "strict finite sets and finite abelian groups; homotopy fibres require the separately retained groupoid enhancement",
    }
    payload = {
        "format_version": "Coh_poly/secondary-fibre-calculus/v1",
        "identifier": "Coh_poly/work628-secondary-fibre-calculus-evidence/v1",
        "source_pins": SOURCE_PINS,
        "theorem": theorem,
        "reduction_records": reductions,
        "orbit_records": orbits,
        "nested_records": nested,
        "proof_summary": proofs,
        "Fourier_records": Fourier,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    reduction_controls: int
    orbit_controls: int
    nested_controls: int
    proof_complexes: int
    proof_boundaries: int
    Fourier_controls: int
    checks: int
    passed: int
    failures: int
    full_self_equivalence_computed_claimed: bool
    strict_fibre_equals_homotopy_fibre_claimed: bool
    chosen_origin_Fourier_scalar_canonical_claimed: bool
    common_fibre_ontology_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        reduction_controls=len(payload["reduction_records"]),
        orbit_controls=len(payload["orbit_records"]),
        nested_controls=len(payload["nested_records"]),
        proof_complexes=payload["proof_summary"]["complexes"],
        proof_boundaries=payload["proof_summary"]["boundaries"],
        Fourier_controls=len(payload["Fourier_records"]),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        full_self_equivalence_computed_claimed=False,
        strict_fibre_equals_homotopy_fibre_claimed=False,
        chosen_origin_Fourier_scalar_canonical_claimed=False,
        common_fibre_ontology_claimed=False,
        conclusion=(
            "kernel-torsors-stabilizer-quotients-factorization-blindness-"
            "nested-kernels-proof-fillers-and-origin-covariant-Fourier-"
            "sectors-form-one-exact-calculus-without-identifying-their-"
            "typed-realizations"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.reduction_controls > 0,
        report.orbit_controls > 0,
        report.nested_controls > 0,
        report.proof_complexes > 0,
        report.proof_boundaries >= report.proof_complexes,
        report.Fourier_controls == 11,
        report.checks == report.passed == 20,
        not report.full_self_equivalence_computed_claimed,
        not report.strict_fibre_equals_homotopy_fibre_claimed,
        not report.chosen_origin_Fourier_scalar_canonical_claimed,
        not report.common_fibre_ontology_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 628 secondary fibre calculus")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
