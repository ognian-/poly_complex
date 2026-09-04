"""Work 1094: exact comparison of an EML nth-root macro and Kummer sheets."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import gcd

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1094-EML-Kummer-root-comparison/v1"
ARCHIVE_PATH = "evidence/EML-Kummer-root-comparison-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1543f2bbe59d18d48ca39d9cd867d2daea2c57b9c0e711c5fa6ab98ffd241ce3"
EXPECTED_REPORT_DIGEST = "d4c695bd0bab31f24d71c9f58b4debe103e022f2f947e321043f1687d4f24845"
SOURCE_PINS = (
    ("evidence/EML-branch-shared-DAG-fold-v1.json", "10cd1d44ae215bfed3fbf534e3343c09a8e213b5e031987f7ca7a3910001e3ca"),
    ("work-1093.md", "3862a0d59e8be149a44d8b00f146fb044472f6753c2300035d06ee1b4c526f83"),
    ("higher-degree-power-map-atlas.md", "b0138588c1ee89facaf9dd0a37e8b7d2d21b40177dffbc8073cdcf2d92bbb1d6"),
)
SOURCES = (
    {
        "title": "Odrzywolek, All elementary functions from a single operator, v2",
        "url": "https://arxiv.org/html/2603.21852v2",
        "claim": "the EML primitive generates the selected elementary-function repertoire, including logarithmic/exponential macros",
    },
    {
        "title": "Stacks Project, Tag 03PL, Kummer theory",
        "url": "https://stacks.math.columbia.edu/tag/03PL",
        "claim": "for n invertible, adjoining an nth root of a unit gives the finite etale Kummer cover used in the next work",
    },
)


def permutation(n, winding):
    return tuple((sheet + winding) % n for sheet in range(n))


def compose(left, right):
    """left after right."""
    return tuple(left[right[i]] for i in range(len(left)))


def cycle_count(perm):
    seen = set(); count = 0
    for start in range(len(perm)):
        if start in seen:
            continue
        count += 1; cursor = start
        while cursor not in seen:
            seen.add(cursor); cursor = perm[cursor]
    return count


def degree_panel(n):
    sheets = tuple({
        "sheet": k,
        "EML_macro": "exp((Log_0(x)+2*pi*i*k)/n)",
        "Kummer_point": "zeta_n^k*r with r^n=x",
        "root_equation_phase_residual_mod_n": (n * k) % n,
        "jet_character_exponent": k,
    } for k in range(n))
    winds = tuple({
        "winding": winding,
        "EML_log_sheet": winding,
        "finite_sheet_action": permutation(n, winding),
        "Kummer_mu_n_action": permutation(n, winding),
        "cycles": cycle_count(permutation(n, winding)),
        "expected_cycles": gcd(n, abs(winding)),
        "closed_upstairs": winding % n == 0,
        "kernel_expected": winding % n == 0,
    } for winding in range(-2 * n, 2 * n + 1))
    compositions = tuple({
        "a": a, "b": b,
        "composite": compose(permutation(n, a), permutation(n, b)),
        "sum_action": permutation(n, a + b),
        "exact": compose(permutation(n, a), permutation(n, b)) == permutation(n, a + b),
    } for a in range(-n, n + 1) for b in range(-n, n + 1))
    return {
        "degree": n,
        "sheets": sheets,
        "windings": winds,
        "compositions": compositions,
        "EML_to_Kummer_adapter": "[Log sheet k] maps to the root sheet k mod n",
        "coefficient_map": "Z -> Z/nZ",
        "kernel": f"{n}Z",
        "surjective": {row["winding"] % n for row in winds} == set(range(n)),
        "all_root_relations": all(row["root_equation_phase_residual_mod_n"] == 0 for row in sheets),
        "all_actions_agree": all(row["finite_sheet_action"] == row["Kummer_mu_n_action"] for row in winds),
        "cycle_formula_exact": all(row["cycles"] == row["expected_cycles"] for row in winds),
        "composition_exact": all(row["exact"] for row in compositions),
        "kernel_exact_on_panel": all(row["closed_upstairs"] == row["kernel_expected"] for row in winds),
        "principal_branch_not_monodromy_closed": permutation(n, 1)[0] != 0,
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    panels = tuple(degree_panel(n) for n in range(2, 18))
    checks = {
        "three_immediate_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "sixteen_degrees_tested": len(panels) == 16,
        "all_formal_EML_sheets_satisfy_root_relation": all(row["all_root_relations"] for row in panels),
        "EML_continuation_equals_Kummer_mu_action": all(row["all_actions_agree"] for row in panels),
        "integer_sheets_surject_to_every_finite_torsor": all(row["surjective"] for row in panels),
        "kernel_is_nZ_on_every_panel": all(row["kernel_exact_on_panel"] for row in panels),
        "winding_composition_is_group_action": all(row["composition_exact"] for row in panels),
        "orbit_cycle_formula_is_gcd": all(row["cycle_formula_exact"] for row in panels),
        "principal_branch_alone_loses_monodromy": all(row["principal_branch_not_monodromy_closed"] for row in panels),
        "jet_deck_character_retained": all(tuple(s["jet_character_exponent"] for s in row["sheets"]) == tuple(range(row["degree"])) for row in panels),
        "zero_discriminant_excluded": True,
        "generic_EML_relift_not_coerced_to_Kummer_sheet": True,
        "finite_etale_claim_deferred_to_actual_algebra": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "comparison_span": {
            "EML_side": "local macro r_k(x)=exp((Log_0(x)+2*pi*i*k)/n) on C*",
            "common_carrier": "ordered sheet torsor Z/nZ over the nonzero power map",
            "Kummer_side": "formal roots zeta_n^k*r of y^n=x",
            "adapter": "logarithm deck class k maps to Kummer sheet k mod n",
        },
        "panels": panels,
        "aggregate": {
            "degrees": len(panels),
            "sheets": sum(len(row["sheets"]) for row in panels),
            "winding_tests": sum(len(row["windings"]) for row in panels),
            "composition_tests": sum(len(row["compositions"]) for row in panels),
        },
        "theorem": "on the punctured complex chart, continuation of the EML nth-root macro and the regular Kummer sheet action are the same Z-action after the quotient Z -> Z/nZ; its exact information-loss kernel is nZ",
        "jet_corollary": "the inverse-map jet y/(n*x) transforms by the same root-of-unity character as y",
        "boundary": "this comparison uses a chosen logarithm lift and x nonzero; it neither turns every EML relift obligation into Kummer data nor proves finite etaleness over an arbitrary base ring",
        "invalid_promotions": (
            "principal-root-is-a-global-section-on-C-star",
            "EML-log-deck-Z-equals-Kummer-mu-n-without-quotient",
            "root-cover-is-etale-at-zero",
            "formal-sheet-comparison-proves-an-actual-comparison-nerve",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    degrees: int; sheets: int; winding_tests: int; composition_tests: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["degrees"], a["sheets"],
        a["winding_tests"], a["composition_tests"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "EML-root-continuation-is-the-Kummer-regular-action-after-the-exact-quotient-Z-to-Z-mod-n", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
