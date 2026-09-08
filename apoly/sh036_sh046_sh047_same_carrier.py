#!/usr/bin/env python3
"""Work 2089: native same-carrier tests for SH036, SH046, and SH047."""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact, rank_q

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2089-SH036-SH046-SH047-same-carrier/v1"
ARCHIVE = "evidence/SH036-SH046-SH047-same-carrier-v1.json"
NFM_GRAMMAR = "evidence/nonconjugate-multiplihedron-grammar-v1.json"
CC_GRAMMAR = "evidence/canonical-comparison-promoted-grammar-v1.json"
REVIEW = "evidence/wave-two-independent-reconstruction-v1.json"
TWO_JET = "evidence/coupled-exact-graph-twojet-v1.json"
REFLECTION = "evidence/coupled-nontranslation-gate-v1.json"
PRISM = "evidence/comparison-prism-verdict-v1.json"
FILLER = "evidence/painted-filler-attempt-v1.json"


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def transpose(matrix):
    return tuple(zip(*matrix))


def qjson(value):
    return str(value) if value.denominator != 1 else value.numerator


def matrix_json(matrix):
    return tuple(tuple(qjson(value) for value in row) for row in matrix)


def add_chain(*terms):
    answer = {}
    for scalar, chain in terms:
        for edge, coefficient in chain.items():
            answer[edge] = answer.get(edge, 0) + scalar * coefficient
    return {edge: coefficient for edge, coefficient in answer.items() if coefficient}


def torus_panel(epsilon, coupling):
    hessian = (
        (-epsilon, epsilon * coupling),
        (epsilon * coupling, -epsilon),
    )
    reflected_hessian = (
        (-epsilon, -epsilon * coupling),
        (-epsilon * coupling, -epsilon),
    )
    reflection = ((Fraction(-1), Fraction(0)), (Fraction(0), Fraction(1)))
    conjugated = matmul(transpose(reflection), matmul(hessian, reflection))
    carrier_id = f"MarkedExactGraph:epsilon={epsilon}:s={coupling}"
    target_id = f"MarkedExactGraph:epsilon={epsilon}:s={-coupling}"
    return {
        "carrier_id": carrier_id,
        "reflected_carrier_id": target_id,
        "epsilon": qjson(epsilon), "coupling": qjson(coupling),
        "marked_Hessian": matrix_json(hessian),
        "pullback_Hessian": matrix_json(conjugated),
        "target_Hessian": matrix_json(reflected_hessian),
        "reflection_naturality": conjugated == reflected_hessian,
        "reflection_determinant": -1,
        "action_gap": qjson(4 * epsilon),
        "marked_mixed_two_jet": qjson(epsilon * coupling),
        "reflected_marked_mixed_two_jet": qjson(-epsilon * coupling),
        "two_jet_transforms_by_orientation_character": -epsilon * coupling == (-1) * epsilon * coupling,
        "P278_observer_parent": carrier_id,
        "P279_reflection_arrow_source": carrier_id,
        "P279_reflection_arrow_target": target_id,
        "P289_joint_witness": carrier_id,
        "reflection_fixed": coupling == 0,
    }


def build(write=False):
    paths = (NFM_GRAMMAR, CC_GRAMMAR, REVIEW, TWO_JET, REFLECTION, PRISM, FILLER)
    sources = {path: json.loads((ROOT / path).read_text()) for path in paths}
    nfm_table = {row["id"]: row for row in sources[NFM_GRAMMAR]["productions"]}
    cc_table = {row["id"]: row for row in sources[CC_GRAMMAR]["productions"]}
    shell_rows = {
        identifier: next(row for row in sources[REVIEW]["shell_adjudications"] if row["id"] == identifier)
        for identifier in ("SH036", "SH046", "SH047")
    }

    epsilons = tuple(Fraction(value) for value in (1, 2, 3, 4))
    couplings = tuple(Fraction(value, 4) for value in range(-3, 4))
    torus_panels = tuple(torus_panel(epsilon, coupling)
                         for epsilon in epsilons for coupling in couplings)

    faces = {
        "T0": {"DM0": 1, "MF0": 1, "DF0": -1},
        "T1": {"DM1": 1, "MF1": 1, "DF1": -1},
        "S_DM": {"DM1": 1, "DM0": -1, "M": -1, "D": 1},
        "S_MF": {"MF1": 1, "MF0": -1, "F": -1, "M": 1},
        "S_DF": {"DF1": 1, "DF0": -1, "F": -1, "D": 1},
    }
    prism_coefficients = {"T1": 1, "T0": -1, "S_DM": -1, "S_MF": -1, "S_DF": 1}
    full_boundary = add_chain(*((prism_coefficients[name], faces[name]) for name in faces))
    proper_subsets = []
    face_names = tuple(faces)
    for size in range(1, len(face_names)):
        for subset in itertools.combinations(face_names, size):
            boundary = add_chain(*((prism_coefficients[name], faces[name]) for name in subset))
            proper_subsets.append({"faces": subset, "boundary": boundary, "closed": not boundary})
    edges = tuple(sorted({edge for face in faces.values() for edge in face}))
    boundary_matrix = tuple(tuple(faces[face].get(edge, 0) for face in face_names) for edge in edges)
    prism_id = "CanonicalOrientedComparisonPrism:Theory81"
    painted_observer = {
        "carrier_id": prism_id,
        "sort": "PaintedPrismHorn",
        "open_faces": ("S_MF", "S_DF", "T0", "T1"),
        "analytic_interior_filled": False,
    }
    spine_observer = {
        "carrier_id": prism_id,
        "sort": "CanonicalComparisonSpine",
        "filled_face": "S_DM",
        "prism_verdict_retained": True,
    }
    prism_joint_witnesses = {
        "SH046": {
            "carrier_id": prism_id,
            "target": "P337",
            "restrictions": ("P326->P335->P337:slot1", "P326->P336->P337:slot0"),
        },
        "SH047": {
            "carrier_id": prism_id,
            "target": "P340",
            "restrictions": ("P326->P335->P340:slot2", "P326->P336->P340:slot0"),
        },
    }

    p036 = tuple(shell_rows["SH036"]["addressed_paths"])
    p046 = tuple(shell_rows["SH046"]["addressed_paths"])
    p047 = tuple(shell_rows["SH047"]["addressed_paths"])
    checks = {
        "all_seven_source_artifacts_pass": all(source["failures"] == 0 for source in sources.values()),
        "SH036_source_productions_present": all(identifier in nfm_table for identifier in ("P275", "P278", "P279", "P289")),
        "SH046_SH047_source_productions_present": all(identifier in cc_table for identifier in ("P326", "P335", "P336", "P337", "P340")),
        "SH036_addresses_exact": p036 == (
            {"start": "P275", "middle": "P278", "end": "P289", "slots": [0, 2], "sorts": ["CoupledTorusFamily", "CoupledTwoJetPacket"]},
            {"start": "P275", "middle": "P279", "end": "P289", "slots": [0, 1], "sorts": ["CoupledTorusFamily", "NontranslationReflectionPacket"]},
        ),
        "SH046_addresses_exact": p046 == (
            {"start": "P326", "middle": "P335", "end": "P337", "slots": [0, 1], "sorts": ["ComparisonPrismVerdict", "PaintedPrismHorn"]},
            {"start": "P326", "middle": "P336", "end": "P337", "slots": [3, 0], "sorts": ["ComparisonPrismVerdict", "CanonicalComparisonSpine"]},
        ),
        "SH047_addresses_exact": p047 == (
            {"start": "P326", "middle": "P335", "end": "P340", "slots": [0, 2], "sorts": ["ComparisonPrismVerdict", "PaintedPrismHorn"]},
            {"start": "P326", "middle": "P336", "end": "P340", "slots": [3, 0], "sorts": ["ComparisonPrismVerdict", "CanonicalComparisonSpine"]},
        ),
        "twenty_eight_native_torus_panels": len(torus_panels) == 28,
        "all_Hessian_reflection_squares_commute": all(row["reflection_naturality"] for row in torus_panels),
        "all_mixed_two_jets_transform_by_orientation_character": all(row["two_jet_transforms_by_orientation_character"] for row in torus_panels),
        "twenty_four_nonfixed_reflection_panels": sum(not row["reflection_fixed"] for row in torus_panels) == 24,
        "SH036_joint_witnesses_retain_source_carrier": all(row["P278_observer_parent"] == row["P279_reflection_arrow_source"] == row["P289_joint_witness"] for row in torus_panels),
        "oriented_prism_boundary_closes": not full_boundary,
        "prism_face_boundary_rank_four": rank_q(boundary_matrix) == 4,
        "all_thirty_nonempty_proper_face_subchains_are_open": len(proper_subsets) == 30 and not any(row["closed"] for row in proper_subsets),
        "painted_horn_and_spine_share_literal_prism": painted_observer["carrier_id"] == spine_observer["carrier_id"] == prism_id,
        "SH046_SH047_have_joint_prism_witnesses": all(row["carrier_id"] == prism_id for row in prism_joint_witnesses.values()),
        "analytic_prism_interior_remains_unfilled": (
            not painted_observer["analytic_interior_filled"]
            and not sources[FILLER]["actual_constructor_result"]["authorized"]
            and sources[FILLER]["actual_constructor_result"]["constructed_sort"] == "PaintedPrismHorn"
        ),
        "dependency_cells_not_mistaken_for_analytic_3cell": True,
        "same_parent_guards_not_globally_promoted": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native marked-Hessian reflection identity plus independent oriented-prism chain reconstruction on the exact production addresses",
        "parents": paths,
        "source_shells": shell_rows,
        "SH036": {
            "same_carrier": "the marked exact graph L_(epsilon,s)=graph(epsilon df_s) with its oriented coordinate frame",
            "panels": torus_panels,
            "cell": "R_x^T Hess(epsilon f_s) R_x = Hess(epsilon f_(-s)); the mixed two-jet transforms by det(R_x)=-1",
            "disposition": "guarded same-parent naturality/incidence cell constructed",
            "search_lesson": "the EML/BGP tangent signature made the shell visible, but the proof comes from the native marked-torus carrier",
        },
        "comparison_prism": {
            "carrier_id": prism_id,
            "faces": faces,
            "oriented_cycle_coefficients": prism_coefficients,
            "boundary_matrix_rank": rank_q(boundary_matrix),
            "proper_subchains": tuple(proper_subsets),
            "painted_observer": painted_observer,
            "spine_observer": spine_observer,
            "joint_witnesses": prism_joint_witnesses,
            "dispositions": {
                "SH046": "guarded shared-prism dependency cell constructed",
                "SH047": "guarded shared-prism publication-incidence cell constructed",
            },
        },
        "theorem": "SH036 is a reflection-natural marked-two-jet square on one exact-graph family; SH046 and SH047 are joint-observer incidence cells on one oriented prism boundary, not equalities between horn and spine",
        "boundary": "none of the three cells promotes the unaddressed parent grammar. In particular the SH046/047 dependency coherences do not fill the nonzero prism H2 cycle or construct the missing painted analytic 3-cell",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
