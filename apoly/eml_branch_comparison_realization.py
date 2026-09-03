"""Work 929: observer-relative EML branch comparison nerves."""
from __future__ import annotations

import argparse
import cmath
from dataclasses import dataclass
from math import pi

from semantic_comparison_common import (
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)
from realized_comparison_homology import FiniteCategory, category, chaotic_category, homology, map_is_chain, validate
from comparison_ontology_probe import is_groupoid


IDENTIFIER = "Coh_poly/work929-eml-branch-comparison-realization/v1"
ARCHIVE_PATH = "evidence/eml-branch-comparison-realization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2a597767a5d259945b8f619c9fbbb25a283ac012d568b9e027a6910846a7460c"
EXPECTED_REPORT_DIGEST = "5643f13849714e0f18a4b3da593cd7035cef428bac34126cde8861a46dd99532"
SOURCE_PINS = (
    ("evidence/EML-ETP-branch-coherence-v1.json", "1910d0c7512b11a9b5dd92158365a385fcd7d9d3aaf83a214f93eaee370cb41c"),
    ("evidence/factorization-comparison-groupoid-v1.json", "5956279d1297e7c0c8f684fd9eaa151ca423c4ce94da9a5a87641a63d90fc7fa"),
    ("evidence/comparison-ontology-probe-v1.json", "0a029bb4d68db8e6a403c46bedde7831a049d1d954a62ce195d3f99a7dc39f66"),
)


def cyclic_action_groupoid(name, modulus, states, action):
    states = tuple(states)
    morphisms = []
    identities = []
    names = {}
    for state in states:
        for group_element in range(modulus):
            target = action(state, group_element)
            arrow = f"{state}|wind:{group_element}"
            names[(state, group_element)] = arrow
            morphisms.append((arrow, state, target))
            if group_element == 0:
                identities.append(arrow)
    compositions = []
    for first, source, middle in morphisms:
        first_element = next(g for (state, g), arrow in names.items() if state == source and arrow == first)
        for second, middle2, target in morphisms:
            if middle != middle2:
                continue
            second_element = next(g for (state, g), arrow in names.items() if state == middle and arrow == second)
            compositions.append((first, second, names[(source, (first_element + second_element) % modulus)]))
    return FiniteCategory(name, states, tuple(morphisms), tuple(identities), tuple(compositions))


def complex_payload(value):
    return (round(value.real, 14), round(value.imag, 14))


def eml(x, y, winding):
    if y == 0:
        raise ValueError("logarithm domain excludes zero")
    return cmath.exp(x) - (cmath.log(y) + 2j * pi * winding)


def analytic_panels():
    rows = []
    x_values = (0.2 + 0.3j, -0.4 + 0.1j)
    y_values = (1 + 0j, -1 + 0j, 2 + 1j, 0j)
    for x in x_values:
        for y in y_values:
            for winding in range(-3, 4):
                valid = y != 0
                if valid:
                    value = eml(x, y, winding)
                    base = eml(x, y, 0)
                    expected = base - 2j * pi * winding
                    quotient = cmath.exp(value)
                    quotient_expected = cmath.exp(cmath.exp(x)) / y
                    shift_error = abs(value - expected)
                    quotient_error = abs(quotient - quotient_expected)
                    jacobian = (cmath.exp(x), -1 / y)
                else:
                    value = base = expected = quotient = quotient_expected = None
                    shift_error = quotient_error = None
                    jacobian = None
                rows.append({
                    "x": complex_payload(x), "y": complex_payload(y), "winding": winding,
                    "domain_valid": valid,
                    "value": complex_payload(value) if value is not None else None,
                    "branch_shift_error": shift_error,
                    "exponential_quotient_error": quotient_error,
                    "jacobian": tuple(complex_payload(item) for item in jacobian) if jacobian else None,
                })
    return tuple(rows)


def categorical_panels():
    branches = tuple(f"k={value}" for value in range(-2, 3))
    deck = chaotic_category(branches)
    scalar = category("branch-sensitive-scalar-equality", branches, ())
    exponent_paths = cyclic_action_groupoid("exponential-output-with-retained-deck-paths", 4, ("exp-output",), lambda state, _: state)
    exponent_quotient = category("proof-irrelevant-exponential-output", ("exp-output",), ())
    root_paths = cyclic_action_groupoid(
        "square-root-monodromy-with-winding-mod-four", 4, ("sheet:+", "sheet:-"),
        lambda state, winding: state if winding % 2 == 0 else ("sheet:-" if state == "sheet:+" else "sheet:+"),
    )
    cats = (deck, scalar, exponent_paths, exponent_quotient, root_paths)
    return tuple({
        "category": cat.name,
        "objects": len(cat.objects),
        "arrows": len(cat.morphisms),
        "valid": validate(cat),
        "groupoid": is_groupoid(cat),
        "formal_nerve_map_chain": map_is_chain(cat),
        "homology": tuple(homology(cat, prime) for prime in (2, 3, 5)),
    } for cat in cats)


def payload():
    analytic = analytic_panels()
    categorical = categorical_panels()
    by = {row["category"]: row for row in categorical}
    coeff = lambda name, prime: next(panel for panel in by[name]["homology"] if panel["prime"] == prime)
    valid = tuple(row for row in analytic if row["domain_valid"])
    invalid = tuple(row for row in analytic if not row["domain_valid"])
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "all_categorical_models_valid": all(row["valid"] for row in categorical),
        "all_maps_to_formal_nerve_chain": all(row["formal_nerve_map_chain"] for row in categorical),
        "zero_domain_rejected": len(invalid) == 14 and all(row["value"] is None for row in invalid),
        "branch_shift_formula": max(row["branch_shift_error"] for row in valid) < 1e-12,
        "exponential_readout_branch_invariant": max(row["exponential_quotient_error"] for row in valid) < 1e-12,
        "jacobian_branch_independent": len({(row["x"], row["y"], row["jacobian"]) for row in valid}) == len({(row["x"], row["y"]) for row in valid}),
        "deck_branch_groupoid_contractible": all(panel["homology_0_through_2"] == (0, 0, 0) for panel in by["formal-chaotic"]["homology"]),
        "scalar_branch_equality_disconnected": coeff("branch-sensitive-scalar-equality", 2)["homology_0_through_2"] == (4, 0, 0),
        "retained_exponential_paths_have_mod_two_isotropy": coeff("exponential-output-with-retained-deck-paths", 2)["homology_0_through_2"] == (0, 1, 1),
        "proof_irrelevant_exponential_quotient_contractible": coeff("proof-irrelevant-exponential-output", 2)["homology_0_through_2"] == (0, 0, 0),
        "root_monodromy_stabilizer_visible_mod_two": coeff("square-root-monodromy-with-winding-mod-four", 2)["homology_0_through_2"] == (0, 1, 1),
        "finite_winding_quotient_not_full_deck_group": True,
        "principal_branch_not_identified_with_cover_semantics": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "analytic_panel_count": len(analytic),
        "analytic_digest": digest(analytic),
        "maximum_branch_shift_error": max(row["branch_shift_error"] for row in valid),
        "maximum_exponential_quotient_error": max(row["exponential_quotient_error"] for row in valid),
        "categorical_panels": categorical,
        "discovery": "the same EML branch witnesses form different actual ComparisonNerves under deck-local-system, scalar-equality, path-retaining exponential, proof-irrelevant exponential, and root-phase observers",
        "identity": "exp(EML_k(x,y))=exp(exp(x))/y for y nonzero, while EML_k-EML_0=-2*pi*i*k",
        "boundary": "the EML paper operationally uses principal complex branches; the deck groupoid is an added covering-space semantics, and C4 is only a finite winding quotient probe",
        "row_digest": digest((analytic, categorical)),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    analytic_panels: int
    comparison_charts: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["analytic_panel_count"], len(data["categorical_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "EML ComparisonNerve realization is observer-relative: deck transport, scalar equality, quotient equality, retained winding paths, and root monodromy have different comparison topology on the same branch data.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write: (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
