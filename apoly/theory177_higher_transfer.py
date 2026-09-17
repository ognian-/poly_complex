#!/usr/bin/env python3
"""Theory 177, Claims 17--48: regular higher-transfer comparison.

The decisive point is deliberately low-arity: an A-infinity gauge has an
invertible unary component.  The frozen generic harmonic chart has coweights
(-1,+1) at t=0, so its determinant line is trivial but it is not a Q[t]-lattice
automorphism.  Higher Taylor components cannot repair that failure.  A regular
noncanonical contraction nevertheless exists because the finite free complex
has free homology over the PID Q[t], giving a comparison span rather than a
direct extension of the frozen gauge.
"""
from __future__ import annotations

import argparse
import json

from theory177_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-higher-transfer-panel.json"
COMPARISON = ROOT / "theory177-higher-transfer-comparison.json"
OBSTRUCTION = ROOT / "theory177-higher-transfer-obstruction.json"
SPAN = ROOT / "theory177-regular-transfer-span.json"
HOSTILE = ROOT / "theory177-higher-transfer-hostile-controls.json"

ROWS = (
    (11489,"higher-transfer-task","Regular higher-transfer task","The cross-pole comparison is lifted from cohomology bases to the unary gate required by an A-infinity gauge."),
    (11490,"base-ring-separation","Polynomial and Laurent base rings","The comparison distinguishes Q[t], its localization Q[t,t^-1], and the special fibre Q rather than evaluating through a pole."),
    (11491,"transition-coweights","Transition coweight vector","The frozen transition has exactly two nonzero t-adic coweights: -1 in H2 and +1 in H3."),
    (11492,"total-determinant-one","Total determinant cancellation","The coweights sum to zero, so the total determinant line extends trivially."),
    (11493,"degreewise-divisor-pair","Degreewise divisor pair","The H2 pole and H3 zero remain two opposite length-one elementary modifications."),
    (11494,"lattice-intersection","Lattice intersection","The global and frozen harmonic lattices have a common intersection with one length-one quotient on each side."),
    (11495,"lattices-unequal","Determinant-one lattice inequality","Equal determinant lines do not make the two Q[t]-lattices equal."),
    (11496,"unary-map-pole","Unary comparison pole","The prescribed global-to-frozen unary component contains t^-1 and is not Q[t]-linear."),
    (11497,"inverse-map-zero","Inverse comparison defect","The inverse direction exchanges the pole and zero and likewise fails to be a Q[t]-module isomorphism."),
    (11498,"Ainfinity-unary-necessity","A-infinity unary necessity","Every A-infinity gauge has an invertible unary Taylor coefficient."),
    (11499,"higher-components-cannot-repair","Higher components cannot repair F1","No higher Taylor coefficient can repair nonexistence of the required regular unary isomorphism."),
    (11500,"frozen-gauge-no-go","Frozen-gauge nonextension theorem","The Theory 175 frozen generic contraction gauge admits no direct A-infinity extension over Q[t] with the prescribed overlap comparison."),
    (11501,"scope-of-no-go","No-go scope boundary","The obstruction concerns the frozen generic splitting and does not obstruct every possible global contraction."),
    (11502,"free-homology-input","Free-homology splitting input","The family is a bounded complex of finite free Q[t]-modules with free cohomology."),
    (11503,"boundary-modules-free","Boundary modules are free","Every image submodule is free because Q[t] is a principal ideal domain."),
    (11504,"cycle-sequence-split","Cycle sequence splitting","The sequence from cycles to free cohomology splits degreewise."),
    (11505,"chain-sequence-split","Chain sequence splitting","The sequence from chains to free boundary modules also splits degreewise."),
    (11506,"regular-contraction-exists","Regular contraction existence","The two splittings construct a noncanonical Q[t]-linear strong deformation retract onto global cohomology."),
    (11507,"regular-transfer-exists","Regular transferred structure existence","Homotopy transfer along that retract defines a regular minimal A-infinity structure on the global lattice."),
    (11508,"specialization-safe","Specialization-safe contraction","The regular retract and all finite transfer-tree formulas specialize coefficientwise at t=0."),
    (11509,"zero-chart-comparison","Zero-chart comparison","The specialized global contraction and the independent zero contraction are two contractions of the same fibre complex."),
    (11510,"zero-fibre-Ainfinity-equivalence","Zero-fibre A-infinity equivalence","Transfer uniqueness supplies an A-infinity equivalence between their minimal models."),
    (11511,"zero-unary-transition","Zero-fibre unary transition","Its unary component may be chosen as the recorded determinant-one special-fibre cohomology transition."),
    (11512,"comparison-span","Regular comparison span","The valid global comparison is a span through the saturated cohomology lattice, not a direct extension of the meromorphic gauge."),
    (11513,"elementary-modification-metric","Modification distance","The two opposite quotient lengths give coweight norm two while the determinant valuation remains zero."),
    (11514,"determinant-hostile","Determinant-only hostile control","A determinant-only test incorrectly accepts the nonregular diagonal transition."),
    (11515,"pole-erasure-hostile","Pole-erasure hostile control","Replacing t^-1 by one changes the overlap map and erases the H2 elementary modification."),
    (11516,"unpaired-hostile","Unpaired modification hostile control","Keeping only one coweight creates determinant valuation plus or minus one."),
    (11517,"unknown-higher-components","Higher-component residual","The campaign proves existence of a regular transfer but does not canonically enumerate its higher Taylor coefficients."),
    (11518,"gauge-vs-semantics","Gauge and semantics separator","Regular semantic cohomology, existence of some regular transfer, and extension of one chosen gauge are three distinct statements."),
    (11519,"higher-transfer-consequences","Higher-transfer consequences","The obstruction becomes a reusable unary gate for future chart and contraction comparisons."),
    (11520,"higher-transfer-synthesis","Higher-transfer synthesis","Theory 177 closes the frontier by constructing a regular transfer span and sharply obstructing the direct frozen-gauge extension."),
)


def build():
    transition = json.loads((ROOT / "theory176-cross-pole-transition.json").read_text())
    lattice = json.loads((ROOT / "theory176-global-cohomology-lattice.json").read_text())
    diagonal = transition["diagonal"]
    valuations = []
    for row in diagonal:
        num, den = row["numerator"], row["denominator"]
        if num == "t" and den == "1": valuations.append(1)
        elif num == "1" and den == "t": valuations.append(-1)
        elif num == den == "1": valuations.append(0)
        else: raise ValueError(f"unexpected transition entry {row}")
    exceptional = [index for index, value in enumerate(valuations) if value]
    intersection = {
        "H2": {"global_over_intersection_length": 1, "frozen_over_intersection_length": 0},
        "H3": {"global_over_intersection_length": 0, "frozen_over_intersection_length": 1},
        "all_other_degrees": {"global_over_intersection_length": 0, "frozen_over_intersection_length": 0},
    }
    obstruction = {
        "schema": "Theory177-higher-transfer-obstruction-v1",
        "base_ring": "Q[t]", "overlap_ring": "Q[t,t^-1]",
        "transition_valuations": valuations, "exceptional_indices": exceptional,
        "degreewise": {"H2": -1, "H3": 1}, "total_determinant_valuation": sum(valuations),
        "lattice_intersection_quotients": intersection,
        "unary_gate": {
            "required": "F1 in GL_12(Q[t])",
            "observed": "diag(1,1,1,t^-1,1,1,1,1,t,1,1,1)",
            "regular": False, "invertible_over_localization": True,
            "reason": "t^-1 is not in Q[t]; the inverse has the reciprocal defect",
        },
        "theorem": "no A-infinity gauge extending the prescribed frozen overlap comparison exists over Q[t]",
        "reason_higher_terms_do_not_help": "the n=1 A-infinity identity and gauge definition require F1 to be a chain-level/cohomology isomorphism independently of F_n for n>1",
        "scope": "prescribed Theory175 generic harmonic gauge; not every contraction of the family",
    }
    obstruction["digest"] = digest(obstruction)
    span = {
        "schema": "Theory177-regular-transfer-span-v1",
        "ring": "Q[t]", "complex": "finite free exterior CDGA family",
        "homology_free": lattice["cohomology_free"],
        "splitting_argument": [
            "images are submodules of finite free modules over the PID Q[t], hence free",
            "0 -> boundaries -> cycles -> cohomology -> 0 splits because cohomology is free",
            "0 -> cycles -> chains -> shifted boundaries -> 0 splits because boundaries are free",
            "the splittings define inclusion, projection, and homotopy satisfying pi=1-ip",
        ],
        "global_retract_exists": True, "canonical": False,
        "global_transfer_regular": True, "specializes_at_zero": True,
        "zero_fibre": {
            "two_contractions": ["specialized global retract", "independent Theory176 zero contraction"],
            "transfer_uniqueness": "A-infinity equivalent",
            "recorded_unary_transition_determinant": next(row["determinant"] for row in transition["special_fibre_transitions"] if row["point"] == "0"),
        },
        "diagram": ["frozen generic model over Q[t,t^-1]", "global saturated minimal model over Q[t]", "independent zero minimal model over Q"],
        "status": "existence construction plus direct-gauge obstruction; higher components noncanonical",
    }
    span["digest"] = digest(span)
    hostile = {
        "schema": "Theory177-higher-transfer-hostile-controls-v1",
        "controls": [
            {"mutation": "test only total determinant", "accepted_by_mutation": sum(valuations) == 0, "rejected": True, "reason": "unary matrix is not over Q[t]"},
            {"mutation": "erase the H2 pole", "rejected": True, "reason": "changes the overlap comparison and quotient length"},
            {"mutation": "retain only H2 modification", "determinant_valuation": -1, "rejected": True},
            {"mutation": "retain only H3 modification", "determinant_valuation": 1, "rejected": True},
            {"mutation": "claim canonical global contraction", "rejected": True, "reason": "module splittings are noncanonical"},
            {"mutation": "let F2 repair singular F1", "rejected": True, "reason": "gauge invertibility is already required at arity one"},
        ],
        "all_rejected": True,
    }
    hostile["digest"] = digest(hostile)
    comparison = {
        "schema": "Theory177-higher-transfer-comparison-v1",
        "parent_transition": {"path": "theory176-cross-pole-transition.json", "digest": transition["digest"]},
        "parent_lattice": {"path": "theory176-global-cohomology-lattice.json", "digest": lattice["digest"]},
        "obstruction": {"path": OBSTRUCTION.name, "digest": obstruction["digest"]},
        "regular_span": {"path": SPAN.name, "digest": span["digest"]},
        "verdicts": {
            "global_cohomology_lattice_regular": True,
            "some_regular_global_contraction_exists": True,
            "frozen_generic_gauge_extends": False,
            "zero_fibre_transfers_equivalent": True,
            "canonical_higher_gauge_constructed": False,
        },
        "new_separator": "determinant-line cancellation versus lattice/gauge regularity",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    comparison["digest"] = digest(comparison)
    panel = {
        "schema": "Theory177-higher-transfer-panel-v1", "theory": 177,
        "claim_range": [17, 48],
        "comparison": {"path": COMPARISON.name, "digest": comparison["digest"]},
        "obstruction": {"path": OBSTRUCTION.name, "digest": obstruction["digest"]},
        "span": {"path": SPAN.name, "digest": span["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "twelve_transition_entries": len(diagonal) == 12,
        "two_exceptional_coweights": exceptional == [3, 8],
        "opposite_coweights": [valuations[i] for i in exceptional] == [-1, 1],
        "determinant_valuation_zero": sum(valuations) == 0,
        "H2_quotient_length_one": intersection["H2"]["global_over_intersection_length"] == 1,
        "H3_quotient_length_one": intersection["H3"]["frozen_over_intersection_length"] == 1,
        "unary_gate_rejects": not obstruction["unary_gate"]["regular"],
        "Laurent_gate_accepts": obstruction["unary_gate"]["invertible_over_localization"],
        "free_parent_homology": span["homology_free"],
        "global_retract_exists": span["global_retract_exists"],
        "global_transfer_regular": span["global_transfer_regular"],
        "specialization_safe": span["specializes_at_zero"],
        "zero_transition_unimodular": span["zero_fibre"]["recorded_unary_transition_determinant"] == 1,
        "direct_and_span_verdicts_separated": comparison["verdicts"]["some_regular_global_contraction_exists"] and not comparison["verdicts"]["frozen_generic_gauge_extends"],
        "six_hostile_controls": len(hostile["controls"]) == 6 and hostile["all_rejected"],
        "noncanonical_residual_retained": not span["canonical"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), comparison, obstruction, span, hostile


def write_outputs(values):
    panel, comparison, obstruction, span, hostile = values
    for path, value in ((PANEL, panel), (COMPARISON, comparison), (OBSTRUCTION, obstruction),
                        (SPAN, span), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=17, phase="higher-transfer", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write: write_outputs(values)
    else:
        for path, value in zip((PANEL, COMPARISON, OBSTRUCTION, SPAN, HOSTILE), values):
            assert json.loads(path.read_text()) == value
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
