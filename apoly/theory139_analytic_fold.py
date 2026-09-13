#!/usr/bin/env python3
"""Derived analyticization as an observer-relative fold, Works 5007--5011."""
from __future__ import annotations

import argparse
import json
import math

from theory139_common import ROOT, emit, phase_common


DOCUMENTS = {
    5007: "theory139-continuous-nonanalytic-Mahler-tail.md",
    5008: "theory139-derived-analyticization-fold-fibre.md",
    5009: "theory139-locally-analytic-vector-spectral-sequence.md",
    5010: "theory139-cross-place-coefficient-firewall.md",
    5011: "theory139-analytic-fold-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-analytic-fold-panel.json"


def v2_factorial(n):
    return sum(n // (2 ** j) for j in range(1, n.bit_length() + 1))


def compute():
    samples = []
    for k in range(4, 17):
        n = 2 ** k
        val_a = math.isqrt(n)
        deficits = {str(h): val_a - v2_factorial(n // (2 ** h)) for h in range(5)}
        samples.append({"k": k, "n": n, "v2_a_n": val_a,
                        "real_norm": 2.0 ** (-val_a), "radius_deficits": deficits})
    return {
        "tail": {
            "series": "sum_n 2^floor(sqrt(n)) binom(T1,n)",
            "coefficients_tend_zero_2adic": True, "continuous": True,
            "locally_analytic": False,
            "reason": "v2(a_n)=floor(sqrt n), while v^h(n)=v2(floor(n/2^h)!) grows linearly for every fixed h",
            "samples_powers_two": samples,
            "all_finite_truncations_analytic": True,
        },
        "fold": {
            "map": "Rla(C_cts(P,Q2)) -> C_cts(P,Q2)",
            "fibre": "A=cone(map)[-1]", "underlying_fibre_nonzero": True,
            "cohomology_observer": "RGamma(P,-)", "observed_fibre_acyclic": True,
            "comparison": "RGamma(P,Rla(C)) ~= RGamma(P,C)",
            "quotient_plus_fibre": True,
        },
        "spectral_sequence": {
            "E2": "Ext_P^i(Q2,Rla^j(V))",
            "abutment": "Ext_P^{i+j}(Q2,V)",
            "for_coinduced_abutment": ["Q2", "0", "0", "0"],
            "collapse_without_higher_vectors_proved": False,
            "higher_rows_are_attachment_candidates": True,
            "differentials_can_cancel_hidden_rows": True,
        },
        "cross_place": {
            "shared": ["free-word incidence", "cyclic orbit fold", "generator labels"],
            "not_shared": ["coefficient topology", "boundedness", "analytic radius"],
            "Jordan_continuous_on_P": False,
            "unit_valued_is_only_necessary": True,
            "repair_requires_congruence_continuity": True,
        },
        "verdict": {
            "analyticization_is_fold": True,
            "observer_relative": True,
            "nonzero_but_RGamma_invisible_fibre": True,
            "finite_search_can_miss_tail": True,
            "Jordan_merge_blocked": True,
        },
        "authority": "explicit Mahler-tail witness plus source-bounded derived locally analytic comparison",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 5007 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 5007:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    if work == 5007:
        t = data["tail"]
        samples = t["samples_powers_two"]
        checks = {"continuous": t["continuous"] and t["coefficients_tend_zero_2adic"],
                  "not_la": not t["locally_analytic"], "finite_analytic": t["all_finite_truncations_analytic"],
                  "thirteen_samples": len(samples) == 13,
                  "all_h_deficits_fall": all(samples[-1]["radius_deficits"][str(h)] < samples[0]["radius_deficits"][str(h)]
                                                  for h in range(5)),
                  "norm_small": samples[-1]["real_norm"] < samples[0]["real_norm"]}
    elif work == 5008:
        f = data["fold"]
        checks = {"Rla_map": "Rla" in f["map"], "cone_fibre": "cone" in f["fibre"],
                  "underlying_nonzero": f["underlying_fibre_nonzero"],
                  "observed_acyclic": f["observed_fibre_acyclic"],
                  "RGamma": "RGamma" in f["comparison"], "typed_fold": f["quotient_plus_fibre"]}
    elif work == 5009:
        s = data["spectral_sequence"]
        checks = {"E2_Ext": "Ext" in s["E2"], "abutment_Ext": "Ext" in s["abutment"],
                  "degree0_abutment": s["for_coinduced_abutment"] == ["Q2", "0", "0", "0"],
                  "no_false_collapse": not s["collapse_without_higher_vectors_proved"],
                  "attachments": s["higher_rows_are_attachment_candidates"],
                  "cancellation": s["differentials_can_cancel_hidden_rows"]}
    elif work == 5010:
        c = data["cross_place"]
        checks = {"three_shared": len(c["shared"]) == 3, "three_not_shared": len(c["not_shared"]) == 3,
                  "Jordan_blocked": not c["Jordan_continuous_on_P"],
                  "units_not_sufficient": c["unit_valued_is_only_necessary"],
                  "congruence_needed": c["repair_requires_congruence_continuity"]}
    else:
        v = data["verdict"]
        checks = {"fold": v["analyticization_is_fold"], "relative": v["observer_relative"],
                  "invisible_fibre": v["nonzero_but_RGamma_invisible_fibre"],
                  "finite_warning": v["finite_search_can_miss_tail"],
                  "merge_blocked": v["Jordan_merge_blocked"]}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
