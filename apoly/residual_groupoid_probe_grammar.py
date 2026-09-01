"""Work 643: typed residual-groupoid probes and finite exact controls."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work643-residual-groupoid-probe-grammar/v1"
ARCHIVE_PATH = "evidence/residual-groupoid-probe-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "759bad45182a94f78b2353cf19329ad0070e5b9fbbf5396bd1a1f00368d7d637"
EXPECTED_REPORT_DIGEST = "35795f6e308e73eb9d89584960f18e809d599319031749c2a195e64804e66d56"
SOURCE_PINS = (
    ("apoly/residual_groupoid_duality_charter.py", "889902f9ba36219f7cd0c4f3007e4a2c40d1eb7e35777212ab278235ba31273b"),
    ("work-642.md", "1fa750284ca37d7b23d5bb00ef91b6da5729ff66592e8964ec46df88e562022e"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def affine_apply(n, multiplier, translation, point):
    return (multiplier * point + translation) % n


def affine_power(n, multiplier, translation, power, point):
    for _ in range(power):
        point = affine_apply(n, multiplier, translation, point)
    return point


def orbit(n, group_order, multiplier, translation, point):
    return tuple(sorted({
        affine_power(n, multiplier, translation, power, point)
        for power in range(group_order)
    }))


def action_record(n, group_order, multiplier, translation):
    orbits = []
    unseen = set(range(n))
    while unseen:
        representative = min(unseen)
        points = orbit(n, group_order, multiplier, translation, representative)
        stabilizer = tuple(
            power for power in range(group_order)
            if affine_power(n, multiplier, translation, power,
                            representative) == representative
        )
        orbits.append({
            "representative": representative,
            "points": points,
            "orbit_order": len(points),
            "stabilizer_powers": stabilizer,
            "stabilizer_order": len(stabilizer),
        })
        unseen.difference_update(points)
    fixed_counts = tuple(sum(
        affine_power(n, multiplier, translation, power, point) == point
        for point in range(n)
    ) for power in range(group_order))
    groupoid_mass = sum(
        (Fraction(1, row["stabilizer_order"]) for row in orbits),
        Fraction(0),
    )
    return {
        "set_modulus": n,
        "group_order": group_order,
        "multiplier": multiplier,
        "translation": translation,
        "orbits": orbits,
        "component_count": len(orbits),
        "fixed_counts": fixed_counts,
        "inertia_object_count": sum(fixed_counts),
        "binary_invariant_functions": 2 ** len(orbits),
        "groupoid_mass": groupoid_mass,
        "set_over_group_mass": Fraction(n, group_order),
        "Burnside_component_count": Fraction(sum(fixed_counts), group_order),
        "action_relation_holds": all(
            affine_power(n, multiplier, translation, group_order, point)
            == point for point in range(n)
        ),
        "orbit_stabilizer_holds": all(
            row["orbit_order"] * row["stabilizer_order"] == group_order
            for row in orbits
        ),
    }


def action_records():
    """Every affine C_r action on C_n in the frozen finite box."""
    rows = []
    for n in range(2, 13):
        for group_order in range(2, 7):
            for multiplier in range(n):
                if gcd(multiplier, n) != 1:
                    continue
                for translation in range(n):
                    row = action_record(
                        n, group_order, multiplier, translation,
                    )
                    if row["action_relation_holds"]:
                        rows.append(row)
    return rows


PROBES = (
    {
        "name": "components",
        "source": "finite-action-groupoid",
        "target": "finite-set",
        "requires": ("certified-action",),
        "returns": "orbit set pi0",
        "does_not_supply": "an invariant distinguishing points in one orbit",
    },
    {
        "name": "inertia",
        "source": "finite-action-groupoid",
        "target": "stabilizer-family",
        "requires": ("certified-action", "object"),
        "returns": "automorphism group at each object",
        "does_not_supply": "an algebraic ramification multiplicity",
    },
    {
        "name": "invariant-functions",
        "source": "finite-action-groupoid",
        "target": "function-space-on-pi0",
        "requires": ("coefficient-object",),
        "returns": "functions constant on action orbits",
        "does_not_supply": "a preferred nonconstant function",
    },
    {
        "name": "groupoid-integral",
        "source": "finite-action-groupoid",
        "target": "rational-scalar",
        "requires": ("invariant-weight", "finite-stabilizers"),
        "returns": "sum over components weighted by inverse inertia",
        "does_not_supply": "an analytic path measure",
    },
    {
        "name": "cotangent-probe",
        "source": "algebraic-moduli-presentation",
        "target": "derived-module",
        "requires": ("ring-presentation", "Jacobian-or-cotangent-map"),
        "returns": "deformation and obstruction complex",
        "does_not_supply": "data for a merely finite orbit table",
    },
    {
        "name": "discriminant-dual",
        "source": "nondegenerate-integral-lattice",
        "target": "finite-bilinear-or-quadratic-module",
        "requires": ("integral-Gram", "dual-lattice"),
        "returns": "L-dual/L with induced pairing",
        "does_not_supply": "a complete lattice classifier in general",
    },
    {
        "name": "inverse-limit-measure",
        "source": "surjective-projective-system-of-finite-probability-spaces",
        "target": "cylinder-measure",
        "requires": ("bonding-maps", "pushforward-compatibility"),
        "returns": "consistent cylinder integrals",
        "does_not_supply": "convergence for arbitrary infinite actions",
    },
    {
        "name": "transfer-trace",
        "source": "weighted-correspondence",
        "target": "operator-and-trace-data",
        "requires": ("source-derived-kernel", "declared-function-space"),
        "returns": "iterated traces and character spectrum when defined",
        "does_not_supply": "a natural dynamical correspondence",
    },
)


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 643 source pin changed: {path}")
    rows = action_records()
    checks = (
        len(PROBES) == 8,
        len({row["name"] for row in PROBES}) == len(PROBES),
        all(row["requires"] and row["does_not_supply"] for row in PROBES),
        all(row["action_relation_holds"] for row in rows),
        all(row["orbit_stabilizer_holds"] for row in rows),
        all(row["Burnside_component_count"] == row["component_count"]
            for row in rows),
        all(row["groupoid_mass"] == row["set_over_group_mass"]
            for row in rows),
        all(row["binary_invariant_functions"]
            == 2 ** row["component_count"] for row in rows),
        any(all(orbit["stabilizer_order"] == 1 for orbit in row["orbits"])
            for row in rows),
        any(any(orbit["stabilizer_order"] > 1 for orbit in row["orbits"])
            for row in rows),
    )
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("probe-grammar", "probe-grammar-evidence"),
        "source_pins": SOURCE_PINS,
        "grammar": {
            "set_moduli": [2, 12],
            "cyclic_group_orders": [2, 6],
            "affine_maps": "all unit multipliers and translations satisfying generator^r=id",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        "probes": PROBES,
        "action_records": rows,
        "summary": {
            "actions": len(rows),
            "free_actions": sum(
                all(orbit["stabilizer_order"] == 1 for orbit in row["orbits"])
                for row in rows
            ),
            "actions_with_inertia": sum(
                any(orbit["stabilizer_order"] > 1 for orbit in row["orbits"])
                for row in rows
            ),
            "maximum_components": max(row["component_count"] for row in rows),
            "maximum_inertia_object_count": max(
                row["inertia_object_count"] for row in rows
            ),
        },
        "theorem": {
            "orbit_stabilizer": "|Orb(x)| |G_x| = |G|",
            "Burnside": "|pi0[X/G]| = |G|^-1 sum_g |X^g|",
            "groupoid_mass": "sum_[x] |G_x|^-1 = |X|/|G|",
            "function_descent": "a function descends to pi0 exactly when it is orbit-constant",
            "typed_boundary": "inertia, cotangent, discriminant, measure and transfer probes require different source structure",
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
    probes: int
    affine_actions: int
    free_actions: int
    actions_with_inertia: int
    orbit_stabilizer_exact: bool
    Burnside_exact: bool
    groupoid_mass_exact: bool
    preferred_weight_supplied: bool
    cotangent_from_finite_table_claimed: bool
    check_count: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["summary"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        probes=len(PROBES),
        affine_actions=summary["actions"],
        free_actions=summary["free_actions"],
        actions_with_inertia=summary["actions_with_inertia"],
        orbit_stabilizer_exact=payload["checks"][4],
        Burnside_exact=payload["checks"][5],
        groupoid_mass_exact=payload["checks"][6],
        preferred_weight_supplied=False,
        cotangent_from_finite_table_claimed=False,
        check_count=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "finite-residual-action-groupoids-have-exact-component-inertia-"
            "function-descent-Burnside-and-groupoid-integration-probes-while-"
            "cotangent-discriminant-measure-and-transfer-probes-remain-typed-"
            "and-require-additional-source-structure"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.probes == 8,
        report.affine_actions > 0,
        report.free_actions > 0,
        report.actions_with_inertia > 0,
        report.orbit_stabilizer_exact,
        report.Burnside_exact,
        report.groupoid_mass_exact,
        not report.preferred_weight_supplied,
        not report.cotangent_from_finite_table_claimed,
        report.check_count == report.passed == 10,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 643 residual-groupoid probe grammar")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
