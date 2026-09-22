#!/usr/bin/env python3
"""Hilbert dominance, prelog obstruction, and K-elevator wall funnel."""
from __future__ import annotations

import argparse
import itertools
import json
from math import comb
from pathlib import Path

from theory240_common import ROOT, file_digest, finalize_panel, seal, write_json


MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def h0_projective_5(degree):
    return comb(degree + 5, 5) if degree >= 0 else 0


def h0_complete_intersection(degree, multidegree):
    value = 0
    for size in range(4):
        for subset in itertools.combinations(multidegree, size):
            value += (-1) ** size * h0_projective_5(degree - sum(subset))
    return value


def ci_profile(multidegree):
    conditions = h0_complete_intersection(8, multidegree)
    hilbert_tangent = sum(h0_complete_intersection(degree, multidegree) for degree in multidegree)
    return {
        "multidegree": list(multidegree),
        "octic_conditions": conditions,
        "Hilbert_component_tangent_dimension": hilbert_tangent,
        "expected_dominance_defect": conditions - hilbert_tangent,
    }


def pin(key, version, locator):
    directory = MIRROR / key
    return {
        "paper": version,
        "read_only_path": str(directory.relative_to(ROOT.parent)),
        "source_tar_sha256": file_digest(directory / "source.tar"),
        "locator": locator,
    }


def build(write=False):
    plane = ci_profile((1, 1, 1))
    quadric = ci_profile((1, 1, 2))
    ambient = ci_profile((1, 1, 8))
    sources = {
        "semistable_reduction": pin("1810.03131v2", "1810.03131v2", "source/semistable_reduction_final.tex:828-900"),
        "prelog_Chow": pin("1911.08930v3", "1911.08930v3", "source/PrelogChowRingsRevision.tex:545-870"),
        "K_elevator": pin("1704.04779v2", "1704.04779v2", "source/Kelevator082418.tex:873-1032,1191-1324,1515-1705"),
        "explicit_elevator": pin("1809.05633", "1809.05633 mirror-key", "source/Limits_and_Singularities_of_Normal_Functions.tex:267-331,1080-1210"),
        "cycles_with_modulus": pin("1412.0385v3", "1412.0385v3", "source/relchow-Sept2017-final-JIMJ.tex:541-605,692-711,1159-1177,1527-1575"),
        "proper_correspondence": pin("2407.05177v3", "2407.05177v3", "source/Motive_Hitchin.tex:242-314,898-958,1772-1867"),
        "persistent_support": pin("2604.02628v1", "2604.02628v1", "source/K1Fcub4arXiv.tex:1018-1216,1395-1580"),
    }
    result = seal({
        "schema": "Theory240-wall-replacement-funnel-v1",
        "source_pins": sources,
        "HilbertDominanceCriterion": {
            "ambient_octic_parameter_dimension": h0_projective_5(8) - 1,
            "criterion": "for a Hilbert component H whose members impose c independent conditions on octics, its incidence image has codimension at least max(c-dim(H),0); dominance requires dim(H)>=c",
            "relative_Hodge_locus_version": "to dominate a target locus of codimension k it is necessary that dim(H)>=c-k",
            "guard": "this is necessary dimension bookkeeping, not proof that the incidence projection is dominant",
            "complete_intersection_examples": [plane, quadric, ambient],
        },
        "DominanceNoveltySeparator": {
            "literal_plane": {"dominance_defect": plane["expected_dominance_defect"], "primitive_novelty": True, "verdict": "primitive but trapped behind a codimension-at-least-36 wall"},
            "ambient_linear_section": {"multidegree": [1, 1, 8], "dominance_defect": ambient["expected_dominance_defect"], "primitive_novelty": False, "class_on_X": "h^2", "verdict": "moves over every X but contributes only the ambient Hodge class"},
            "theorem": "incidence dominance and primitive Hodge novelty are independent search axes; optimizing either one alone returns a false solution",
        },
        "PrelogObstructionReceiver": {
            "required_model": "regular total space with reduced SNC special fibre after a pinned alteration/modification",
            "test": "component cycle classes must have equal restrictions on every double stratum",
            "ramified_version": "after ramified base change the specialization lands in saturated prelog Chow only modulo torsion",
            "current_octic_status": "the degree-eight weighted semistable model and 49 explicit Q_plus-Q_minus componentwise candidates are constructed in theory240-semistable; their nonzero prelog Chow classes and Gram remain open",
            "cheapest_falsifier": "one double-stratum mismatch",
            "non_sufficiency": "prelog compatibility is necessary for specialization and does not lift a special class to the generic fibre",
        },
        "KElevatorAdapter": {
            "source_shape": "a higher precycle with cancelling divisors on an SNC model can, after a tailored dimension-raising degeneration and blowups, yield ordinary exceptional cycles on nearby fibres",
            "why_promising": "the nearby supports can be exceptional or nonlinear rather than the literal planes blocked by the codimension-36 wall",
            "octic_type_input": "a degree-correct CH^3(-,1) precycle if the desired boundary is in CH^2",
            "dimension_shift": "the demonstrated elevator raises the geometric dimension by one while preserving codimension p",
            "octic_output_without_return": "an ordinary codimension-three cycle on an elevated fivefold, not yet a codimension-two cycle on the original octic fourfold",
            "missing_return_adapter": "a proper incidence/Gysin correspondence taking the elevated class back to CH^2 of the original fourfold with nonzero primitive image",
            "hard_checks": [
                "explicit rational functions with complete divisor cancellation",
                "proper intersection with every SNC stratum",
                "nonzero localization boundary or regulator as intended",
                "strict-transform and exceptional correction bookkeeping",
                "degree-correct return correspondence to the original carrier",
            ],
            "status": "high-value construction target, not an octic replacement cycle",
        },
        "BoundaryLimitBifurcation": {
            "boundary_branch": "a nonzero CH^3(U,1)->CH^2(X0) localization boundary can produce an ordinary central class but generally carries a singular normal function",
            "limit_branch": "a class extending over the total space has zero localization boundary and supports the clean LMHS limit theorem",
            "consequence": "the same unqualified higher-cycle arrow cannot simultaneously stand for nonzero ordinary boundary production and clean extendable-limit transport",
            "reopening": "construct separate compatible classes or an explicit correction cancelling the singularity while preserving the desired ordinary residue",
        },
        "other_adapters": {
            "modulus": "precise divisor-inequality and regulator contract once an octic precycle exists; no producer",
            "proper_correspondence": "specializes an already existing proper generic correspondence; direction is never special-to-generic",
            "persistent_support": "search template for nonlinear flat supports and universal-incidence push-pull; carrier-specific theorem only",
        },
        "ProperRelativeCycleCorrespondence_status": "unfilled; the K-elevator plus return correspondence is the strongest typed reopening",
        "automatic_promotions": 0,
    })
    checks = {
        "seven_sources_pinned": len(sources) == 7 and all(len(row["source_tar_sha256"]) == 64 for row in sources.values()),
        "octic_parameter_1286": result["HilbertDominanceCriterion"]["ambient_octic_parameter_dimension"] == 1286,
        "plane_profile_45_9_36": [plane[key] for key in ("octic_conditions", "Hilbert_component_tangent_dimension", "expected_dominance_defect")] == [45, 9, 36],
        "quadric_profile_81_17_64": [quadric[key] for key in ("octic_conditions", "Hilbert_component_tangent_dimension", "expected_dominance_defect")] == [81, 17, 64],
        "ambient_profile_164_172_minus8": [ambient[key] for key in ("octic_conditions", "Hilbert_component_tangent_dimension", "expected_dominance_defect")] == [164, 172, -8],
        "two_search_axes": result["DominanceNoveltySeparator"]["literal_plane"]["primitive_novelty"] and not result["DominanceNoveltySeparator"]["ambient_linear_section"]["primitive_novelty"],
        "five_elevator_checks": len(result["KElevatorAdapter"]["hard_checks"]) == 5,
        "boundary_limit_separated": "cannot simultaneously" in result["BoundaryLimitBifurcation"]["consequence"],
        "proper_correspondence_open": result["ProperRelativeCycleCorrespondence_status"].startswith("unfilled"),
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-wall-funnel-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-wall-funnel.json", result)
        write_json(ROOT / "theory240-wall-funnel-computation-panel.json", panel)
        (ROOT / "theory240-wall-funnel.md").write_text(
            "# Theory 240 wall and replacement-cycle funnel\n\n"
            "A Hilbert component can reach a target locus only if its parameter dimension pays for "
            "the conditions imposed on octics. Planes have defect 36. Conversely, the ubiquitous "
            "`(1,1,8)` linear-section family clears the dimension test but contributes only `h^2`. "
            "Dominance and primitive novelty are therefore independent search coordinates.\n\n"
            "The most promising literature reopening is a K-theory elevator checked against prelog "
            "Chow compatibility. It can replace literal supports by exceptional nonlinear cycles, but "
            "the demonstrated construction raises dimension: the degree-correct octic precycle would "
            "land on an elevated fivefold until a proper return correspondence is built. A second hard "
            "separator distinguishes nonzero localization boundary from a clean extendable LMHS limit. "
            "These are construction targets, not a filled global correspondence.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "plane_defect": result["DominanceNoveltySeparator"]["literal_plane"]["dominance_defect"],
        "ambient_defect": result["DominanceNoveltySeparator"]["ambient_linear_section"]["dominance_defect"],
        "wall_status": result["ProperRelativeCycleCorrespondence_status"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
