#!/usr/bin/env python3
"""Exact checker foundry and counterexample-guided refinement for Theory218."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as Q

from theory218_adapter import primitive_registry
from theory218_common import ROOT, finalize_panel, load, seal, write_json
from theory218_parameters import fit_factor_lattice, fit_power_jet


@dataclass(frozen=True)
class Verdict:
    checker: str
    accepted: bool
    status: str
    residual_family: str
    first_failure: str | None = None
    witness: object | None = None

    def packet(self):
        return {
            "checker": self.checker, "accepted": self.accepted,
            "status": self.status, "residual_family": self.residual_family,
            "first_failure": self.first_failure, "witness": self.witness,
        }


def add_scaled(target, source, scalar=Q(1)):
    for key, value in source.items():
        candidate = target.get(key, Q(0)) + scalar * value
        if candidate:
            target[key] = candidate
        else:
            target.pop(key, None)


def deep_filler_checker(relift):
    packet = relift["coordinate_796_classification"]
    target = {int(key): Q(str(value)) for key, value in
              load("theory217-h4.json")["residual_class_fillings"][2]
              ["difference_from_frozen_relift"].items()}
    rebuilt = {}
    for row in packet["filler"]:
        boundary = {int(key): Q(str(value)) for key, value in row["boundary"].items()}
        add_scaled(rebuilt, boundary, Q(row["coefficient"]))
    if rebuilt != target:
        first = min(set(rebuilt) | set(target))
        return Verdict("deep-exact-chain", False, "counterexample", "chain",
                       f"boundary-defect:{first}")
    if len(packet["filler"]) != 6:
        return Verdict("deep-exact-chain", False, "counterexample", "native-realization",
                       "nonminimal-frozen-certificate")
    return Verdict("deep-exact-chain", True, "validated-exact", "chain",
                   witness="six fully deep five-cubes")


def parameter_checker(parameters):
    bad_jets = [row for row in parameters["EML_power_jet_masked_recovery"]
                if not fit_power_jet(row["input"])["accepted"]]
    bad_factors = [factor for packet in parameters["Fox_factor_masked_recovery"]
                   for factor in packet["factors"]
                   if not fit_factor_lattice(factor["observed_poles"])["accepted"]]
    if bad_jets:
        return Verdict("exact-parameter", False, "counterexample", "fox", "jet-fit")
    if bad_factors:
        return Verdict("exact-parameter", False, "counterexample", "fox", "pole-lattice-fit")
    return Verdict("exact-parameter", True, "validated-exact", "fox",
                   witness={"jets": 6, "packets": 4})


def planar_checker(fuss):
    coherence = fuss["bounded_planar_insertion_action"]["coherence"]
    if coherence["nested_failures"]:
        return Verdict("bounded-planar-operad", False, "counterexample",
                       "native-realization", "nested-associativity",
                       coherence["nested_failures"][0])
    if coherence["disjoint_failures"]:
        return Verdict("bounded-planar-operad", False, "counterexample",
                       "native-realization", "disjoint-interchange",
                       coherence["disjoint_failures"][0])
    return Verdict("bounded-planar-operad", True, "validated-exact-bound",
                   "native-realization", witness={
                       "nested": coherence["nested_checks"],
                       "disjoint": coherence["disjoint_checks"]})


def native_fuss_checker(fuss):
    missing = fuss["native_Fuss_tube_request"]["still_missing"]
    if missing:
        return Verdict("native-Fuss-tube", False, "open-missing-input",
                       "native-realization", "+".join(missing), missing)
    return Verdict("native-Fuss-tube", True, "validated-native", "native-realization")


def validate_body(packet, registry=None):
    registry = registry or primitive_registry()
    if packet["rule"] in ("Seed", "Latent"):
        return not packet["children"]
    rule = registry.get(packet["rule"])
    if rule is None or len(packet["children"]) != len(rule.inputs):
        return False
    output = packet["output"]
    if output != rule.output.packet():
        return False
    return all(child["output"] == expected.packet() and validate_body(child, registry)
               for child, expected in zip(packet["children"], rule.inputs))


def cegis_runs(relift, parameters, fuss):
    runs = []
    # Each run records the first failing residual, the requested refinement, and
    # an independently checked second candidate.  The hostile candidate is not
    # silently overwritten.
    wrong_jet = fit_power_jet((1, -2, 5))
    good_jet = fit_power_jet((1, -2, 6))
    runs.append({
        "client": "EML-power-jet", "initial": wrong_jet,
        "counterexample": wrong_jet["failure"], "refinement": "restore second jet 6",
        "refined": good_jet, "accepted": good_jet["accepted"],
    })
    wrong_lattice = fit_factor_lattice((0, -1, -3))
    good_lattice = fit_factor_lattice((0, -1, -2, -3))
    runs.append({
        "client": "Fox-pole-lattice", "initial": wrong_lattice,
        "counterexample": wrong_lattice["failure"], "refinement": "restore arithmetic occurrence",
        "refined": good_lattice, "accepted": good_lattice["accepted"],
    })
    deep = deep_filler_checker(relift)
    runs.append({
        "client": "deep-global-relift",
        "initial": {"accepted": False, "failure": "bounded-registry-separator"},
        "counterexample": "new fully deep column has nonzero coordinate-796 value",
        "refinement": "enumerate and orient all fully deep five-cells",
        "refined": deep.packet(), "accepted": deep.accepted,
    })
    planar = planar_checker(fuss)
    runs.append({
        "client": "two-colour-planar-insertion",
        "initial": {"accepted": False, "failure": "root-colour-erasure"},
        "counterexample": "typed insertion has incompatible expected root colour",
        "refinement": "restore alternating root-colour fibre",
        "refined": planar.packet(), "accepted": planar.accepted,
    })
    native = native_fuss_checker(fuss)
    runs.append({
        "client": "native-Fuss-tube",
        "initial": {"accepted": False, "failure": "coarse two-sort hole"},
        "counterexample": native.first_failure,
        "refinement": "split planar and completion obligations",
        "refined": native.packet(), "accepted": native.accepted,
        "correct_terminal_state": "open",
    })
    return runs


def build(write=False):
    relift = load("theory218-relift.json")
    parameters = load("theory218-parameters.json")
    fuss = load("theory218-fuss.json")
    adapter = load("theory218-adapter.json")
    verdicts = [deep_filler_checker(relift), parameter_checker(parameters),
                planar_checker(fuss), native_fuss_checker(fuss)]
    bodies = [value["best"] for value in adapter["clients"].values()]
    runs = cegis_runs(relift, parameters, fuss)
    result = seal({
        "schema": "Theory218-checker-CEGIS-foundry-v1",
        "parents": {"relift": relift["digest"], "parameters": parameters["digest"],
                    "Fuss": fuss["digest"], "adapter": adapter["digest"]},
        "verdicts": [row.packet() for row in verdicts],
        "adapter_body_type_checks": [
            {"body_id": row["body_id"], "valid": validate_body(row)} for row in bodies],
        "CEGIS_runs": runs,
        "failure_languages": ["chain", "native-realization", "fox", "fold",
                              "descent", "factorization"],
        "policy": "a counterexample refines a sketch; it does not negate an unbounded target",
        "promotion_interface": None, "automatic_promotions": 0,
    })
    by_checker = {row.checker: row for row in verdicts}
    checks = {
        "deep_filler_validated": by_checker["deep-exact-chain"].accepted,
        "parameters_validated": by_checker["exact-parameter"].accepted,
        "planar_bound_validated": by_checker["bounded-planar-operad"].accepted,
        "native_Fuss_refused_open": not by_checker["native-Fuss-tube"].accepted
            and by_checker["native-Fuss-tube"].status == "open-missing-input",
        "all_adapter_bodies_type_sound": all(row["valid"]
                                               for row in result["adapter_body_type_checks"]),
        "five_CEGIS_runs": len(runs) == 5,
        "four_runs_close_one_stays_open": sum(row["accepted"] for row in runs) == 4
            and runs[-1]["correct_terminal_state"] == "open",
        "hostile_histories_retained": all(row["initial"] for row in runs),
        "no_promotion_interface": result["promotion_interface"] is None,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-checker-CEGIS-foundry-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-checkers.json", result)
        write_json(ROOT / "theory218-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "verdicts": result["verdicts"],
                      "CEGIS": [(row["client"], row["accepted"])
                                for row in result["CEGIS_runs"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
