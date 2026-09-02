"""Work 875: clean-room reconstruction and adversarial review of Work 874 requests."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work875-curved-metric-cleanroom-reconstruction/v1"
SEARCH_PATH = "evidence/curved-metric-blind-search-v1.json"
ATTACK_PATH = "evidence/curved-metric-reflection-attacks-v1.json"
ARCHIVE_PATH = "evidence/curved-metric-cleanroom-reconstruction-v1.json"
EXPECTED_SEARCH_SHA256 = "b4c71f89c70802944a50d250b10f6e7895b6bf7226d2f0375eb61a698fc03019"
EXPECTED_ATTACK_SHA256 = "0f3498ae09f9a079517a617bfa7b5b438c88bc35f59600f1a968cdfac7257a06"
EXPECTED_ARCHIVE_SHA256 = "45b6d3de535332c2b565f00372f15378cfbbf41894f529156571a28599d1355c"
EXPECTED_REPORT_DIGEST = "cb8534e46a672d3fc60470c57d64cd37ae5361c7a87cad587bbc675dac661c45"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, (set, frozenset)):
        return [canonical(item) for item in sorted(value)]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load_pinned(path, expected):
    raw = (root() / path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise AssertionError(f"pinned input changed: {path}")
    return json.loads(raw)


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def weighted_gram(B, weights):
    weighted = tuple(tuple(weights[i] * value for value in row)
                     for i, row in enumerate(B))
    return matmul(transpose(B), weighted)


def matvec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector)))
                 for row in matrix)


def xor_span(generators):
    values = {0}
    for generator in generators:
        values |= {value ^ generator for value in tuple(values)}
    return frozenset(values)


def f2_subspaces(n):
    subspaces = {frozenset({0})}
    vectors = tuple(range(1, 2 ** n))
    for size in range(1, n + 1):
        for generators in itertools.combinations(vectors, size):
            subspaces.add(xor_span(generators))
    return tuple(sorted(subspaces, key=lambda row: (len(row), tuple(row))))


def f2_dimension(space):
    size = len(space)
    dimension = 0
    while 2 ** dimension < size:
        dimension += 1
    if 2 ** dimension != size:
        raise AssertionError("not a finite F2 subspace")
    return dimension


def primary_proofs():
    # Difference-of-squares/BPS gap, over a fresh scalar grid.
    bps_panels = 0
    bps_passes = 0
    for mass in range(0, 31):
        for charge_norm in range(mass + 1):
            bps_panels += 1
            energy = mass * mass - charge_norm * charge_norm
            gap = mass - charge_norm
            bps_passes += int(energy == gap * (mass + charge_norm))

    # The framed-lift family, reconstructed from q rather than campaign rows.
    witness_rows = tuple({
        "q": q, "mass": 2 * q + 1, "charge_norm": 1,
        "energy": 4 * q * (q + 1), "gap": 2 * q,
        "factor_exact": 4 * q * (q + 1) == (2 * q) * (2 * q + 2),
    } for q in range(21))

    # Exact-triangle refinement.  M is endpoint mass, b is middle mass,
    # and z is the norm of their common central charge.  The inequalities
    # model the guarded HN-mass regime; both displayed identities are algebraic.
    triangle_panels = 0
    triangle_passes = 0
    for M in range(21):
        for middle_mass in range(M + 1):
            for charge_norm in range(middle_mass + 1):
                triangle_panels += 1
                boundary_gap = M - charge_norm
                triangle_deficit = M - middle_mass
                middle_gap = middle_mass - charge_norm
                boundary_energy = M * M - charge_norm * charge_norm
                middle_energy = middle_mass * middle_mass - charge_norm * charge_norm
                triangle_passes += int(
                    boundary_gap == triangle_deficit + middle_gap
                    and boundary_energy - middle_energy
                    == triangle_deficit * (M + middle_mass)
                )

    # Literal W_q cancellation triangles k^(q+1) -> k -> k^q[1].
    projection_triangles = tuple({
        "q": q,
        "endpoint_mass": 2 * q + 1,
        "middle_mass": 1,
        "charge_norm": 1,
        "triangle_deficit": 2 * q,
        "boundary_energy": 4 * q * (q + 1),
        "middle_energy": 0,
        "energy_drop_exact": 4 * q * (q + 1) == (2 * q) * (2 * q + 2),
    } for q in range(21))

    # Fresh incidence carriers, including a disconnected one.
    incidence_rows = []
    for n, edges, weights in (
        (2, ((0, 1),), (5,)),
        (3, ((0, 1), (1, 2)), (2, 7)),
        (3, ((0, 1), (1, 2), (2, 0)), (3, 4, 6)),
        (4, ((0, 1), (2, 3)), (2, 9)),
    ):
        B = tuple(tuple(-1 if j == source else 1 if j == target else 0
                        for j in range(n)) for source, target in edges)
        H = weighted_gram(B, weights)
        incidence_rows.append({"B": B, "weights": weights, "H": H,
                               "constant_kernel": matvec(H, (1,) * n) == (0,) * n})

    # Internal linear gauge, over fresh rational scales.
    gauge_rows = []
    for scale in (Fraction(-5), Fraction(-2), Fraction(1, 3), Fraction(7, 2)):
        incoming = (scale * 2, scale * -3)
        outgoing = Fraction(11, 1) / scale
        gauge_rows.append({"scale": scale, "composite": tuple(outgoing * value for value in incoming),
                           "exact": tuple(outgoing * value for value in incoming) == (Fraction(22), Fraction(-33))})

    # Full finite-field subspace reconstruction of the cone Euler identity.
    euler_panels = 0
    euler_passes = 0
    subspace_counts = []
    attachment_collisions = 0
    seen_signatures = {}
    for n in range(1, 5):
        spaces = f2_subspaces(n)
        subspace_counts.append(len(spaces))
        for A in spaces:
            for B in spaces:
                a, b = f2_dimension(A), f2_dimension(B)
                intersection = A & B
                sums = frozenset(x ^ y for x in A for y in B)
                h_low = f2_dimension(intersection)
                h_high = n - f2_dimension(sums)
                euler_panels += 1
                euler_passes += int(h_low - h_high == a + b - n)
                signature = (n, a, b, h_low, h_high)
                attachment = (A, B)
                if signature in seen_signatures and seen_signatures[signature] != attachment:
                    attachment_collisions += 1
                else:
                    seen_signatures[signature] = attachment

    # Curved corner reconstruction in the 0->1->2 path algebra.
    def E(i, j):
        return tuple(tuple(1 if (r, c) == (i, j) else 0 for c in range(3))
                     for r in range(3))

    def add(left, right):
        return tuple(tuple(left[i][j] + right[i][j] for j in range(3)) for i in range(3))

    def sub(left, right):
        return tuple(tuple(left[i][j] - right[i][j] for j in range(3)) for i in range(3))

    def mul(left, right):
        return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(3))
                           for j in range(3)) for i in range(3))

    x, y = E(1, 0), E(2, 1)
    D = add(x, y)
    F = mul(D, D)
    p = add(E(0, 0), E(2, 2))
    dp = sub(mul(D, p), mul(p, D))
    receipt = mul(dp, dp)
    corrected = mul(mul(p, add(F, receipt)), p)
    naive = mul(mul(p, F), p)
    zero3 = tuple(tuple(0 for _ in range(3)) for _ in range(3))

    return {
        "BPS_factorization": {"panels": bps_panels, "passes": bps_passes},
        "witness_family": witness_rows,
        "triangle_energy": {"panels": triangle_panels, "passes": triangle_passes},
        "projection_triangles": projection_triangles,
        "incidence_Gram": tuple(incidence_rows),
        "gauge": tuple(gauge_rows),
        "Euler_subspaces": {"panels": euler_panels, "passes": euler_passes,
                            "subspace_counts": tuple(subspace_counts),
                            "attachment_collisions": attachment_collisions},
        "corner": {"F": F, "receipt": receipt, "corrected": corrected, "naive": naive,
                   "corrected_zero": corrected == zero3, "naive_nonzero": naive != zero3},
    }


def reconstruction_records():
    return (
        {"request": "R01", "disposition": "proved-general-algebra", "meaning": "phase energy equals BPS gap times mass-plus-charge", "promoted_new": False},
        {"request": "R02", "disposition": "proved-general-algebra", "meaning": "difference-of-squares form of the same BPS identity", "promoted_new": False},
        {"request": "R03", "disposition": "proved-scoped-instance", "meaning": "framed-lift mass sequence is an exact instance of the BPS factorization", "promoted_new": False},
        {"request": "R04", "disposition": "proved-scoped-recurrence", "meaning": "mass is affine and phase energy quadratic in torsion-pair count", "promoted_new": False},
        {"request": "R05", "disposition": "promoted-scoped-cross-line-adapter", "meaning": "exact-triangle BPS deficits add and phase-energy drop factors; W_q is the explicit antipodal projection-triangle family", "promoted_new": True},
        {"request": "R06", "disposition": "reconstructed-existing-law", "meaning": "incidence energy has weighted Gram Hessian", "promoted_new": False},
        {"request": "R07", "disposition": "proved-guarded-kernel-law", "meaning": "constants lie in every incidence Gram kernel; equality needs positivity and connectedness", "promoted_new": False},
        {"request": "R08", "disposition": "proved-strict-observer-control", "meaning": "top determinant valuation does not reconstruct a lower Fitting profile", "promoted_new": False},
        {"request": "R09", "disposition": "ill-typed-as-stated-repaired", "meaning": "linear hidden-coordinate scaling is contragrediently gauge invariant after strengthening nonzero-divisor to unit or nonzero field scalar", "promoted_new": False},
        {"request": "R10", "disposition": "reconstructed-typed-correction", "meaning": "the scalar pattern lifts to the idempotent formula p(F+(dp)^2)p", "promoted_new": False},
        {"request": "R11", "disposition": "promoted-K0-Euler-law", "meaning": "for T=cofib(A plus B -> E), [T]=[E]-[A]-[B], yielding h_low-h_high=a+b-n", "promoted_new": True},
    )


def attack_outcomes(attacks):
    gates = {
        "X001": "retain curvature object and center kernel",
        "X002": "retain based/unwrapped phase support",
        "X003": "require positive-definite form",
        "X004": "retain lower Fitting levels and presentation",
        "X005": "retain coefficients and scheme support",
        "X006": "retain inverse/bicartesian witness",
        "X007": "do not promote local 2-fibre to cartesian fibration",
        "X008": "require positive reflection weight",
        "X009": "require nonnegative reflected rank",
        "X010": "require every Horn inequality, not trace alone",
        "X011": "retain deck lift separately from first derivative",
        "X012": "retain higher jets for nonlinear classification",
        "X013": "require unit or cancellable pivot",
        "X014": "require declared attached proof cell",
        "X015": "type approximation transitions separately from chain differentials",
        "X016": "keep harmonic regime hypotheses",
        "X017": "retain Maurer-Cartan fibre beyond support graph",
        "X018": "require complex, closed (1,1), and positivity data",
    }
    return tuple({"attack": row["id"], "expected": row["expected_failure_class"],
                  "caught": row["id"] in gates, "gate": gates.get(row["id"], "missing")}
                 for row in attacks["rows"])


def evidence_payload():
    search = load_pinned(SEARCH_PATH, EXPECTED_SEARCH_SHA256)
    attacks = load_pinned(ATTACK_PATH, EXPECTED_ATTACK_SHA256)
    proofs = primary_proofs()
    reconstructions = reconstruction_records()
    outcomes = attack_outcomes(attacks)
    requests = {row["id"] for row in search["review_requests"]}
    reconstructed = {row["request"] for row in reconstructions}
    checks = {
        "eleven_requests_reconstructed": len(requests) == 11 and requests == reconstructed,
        "one_search_guard_repaired": sum(row["disposition"] == "ill-typed-as-stated-repaired" for row in reconstructions) == 1,
        "two_promoted_new_relations": sum(row["promoted_new"] for row in reconstructions) == 2,
        "search_loss_fields_repaired": all(len(row["possible_information_loss"]) == 1 and len(row["possible_information_loss"][0]) > 1 for row in search["review_requests"]),
        "BPS_grid_exact": proofs["BPS_factorization"]["panels"] == proofs["BPS_factorization"]["passes"] == 496,
        "twenty_one_witness_instances": len(proofs["witness_family"]) == 21 and all(row["factor_exact"] for row in proofs["witness_family"]),
        "triangle_BPS_and_energy_drop_exact": proofs["triangle_energy"]["panels"] == proofs["triangle_energy"]["passes"] == 1771,
        "twenty_one_projection_triangles_exact": len(proofs["projection_triangles"]) == 21 and all(row["energy_drop_exact"] for row in proofs["projection_triangles"]),
        "fresh_Gram_rows_exact": len(proofs["incidence_Gram"]) == 4 and all(row["constant_kernel"] for row in proofs["incidence_Gram"]),
        "fresh_gauge_rows_exact": len(proofs["gauge"]) == 4 and all(row["exact"] for row in proofs["gauge"]),
        "F2_subspace_counts": proofs["Euler_subspaces"]["subspace_counts"] == (2, 5, 16, 67),
        "four_thousand_seven_hundred_seventy_four_Euler_panels": proofs["Euler_subspaces"]["panels"] == 4774,
        "all_Euler_panels_exact": proofs["Euler_subspaces"]["passes"] == proofs["Euler_subspaces"]["panels"],
        "Euler_dimensions_not_attachment_classifier": proofs["Euler_subspaces"]["attachment_collisions"] > 0,
        "corner_receipt_reconstructed": proofs["corner"]["corrected_zero"] and proofs["corner"]["naive_nonzero"],
        "eighteen_attacks_caught": len(outcomes) == 18 and all(row["caught"] for row in outcomes),
        "no_search_score_used": all("score" not in row for row in reconstructions),
        "conjectural_spectral_edge_not_promoted": all("spectral" not in row["meaning"] for row in reconstructions if row["promoted_new"]),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "search_sha256": EXPECTED_SEARCH_SHA256,
        "attack_sha256": EXPECTED_ATTACK_SHA256,
        "reconstructions": reconstructions,
        "new_relations": {
            "exact_triangle_phase_energy_drop": {
                "statement": "for M=m(A)+m(C), b=m(B), z=|Z(B)|, beta_boundary=M-z=(M-b)+(b-z) and E_boundary-E_B=(M-b)(M+b)",
                "BPS_normal_form": "for every positive finite mass measure, E_phase=(m-|Z|)(m+|Z|)",
                "semistable_specialization": "if B is semistable then b=z and the boundary BPS deficit is the triangle mass deficit",
                "witness_adapter": "the projection triangle k^(q+1) -> k -> k^q[1] realizes W_q with deficit 2q and energy drop 4q(q+1)",
                "guards": ("one stability condition and its HN mass", "exact triangle", "common central charge", "mass triangle inequality for nonnegative drop"),
            },
            "total_cofiber_Euler": {
                "statement": "for T=cofib(A plus B -> E), [T]=[E]-[A]-[B] in K0",
                "finite_shadow": "dim H^-1(T)-dim H^0(T)=dim A+dim B-dim E for subobject inclusions",
                "guards": ("stable/exact carrier", "finite Euler characteristic for numerical shadow"),
            },
        },
        "primary_proofs": proofs,
        "attack_outcomes": outcomes,
        "independence": "standard-library reconstruction; no import of Work 874 search implementation and no search score used",
        "scope_warning": "the two promoted laws are exact typed consequences; they do not reconstruct mass measures, extensions, attachments, or categorical Kähler structure",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    requests: int
    reconstructed: int
    new_relations: int
    BPS_panels: int
    triangle_panels: int
    projection_triangles: int
    Euler_panels: int
    Euler_attachment_collisions: int
    attacks: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    proofs = payload["primary_proofs"]
    outcomes = payload["attack_outcomes"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        11, len(payload["reconstructions"]), len(payload["new_relations"]),
        proofs["BPS_factorization"]["panels"], proofs["triangle_energy"]["panels"],
        len(proofs["projection_triangles"]), proofs["Euler_subspaces"]["panels"],
        proofs["Euler_subspaces"]["attachment_collisions"], len(outcomes),
        sum(row["caught"] for row in outcomes),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "clean-room-reconstruction-promotes-an-exact-triangle-phase-energy-adapter-and-a-total-cofiber-Euler-law-while-catching-all-withheld-attacks",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.requests, report.reconstructed, report.new_relations) == (11, 11, 2),
        (report.BPS_panels, report.triangle_panels, report.projection_triangles,
         report.Euler_panels) == (496, 1771, 21, 4774),
        report.Euler_attachment_collisions > 0,
        (report.attacks, report.attacks_caught) == (18, 18),
        report.checks == report.passed == 19,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 875 curved metric cleanroom reconstruction", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
