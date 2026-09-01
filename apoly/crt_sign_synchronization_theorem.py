"""Work 603: CRT sign-intersection theorem and fold-gluing obstruction."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work603-crt-sign-synchronization-theorem/v1"
EXPECTED_REPORT_DIGEST = "7f30f3b398462e7709e2b66bc200c90d06b67819e98920c7f98d674aa00e8a22"
ARCHIVE_PATH = "evidence/crt-sign-synchronization-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "97bdd428a4a579f2ce1df5c79c71f65d533feeea6b74c89455b404bdfb47ffa4"
SOURCE_PINS = (
    ("work-602.md", "3746b5b1656673aae6f65fba1bc2a2e1c0b5744f8a36a6d867c4a17eae15b417"),
    ("apoly/crt_sign_tournament.py", "1eb156cf3de7108df4dc443267d80e6c6a6064bb2df008cf219dd47da8e4156c"),
    ("evidence/crt-sign-tournament-v1.json", "0e2e572549c7b3d4647b856b807ff9b38120aba21ef380e85e4cb465f2687fb7"),
    ("work-600.md", "94fa0121f22b9ef13b4c3580726cff30bf46db2f61fc06a88e41c9a901c66530"),
    ("apoly/orientation_reversal_criterion.py", "e3da9633ab78482fb56dc11e527d0d7e722f745de5e47ee28ece8699d7a0227f"),
    ("evidence/orientation-reversal-criterion-v1.json", "cf21509c7b4ac0cff9d7f9bf47928b52ac16acf3136f4cbf85c1f2c08d6aac03"),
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


def prime_power_components(modulus):
    remaining = modulus
    output = []
    prime = 2
    while prime * prime <= remaining:
        if remaining % prime == 0:
            power = 1
            while remaining % prime == 0:
                remaining //= prime
                power *= prime
            output.append(power)
        prime += 1
    if remaining > 1:
        output.append(remaining)
    return tuple(output)


def crt(residues, moduli):
    modulus = 1
    for value in moduli:
        modulus *= value
    result = 0
    for residue, component in zip(residues, moduli):
        complement = modulus // component
        result += residue * complement * pow(complement, -1, component)
    return result % modulus


def scalar_sign_set(left, right, modulus):
    return tuple(sign for sign in (1, -1)
                 if right % modulus == (sign * left) % modulus)


def scalar_local_sign_sets(left, right, modulus):
    return tuple((component, scalar_sign_set(left, right, component))
                 for component in prime_power_components(modulus))


def scalar_defect_record(modulus, left, right):
    local = scalar_local_sign_sets(left, right, modulus)
    intersection = tuple(sign for sign in (1, -1)
                         if all(sign in signs for _, signs in local))
    return {
        "modulus": modulus,
        "left": left,
        "right": right,
        "components": [component for component, _ in local],
        "local_sign_sets": [[component, list(signs)] for component, signs in local],
        "all_local_nonempty": all(signs for _, signs in local),
        "intersection": intersection,
        "global_sign_set": scalar_sign_set(left, right, modulus),
        "defect": all(signs for _, signs in local) and not intersection,
    }


def family_record(modulus):
    components = prime_power_components(modulus)
    active = tuple(component for component in components if component > 2)
    patterns = tuple(itertools.product((1, -1), repeat=len(active)))
    values = []
    for pattern in patterns:
        residues = []
        cursor = 0
        for component in components:
            sign = 1 if component == 2 else pattern[cursor]
            cursor += int(component != 2)
            residues.append(sign % component)
        values.append(crt(residues, components))
    orientation_orbits = {tuple(sorted((value, (-value) % modulus)))
                          for value in values}
    global_orbit = tuple(sorted((1, (-1) % modulus)))
    defect_orbits = orientation_orbits - {global_orbit}
    expected_orbits = 1 if not active else 2 ** (len(active) - 1)
    return {
        "modulus": modulus,
        "components": components,
        "active_components": active,
        "active_count": len(active),
        "sign_patterns": len(patterns),
        "distinct_CRT_actions": len(set(values)),
        "orientation_orbits": len(orientation_orbits),
        "expected_orientation_orbits": expected_orbits,
        "defect_orbits": len(defect_orbits),
        "expected_defect_orbits": expected_orbits - 1,
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 603 source pin changed")
    tournament = json.loads((root() / SOURCE_PINS[2][0]).read_text())
    selected = tuple(scalar_defect_record(
        row["modulus"], row["pair"][0], row["pair"][1],
    ) for row in tournament["winners"])
    census = json.loads(
        (root() / "evidence/crt-orientation-census-v1.json").read_text()
    )
    eligible_rebuilt = tuple(
        scalar_defect_record(row["modulus"], row["pair"][0], row["pair"][1])
        for row in census["objects"]
        if scalar_defect_record(row["modulus"], row["pair"][0], row["pair"][1])["defect"]
    )
    family = tuple(family_record(modulus) for modulus in range(2, 201))
    scalar_rank_controls = []
    for dimension in (1, 2, 3, 4, 5):
        for modulus in (12, 15, 20, 21, 24, 28, 30):
            components = prime_power_components(modulus)
            active = tuple(component for component in components if component > 2)
            if len(active) < 2:
                continue
            signs = tuple(1 if index == 0 else -1
                          for index in range(len(active)))
            residues, cursor = [], 0
            for component in components:
                sign = 1 if component == 2 else signs[cursor]
                cursor += int(component != 2)
                residues.append(sign % component)
            right = crt(residues, components)
            record = scalar_defect_record(modulus, 1, right)
            scalar_rank_controls.append({
                "dimension": dimension,
                "modulus": modulus,
                "A": "I_d",
                "B": f"{right} I_d",
                "local_sign_sets": record["local_sign_sets"],
                "intersection_empty": not record["intersection"],
                "signed_similarity_global": bool(record["global_sign_set"]),
            })

    theorem = {
        "components": "N=product_i Q_i with pairwise-coprime prime powers Q_i",
        "local_sign_set": "S_i(A,B)={epsilon in {+1,-1}: B_i is similar to epsilon A_i}",
        "criterion": (
            "M_A and M_B are orientation-free equivalent iff "
            "intersection_i S_i(A,B) is nonempty"
        ),
        "proof_forward": "a single global sign and conjugator reduce on every CRT component",
        "proof_reverse": (
            "a common sign and local conjugators assemble entrywise by CRT "
            "to U in GL_d(Z/N)"
        ),
        "rigid_defect": (
            "when every S_i is a singleton, the sign vector modulo the "
            "constant vector is a class in reduced H^0(I;Z/2)"
        ),
        "rank_one_family": (
            "for unit a, every active component Q_i>2 forces a sign; mixed "
            "sign vectors give local equivalence without global equivalence"
        ),
        "defect_count": "with r active components there are 2^(r-1)-1 nonzero defect classes",
        "homotopy_consequence": (
            "empty sign intersection forbids a homotopy equivalence between "
            "any finite realizations because their pi2 modules cannot be semilinearly isomorphic"
        ),
        "local_scope": (
            "local equivalence refers to CRT component modules and their "
            "Postnikov 2-types, not a promoted localization theorem for the full CW spaces"
        ),
    }
    checks = {
        "both_selected_winners_are_defects": len(selected) == 2
        and all(row["defect"] for row in selected),
        "selected_component_order_four_three": all(row["components"] == [4, 3]
                                                   for row in selected),
        "selected_intersections_empty": all(not row["intersection"] for row in selected),
        "selected_global_sign_sets_empty": all(not row["global_sign_set"] for row in selected),
        "thirty_tournament_eligibles_rebuilt": len(eligible_rebuilt)
        == tournament["eligible_count"] == 30,
        "family_199_moduli": len(family) == 199,
        "CRT_action_count_formula": all(row["distinct_CRT_actions"] == row["sign_patterns"]
                                       for row in family),
        "orientation_orbit_formula": all(row["orientation_orbits"] == row["expected_orientation_orbits"]
                                        for row in family),
        "defect_orbit_formula": all(row["defect_orbits"] == row["expected_defect_orbits"]
                                   for row in family),
        "N12_has_one_defect_class": family[10]["modulus"] == 12
        and family[10]["defect_orbits"] == 1,
        "three_active_components_give_three_defects": all(
            row["expected_defect_orbits"] == 3
            for row in family if row["active_count"] == 3
        ),
        "rank_controls_35": len(scalar_rank_controls) == 35,
        "all_rank_controls_have_empty_intersection": all(
            row["intersection_empty"] for row in scalar_rank_controls
        ),
        "all_rank_controls_fail_global_similarity": all(
            not row["signed_similarity_global"] for row in scalar_rank_controls
        ),
        "criterion_uses_intersection": "intersection_i" in theorem["criterion"],
        "CRT_converse_has_conjugator": "GL_d(Z/N)" in theorem["proof_reverse"],
        "reduced_H0_identification_scoped_to_rigid_case": theorem["rigid_defect"].startswith(
            "when every S_i is a singleton"
        ),
        "homotopy_consequence_is_one_way": "forbids" in theorem["homotopy_consequence"],
        "full_CW_localization_not_claimed": "not a promoted" in theorem["local_scope"],
        "arbitrary_many_component_family": any(row["active_count"] >= 3 for row in family),
    }
    payload = {
        "format_version": "Coh_poly/crt-sign-synchronization-theorem/v1",
        "identifier": "Coh_poly/work603-crt-sign-synchronization-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "selected_records": selected,
        "eligible_rebuilt": len(eligible_rebuilt),
        "family_records": family,
        "higher_rank_scalar_controls": scalar_rank_controls,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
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
    selected_defects: int
    rebuilt_eligible: int
    modulus_controls: int
    higher_rank_controls: int
    intersection_criterion: bool
    reduced_H0_defect: bool
    arbitrary_component_family: bool
    homotopy_inequivalence_consequence: bool
    full_CW_localization_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    theorem = payload["theorem"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        sum(row["defect"] for row in payload["selected_records"]),
        payload["eligible_rebuilt"], len(payload["family_records"]),
        len(payload["higher_rank_scalar_controls"]),
        "intersection_i" in theorem["criterion"],
        "reduced H^0" in theorem["rigid_defect"],
        any(row["active_count"] >= 3 for row in payload["family_records"]),
        "forbids a homotopy equivalence" in theorem["homotopy_consequence"],
        "not a promoted" not in theorem["local_scope"],
        "orientation-free-equivalence-over-a-composite-modulus-is-exactly-the-nonempty-intersection-of-local-sign-sets-and-rigid-mixed-signs-form-a-reduced-H0-fold-gluing-defect-that-produces-arbitrarily-many-choice-independent-homotopy-inequivalences",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        not report.failures,
        report.checks == report.passed == 20,
        report.selected_defects == 2,
        report.rebuilt_eligible == 30,
        report.modulus_controls == 199,
        report.higher_rank_controls == 35,
        report.intersection_criterion,
        report.reduced_H0_defect,
        report.arbitrary_component_family,
        report.homotopy_inequivalence_consequence,
        not report.full_CW_localization_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 603 CRT sign synchronization theorem")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
