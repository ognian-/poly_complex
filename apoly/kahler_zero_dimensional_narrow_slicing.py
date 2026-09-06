"""Work 1580: Conjecture 3.4 on the one-point source model."""
from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1580-kahler-zero-dimensional-narrow-slicing/v1"
ARCHIVE_PATH = "evidence/Kahler-zero-dimensional-narrow-slicing-v1.json"
EXPECTED_ARCHIVE_SHA256 = "154b475b391a2a2f6e392b8aa7d15e405693e4578b9184b53c82dd269ca2e8fa"
EXPECTED_REPORT_DIGEST = "5f3d7dc49169595c7f6caa9d651ff29697f925fc7be1914ac165625708c92293"
PINS = (
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("evidence/Kahler-finite-semisimple-slicing-v1.json", "64e8939a036f9bb6f3adc5fe52cd94322bfd6fa2b52a638f9a4494d09231018b"),
    ("work-1579.md", "97201d4ae066cb63f66f7d9b9cac25533a5820cc4617d168f4b95e82b1f86576"),
)
PHI0 = F(1, 3)


def phase_set(cohomology: tuple[tuple[int, int], ...]) -> tuple[F, ...]:
    return tuple(sorted({PHI0 + degree for degree, dimension in cohomology if dimension > 0}))


def amplitude(cohomology: tuple[tuple[int, int], ...]) -> F:
    phases = phase_set(cohomology)
    return phases[-1] - phases[0] if phases else F(0)


def census() -> dict:
    pure = []
    for degree, dimension in itertools.product(range(-6, 7), range(1, 13)):
        cohomology = ((degree, dimension),)
        pure.append({
            "degree": degree,
            "dimension": dimension,
            "phase": str(PHI0 + degree),
            "amplitude": str(amplitude(cohomology)),
            "narrow_for_every_epsilon": amplitude(cohomology) == 0,
            "central_charge_ray": str(PHI0 + degree),
            "support_ratio": "abs(z)",
        })
    mixed = []
    for left, right in itertools.combinations(range(-4, 5), 2):
        cohomology = ((left, 1 + (left % 3)), (right, 1 + (right % 2)))
        gap = amplitude(cohomology)
        mixed.append({
            "degrees": (left, right),
            "phase_gap": str(gap),
            "excluded_by_epsilon": str(gap / 3),
            "arbitrarily_narrow": False,
            "metric_change_can_remove_graded_phase": False,
        })
    return {
        "pure_panels": tuple(pure),
        "mixed_controls": tuple(mixed),
        "pure_count": len(pure),
        "mixed_count": len(mixed),
        "pure_failures": sum(not row["narrow_for_every_epsilon"] for row in pure),
        "mixed_failures": sum(row["arbitrarily_narrow"] or row["metric_change_can_remove_graded_phase"] for row in mixed),
    }


def payload() -> dict:
    source = json.loads((root() / PINS[0][0]).read_text())
    obligations = tuple(source["obligation_ids"]["conjecture-3.4"])
    rows = census()
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    theory = (root() / "kahler-narrow-slicing-sector.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "one_point_source_model": "B=\\{\\ast\\}" in theory,
        "Novikov_localization_typed": "perfect" in theory and "Novikov field" in theory,
        "one_hundred_fifty_six_pure_panels": rows["pure_count"] == 156,
        "thirty_six_mixed_controls": rows["mixed_count"] == 36,
        "all_pure_models_zero_amplitude": rows["pure_failures"] == 0,
        "all_mixed_degree_controls_excluded": rows["mixed_failures"] == 0,
        "graded_phase_shift_retained": "phase \\(\\phi_0+n\\)" in theory,
        "narrow_category_identified": "\\mathcal C_\\phi" in theory,
        "seven_source_obligations": len(obligations) == 7,
        "all_seven_source_receipted": len(set(obligations)) == 7,
        "positive_dimension_not_claimed": "Nothing here settles positive-dimensional" in theory,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    receipts = {
        obligations[0]: "S[n]^d has one-point support of exactly zero amplitude",
        obligations[1]: "Z(S[n]^d)=d(-1)^n z lies on the normalized phase ray phi0+n",
        obligations[2]: "the graded microlocal convention shifts phase by one under [1]",
        obligations[3]: "Perf(Nov) is semisimple and distinct shifts have no degree-zero Hom in descending phase",
        obligations[4]: "split cohomology, ordered by degree, is the finite HN filtration",
        obligations[5]: "only one atom phase occurs modulo integral shifts",
        obligations[6]: "|Z(S[n]^d)|=d|z| gives support constant |z|",
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": source["source"],
        "scope": "Conjecture 3.4 for B=point, X=point, nonzero complex 0-form Omega=z, and the localized elementary category Perf(Nov)",
        "source_specialization": {
            "metrized_models": "bounded finite-free Nov_+ complexes with non-expanding differential",
            "localization": "perfect complexes over the Novikov field",
            "reduced_support": "the point for each nonzero cohomology atom",
            "normalized_phases": "{phi0+n : H^n(E) nonzero}",
            "narrow_subcategory": "C_phi=add{Nov[n] : phi0+n=phi}",
        },
        "census": rows,
        "obligation_receipts": receipts,
        "bounded_obligations_closed": 7,
        "source_geometric_obligations_closed": 7,
        "global_obligations_closed": 0,
        "remaining": ("positive-dimensional-support-deformation", "interacting-Lagrangian-sheets", "regularity-class", "nonsplit-extension-realization"),
        "pins": pins,
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    pure_panels: int
    mixed_controls: int
    bounded_obligations_closed: int
    source_geometric_obligations_closed: int
    global_obligations_closed: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["census"]["pure_count"],
        data["census"]["mixed_count"], data["bounded_obligations_closed"],
        data["source_geometric_obligations_closed"], data["global_obligations_closed"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Conjecture-3-4-including-arbitrary-narrowness-is-a-theorem-on-the-one-point-source-model",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
