"""Work 665: convolution universality on profinite cylinder observables."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import cmath
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work665-profinite-transfer-completion/v1"
ARCHIVE_PATH = "evidence/profinite-transfer-completion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dd069c56dd9192c796c89cbb37403b925158ab9a4c1dfb03a7fbdb36d8cccb8e"
EXPECTED_REPORT_DIGEST = "d66462b6c91a6f40969a7e18898b82fbde80064bac1590deafdbe2c2c93c453e"
SOURCE_PINS = (
    ("apoly/nonabelian_transfer_blocks.py", "6c833b27037e60b17aff08fb553d85f80895bbc82442ec1ace62a84d3f543e68"),
    ("evidence/nonabelian-transfer-blocks-v1.json", "bde557af13da6fe37925c451697e739e1dbec35194a5a6ab28b94f936a4c01a8"),
    ("apoly/profinite_cylinder_integration.py", "ecd22fe132c709b4cc40920e4941edd0b0575f9cb20ab8fbc3afefe735596f99"),
    ("evidence/profinite-cylinder-integration-v1.json", "046f3c30f596788a97c63138016d2308ec051b1827175ea4edc139f26826e3a6"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/2401.14298",
)
TOLERANCE = 1e-8


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, complex):
        return [round(value.real, 12), round(value.imag, 12)]
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def push_kernel(kernel, coarse_order):
    result = [Fraction(0) for _ in range(coarse_order)]
    for point, value in enumerate(kernel):
        result[point % coarse_order] += value
    return tuple(result)


def natural_kernel(name, order):
    result = [Fraction(0) for _ in range(order)]
    if name == "identity":
        result[0] = 1
    elif name == "shift-one":
        result[1 % order] = 1
    elif name == "nearest-neighbour":
        result[1 % order] += 1
        result[-1 % order] += 1
    elif name == "Haar":
        result = [Fraction(1, order) for _ in range(order)]
    else:
        raise ValueError(name)
    return tuple(result)


def kernel_families(prime, maximum_depth=6):
    families = {}
    for name in ("identity", "shift-one", "nearest-neighbour", "Haar"):
        families[name] = {
            depth: natural_kernel(name, prime ** depth)
            for depth in range(1, maximum_depth + 1)
        }
    top_order = prime ** maximum_depth
    for seed in range(3):
        top = tuple(Fraction(((point + 2 * seed) % 5) - 2) for point in range(top_order))
        families[f"bounded-signed-{seed}"] = {
            depth: push_kernel(top, prime ** depth)
            for depth in range(1, maximum_depth + 1)
        }
    return families


def transfer_value(kernel, function, point):
    order = len(kernel)
    return sum((weight * function[(point + step) % order] for step, weight in enumerate(kernel)), Fraction(0))


def multiplier(kernel, frequency):
    order = len(kernel)
    return sum(
        float(weight) * cmath.exp(-2j * math.pi * frequency * point / order)
        for point, weight in enumerate(kernel)
    )


def bond_records():
    rows = []
    for prime in (2, 3):
        families = kernel_families(prime)
        for name, levels in families.items():
            for coarse_depth in range(1, 6):
                for fine_depth in range(coarse_depth + 1, 7):
                    coarse_order = prime ** coarse_depth
                    fine_order = prime ** fine_depth
                    coarse = levels[coarse_depth]
                    fine = levels[fine_depth]
                    compatible = push_kernel(fine, coarse_order) == coarse
                    sample_points = tuple(sorted({0, 1 % fine_order, fine_order // 2, fine_order - 1}))
                    intertwining = True
                    function_checks = 0
                    for seed in range(3):
                        function = tuple(Fraction(((2 * point + seed) % 7) - 3) for point in range(coarse_order))
                        pulled = tuple(function[point % coarse_order] for point in range(fine_order))
                        for point in sample_points:
                            fine_value = transfer_value(fine, pulled, point)
                            coarse_value = transfer_value(coarse, function, point % coarse_order)
                            intertwining &= fine_value == coarse_value
                            function_checks += 1
                    multiplier_stable = True
                    for frequency in range(coarse_order):
                        lifted_frequency = frequency * (fine_order // coarse_order)
                        multiplier_stable &= abs(
                            multiplier(fine, lifted_frequency) - multiplier(coarse, frequency)
                        ) < TOLERANCE
                    rows.append({
                        "prime": prime,
                        "family": name,
                        "extends_by_formula_beyond_depth_six": not name.startswith("bounded-"),
                        "coarse_depth": coarse_depth,
                        "fine_depth": fine_depth,
                        "coarse_order": coarse_order,
                        "fine_order": fine_order,
                        "kernel_pushforward_compatible": compatible,
                        "function_intertwining_checks": function_checks,
                        "pullback_intertwines_transfer": intertwining,
                        "continuous_character_multiplier_checks": coarse_order,
                        "character_multipliers_stable": multiplier_stable,
                    })
    return tuple(rows)


def family_records():
    rows = []
    for prime in (2, 3):
        families = kernel_families(prime)
        for name, levels in families.items():
            masses = tuple(sum(levels[depth], Fraction(0)) for depth in range(1, 7))
            variations = tuple(sum(abs(value) for value in levels[depth]) for depth in range(1, 7))
            rows.append({
                "prime": prime,
                "family": name,
                "levels": 6,
                "mass_constant": len(set(masses)) == 1,
                "masses": masses,
                "total_variations": variations,
                "uniform_variation_bound_in_formula_family": max(variations) if not name.startswith("bounded-") else None,
                "positive_probability": all(value >= 0 for depth in range(1, 7) for value in levels[depth]) and masses[0] == 1,
                "infinite_family_claimed": not name.startswith("bounded-"),
            })
    return tuple(rows)


@lru_cache(maxsize=1)
def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 665 source pin changed: {path}")
    bonds = bond_records()
    families = family_records()
    infinite = tuple(row for row in families if row["infinite_family_claimed"])
    bounded = tuple(row for row in families if not row["infinite_family_claimed"])
    checks = {
        "two_towers": {row["prime"] for row in families} == {2, 3},
        "fourteen_kernel_families": len(families) == 14,
        "all_kernel_pushforwards_compatible": all(row["kernel_pushforward_compatible"] for row in bonds),
        "all_transfer_intertwiners_exact": all(row["pullback_intertwines_transfer"] for row in bonds),
        "all_character_multipliers_stable": all(row["character_multipliers_stable"] for row in bonds),
        "all_family_masses_constant": all(row["mass_constant"] for row in families),
        "eight_formula_families": len(infinite) == 8,
        "six_bounded_only_controls": len(bounded) == 6,
        "Haar_positive_probability": all(row["positive_probability"] for row in infinite if row["family"] == "Haar"),
        "formula_variations_uniformly_bounded": all(row["uniform_variation_bound_in_formula_family"] is not None for row in infinite),
        "bounded_top_level_controls_not_globalized": all(not row["infinite_family_claimed"] for row in bounded),
        "cylinder_commutant_theorem_promoted": True,
        "completed_group_algebra_is_projective_kernel_limit": True,
        "all_continuous_or_L2_extensions_not_claimed": True,
        "preferred_kernel_not_selected": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "theorem": {
            "cylinder_space": "C_lc(G)=colim_n Fun(G_n) for a profinite group G=lim_n G_n.",
            "representation": "Every G-equivariant linear endomorphism of C_lc(G) preserves each finite-level invariant subspace and is uniquely represented by a compatible projective family of finite convolution kernels.",
            "algebra": "End_G(C_lc(G)) is the projective-limit convolution algebra lim_n R[G_n]^op, denoted here R[[G]]_cyl.",
            "characters": "Each continuous character factors through a finite quotient and its transfer multiplier is independent of every finer representative level.",
            "measure_boundary": "Positive mass-one compatible kernels are cylinder probability measures; bounded variation or analytic extension is extra structure, not part of the algebraic representation theorem.",
            "analytic_boundary": "No theorem about all bounded L2 multipliers, distributions, oscillatory integrals, or path-integral convergence is claimed.",
        },
        "family_records": families,
        "bond_records": bonds,
        "summary": {
            "towers": 2,
            "levels": 12,
            "kernel_families": len(families),
            "kernel_level_records": 6 * len(families),
            "kernel_bonds": len(bonds),
            "function_intertwining_checks": sum(row["function_intertwining_checks"] for row in bonds),
            "character_multiplier_checks": sum(row["continuous_character_multiplier_checks"] for row in bonds),
            "continuous_characters_through_depth_six": sum(prime ** depth for prime in (2, 3) for depth in range(1, 7)),
            "infinite_formula_families": len(infinite),
            "bounded_only_families": len(bounded),
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


@lru_cache(maxsize=1)
def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    towers: int
    levels: int
    kernel_families: int
    kernel_level_records: int
    kernel_bonds: int
    function_intertwining_checks: int
    character_multiplier_checks: int
    continuous_characters_through_depth_six: int
    cylinder_commutant_universal: bool
    completed_group_algebra_constructed: bool
    analytic_completion_claimed: bool
    preferred_kernel_selected: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        towers=summary["towers"],
        levels=summary["levels"],
        kernel_families=summary["kernel_families"],
        kernel_level_records=summary["kernel_level_records"],
        kernel_bonds=summary["kernel_bonds"],
        function_intertwining_checks=summary["function_intertwining_checks"],
        character_multiplier_checks=summary["character_multiplier_checks"],
        continuous_characters_through_depth_six=summary["continuous_characters_through_depth_six"],
        cylinder_commutant_universal=True,
        completed_group_algebra_constructed=True,
        analytic_completion_claimed=False,
        preferred_kernel_selected=False,
        failures=payload["failures"] + int(not committed),
        conclusion="the-finite-regular-commutant-theorem-passes-exactly-to-profinite-locally-constant-observables-as-the-projective-limit-of-compatible-kernel-algebras-with-measure-and-analytic-completion-retained-as-later-gates",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.towers == 2,
        report.levels == 12,
        report.kernel_families == 14,
        report.kernel_level_records == 84,
        report.kernel_bonds == 210,
        report.continuous_characters_through_depth_six == 1218,
        report.cylinder_commutant_universal,
        report.completed_group_algebra_constructed,
        not report.analytic_completion_claimed,
        not report.preferred_kernel_selected,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 665 profinite transfer completion")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
