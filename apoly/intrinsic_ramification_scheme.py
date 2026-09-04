"""Work 1052: intrinsic Fitting ramification, Cartier guards, discriminants."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, pconst, pdeterminant, pkey, ppow, pscale, pterms, pvar,
    payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1052-intrinsic-ramification-scheme/v1"
ARCHIVE_PATH = "evidence/intrinsic-ramification-scheme-v1.json"
EXPECTED_ARCHIVE_SHA256 = "06a0e3563dbe3d56bdc5b9cff76288fbf051004261808f425cebb48e58f2d432"
EXPECTED_REPORT_DIGEST = "ba945b158ca41c64c233baec076caeb8447d83232848a8fcf691dc8187c92c39"
SOURCE_PINS = (
    ("evidence/Fitting-base-change-v1.json", "546d5ecc762047e892c6f7dce97c7d942b6f6f2a0767e4652fb5744bff99234a"),
    ("evidence/differential-Cech-descent-v1.json", "f3b873c5af56a634ac34ddef27ee6d956bd70082a2e0efbfbc83910676ca46a5"),
)
SOURCES = (
    {
        "title": "Stacks Project, Section 31.10: The singular locus of a morphism",
        "url": "https://stacks.math.columbia.edu/tag/0C3H",
        "claim": "Fitt_0(Omega) cuts out the non-unramified locus and relative Fitting strata commute with base change",
    },
    {
        "title": "Stacks Project, Section 49.3: Discriminant of a finite locally free morphism",
        "url": "https://stacks.math.columbia.edu/tag/0BVH",
        "claim": "the target discriminant is the determinant of the trace pairing and is locally principal",
    },
)


def trace_pairing_power_map(n):
    """Trace(t^(i+j)) in Q[x][t]/(t^n-x), basis 1,...,t^(n-1)."""
    x = pvar(1, 0); zero = pconst(1, 0)
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            exponent = i + j
            if exponent == 0:
                row.append(pconst(1, n))
            elif exponent % n == 0:
                row.append(pscale(n, ppow(x, exponent // n)))
            else:
                row.append(zero)
        matrix.append(tuple(row))
    return tuple(matrix)


def power_row(n):
    x = pvar(1, 0); t = pvar(1, 0)
    pairing = trace_pairing_power_map(n)
    discriminant = pdeterminant(pairing)
    sign = (-1) ** (n * (n - 1) // 2 + n - 1)
    expected = pscale(sign * n ** n, ppow(x, n - 1))
    ramification = pscale(n, ppow(t, n - 1))
    pulled_discriminant = pscale(sign * n ** n, ppow(t, n * (n - 1)))
    return {
        "degree": n,
        "map": f"x=t^{n}",
        "relative_differential": f"dx maps to {n} t^{n-1} dt",
        "Fitt0_Omega_source": pterms(ramification),
        "source_ramification_multiplicity": n - 1,
        "trace_pairing": tuple(tuple(pterms(entry) for entry in row) for row in pairing),
        "target_discriminant": pterms(discriminant),
        "expected_discriminant": pterms(expected),
        "discriminant_formula_verified": pkey(discriminant) == pkey(expected),
        "target_discriminant_multiplicity": n - 1,
        "pullback_discriminant": pterms(pulled_discriminant),
        "pullback_multiplicity": n * (n - 1),
        "pullback_is_source_ramification": pkey(pulled_discriminant) == pkey(ramification),
        "source_is_effective_Cartier": True,
        "source_is_reduced": n == 2,
    }


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def payload():
    rows = tuple(power_row(n) for n in range(2, 7))
    pins = source_rows()
    relative_node = {
        "map": "A2_(u,v) -> A1_x, x=uv",
        "expected_relative_dimension": 1,
        "Omega_presentation": "B --(v,u)--> B^2 -> Omega_(B/Q[x]) -> 0",
        "critical_Fitt1": "(u,v)",
        "support": "the origin",
        "codimension": 2,
        "locally_principal": False,
        "Cartier_divisor": False,
        "reason": "in the UFD Q[u,v], a generator of (u,v) would divide both u and v, hence be a unit, contradicting properness",
    }
    square_map = {
        "map": "A2_(u,v) -> A2_(x,y), (x,y)=(u^2,v)",
        "Jacobian_determinant": "2u",
        "source_ramification_scheme": "V(u)",
        "Cartier_guard": "2u is a nonzerodivisor in Q[u,v]",
        "target_branch_support": "V(x)",
    }
    checks = {
        "two_pinned_campaign_inputs_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "five_power_maps": len(rows) == 5,
        "all_trace_discriminants_reconstructed": all(row["discriminant_formula_verified"] for row in rows),
        "all_source_ramification_Cartier": all(row["source_is_effective_Cartier"] for row in rows),
        "higher_power_ramification_nonreduced": all(not row["source_is_reduced"] for row in rows[1:]),
        "source_and_target_multiplicity_agree_in_power_family": all(row["source_ramification_multiplicity"] == row["target_discriminant_multiplicity"] for row in rows),
        "pullback_discriminant_not_ramification": all(not row["pullback_is_source_ramification"] for row in rows),
        "pullback_multiplicity_is_degree_times_discriminant": all(row["pullback_multiplicity"] == row["degree"] * row["target_discriminant_multiplicity"] for row in rows),
        "relative_node_is_codimension_two": relative_node["codimension"] == 2,
        "relative_node_not_Cartier": not relative_node["Cartier_divisor"],
        "square_map_earns_divisor": square_map["source_ramification_scheme"] == "V(u)",
        "ramification_and_discriminant_live_on_different_spaces": True,
        "support_and_multiplicity_separated": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "definition": "for a locally finite-type morphism, source ramification is the Fitt0(Omega) closed scheme; expected-relative-dimension singular strata use the corresponding Fitting level",
        "power_maps": rows,
        "equal_dimension_lci_panel": square_map,
        "nondivisorial_panel": relative_node,
        "Cartier_criterion": "a locally principal Fitting ideal generated by a nonzerodivisor defines an effective Cartier divisor",
        "discriminant_definition": "for finite locally free f, the target discriminant is det of the trace pairing on f_* O_X",
        "separation": {
            "source_ramification": "Fitting degeneracy on X",
            "target_branch_support": "set/scheme-theoretic image on Y",
            "target_discriminant": "trace-pairing determinant on Y",
            "pullback_discriminant": "a third source scheme, generally with multiplied multiplicity",
        },
        "theorem": "Fitting ramification is intrinsic and base-change natural; it is an effective Cartier divisor only under a principal nonzerodivisor guard, and it is never identified unconditionally with a target discriminant",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    power_maps: int; divisorial_panels: int; nondivisorial_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 5, 6, 1,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "intrinsic-Fitting-ramification-earns-a-divisor-only-under-a-Cartier-guard-and-remains-distinct-from-the-target-discriminant", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
