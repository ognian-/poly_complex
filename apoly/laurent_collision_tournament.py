"""Work 557: property-driven tournament on the frozen Work 556 census."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work557-laurent-collision-tournament/v1"
EXPECTED_REPORT_DIGEST = "7ce222d674cba6889cc908ee310564b3ab061c8138c584d92bf34e776accb251"
ARCHIVE_PATH = "evidence/laurent-collision-tournament-v1.json"
EXPECTED_ARCHIVE_SHA256 = "150f9dc02974693176510f4534e1ba324a9b04367c57ef3b9d9b76013c15df47"
SOURCE_PINS = (
    ("work-556.md", "70802af0c978941ec2c030b96aadb1bb1ab106db05df064f9467d18dca38f796"),
    ("apoly/bounded_laurent_matrix_census.py", "0ccb18326f8b8d6a15ed013473b0b085ef3d351c8004e1e84cec12765c40d7e2"),
    ("evidence/bounded-laurent-matrix-census-v1.json", "e5718eef9645c81de4ecace9c6d46858dc7bfbebedaaaf30466eda8e75cfb540"),
)
PRIMES = (2, 3, 5)


def _root():
    return Path(__file__).resolve().parents[1]


CENSUS = runpy.run_path(str(Path(__file__).with_name("bounded_laurent_matrix_census.py")))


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
    for column in range(len(work[0]) if work else 0):
        pivot = next((row for row in range(rank, len(work))
                      if work[row][column] % prime), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column] % prime, -1, prime)
        work[rank] = [(value * inverse) % prime for value in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column] % prime:
                scale = work[row][column] % prime
                work[row] = [(a - scale * b) % prime
                             for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def jet_cokernel_dimension(flat, prime):
    """Dimension after q=epsilon over F_p[epsilon]/(epsilon^2)."""
    linear = [[0] * 6 for _ in range(4)]
    for row_index, row in enumerate(CENSUS["matrix_rows"](flat)):
        for column_index, token in enumerate(row):
            constant, tangent = ((0, 0) if token == "0" else
                                 (0, 1) if token == "q" else
                                 (int(token), 0))
            linear[2 * row_index][2 * column_index] = constant % prime
            linear[2 * row_index + 1][2 * column_index] = tangent % prime
            linear[2 * row_index + 1][2 * column_index + 1] = constant % prime
    return 4 - rank_mod(linear, prime)


def eval_dual(polynomial, prime):
    return ((polynomial[0] if polynomial else 0) % prime,
            (polynomial[1] if len(polynomial) > 1 else 0) % prime)


def ideal_annihilated(minors, prime):
    return all(eval_dual(polynomial, prime) == (0, 0) for polynomial in minors)


def ideal_detected(minors, prime):
    return any(eval_dual(polynomial, prime) != (0, 0) for polynomial in minors)


def coarse_key(record):
    return (_canonical(record["q_zero_smith"]), _canonical(record["field_profile"]))


def known_seeded_classes():
    # The only Work 555 presentation lying in the Work 556 token grammar is
    # the mixed H_{2,2}; the principal p=2-z entry is outside the palette.
    mixed_h22 = ("2", "q", "0", "0", "2", "q")
    return {CENSUS["orbit_key"](mixed_h22)}


def candidate_rows(records):
    groups = {}
    for record in records:
        groups.setdefault(_digest(coarse_key(record)), []).append(record)
    seeded = known_seeded_classes()
    candidates = []
    for group in groups.values():
        for left, right in combinations(group, 2):
            left_matrix, right_matrix = tuple(left["matrix"]), tuple(right["matrix"])
            if left_matrix in seeded or right_matrix in seeded:
                continue
            left_jet = tuple(jet_cokernel_dimension(left_matrix, prime) for prime in PRIMES)
            right_jet = tuple(jet_cokernel_dimension(right_matrix, prime) for prime in PRIMES)
            if left_jet == right_jet:
                continue
            left_minors = tuple(tuple(value) for value in left["signed_minors"])
            right_minors = tuple(tuple(value) for value in right["signed_minors"])
            left_annihilated = tuple(prime for prime in PRIMES
                if ideal_annihilated(left_minors, prime) and ideal_detected(right_minors, prime))
            right_annihilated = tuple(prime for prime in PRIMES
                if ideal_annihilated(right_minors, prime) and ideal_detected(left_minors, prime))
            if not left_annihilated or not right_annihilated:
                continue
            exchange = sorted(left_jet) == sorted(right_jet)
            arithmetic_tokens = (set(left_matrix) | set(right_matrix)) - {"0", "1", "q"}
            q_count = left_matrix.count("q") + right_matrix.count("q")
            torsion = left["q_zero_smith"][1]
            score = (int(exchange), len(left_annihilated) + len(right_annihilated),
                     int(torsion > 1), len(arithmetic_tokens), q_count)
            candidates.append({
                "left": list(left_matrix), "right": list(right_matrix),
                "score": list(score), "coarse_fingerprint": _digest(coarse_key(left)),
                "q_zero_smith": left["q_zero_smith"],
                "field_profile": left["field_profile"],
                "left_jet_dimensions": list(left_jet),
                "right_jet_dimensions": list(right_jet),
                "left_ideal_annihilated_primes": list(left_annihilated),
                "right_ideal_annihilated_primes": list(right_annihilated),
                "left_signed_minors": left["signed_minors"],
                "right_signed_minors": right["signed_minors"],
                "prime_exchange": exchange,
            })
    return sorted(candidates, key=lambda row: (
        tuple(-value for value in row["score"]), tuple(row["left"]), tuple(row["right"])))


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 557 source pin changed")
    census = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    candidates = candidate_rows(census["records"])
    if not candidates:
        raise AssertionError("property tournament found no candidate")
    selected = candidates[0]
    payload = {
        "format_version": "Coh_poly/laurent-collision-tournament/v1",
        "identifier": "Coh_poly/work557-laurent-collision-tournament-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "selection_rule": {
            "group_by": ["q-zero-Smith-shadow", "bounded-complete-field-rank-profile"],
            "eligibility": ["different-dual-number-cokernel-profile", "reciprocal-exact-ideal-separation-witnesses", "not-a-known-input-class"],
            "descending_score": ["prime-exchange", "number-of-reciprocal-witness-primes", "nontrivial-ordinary-torsion", "arithmetic-token-diversity", "q-incidences"],
            "tie_break": "lexicographic-canonical-matrix-pair",
            "matrix-identities-mentioned": 0,
        },
        "known_seeded_classes": [list(row) for row in sorted(known_seeded_classes())],
        "eligible_candidates": candidates,
        "eligible_candidate_count": len(candidates),
        "selected": selected,
        "selected_was_named_before_census": False,
        "selected_is_seeded": tuple(selected["left"]) in known_seeded_classes() or tuple(selected["right"]) in known_seeded_classes(),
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
    census_classes: int
    coarse_groups: int
    eligible_candidates: int
    selected_left: tuple[str, ...]
    selected_right: tuple[str, ...]
    selected_score: tuple[int, ...]
    same_q_zero_smith: bool
    same_bounded_field_profile: bool
    prime_exchange: bool
    reciprocal_witness_primes: tuple[int, ...]
    selected_seeded: bool
    selection_named_matrix_identities: int
    exhaustive_within_frozen_census: bool
    unbounded_exhaustiveness_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    census = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    selected = payload["selected"]
    groups = {_digest(coarse_key(record)) for record in census["records"]}
    reciprocal = tuple(sorted(selected["left_ideal_annihilated_primes"] +
                              selected["right_ideal_annihilated_primes"]))
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    checks = (
        committed, payload["eligible_candidate_count"] == len(payload["eligible_candidates"]),
        selected == payload["eligible_candidates"][0],
        not payload["selected_is_seeded"], selected["prime_exchange"],
        selected["q_zero_smith"][1] > 1, len(reciprocal) >= 2,
        payload["selection_rule"]["matrix-identities-mentioned"] == 0,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        census["quotient_classes"], len(groups), payload["eligible_candidate_count"],
        tuple(selected["left"]), tuple(selected["right"]), tuple(selected["score"]),
        True, True, selected["prime_exchange"], reciprocal,
        payload["selected_is_seeded"], payload["selection_rule"]["matrix-identities-mentioned"],
        True, False, sum(not check for check in checks),
        "a-property-only-tournament-found-an-unseeded-pair-with-the-same-ordinary-Smith-shadow-and-bounded-field-rank-profile-but-reciprocally-separated-Fitting-ideals-and-prime-switched-dual-number-cokernel-dimensions",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.selected_seeded or report.selection_named_matrix_identities:
        raise AssertionError("Work 557 Laurent collision tournament")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 557 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 557 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 557 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
