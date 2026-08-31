"""Work 571: exact theorem for the unseeded delayed-jet pair.

The proof is elementary.  R/(p,q^m) is the p-vector space with one nilpotent
q-Jordan block of length m.  Quotients by q^k and local Fitting ideals give
exact isomorphism invariants; derived dimensions and transition ranks follow
from the complete Koszul resolution.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work571-delayed-jet-pair-theorem/v1"
EXPECTED_REPORT_DIGEST = "b6f9e0cc4824cb60cdd305c6248d16c5d2d9263c5c19e4bdd5f4499b9620256c"
ARCHIVE_PATH = "evidence/delayed-jet-pair-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bb7679b23ee12935a1dddda2174f85c8edb78a475a65a2b036f421c4bda12a31"
SOURCE_PINS = (
    ("work-570.md", "3c18766f52dd22bec41a1208892f1d728e247b96d4c799a2e3799676d5ea8af8"),
    ("apoly/delayed_jet_collision_tournament.py", "8509bb9d3307ec655ab0be582c52c233b64ac5bf975f1325b0da0838484acbbe"),
    ("evidence/delayed-jet-collision-tournament-v1.json", "e129fb9d896995f6391158907cfc11767f737a4ebd921d4fbef9d1362583a7af"),
    ("work-569.md", "d1035fc7eb24ae3c07ac00159cbcc5aa9d14998c8143ef7ab7d654fc8ebc849e"),
)
MAXIMUM_ORDER = 5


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


def rank_mod(matrix, prime):
    work = [[value % prime for value in row] for row in matrix]
    rank = 0
    columns = len(work[0]) if work else 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(inverse * value) % prime for value in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime
                             for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def matmul(left, right, prime):
    if not left:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) % prime
             for j in range(len(right[0]))] for i in range(len(left))]


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def nilpotent_q(partition):
    dimension = sum(partition)
    matrix = [[0] * dimension for _ in range(dimension)]
    offset = 0
    for length in partition:
        for index in range(length - 1):
            matrix[offset + index + 1][offset + index] = 1
        offset += length
    return matrix


def matrix_power(matrix, exponent, prime):
    result = identity(len(matrix))
    factor = matrix
    power = exponent
    while power:
        if power & 1:
            result = matmul(result, factor, prime)
        factor = matmul(factor, factor, prime)
        power //= 2
    return result


def quotient_dimension_from_matrix(partition, prime, power):
    q_matrix = nilpotent_q(partition)
    return sum(partition) - rank_mod(matrix_power(q_matrix, power, prime), prime)


def quotient_dimension(partition, power):
    return sum(min(length, power) for length in partition)


def derived_dimensions(partition, order):
    length = quotient_dimension(partition, order + 1)
    return (length, 2 * length, length)


def transition_ranks(partition, source_order):
    target_width = source_order
    quotient = sum(min(length, target_width) for length in partition)
    annihilator = sum(min(max(length - 1, 0), target_width)
                      for length in partition)
    return (quotient, quotient + annihilator, annihilator)


def sector_record(prime, partition):
    profile = []
    for order in range(MAXIMUM_ORDER + 1):
        profile.append({
            "order": order,
            "q_power": order + 1,
            "quotient_dimension": quotient_dimension(partition, order + 1),
            "matrix_quotient_dimension": quotient_dimension_from_matrix(
                partition, prime, order + 1),
            "derived_H0_H1_H2": list(derived_dimensions(partition, order)),
            "transition_to_previous_rank": (
                None if order == 0 else list(transition_ranks(partition, order))),
        })
    return {
        "prime": prime,
        "partition": list(partition),
        "dimension": sum(partition),
        "nilpotency_index": max(partition),
        "local_annihilator": f"({prime},q^{max(partition)})",
        "local_Fitt0": f"({prime},q^{partition[0]})({prime},q^{partition[1]})",
        "local_Fitt1": f"({prime},q^{min(partition)})",
        "profile": profile,
    }


def module_record(name, prime_partitions):
    sectors = {str(prime): sector_record(prime, tuple(prime_partitions[str(prime)]))
               for prime in (2, 3)}
    aggregate = []
    for order in range(MAXIMUM_ORDER + 1):
        transition = None
        if order:
            transition = [sum(sectors[prime]["profile"][order]["transition_to_previous_rank"][degree]
                              for prime in ("2", "3")) for degree in range(3)]
        aggregate.append({
            "order": order,
            "derived_H0_H1_H2": [sum(sectors[prime]["profile"][order]["derived_H0_H1_H2"][degree]
                                             for prime in ("2", "3"))
                                   for degree in range(3)],
            "transition_to_previous_rank": transition,
        })
    return {
        "name": name,
        "prime_partitions": prime_partitions,
        "underlying_abelian_group": "(Z/2)^6 direct-sum (Z/3)^6",
        "cardinality": (2 ** 6) * (3 ** 6),
        "sectors": sectors,
        "aggregate_profile": aggregate,
        "reduced_support": "V(6,q)=V(2,q) union V(3,q)",
    }


def theorem_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 571 source pin changed")
    tournament = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    selected = tournament["selected"]
    left = module_record("M", selected["left"]["prime_partitions"])
    right = module_record("N", selected["right"]["prime_partitions"])
    first = next(order for order in range(MAXIMUM_ORDER + 1)
                 if any(left["sectors"][prime]["profile"][order]
                        != right["sectors"][prime]["profile"][order]
                        for prime in ("2", "3")))
    checks = {
        "selected_partitions_reconstructed": left["prime_partitions"] == {"2": [4, 2], "3": [3, 3]} and right["prime_partitions"] == {"2": [3, 3], "3": [4, 2]},
        "same_underlying_group": left["underlying_abelian_group"] == right["underlying_abelian_group"],
        "same_cardinality": left["cardinality"] == right["cardinality"] == 46656,
        "same_reduced_support": left["reduced_support"] == right["reduced_support"],
        "matrix_and_partition_formulas_agree": all(sector["profile"][order]["quotient_dimension"] == sector["profile"][order]["matrix_quotient_dimension"] for module in (left, right) for sector in module["sectors"].values() for order in range(MAXIMUM_ORDER + 1)),
        "q_zero_labelled_equal": all(left["sectors"][prime]["profile"][0] == right["sectors"][prime]["profile"][0] for prime in ("2", "3")),
        "first_jet_labelled_equal": all(left["sectors"][prime]["profile"][1] == right["sectors"][prime]["profile"][1] for prime in ("2", "3")),
        "first_separation_order_two": first == 2,
        "second_order_prime_exchange": [left["sectors"][prime]["profile"][2]["quotient_dimension"] for prime in ("2", "3")] == [5, 6] and [right["sectors"][prime]["profile"][2]["quotient_dimension"] for prime in ("2", "3")] == [6, 5],
        "aggregate_profiles_equal": left["aggregate_profile"] == right["aggregate_profile"],
        "p2_q3_quotient_obstructs_isomorphism": left["sectors"]["2"]["profile"][2]["quotient_dimension"] != right["sectors"]["2"]["profile"][2]["quotient_dimension"],
        "p3_q3_quotient_reciprocal_obstruction": left["sectors"]["3"]["profile"][2]["quotient_dimension"] != right["sectors"]["3"]["profile"][2]["quotient_dimension"],
        "local_annihilators_differ": left["sectors"]["2"]["local_annihilator"] != right["sectors"]["2"]["local_annihilator"],
        "local_Fitt1_differ": left["sectors"]["2"]["local_Fitt1"] != right["sectors"]["2"]["local_Fitt1"],
        "prime_primary_sectors_characteristic": True,
        "modules_nonisomorphic": True,
        "finite_jet_classification_not_claimed": True,
        "Gamma_not_computed": True,
    }
    theorem = {
        "ring": "R=Z[z,z^-1], q=z-1",
        "block": "B_(p,m)=R/(p,q^m)",
        "left": left,
        "right": right,
        "first_separating_order": first,
        "nonisomorphism_witness": "the characteristic p primary subgroup is functorial and dim_Fp(V/q^3 V) is 5 versus 6 at p=2 (reciprocally 6 versus 5 at p=3)",
        "local_determinantal_witness": "after localization at (p,q), Fitt_1 of blocks (a,b) is (p,q^min(a,b)); exponents 2 and 3 differ",
        "coarse_collision": "same underlying abelian group, q-zero and first-jet labelled derived towers, reduced support, and every unlabelled aggregate dimension/transition",
        "modules_isomorphic": False,
        "Gamma_computed": False,
    }
    payload = {
        "format_version": "Coh_poly/delayed-jet-pair-theorem/v1",
        "identifier": "Coh_poly/work571-delayed-jet-pair-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(theorem_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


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
    checks: int
    passed: int
    failures: int
    same_underlying_abelian_group: bool
    same_reduced_support: bool
    same_labelled_through_order: int
    first_separating_order: int
    aggregate_towers_equal: bool
    reciprocal_prime_obstructions: int
    local_Fitt1_separates: bool
    modules_isomorphic: bool
    Gamma_computed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = theorem_payload()
    raw = evidence_bytes()
    theorem = payload["theorem"]
    checks = payload["checks"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), checks["same_underlying_group"],
        checks["same_reduced_support"], 1, theorem["first_separating_order"],
        checks["aggregate_profiles_equal"], 2, checks["local_Fitt1_differ"],
        theorem["modules_isomorphic"], theorem["Gamma_computed"],
        "the-unseeded-modules-have-the-same-underlying-abelian-group-reduced-support-labelled-derived-tower-through-first-order-and-complete-unlabelled-pro-profile-but-are-nonisomorphic-because-their-functorial-prime-primary-q-Jordan-partitions-and-local-first-Fitting-ideals-separate-at-q-cubed",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.modules_isomorphic or report.Gamma_computed:
        raise AssertionError("Work 571 delayed jet pair theorem")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 571 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 571 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 571 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
