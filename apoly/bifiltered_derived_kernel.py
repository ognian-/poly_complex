"""Work 581: exact p-adic/q-adic rectangular derived kernel.

The standard-library checker computes the Koszul complex for
C_(p,a,m)=R/(p^a,q^m) after base change to
A_(p;b,k)=(Z/p^b)[q]/q^k.  Homology is represented by exact p-primary
invariant factors, and transitions in the b and k directions remain distinct.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work581-bifiltered-derived-kernel/v1"
EXPECTED_REPORT_DIGEST = "9b76f2b42d0f8ff230b0c15aa10fe023b2f2fc839e3420326d1103e75b910fca"
ARCHIVE_PATH = "evidence/bifiltered-derived-kernel-v1.json"
EXPECTED_ARCHIVE_SHA256 = "48fbe59aa050b20bcb8a201ebef760a9fd1e90d3ebdf1072f8cd33252702e25d"
SOURCE_PINS = (
    ("work-580.md", "48e438c166b8364daaf148ee8dedcf9009601b078aca7114800e536d3bd5b0ee"),
    ("apoly/bifiltered_quadratic_realization_charter.py", "0b65cc64ce12f13de8eb18ea605a69a03b6d23b8a9c2093353c7783e964e9085"),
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


def _group(*terms):
    """Canonical ((p-exponent,multiplicity),...) with zero terms removed."""
    counts = {}
    for exponent, multiplicity in terms:
        if exponent > 0 and multiplicity > 0:
            counts[exponent] = counts.get(exponent, 0) + multiplicity
    return tuple((exponent, counts[exponent]) for exponent in sorted(counts))


def _log_order(group):
    return sum(exponent * multiplicity for exponent, multiplicity in group)


def rectangular_homology(a, m, b, k):
    """Invariant factors in H0,H1,H2, encoded by p-exponents."""
    if min(a, m, b, k) < 1:
        raise ValueError("all bifiltered depths must be positive")
    r, s = min(a, b), min(m, k)
    return (_group((r, s)), _group((r, 2 * s)), _group((r, s)))


def p_transition_image(a, m, b, k):
    """Image invariants for A_(b,k)->A_(b-1,k), b>=2."""
    if b < 2:
        raise ValueError("p transition needs b>=2")
    s = min(m, k)
    h0_exponent = min(a, b - 1)
    top_exponent = min(a - 1, b - 1)
    return (
        _group((h0_exponent, s)),
        _group((top_exponent, s), (h0_exponent, s)),
        _group((top_exponent, s)),
    )


def q_transition_image(a, m, b, k):
    """Image invariants for A_(b,k)->A_(b,k-1), k>=2."""
    if k < 2:
        raise ValueError("q transition needs k>=2")
    r = min(a, b)
    h0_rank = min(m, k - 1)
    top_rank = min(m - 1, k - 1)
    return (
        _group((r, h0_rank)),
        _group((r, h0_rank + top_rank)),
        _group((r, top_rank)),
    )


def _elements(modulus, width):
    return tuple(itertools.product(range(modulus), repeat=width))


def _add(left, right, modulus):
    return tuple((x + y) % modulus for x, y in zip(left, right))


def _scale(value, scalar, modulus):
    return tuple((scalar * x) % modulus for x in value)


def _shift(value, power):
    width = len(value)
    if power >= width:
        return (0,) * width
    return (0,) * power + value[:width - power]


def _d1(pair, prime, a, m, b):
    modulus = prime ** b
    left, right = pair
    return _add(_scale(left, prime ** a, modulus), _shift(right, m), modulus)


def _d2(value, prime, a, m, b):
    modulus = prime ** b
    return (_scale(_shift(value, m), -1, modulus),
            _scale(value, prime ** a, modulus))


def _flat(pair):
    return pair[0] + pair[1]


def _brute_complex(prime, a, m, b, k):
    modulus = prime ** b
    ring = _elements(modulus, k)
    zero = (0,) * k
    cycles1 = set()
    for left in ring:
        for right in ring:
            if _d1((left, right), prime, a, m, b) == zero:
                cycles1.add(_flat((left, right)))
    boundaries1 = {_flat(_d2(value, prime, a, m, b)) for value in ring}
    cycles2 = {value for value in ring
               if _d2(value, prime, a, m, b) == (zero, zero)}
    image1 = {_d1((left, right), prime, a, m, b)
              for left in ring for right in ring}
    chain_zero = all(_d1(_d2(value, prime, a, m, b), prime, a, m, b) == zero
                     for value in ring)
    return {
        "ring": ring,
        "cycles1": cycles1,
        "boundaries1": boundaries1,
        "cycles2": cycles2,
        "orders": (len(ring) // len(image1),
                   len(cycles1) // len(boundaries1), len(cycles2)),
        "chain_zero": chain_zero,
    }


def _project_vector(value, source_b, source_k, target_b, target_k, prime):
    modulus = prime ** target_b
    return tuple(coefficient % modulus for coefficient in value[:target_k])


def _project_flat_pair(value, source_b, source_k, target_b, target_k, prime):
    left, right = value[:source_k], value[source_k:]
    return (_project_vector(left, source_b, source_k, target_b, target_k, prime) +
            _project_vector(right, source_b, source_k, target_b, target_k, prime))


def _induced_orders(prime, a, m, source_b, source_k, target_b, target_k):
    source = _brute_complex(prime, a, m, source_b, source_k)
    target = _brute_complex(prime, a, m, target_b, target_k)
    target_modulus = prime ** target_b
    projected_cycles1 = {
        _project_flat_pair(value, source_b, source_k, target_b, target_k, prime)
        for value in source["cycles1"]
    }
    boundaries = target["boundaries1"]
    cosets = set()
    for value in projected_cycles1:
        cosets.add(min(_add(value, boundary, target_modulus)
                       for boundary in boundaries))
    projected_cycles2 = {
        _project_vector(value, source_b, source_k, target_b, target_k, prime)
        for value in source["cycles2"]
    }
    return (target["orders"][0], len(cosets), len(projected_cycles2))


def _record(prime, a, m, b, k):
    homology = rectangular_homology(a, m, b, k)
    return {
        "prime": prime,
        "block_p_depth": a,
        "block_q_depth": m,
        "observer_p_depth": b,
        "observer_q_depth": k,
        "r_min_p": min(a, b),
        "s_min_q": min(m, k),
        "ordinary_quotient_invariants": homology[0],
        "derived_H0_H1_H2_invariants": homology,
        "derived_log_p_orders": tuple(_log_order(group) for group in homology),
        "p_transition_image_invariants": None if b == 1 else p_transition_image(a, m, b, k),
        "q_transition_image_invariants": None if k == 1 else q_transition_image(a, m, b, k),
    }


def evidence_payload():
    records = [_record(prime, a, m, b, k)
               for prime in (2, 3)
               for a in range(1, 4)
               for m in range(1, 6)
               for b in range(1, 4)
               for k in range(1, 6)]
    checks = {
        "record_count_450": len(records) == 450,
        "all_Euler_orders_zero": all(
            row["derived_log_p_orders"][0] - row["derived_log_p_orders"][1]
            + row["derived_log_p_orders"][2] == 0 for row in records),
        "all_H0_H2_equal": all(
            row["derived_H0_H1_H2_invariants"][0]
            == row["derived_H0_H1_H2_invariants"][2] for row in records),
        "all_H1_double": all(
            row["derived_log_p_orders"][1] == 2 * row["derived_log_p_orders"][0]
            for row in records),
        "p_top_can_lose": _log_order(p_transition_image(1, 2, 2, 2)[2]) == 0,
        "q_top_can_lose": _log_order(q_transition_image(2, 1, 2, 2)[2]) == 0,
        "p_H0_surjects": p_transition_image(3, 4, 3, 5)[0] == _group((2, 4)),
        "q_H0_surjects": q_transition_image(3, 4, 3, 5)[0] == _group((3, 4)),
    }
    brute_records = []
    for prime in (2, 3):
        for a, m, b, k in itertools.product((1, 2), repeat=4):
            brute = _brute_complex(prime, a, m, b, k)
            expected = rectangular_homology(a, m, b, k)
            expected_orders = tuple(prime ** _log_order(group) for group in expected)
            key = f"p{prime}-a{a}-m{m}-b{b}-k{k}"
            checks[key + "-chain"] = brute["chain_zero"]
            checks[key + "-orders"] = brute["orders"] == expected_orders
            p_image = None
            q_image = None
            if b == 2:
                p_image = _induced_orders(prime, a, m, b, k, 1, k)
                p_expected = tuple(prime ** _log_order(group)
                                   for group in p_transition_image(a, m, b, k))
                checks[key + "-p-transition"] = p_image == p_expected
            if k == 2:
                q_image = _induced_orders(prime, a, m, b, k, b, 1)
                q_expected = tuple(prime ** _log_order(group)
                                   for group in q_transition_image(a, m, b, k))
                checks[key + "-q-transition"] = q_image == q_expected
            brute_records.append({
                "id": key,
                "homology_orders": brute["orders"],
                "p_transition_image_orders": p_image,
                "q_transition_image_orders": q_image,
            })
    payload = {
        "format_version": "Coh_poly/bifiltered-derived-kernel/v1",
        "identifier": "Coh_poly/work581-bifiltered-derived-kernel-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "ring": "R=Z[z,z^-1], q=z-1",
        "observer_ring": "A_(p;b,k)=(Z/p^b)[q]/q^k",
        "block": "C_(p,a,m)=R/(p^a,q^m)",
        "homology_formula": "H_i=(Z/p^min(a,b))^(min(m,k)*(1,2,1)_i)",
        "p_transition_direction": "A_(p;b,k)->A_(p;b-1,k)",
        "q_transition_direction": "A_(p;b,k)->A_(p;b,k-1)",
        "records": records,
        "brute_force_controls": brute_records,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "ordinary_equals_derived_claimed": False,
        "scalar_profile_reflects_arbitrary_modules_claimed": False,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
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
    formula_records: int
    brute_controls: int
    checks: int
    passed: int
    failures: int
    p_transition_records: int
    q_transition_records: int
    exact_primary_invariants: bool
    two_directional_tower: bool
    ordinary_equals_derived_claimed: bool
    arbitrary_reflection_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    records = payload["records"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(records), len(payload["brute_force_controls"]), payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        sum(row["p_transition_image_invariants"] is not None for row in records),
        sum(row["q_transition_image_invariants"] is not None for row in records),
        True, True, payload["ordinary_equals_derived_claimed"],
        payload["scalar_profile_reflects_arbitrary_modules_claimed"],
        "the-exact-bifiltered-kernel-computes-primary-invariant-factors-for-all-three-Koszul-homology-degrees-and-shows-that-p-adic-and-q-adic-truncations-have-distinct-directional-top-Tor-images-while-ordinary-derived-and-global-reflection-claims-remain-separated",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.ordinary_equals_derived_claimed or
            report.arbitrary_reflection_claimed):
        raise AssertionError("Work 581 bifiltered derived kernel")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 581 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 581 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 581 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
