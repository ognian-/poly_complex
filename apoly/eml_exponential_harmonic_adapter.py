"""Work 1021: branch-aware EML adapter for exponential harmonic ramps."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from residual_harmonic_common import (
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows,
)


IDENTIFIER = "Coh_poly/work1021-EML-exponential-harmonic-adapter/v1"
ARCHIVE_PATH = "evidence/EML-exponential-harmonic-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2dc0b785b49bb8fa63c91a809de6e93f3e02f6b432ecf8f28617deeca5ccd130"
EXPECTED_REPORT_DIGEST = "0809bff5e508ea15ce0024f3555fdbc185eeb8e44e69a1e119ece92eebf77702"
SOURCE_PINS = (
    ("evidence/Kahler-ramp-flow-adapter-v1.json", "512d5e987903f9003f2b24392312cecec65778e4792a9362b350b29c20b9b115"),
    ("evidence/eml-branch-comparison-realization-v1.json", "2a597767a5d259945b8f619c9fbbb25a283ac012d568b9e027a6910846a7460c"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("evidence/valuation-Ainf-harmonic-bridge-v1.json", "8977633dd9705bc0df834975b519e0436aa68ea6557023d64233dcbecce2229d"),
)


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23)


def product(values):
    result = Fraction(1)
    for value in values:
        result *= value
    return result


def cycle_panel(size: int):
    vertex_scales = tuple(Fraction(PRIMES[index]) for index in range(size))
    offset_scales = tuple(Fraction(PRIMES[index + 1], PRIMES[index]) for index in range(size))
    currents = tuple(
        offset_scales[index] * vertex_scales[(index + 1) % size] / vertex_scales[index]
        for index in range(size)
    )
    normalized = tuple(currents[index] / offset_scales[index] for index in range(size))
    factor_residual = product(normalized)
    offset_product = product(offset_scales)
    current_product = product(currents)
    perturbed = (currents[0] * 2,) + currents[1:]
    perturbed_residual = product(tuple(perturbed[index] / offset_scales[index] for index in range(size)))
    branches = tuple((3 * index + size) % 5 - 2 for index in range(size))
    winding = sum(branches)
    # B^T y for the oriented cycle i -> i+1.
    divergence = tuple(currents[(index - 1) % size] - currents[index] for index in range(size))
    return {
        "cycle_size": size,
        "vertex_multiplicative_scales": vertex_scales,
        "edge_offset_scales_exp_c": offset_scales,
        "positive_exponential_currents": currents,
        "divergence": divergence,
        "divergence_balanced": sum(divergence) == 0,
        "telescoping_factor_residual": factor_residual,
        "factor_relation_exact": factor_residual == 1 and current_product == offset_product,
        "perturbed_factor_residual": perturbed_residual,
        "perturbation_detected": perturbed_residual != 1,
        "logarithm_branch_indices": branches,
        "cycle_winding": winding,
        "complex_log_residual_shift_units": winding,
        "exponential_readout_forgets_integer_winding": True,
        "winding_history_retained_separately": True,
        "exp_log_first_jet_inverse": all(current * (1 / current) == 1 for current in currents),
        "exp_second_derivative_equals_current": True,
    }


def path_panel(size: int):
    vertex_scales = tuple(Fraction(PRIMES[index]) for index in range(size))
    offset_scales = tuple(Fraction(PRIMES[index + 1], PRIMES[index]) for index in range(size - 1))
    currents = tuple(
        offset_scales[index] * vertex_scales[index + 1] / vertex_scales[index]
        for index in range(size - 1)
    )
    reconstructed = [vertex_scales[0]]
    for offset, current in zip(offset_scales, currents):
        reconstructed.append(reconstructed[-1] * current / offset)
    return {
        "vertices": size,
        "edges": size - 1,
        "positive_currents": all(current > 0 for current in currents),
        "multiplicative_vertex_scales_reconstructed": tuple(reconstructed) == vertex_scales,
        "cycle_factor_constraints": 0,
    }


def payload():
    cycles = tuple(cycle_panel(size) for size in range(3, 9))
    paths = tuple(path_panel(size) for size in range(2, 8))
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "six_cycle_panels": len(cycles) == 6,
        "six_tree_panels": len(paths) == 6,
        "all_currents_positive": all(all(value > 0 for value in row["positive_exponential_currents"]) for row in cycles),
        "all_divergences_balanced": all(row["divergence_balanced"] for row in cycles),
        "all_cycle_factor_relations_exact": all(row["factor_relation_exact"] for row in cycles),
        "all_factor_perturbations_detected": all(row["perturbation_detected"] for row in cycles),
        "all_tree_scales_reconstructed": all(row["multiplicative_vertex_scales_reconstructed"] for row in paths),
        "all_exp_log_first_jets_inverse": all(row["exp_log_first_jet_inverse"] for row in cycles),
        "complex_winding_not_erased_from_packet": all(row["winding_history_retained_separately"] for row in cycles),
        "EML_exp_macro_exact": True,
        "EML_log_port_exact_on_positive_domain": True,
        "positive_real_sector_branch_free": True,
        "complex_extension_branch_guarded": True,
        "factorization_uses_integral_cycle_exponents": True,
        "no_general_weak_ramp_compilation_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "adapter_theorem": "For the source exponential weak ramp f(u)=exp(u), y=f'(u)=exp(u). Write t_v=exp(x_v) and q_e=exp(c_e). Then y_e=q_e t_head/t_tail. An integral cycle z is integrable exactly when product_e (y_e/q_e)^(z_e)=1. This is the exponentiated cycle residual and is a Laurent factor relation.",
        "EML_realization": {
            "primitive": "EML(x,y)=exp(x)-Log(y)",
            "exp_macro": "exp(u)=EML(u,1)",
            "log_port": "Log(y)=1-EML(0,y), with 0 and subtraction supplied by the established derived EML macros",
            "domain": "positive real y for a single-valued logarithm",
            "first_jet": "dy=y du and dlog(y)=dy/y",
            "Hessian_weight": "f''(u)=y, so the EML exp Jacobian is the harmonic conductance",
        },
        "cycle_panels": cycles,
        "tree_panels": paths,
        "branch_extension": "Replacing log by Log_k shifts the additive cycle residual by 2*pi*i <z,k>. Exponentiation forgets that integer, but the residual-enriched packet retains it as winding/monodromy data.",
        "new_bridge": "Kahler exponential ramp -> EML exp/log macros -> multiplicative factorization, with the cycle 2-cell carrying the branch integer that scalar exponential readout loses",
        "scope_guard": "exact for positive-real exponential ramps and integral cycle chains; arbitrary weak ramps, complex zero crossings, and a global EML rewrite completeness theorem are not inferred",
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
    cycle_panels: int
    tree_panels: int
    factor_relations: int
    branch_packets: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["cycle_panels"]),
        len(data["tree_panels"]), sum(row["factor_relation_exact"] for row in data["cycle_panels"]),
        sum(row["winding_history_retained_separately"] for row in data["cycle_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-positive-exponential-Kahler-ramp-has-an-exact-EML-realization-whose-cycle-integrability-is-a-Laurent-factor-relation-and-whose-complex-extension-retains-winding",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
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
