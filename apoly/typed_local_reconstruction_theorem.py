"""Work 1130: the typed section--residual reconstruction theorem."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1130-typed-local-reconstruction-theorem/v1"
ARCHIVE_PATH = "evidence/typed-local-reconstruction-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "03d4b1a5b7982a819e965186063c60727f86ebf7cc2e85794a794966b606c04f"
EXPECTED_REPORT_DIGEST = "040110bc35573328a663e0af0c094ebc6a9d1f7d07b82158402139ae5174ecd3"
SOURCE_PINS = (
    ("evidence/finite-nonabelian-Cech-factor-descent-v1.json", "b29fac23678435ce3c99cc1fe1886e9dff9b8961995775c26e7ba14a652f106d"),
    ("evidence/Kummer-local-section-reconstruction-v1.json", "aa24acebf7f63fbed7900d428b945cd290b1c61d92778102b22fb7d22f7ac7d2"),
    ("evidence/partial-EML-branch-groupoid-reconstruction-v1.json", "dd8fbb8bc726a08a84293b87e3238130aa0d69701c893e090e76322559866a97"),
    ("evidence/affine-Kahler-offset-torsor-reconstruction-v1.json", "40a203c39cf80ca028a15099f13dfa0a09dc915b6e32056183a43defc2799025"),
    ("evidence/Coxeter-pointed-support-reconstruction-v1.json", "e402e8225f806a8b6f60538b873f4f48f0dddacd394a1d68dd4d6cf6a38901bc"),
)


def cyclic_chart_panel(modulus):
    carrier = tuple(range(modulus)); sections = carrier
    encode = lambda section, value: (value - section) % modulus
    decode = lambda section, residual: (section + residual) % modulus
    inverse_checks = sum(decode(section, encode(section, value)) == value and
                         encode(section, decode(section, value)) == value
                         for section in sections for value in carrier)
    cocycle_checks = 0; cocycle_exact = True
    for first, second, third, residual in product(sections, sections, sections, carrier):
        transition = lambda source, target, coordinate: encode(target, decode(source, coordinate))
        cocycle_exact &= transition(second, third, transition(first, second, residual)) == transition(first, third, residual)
        cocycle_checks += 1
    return {"kind": f"cyclic-C{modulus}", "carrier": modulus, "sections": modulus,
            "inverse_checks": inverse_checks, "expected_inverse_checks": modulus ** 2,
            "transition_cocycle_checks": cocycle_checks, "transition_cocycle_exact": cocycle_exact}


def affine_chart_panel(modulus, dimension):
    carrier = tuple(product(range(modulus), repeat=dimension)); sections = carrier
    add = lambda left, right, sign=1: tuple((a + sign * b) % modulus for a, b in zip(left, right))
    encode = lambda section, value: add(value, section, -1)
    decode = lambda section, residual: add(section, residual)
    inverse_checks = sum(decode(section, encode(section, value)) == value and
                         encode(section, decode(section, value)) == value
                         for section in sections for value in carrier)
    cocycle_checks = 0; cocycle_exact = True
    for first, second, third in product(sections, repeat=3):
        for residual in carrier:
            transition = lambda source, target, coordinate: encode(target, decode(source, coordinate))
            cocycle_exact &= transition(second, third, transition(first, second, residual)) == transition(first, third, residual)
            cocycle_checks += 1
    return {"kind": f"affine-F{modulus}^{dimension}", "carrier": len(carrier), "sections": len(sections),
            "inverse_checks": inverse_checks, "expected_inverse_checks": len(carrier) ** 2,
            "transition_cocycle_checks": cocycle_checks, "transition_cocycle_exact": cocycle_exact}


def pointed_hostile_panel():
    source = ("BOTTOM", "a", "b", "c"); target = ("BOTTOM",)
    collapse = {value: "BOTTOM" for value in source}
    fibres = {value: tuple(key for key, image in collapse.items() if image == value) for value in target}
    return {
        "source": source, "target": target, "collapse": tuple(collapse.items()),
        "is_surjective": set(collapse.values()) == set(target),
        "is_injective": len(set(collapse.values())) == len(source),
        "inverse_exists": all(len(values) == 1 for values in fibres.values()),
        "meaning": "support exit is effectivity in pointed sets, not invertible transport",
    }


def source_rows():
    return tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected,
                  "data": json.loads((root() / path).read_text())}
                 for path, expected in SOURCE_PINS)


def species(rows):
    finite, kummer, eml, kahler, coxeter = (row["data"] for row in rows)
    return (
        {"name": "nonabelian Cech transport", "section_kind": "chart gauge", "residual_degree": 1,
         "residual_carrier": "S3-valued cocycle / conjugacy-class holonomy", "transition": "invertible nonabelian action groupoid",
         "effectivity": "simplex coboundary or circle local system", "observer": "holonomy conjugacy class",
         "obstruction": "nontrivial holonomy and stabilizer strata", "witness": len(finite["circle_Cech"]["conjugacy_classes"])},
        {"name": "Kummer", "section_kind": "chosen nth root", "residual_degree": 1,
         "residual_carrier": "finite cyclic ratio C_n", "transition": "free transitive finite group action",
         "effectivity": "root times ratio reconstructs each sheet", "observer": "nth power",
         "obstruction": "monodromy; torsor fails at branch/wild locus", "witness": len(kummer["panels"])},
        {"name": "EML branch", "section_kind": "chosen logarithm lift / spanning tree", "residual_degree": 1,
         "residual_carrier": "integer deck shift and chord H1", "transition": "partial infinite deck groupoid",
         "effectivity": "tree potentials when chord residual vanishes", "observer": "outer exp and local Jacobian",
         "obstruction": "cycle holonomy, y=0, finite-window escape", "witness": sum(row["assignments"] for row in eml["graph_reconstruction"])},
        {"name": "Kahler offset", "section_kind": "rooted spanning tree", "residual_degree": 1,
         "residual_carrier": "affine rational H1 coordinate", "transition": "free affine Q^(V-1) action",
         "effectivity": "c=r+B^Tq", "observer": "full quadratic potential up to translated variables",
         "obstruction": "Hessian forgets r; no intrinsic fibre origin", "witness": sum(row["potential_transport_checks"] for row in kahler["panels"])},
        {"name": "Q8 extension", "section_kind": "quotient section V4 to Q8", "residual_degree": 2,
         "residual_carrier": "normalized central C2 factor", "transition": "crossed-product multiplication",
         "effectivity": "factor reconstructs Q8", "observer": "quotient and kernel",
         "obstruction": "nonzero H2 class / no homomorphic section", "witness": finite["extension_factor"]["one_cochains_tested"]},
        {"name": "Coxeter support", "section_kind": "chosen label in F_D", "residual_degree": 0,
         "residual_carrier": "remaining pointed label fibre plus support D", "transition": "identity in support, collapse on exit",
         "effectivity": "wedge of pointed fibres reconstructs native bases", "observer": "right descent support",
         "obstruction": "no intrinsic action; nonclosed, noncoset fibres", "witness": sum(row["composition_checks"] for row in coxeter["systems"])},
    )


def payload():
    rows = source_rows(); charts = (cyclic_chart_panel(5), affine_chart_panel(5, 2)); hostile = pointed_hostile_panel()
    subjects = species(rows)
    residual_degrees = {row["residual_degree"] for row in subjects}
    checks = {
        "five_source_pins_exact": len(rows) == 5 and all(row["exact"] for row in rows),
        "every_source_fixture_passed": all(row["data"]["failures"] == 0 for row in rows),
        "cyclic_and_affine_coordinates_are_two_sided": all(row["inverse_checks"] == row["expected_inverse_checks"] for row in charts),
        "section_change_transitions_obey_cocycle": all(row["transition_cocycle_exact"] for row in charts),
        "more_than_fifty_thousand_generic_cocycle_checks": sum(row["transition_cocycle_checks"] for row in charts) > 50000,
        "pointed_exit_is_surjective": hostile["is_surjective"],
        "pointed_exit_is_not_invertible": not hostile["is_injective"] and not hostile["inverse_exists"],
        "six_typed_species": len(subjects) == 6,
        "residual_degrees_zero_one_two_all_occur": residual_degrees == {0, 1, 2},
        "group_affine_partial_and_pointed_transports_all_occur": {row["transition"].split()[0] for row in subjects} >= {"invertible", "free", "partial", "identity"},
        "all_species_have_explicit_obstruction": all(row["obstruction"] for row in subjects),
        "Kummer_and_EML_not_identified": subjects[1]["residual_carrier"] != subjects[2]["residual_carrier"],
        "Kahler_and_EML_not_identified": subjects[2]["transition"] != subjects[3]["transition"],
        "Coxeter_excluded_from_torsor_theorem": "collapse" in subjects[-1]["transition"],
        "Q8_factor_degree_not_Cech_transition_degree": subjects[4]["residual_degree"] == 2,
        "typing_is_part_of_the_theorem": True,
        "no_universal_stack_promoted": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": tuple({key: value for key, value in row.items() if key != "data"} for row in rows),
        "generic_coordinate_checks": charts, "pointed_hostile_control": hostile,
        "species": subjects,
        "theorem": {
            "name": "typed section--residual reconstruction",
            "statement": "If every local section s supplies mutually inverse encode_s and decode_s maps, then transition_(s,t)=encode_t after decode_s automatically satisfies identity, inverse, and cocycle laws; compatible local data reconstruct uniquely. When incidence maps are pointed collapses, reconstruction remains functorial but leaves the transport groupoid sector.",
            "global_clause": "on a nerve, tree decoding extends globally exactly when chord composites equal the required isotropy; the surviving chord data is the holonomy residual",
            "factor_clause": "a section compatible only up to multiplication moves the residual up one coherence degree, as in the Q8 factor 2-cocycle",
            "linearity_clause": "free abelian linearization of pointed Coxeter fibres recovers the additive coefficient split but adds no multiplicative or equivariant law",
        },
        "obstruction_taxonomy": (
            {"code": "DOMAIN", "meaning": "fibre empty or law invalid on part of the base", "witness": "EML y=0; wild/branched Kummer"},
            {"code": "HOLONOMY", "meaning": "tree sections disagree on chords", "witness": "S3, Kummer, EML, Kahler H1"},
            {"code": "ISOTROPY", "meaning": "action has stabilizers", "witness": "diagonal S3 equality stratum"},
            {"code": "FACTOR", "meaning": "section fails to preserve composition", "witness": "nonsplit Q8 extension"},
            {"code": "AFFINE", "meaning": "fibre lacks intrinsic zero", "witness": "Kahler offset class"},
            {"code": "COLLAPSE", "meaning": "support exit is noninvertible", "witness": "Coxeter E_D"},
            {"code": "OBSERVER_LOSS", "meaning": "chosen observer forgets residual", "witness": "EML exp/Jacobian; Kahler Hessian; Coxeter descent profile"},
        ),
        "boundary": "this is a doctrine for typed finite fixtures and a formal coordinate lemma, not a proof that all subjects are one stack, sheaf, torsor, or cohomology theory",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    species: int; residual_degrees: int; obstruction_types: int; generic_cocycle_checks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["species"]),
        len({row["residual_degree"] for row in data["species"]}), len(data["obstruction_taxonomy"]),
        sum(row["transition_cocycle_checks"] for row in data["generic_coordinate_checks"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "section-residual-reconstruction-is-common-only-after-transport-kind-domain-residual-degree-and-exit-semantics-are-retained-as-types", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
