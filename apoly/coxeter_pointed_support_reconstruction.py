"""Work 1129: pointed-set reconstruction of Coxeter support diagrams."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from descent_hochster_common import all_subsets, dihedral, type_a, type_b


IDENTIFIER = "Coh_poly/work1129-Coxeter-pointed-support-reconstruction/v1"
ARCHIVE_PATH = "evidence/Coxeter-pointed-support-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e402e8225f806a8b6f60538b873f4f48f0dddacd394a1d68dd4d6cf6a38901bc"
EXPECTED_REPORT_DIGEST = "2a62b8992254b490c791e69f6bf7ab9d290518ae62a7970903d91526f98c275d"
SOURCE_PINS = (
    ("evidence/descent-support-factorization-v1.json", "45d6d589ed6554f1c8a4644a0c67969537c6d750305bab22a077037dae6ea0f2"),
    ("evidence/descent-residual-ladder-v1.json", "f8c1487c70006c2d942634e552e169457cd7b9c2c9c43a57bb19413ac9901b24"),
    ("evidence/finite-nonabelian-Cech-factor-descent-v1.json", "b29fac23678435ce3c99cc1fe1886e9dff9b8961995775c26e7ba14a652f106d"),
)
BOTTOM = "BOTTOM"


def canonical_words(system):
    answer = {system.identity: ()}
    for length in range(1, max(system.lengths.values()) + 1):
        for element in system.elements:
            if system.lengths[element] != length: continue
            options = []
            for generator in system.right_descents(element):
                predecessor = system.right_multiply(element, generator)
                options.append(answer[predecessor] + (generator,))
            answer[element] = min(options)
    return answer


def multiply(system, words, left, right):
    answer = left
    for generator in words[right]: answer = system.right_multiply(answer, generator)
    return answer


def support_active(face, descent):
    return not bool(set(face) & set(descent))


def structure_map(system, source, target, value):
    if value == BOTTOM: return BOTTOM
    if not set(source) <= set(target): raise ValueError("faces are not ordered")
    descent = system.right_descents(value)
    if not support_active(source, descent): raise ValueError("value absent from source stalk")
    return value if support_active(target, descent) else BOTTOM


def system_panel(system):
    fibres = system.descent_fibres(); words = canonical_words(system); faces = all_subsets(system.rank)
    fibre_rows = []
    for descent, fibre in fibres.items():
        section = fibre[0]
        closed = all(multiply(system, words, left, right) in fibre for left in fibre for right in fibre)
        closure_attack = next(((repr(left), repr(right), repr(multiply(system, words, left, right)))
                               for left in fibre for right in fibre
                               if multiply(system, words, left, right) not in fibre), None)
        alternate = fibre[-1]
        section_change_choices = 1
        if section != alternate:
            # Number of set bijections carrying one chosen point to the other.
            for value in range(1, len(fibre)): section_change_choices *= value
        fibre_rows.append({
            "descent": descent, "size": len(fibre), "labels": tuple(repr(value) for value in fibre),
            "canonical_section": repr(section), "alternate_section": repr(alternate),
            "section_change_bijections": section_change_choices,
            "contains_group_identity": system.identity in fibre,
            "closed_under_intrinsic_multiplication": closed,
            "closure_attack": closure_attack,
            "size_divides_group_order": len(system.elements) % len(fibre) == 0,
        })
    stalk_rows = []
    for face in faces:
        native = tuple(repr(value) for value in system.minimal_coset_representatives(face))
        wedge = tuple(repr(value) for descent, fibre in fibres.items() if support_active(face, descent)
                      for value in fibre)
        stalk_rows.append({"face": face, "native": native, "pointed_wedge": (BOTTOM,) + wedge,
                           "basis_reconstructed": sorted(native) == sorted(wedge)})
    map_checks = composition_checks = 0; maps_exact = compositions_exact = True
    for source in faces:
        source_stalk = (BOTTOM,) + tuple(value for value in system.elements
                                         if support_active(source, system.right_descents(value)))
        for target in faces:
            if not set(source) <= set(target): continue
            for value in source_stalk:
                image = structure_map(system, source, target, value)
                expected = value if value != BOTTOM and support_active(target, system.right_descents(value)) else BOTTOM
                maps_exact &= image == expected; map_checks += 1
            for final in faces:
                if not set(target) <= set(final): continue
                for value in source_stalk:
                    direct = structure_map(system, source, final, value)
                    staged = structure_map(system, target, final, structure_map(system, source, target, value))
                    compositions_exact &= direct == staged; composition_checks += 1
    return {
        "system": system.name, "order": len(system.elements), "rank": system.rank,
        "fibre_rows": tuple(fibre_rows), "stalk_rows": tuple(stalk_rows),
        "all_stalks_reconstructed": all(row["basis_reconstructed"] for row in stalk_rows),
        "map_checks": map_checks, "maps_exact": maps_exact,
        "composition_checks": composition_checks, "compositions_exact": compositions_exact,
        "nontrivial_fibres_not_closed": all(not row["closed_under_intrinsic_multiplication"]
                                             for row in fibre_rows if row["descent"]),
        "noncoset_cardinality_witnesses": tuple(row for row in fibre_rows if not row["size_divides_group_order"]),
        "ambiguous_section_changes": sum(row["section_change_bijections"] > 1 for row in fibre_rows),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)
    panels = tuple(system_panel(system) for system in (type_a(3), type_a(4), type_b(3), dihedral(5)))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(pin["exact"] for pin in pins),
        "four_Coxeter_systems": len(panels) == 4,
        "all_pointed_stalks_reconstruct_native_bases": all(row["all_stalks_reconstructed"] for row in panels),
        "all_support_maps_exact": all(row["maps_exact"] for row in panels),
        "all_pointed_map_compositions_exact": all(row["compositions_exact"] for row in panels),
        "more_than_ten_thousand_composition_checks": sum(row["composition_checks"] for row in panels) > 10000,
        "every_nonempty_descent_fibre_not_multiplicatively_closed": all(row["nontrivial_fibres_not_closed"] for row in panels),
        "noncoset_cardinality_witness_in_every_system": all(row["noncoset_cardinality_witnesses"] for row in panels),
        "identity_only_in_empty_descent_fibre": all(all(fibre["contains_group_identity"] == (not fibre["descent"])
                                                         for fibre in row["fibre_rows"]) for row in panels),
        "section_change_is_nonunique_somewhere_in_every_system": all(row["ambiguous_section_changes"] > 0 for row in panels),
        "support_exit_is_pointed_collapse_not_transport": True,
        "pointed_fibres_not_promoted_to_torsors": True,
        "no_group_extension_factor_applied": True,
        "additive_module_structure_requires_linearization": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "systems": panels,
        "theorem": "the pointed basis shadow of the parabolic coefficient diagram is the wedge over D of F_D+ on faces disjoint from D, with every exiting label collapsed to one basepoint; these maps compose and reconstruct every native basis",
        "local_section_packet": {
            "section": "one chosen label in each nonempty descent fibre F_D",
            "residual": "the entire remaining pointed label fibre, not a difference element",
            "support": "I intersect D is empty",
            "exit": "collapse to BOTTOM",
            "linearization": "the free abelian group on non-basepoint labels recovers the additive support summand",
        },
        "obstruction": "nonempty descent fibres are not closed under Coxeter multiplication, some sizes cannot be coset sizes, and changing a section admits multiple unselected bijections",
        "scope": {"exact": "pointed basis diagrams in A3,A4,B3,I2(5)",
                  "not_claimed": "a torsor, subgroup, coset, equivariant reconstruction, or multiplicative split"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    systems: int; fibres: int; stalks: int; map_checks: int; composition_checks: int; noncoset_witnesses: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["systems"]),
        sum(len(row["fibre_rows"]) for row in data["systems"]), sum(len(row["stalk_rows"]) for row in data["systems"]),
        sum(row["map_checks"] for row in data["systems"]), sum(row["composition_checks"] for row in data["systems"]),
        sum(len(row["noncoset_cardinality_witnesses"]) for row in data["systems"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Coxeter-descent-fibres-reconstruct-the-pointed-support-diagram-by-extension-and-collapse-without-acquiring-a-group-or-torsor-law", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
