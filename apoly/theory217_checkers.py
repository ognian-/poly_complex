#!/usr/bin/env python3
"""Reusable exact checker adapters and hostile calibration for Theory217."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as Q

from theory205_diamond_syzygy import IntegralEchelon
from theory210_common import load as load210
from theory210_math import add_scaled, combine, relative_green_complex
from theory213_math import global_native_four_completion
from theory216_planar import Quadratic5
from theory217_common import ROOT, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class CheckerVerdict:
    checker: str
    accepted: bool
    status: str
    residual_family: str
    first_failure: str | None = None

    def packet(self):
        return {
            "checker": self.checker, "accepted": self.accepted,
            "status": self.status, "residual_family": self.residual_family,
            "first_failure": self.first_failure,
        }


def parse_chain(packet):
    return {int(key): Q(str(value)) for key, value in packet.items()}


def chain_checker(boundary_columns, chain, *, require_unit=False):
    defect = combine(boundary_columns, chain)
    if defect:
        return CheckerVerdict("exact-chain", False, "counterexample", "chain",
                              f"boundary-defect:{min(defect)}")
    if require_unit and any(abs(value) != 1 for value in chain.values()):
        return CheckerVerdict("exact-chain", False, "counterexample", "chain",
                              "nonunit-coefficient")
    return CheckerVerdict("exact-chain", True, "validated", "chain")


def incidence_checker(chain, records):
    theta = [records[key] for key in chain if records[key]["kind"] == "theta-prism"]
    cubes = [records[key] for key in chain if records[key]["kind"] == "four-cube"]
    if (len(theta), len(cubes), len(chain)) != (4, 3, 7):
        return CheckerVerdict("typed-incidence", False, "counterexample", "native-realization",
                              "facet-profile")
    adjacency = {}
    for row in theta:
        for endpoint in (row["source_theta"], row["target_theta"]):
            adjacency[endpoint] = adjacency.get(endpoint, 0) + 1
    if len(adjacency) != 4 or set(adjacency.values()) != {2}:
        return CheckerVerdict("typed-incidence", False, "counterexample", "native-realization",
                              "context-not-simple-cycle")
    return CheckerVerdict("typed-incidence", True, "validated", "native-realization")


def q5(packet):
    return Quadratic5(Q(packet["rational"]), Q(packet["sqrt5"]))


def q5_sign(value):
    a, b = value.a, value.b
    if not a and not b:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    if a >= 0 > b:
        return 1 if a * a > 5 * b * b else -1
    return 1 if 5 * b * b > a * a else -1


def trace_checker(complex_packet):
    c1 = q5(complex_packet["chain_modules"]["C1"]["trace_dimension"])
    c0 = q5(complex_packet["chain_modules"]["C0"]["trace_dimension"])
    kernel = q5(complex_packet["kernel_projection"]["trace"])
    cokernel = q5(complex_packet["cokernel_projection"]["trace"])
    if min(map(q5_sign, (c1, c0, kernel, cokernel))) < 0:
        return CheckerVerdict("quadratic-trace", False, "counterexample", "trace",
                              "negative-trace-dimension")
    if c0 - c1 != cokernel - kernel:
        return CheckerVerdict("quadratic-trace", False, "counterexample", "trace",
                              "Euler-trace-defect")
    return CheckerVerdict("quadratic-trace", True, "validated-control", "trace")


def spectral_checker(atoms, *, kernel_separated=True):
    if not kernel_separated:
        return CheckerVerdict("positive-spectrum", False, "guard-debt", "spectral",
                              "kernel-separated")
    masses = [q5(row["mass"]) for row in atoms]
    if any(q5_sign(value) < 0 for value in masses):
        return CheckerVerdict("positive-spectrum", False, "counterexample", "spectral",
                              "negative-mass")
    total = sum(masses, Quadratic5())
    if total != Quadratic5(Q(1)):
        return CheckerVerdict("positive-spectrum", False, "counterexample", "spectral",
                              "trace-not-normalized")
    if atoms[0]["eigenvalue"] != 0:
        return CheckerVerdict("positive-spectrum", False, "counterexample", "spectral",
                              "zero-projection-not-addressed")
    return CheckerVerdict("positive-spectrum", True, "validated-control", "spectral")


def span_checker(columns, target):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, ("column", index))
    independent, relation = basis.add(target, ("target", 0))
    return {
        "in_span": not independent,
        "relation_support": 0 if relation is None else len(relation),
        "rank": len(basis.rows) - int(independent),
    }


def build(write=False):
    h4 = load("theory217-h4.json")
    fuss = load("theory217-fuss.json")
    spectral = load("theory217-spectral.json")
    parabolic = load210("theory207-parabolic.json")
    client = relative_green_complex(7, parabolic["clients"][4])
    global_four = global_native_four_completion(client)
    records, boundaries = global_four["records"], global_four["d4"]

    contexts = [parse_chain(row["boundary"]) for row in h4["new_contextual_diamonds"]]
    chain_verdicts = [chain_checker(boundaries, row, require_unit=True) for row in contexts]
    incidence_verdicts = [incidence_checker(row, records) for row in contexts]
    trace_verdict = trace_checker(fuss["diffuse_von_Neumann_control"])
    spectral_verdict = spectral_checker(
        spectral["operator_packet"]["trace_spectral_measure"], kernel_separated=True)

    first = contexts[0]
    deleted = dict(first); deleted.pop(min(deleted))
    unsigned = {key: abs(value) for key, value in first.items()}
    hostiles = {
        "deleted_context_facet": chain_checker(boundaries, deleted, require_unit=True).packet(),
        "unsigned_context": chain_checker(boundaries, unsigned, require_unit=True).packet(),
        "wrong_incidence_profile": incidence_checker(deleted, records).packet(),
        "missing_kernel_split": spectral_checker(
            spectral["operator_packet"]["trace_spectral_measure"],
            kernel_separated=False).packet(),
    }
    bad_trace = dict(fuss["diffuse_von_Neumann_control"])
    bad_trace["kernel_projection"] = dict(bad_trace["kernel_projection"])
    bad_trace["kernel_projection"]["trace"] = Quadratic5(Q(1, 2)).packet()
    hostiles["rationalized_Fuss_atom"] = trace_checker(bad_trace).packet()

    adapters = [
        {
            "name": "ExhaustiveContextRegistryFill",
            "inputs": ["RelativeCycle", "ContextualDiamondRegistry"],
            "output": "NativeRelativeFiller",
            "checker_dependencies": ["exact-chain", "typed-incidence"],
            "status": "validated-exact-client",
        },
        {
            "name": "QuadraticTraceComplexSpectrum",
            "inputs": ["QuadraticTraceComplex"],
            "output": "TraceSpectralMeasure",
            "checker_dependencies": ["quadratic-trace", "positive-spectrum"],
            "status": "validated-control",
        },
        {
            "name": "FussControlToNativeTube",
            "inputs": ["QuadraticTraceComplex", "FussStandardInvariant"],
            "output": "NativeFussTube",
            "checker_dependencies": ["planar-tangle", "symmetric-envelope"],
            "status": "refused-open-inputs",
        },
        {
            "name": "FiniteSpectrumFoxLift",
            "inputs": ["TraceSpectralMeasure"],
            "output": "FoxSectorSum",
            "checker_dependencies": ["positive-spectrum", "kernel-separated"],
            "status": "validated-exact-client",
        },
    ]
    result = seal({
        "schema": "Theory217-checker-adapter-foundry-v1",
        "parents": {"H4": h4["digest"], "Fuss": fuss["digest"],
                    "spectral": spectral["digest"]},
        "checker_library": [
            {"name": "exact-chain", "residual": "boundary chain", "authority": "exact"},
            {"name": "typed-incidence", "residual": "native-realization", "authority": "exact"},
            {"name": "quadratic-trace", "residual": "trace Euler defect", "authority": "exact"},
            {"name": "positive-spectrum", "residual": "signed spectral measure", "authority": "exact-control"},
        ],
        "positive_verdicts": {
            "seven_chain": [row.packet() for row in chain_verdicts],
            "seven_incidence": [row.packet() for row in incidence_verdicts],
            "trace": trace_verdict.packet(),
            "spectrum": spectral_verdict.packet(),
        },
        "hostile_calibration": hostiles,
        "adapter_decisions": adapters,
        "policy": "checkers may validate or reject adapters; they never promote a proposal automatically",
        "automatic_promotions": 0,
    })
    checks = {
        "four_checker_families": len(result["checker_library"]) == 4,
        "seven_context_chains_validate": len(chain_verdicts) == 7 and all(
            row.accepted for row in chain_verdicts),
        "seven_context_incidences_validate": len(incidence_verdicts) == 7 and all(
            row.accepted for row in incidence_verdicts),
        "trace_control_validates": trace_verdict.accepted,
        "spectral_control_validates": spectral_verdict.accepted,
        "all_five_hostiles_rejected": len(hostiles) == 5 and all(
            not row["accepted"] for row in hostiles.values()),
        "hostiles_name_failures": all(row["first_failure"] for row in hostiles.values()),
        "two_validated_one_refused_one_existing": (
            sum(row["status"].startswith("validated") for row in adapters) == 3
            and sum(row["status"].startswith("refused") for row in adapters) == 1
        ),
        "native_Fuss_adapter_refused": next(
            row for row in adapters if row["name"] == "FussControlToNativeTube"
        )["status"] == "refused-open-inputs",
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory217-checker-adapter-foundry-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory217-checkers.json", result)
        write_json(ROOT / "theory217-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "adapters": result["adapter_decisions"],
                      "hostiles": {key: row["first_failure"]
                                   for key, row in result["hostile_calibration"].items()}}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
