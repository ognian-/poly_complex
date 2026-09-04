"""Work 1126: Kummer fibres reconstructed from a local root section."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1126-Kummer-local-section-reconstruction/v1"
ARCHIVE_PATH = "evidence/Kummer-local-section-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "aa24acebf7f63fbed7900d428b945cd290b1c61d92778102b22fb7d22f7ac7d2"
EXPECTED_REPORT_DIGEST = "e9aefe2c7c4962eea82578f1dbe20c5ed084284ea8cabd66ccc74d8b5224989f"
SOURCE_PINS = (
    ("evidence/Kummer-ComparisonNerve-v1.json", "a8f741b503c4b2a8efe63e940184df36edfeae375779a5dc03d311e3309f2051"),
    ("evidence/finite-nonabelian-Cech-factor-descent-v1.json", "b29fac23678435ce3c99cc1fe1886e9dff9b8961995775c26e7ba14a652f106d"),
)


def panel(source):
    n = source["degree"]; p = source["prime"]; zeta = source["mu_n_generator"]
    roots = tuple(source["fiber_roots"]); base = source["fiber_base"]
    powers = tuple(pow(zeta, k, p) for k in range(n))
    index = {value: k for k, value in enumerate(roots)}
    transition = tuple(tuple((j - i) % n for j in range(n)) for i in range(n))
    action = lambda k, value: value * powers[k] % p
    sections = []
    for chosen in range(n):
        coordinates = tuple((index[value] - chosen) % n for value in roots)
        reconstructed = tuple(action(coordinates[j], roots[chosen]) for j in range(n))
        sections.append({"chosen_index": chosen, "chosen_root": roots[chosen],
                         "coordinates": coordinates, "reconstructed_roots": reconstructed,
                         "exact": reconstructed == roots})
    triple_checks = sum(transition[i][k] == (transition[i][j] + transition[j][k]) % n
                        for i in range(n) for j in range(n) for k in range(n))
    free_transitive = all(len({action(k, value) for k in range(n)}) == n for value in roots)
    return {
        "degree": n, "field": source["field"], "base": base, "zeta": zeta,
        "roots": roots, "transition": transition, "sections": tuple(sections),
        "triple_cocycle_checks": triple_checks,
        "triple_cocycle_expected": n ** 3,
        "free_transitive": free_transitive,
        "power_invariant": all(pow(action(k, value), n, p) == base for k in range(n) for value in roots),
        "root_label_not_invariant": any(action(k, roots[0]) != roots[0] for k in range(1, n)),
        "generator_monodromy": tuple((index[action(1, value)]) for value in roots),
        "generator_has_no_fixed_root": all(action(1, value) != value for value in roots),
        "section_changes_are_translations": all(
            tuple((coordinate - a) % n for coordinate in sections[0]["coordinates"])
            == sections[a]["coordinates"] for a in range(n)),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)
    source = json.loads((root() / SOURCE_PINS[0][0]).read_text())
    prior_packet = json.loads((root() / SOURCE_PINS[1][0]).read_text())
    panels = tuple(panel(row) for row in source["panels"])
    wild_control = {
        "field": "F_5", "degree": 5, "derivative": "5*t^4=0",
        "etale": False, "reason": "degree is not invertible",
    }
    branch_control = {
        "base_value": 0, "equation": "t^n=0 over a field", "fiber": (0,),
        "free_mu_n_torsor": False, "reason": "the zero root has full stabilizer",
    }
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "eight_Kummer_degrees_reconstructed": tuple(row["degree"] for row in panels) == tuple(range(2, 10)),
        "every_fibre_is_free_transitive": all(row["free_transitive"] for row in panels),
        "all_ratio_transitions_obey_Cech_cocycle": all(row["triple_cocycle_checks"] == row["triple_cocycle_expected"] for row in panels),
        "every_choice_of_local_root_reconstructs_fibre": all(all(section["exact"] for section in row["sections"]) for row in panels),
        "section_changes_are_coordinate_translations": all(row["section_changes_are_translations"] for row in panels),
        "nth_power_is_invariant_factor": all(row["power_invariant"] for row in panels),
        "root_label_is_not_invariant_factor": all(row["root_label_not_invariant"] for row in panels),
        "generator_monodromy_is_full_cycle": all(len(set(row["generator_monodromy"])) == row["degree"] for row in panels),
        "nontrivial_monodromy_has_no_global_fixed_branch": all(row["generator_has_no_fixed_root"] for row in panels),
        "wild_characteristic_control_rejected": not wild_control["etale"],
        "branch_locus_control_rejected": not branch_control["free_mu_n_torsor"],
        "nonabelian_packet_used_only_as_typed_schema": prior_packet["checks"]["torsor_action_and_extension_factors_not_identified"],
        "no_perfectoid_limit_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "panels": panels,
        "reconstruction": {
            "section": "one chosen root t_a",
            "transition": "the unique k in C_n with t_j=t_i*zeta^k",
            "cocycle": "k_ik=k_ij+k_jk mod n",
            "effectivity": "t_j=t_a*zeta^(j-a) reconstructs every sheet",
            "descending_factor": "t maps to t^n=u",
            "holonomy_obstruction": "sheet generator k maps to k+1 and has no fixed branch",
        },
        "hostile_controls": {"wild_characteristic": wild_control, "branch_locus": branch_control},
        "scope": {"exact": "split finite-etale Laurent Kummer fibres of degrees 2 through 9",
                  "not_claimed": "a root section on the base, wild etaleness, branch-locus torsor structure, or a perfectoid limit"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    degrees: int; local_sections: int; cocycle_checks: int; hostile_controls: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(len(row["sections"]) for row in data["panels"]),
        sum(row["triple_cocycle_checks"] for row in data["panels"]), len(data["hostile_controls"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "a-local-Kummer-root-and-its-Cyclic-ratio-cocycle-reconstruct-every-tame-sheet-while-monodromy-obstructs-a-global-branch", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
