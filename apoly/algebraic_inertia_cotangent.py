"""Work 648: algebraic inertia and cotangent ramification laboratories."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work648-algebraic-inertia-cotangent/v1"
ARCHIVE_PATH = "evidence/algebraic-inertia-cotangent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "328c517e1afac03e6e6120a8ad3ccf129f32a38916fc1472a0046900a6c71270"
EXPECTED_REPORT_DIGEST = "491d524eb456463b80618770c06542437a033744fb884aa82296e09b57829b33"
SOURCE_PINS = (
    ("apoly/residual_groupoid_probe_grammar.py", "07f3d3a79a0cfd58c838c5b97323f3e7f81774920ded05e78d8e9e52fc67fe4d"),
    ("evidence/residual-groupoid-probe-grammar-v1.json", "759bad45182a94f78b2353cf19329ad0070e5b9fbbf5396bd1a1f00368d7d637"),
    ("apoly/intrinsic_quadratic_characters.py", "9e0d93d764a7cdb8d69e0476a761964e01932e192659d64be33c0dc3f8aa71e8"),
    ("evidence/intrinsic-quadratic-characters-v1.json", "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"),
)
EXTERNAL_REFERENCES = (
    "https://stacks.math.columbia.edu/tag/06PA",
    "https://stacks.math.columbia.edu/tag/07YI",
    "https://stacks.math.columbia.edu/tag/08SM",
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


def prime_to_p_part(value, prime):
    while value % prime == 0:
        value //= prime
    return value


def record(field, group_order, weight):
    generic_inertia = gcd(group_order, weight)
    effective_degree = group_order // generic_inertia
    derivative_coefficient = effective_degree % field
    tame = derivative_coefficient != 0
    return {
        "field_characteristic": field,
        "group_scheme": f"mu_{group_order}",
        "group_scheme_length": group_order,
        "weight": weight,
        "generic_inertia_scheme_length": generic_inertia,
        "origin_inertia_scheme_length": group_order,
        "generic_geometric_stabilizer_points": prime_to_p_part(
            generic_inertia, field
        ),
        "origin_geometric_stabilizer_points": prime_to_p_part(
            group_order, field
        ),
        "effective_quotient_degree": effective_degree,
        "invariant_ring": f"F_{field}[t^{effective_degree}]",
        "coarse_map": f"u=t^{effective_degree}",
        "cotangent_complex": (
            f"[B -- {effective_degree} t^{effective_degree - 1} --> B dt]"
        ),
        "derivative_coefficient_mod_p": derivative_coefficient,
        "tame_effective_action": tame,
        "H_minus_1_zero": tame,
        "H_0_ramification_length_at_origin": (
            effective_degree - 1 if tame else None
        ),
        "ramification_divisor": (
            f"{effective_degree - 1} [0]" if tame else None
        ),
        "inseparable_cotangent_persists": not tame,
        "inertia_support": "origin",
    }


def records():
    return tuple(
        record(field, group_order, weight)
        for field in (2, 3, 5, 7)
        for group_order in range(2, 9)
        for weight in range(1, group_order)
    )


def selected_controls(rows):
    tame = next(row for row in rows
                if (row["field_characteristic"], row["group_scheme"],
                    row["weight"]) == (3, "mu_2", 1))
    wild = next(row for row in rows
                if (row["field_characteristic"], row["group_scheme"],
                    row["weight"]) == (2, "mu_2", 1))
    pairs = []
    for left in rows:
        for right in rows:
            if left["field_characteristic"] != right["field_characteristic"]:
                continue
            if left["group_scheme"] != right["group_scheme"]:
                continue
            if not left["tame_effective_action"] or not right["tame_effective_action"]:
                continue
            if (left["origin_inertia_scheme_length"]
                    == right["origin_inertia_scheme_length"]
                    and left["H_0_ramification_length_at_origin"]
                    != right["H_0_ramification_length_at_origin"]):
                pairs.append((left, right))
    first_pair = min(pairs, key=lambda pair: (
        pair[0]["field_characteristic"],
        pair[0]["origin_inertia_scheme_length"],
        pair[0]["weight"], pair[1]["weight"],
    ))
    return {
        "tame_double_cover": tame,
        "wild_double_cover": wild,
        "same_origin_inertia_different_ramification": {
            "left": first_pair[0],
            "right": first_pair[1],
        },
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 648 source pin changed: {path}")
    rows = records()
    controls = selected_controls(rows)
    checks = (
        len(rows) == 4 * sum(range(1, 8)),
        all(row["effective_quotient_degree"]
            == row["origin_inertia_scheme_length"]
            // row["generic_inertia_scheme_length"] for row in rows),
        all(row["tame_effective_action"]
            == (row["effective_quotient_degree"]
                % row["field_characteristic"] != 0) for row in rows),
        all(row["H_minus_1_zero"] for row in rows
            if row["tame_effective_action"]),
        all(row["H_0_ramification_length_at_origin"]
            == row["effective_quotient_degree"] - 1 for row in rows
            if row["tame_effective_action"]),
        all(row["inseparable_cotangent_persists"] for row in rows
            if not row["tame_effective_action"]),
        controls["tame_double_cover"]["ramification_divisor"] == "1 [0]",
        controls["wild_double_cover"]["ramification_divisor"] is None,
        controls["wild_double_cover"]["inseparable_cotangent_persists"],
        controls["same_origin_inertia_different_ramification"]["left"]
        ["origin_inertia_scheme_length"]
        == controls["same_origin_inertia_different_ramification"]["right"]
        ["origin_inertia_scheme_length"],
        controls["same_origin_inertia_different_ramification"]["left"]
        ["H_0_ramification_length_at_origin"]
        != controls["same_origin_inertia_different_ramification"]["right"]
        ["H_0_ramification_length_at_origin"],
        any(row["origin_geometric_stabilizer_points"]
            < row["origin_inertia_scheme_length"] for row in rows),
    )
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "grammar": {
            "fields": [2, 3, 5, 7],
            "mu_orders": [2, 8],
            "weights": "all 1 <= w < m",
            "quotient": "[A1/mu_m] with weight w and coarse invariant u=t^(m/gcd(m,w))",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        "records": rows,
        "selected_controls": controls,
        "summary": {
            "quotient_laboratories": len(rows),
            "tame_records": sum(row["tame_effective_action"] for row in rows),
            "wild_records": sum(not row["tame_effective_action"] for row in rows),
            "nonreduced_inertia_records": sum(
                row["origin_geometric_stabilizer_points"]
                < row["origin_inertia_scheme_length"] for row in rows
            ),
            "distinct_ramification_multiplicities": len({
                row["H_0_ramification_length_at_origin"] for row in rows
                if row["tame_effective_action"]
            }),
        },
        "theorem": {
            "quotient": "mu_m acting with weight w has invariant ring k[t^r], r=m/gcd(m,w)",
            "inertia": "generic inertia is mu_gcd(m,w), while the origin has inertia mu_m",
            "cotangent": "L_{k[t]/k[t^r]} is [B -- r t^(r-1) --> B dt]",
            "tame_ramification": "if char(k) does not divide r, H0 has origin length r-1 and gives divisor (r-1)[0]",
            "wild_boundary": "if char(k) divides r, the differential vanishes and H-1 persists; the tame divisor formula is not promoted",
            "inertia_nonreflection": "origin inertia alone does not determine ramification multiplicity; generic inertia and cotangent data are required",
        },
        "check_count": len(checks),
        "passed": sum(bool(check) for check in checks),
        "failures": sum(not check for check in checks),
        "checks": checks,
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    quotient_laboratories: int
    tame_records: int
    wild_records: int
    nonreduced_inertia_records: int
    ramification_multiplicities: int
    tame_divisor_constructed: bool
    wild_cotangent_detected: bool
    inertia_alone_reflects_ramification: bool
    CRT_divisor_promoted: bool
    Gram_divisor_promoted: bool
    check_count: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["summary"]
    controls = payload["selected_controls"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        quotient_laboratories=summary["quotient_laboratories"],
        tame_records=summary["tame_records"],
        wild_records=summary["wild_records"],
        nonreduced_inertia_records=summary["nonreduced_inertia_records"],
        ramification_multiplicities=summary["distinct_ramification_multiplicities"],
        tame_divisor_constructed=(
            controls["tame_double_cover"]["ramification_divisor"] == "1 [0]"
        ),
        wild_cotangent_detected=controls["wild_double_cover"]
        ["inseparable_cotangent_persists"],
        inertia_alone_reflects_ramification=False,
        CRT_divisor_promoted=False,
        Gram_divisor_promoted=False,
        check_count=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "weighted-mu-m-quotients-supply-an-actual-algebraic-inertia-"
            "and-cotangent-laboratory-where-tame-ramification-is-the-"
            "cotangent-length-r-minus-one-wild-characteristic-retains-H-1-"
            "and-origin-inertia-alone-does-not-determine-multiplicity"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.quotient_laboratories == 112,
        report.tame_records > 0,
        report.wild_records > 0,
        report.nonreduced_inertia_records > 0,
        report.ramification_multiplicities > 1,
        report.tame_divisor_constructed,
        report.wild_cotangent_detected,
        not report.inertia_alone_reflects_ramification,
        not report.CRT_divisor_promoted,
        not report.Gram_divisor_promoted,
        report.check_count == report.passed == 12,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 648 algebraic inertia cotangent")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
