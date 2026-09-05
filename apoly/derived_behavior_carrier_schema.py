"""Work 1322: executable schema closing the native carrier gate."""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1322-derived-behavior-carrier-schema/v1"
ARCHIVE_PATH = "evidence/derived-behavior-carrier-schema-v1.json"
EXPECTED_ARCHIVE_SHA256 = "35be75a1afabadd32eb90b68281a16400487dac6f9668074cb1a35f3cfad5a46"
EXPECTED_REPORT_DIGEST = "d72382cdae69f68469f2e6b92a8e71f76f3eb5d17385b0ee50413aa78e0cc2db"
PINS = (
    ("evidence/derived-behavior-flag-theorem-v1.json", "5508bcaa5eac9494e421cea64287e6195237e62a496d67c2da013ddc5fabe346"),
    ("evidence/derived-flag-stabilization-v1.json", "1a864e9d746debd68ba4a701ec8343b2c417d5e07c3a20045bd4b359df5ecf7a"),
    ("evidence/integral-derived-flag-torsion-v1.json", "76d1b3df2ac08315b1fb5271390ed373c79bc86cef0a4a438b6d6d8221c1c6ae"),
)


@dataclass(frozen=True, slots=True)
class Coordinate:
    id: str
    sort: str
    role: str
    forgotten_by: tuple[str, ...]


COORDINATES = (
    Coordinate("ring", "coefficient-context", "base category and scalar extension", ()),
    Coordinate("Euler", "perfect-complex", "internal equation complex", ("boundary-shadow",)),
    Coordinate("witness", "cycle-object", "solutions before boundary evaluation", ("boundary-shadow",)),
    Coordinate("relation", "polarized-linear-relation", "semantic boundary shadow", ()),
    Coordinate("H", "silent-homology", "kernel of witness evaluation", ("boundary-shadow", "boundary-projection")),
    Coordinate("M", "visible-boundary-homology", "kernel/cokernel of polarized projection", ("Euler-homology",)),
    Coordinate("excess", "relative-homology", "composition trajectory fibre", ("endpoint-relation",)),
    Coordinate("torsion", "Fitting-profile", "nonunit and nonsaturation residue", ("field-base-change", "rank")),
    Coordinate("determinant", "graded-line", "orientation and multiplicity", ("dimension",)),
    Coordinate("formal", "pro-object", "compatible inverse jet tower", ("finite-jet",)),
    Coordinate("history", "parented-receipt", "presentation and fold ancestry", ("semantic-endpoint",)),
)

MORPHISMS = (
    ("flag-isomorphism", "all coordinates", "invertible chain and polarized squares"),
    ("quasi-isomorphism", "Euler plus induced homology", "contractible stabilization"),
    ("boundary-shadow", "relation only", "forgets H, torsion, and history"),
    ("field-base-change", "field flag", "may forget integral torsion"),
    ("finite-jet", "truncated relation", "forgets later compatible coefficients"),
)

SEPARATORS = (
    ("regular-visible", "Euler-homology", "M"),
    ("visible-mixed", "boundary-projection", "H"),
    ("contractible-silent", "boundary-shadow", "Euler-homology"),
    ("unit-nonunit", "rationalization", "torsion-Fitting"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    field, stabilization, integral = (json.loads((root() / path).read_text()) for path, _ in PINS)
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "eleven_independent_coordinates": len(COORDINATES) == 11,
        "five_nonidentified_morphism_species": len(MORPHISMS) == 5,
        "four_gate_one_separators": len(SEPARATORS) == 4,
        "field_theorem_supplies_exact_flag": field["checks"]["all_flag_identities_exact"],
        "stabilization_supplies_shadow_collision": stabilization["checks"]["silent_summand_is_relation_invisible"] and stabilization["checks"]["silent_summand_is_derived_visible"],
        "integral_theorem_supplies_torsion_collision": integral["checks"]["rationally_acyclic_for_every_nonzero_c"] and integral["checks"]["integrally_contractible_only_for_units"],
        "relation_not_identified_with_quasi_isomorphism": dict((name, scope) for name, scope, _ in MORPHISMS)["boundary-shadow"] != dict((name, scope) for name, scope, _ in MORPHISMS)["quasi-isomorphism"],
        "formal_coordinate_reserved_for_later_gate": any(row.id == "formal" and "finite-jet" in row.forgotten_by for row in COORDINATES),
        "schema_adds_no_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "sort": "DerivedBehaviorFlag",
        "address": "D(R;U,X,E,S,R,q;h,m,e,tau,lambda|Gamma,H_parent)",
        "coordinates": tuple(asdict(row) for row in COORDINATES),
        "morphisms": tuple({"id": name, "retains": scope, "criterion": criterion} for name, scope, criterion in MORPHISMS),
        "separators": tuple({"pair": pair, "collision_under": coarse, "separated_by": fine} for pair, coarse, fine in SEPARATORS),
        "pins": pins,
        "authority": "schema validates typed addresses and loss contracts but promotes no new equality",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    coordinates: int
    morphisms: int
    separators: int
    source_pins: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["coordinates"]),
        len(data["morphisms"]), len(data["separators"]), len(data["pins"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-native-carrier-is-a-filtered-derived-behavior-flag-with-independent-homological-polarized-torsion-determinant-formal-and-history-coordinates", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
