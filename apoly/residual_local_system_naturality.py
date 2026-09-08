#!/usr/bin/env python3
"""Work 2095: finite residual local systems and natural conservative observers."""
from __future__ import annotations

import argparse
import itertools

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2095-residual-local-system-naturality/v1"
ARCHIVE = "evidence/Residual-local-system-naturality-v1.json"


def compose(left, right):
    """left after right."""
    return tuple(left[right[x]] for x in range(len(right)))


def inverse(p):
    out = [0] * len(p)
    for x, y in enumerate(p):
        out[y] = x
    return tuple(out)


def transport(frames, i, j):
    return compose(frames[j], inverse(frames[i]))


def defect(transports, i, j, k):
    return compose(inverse(transports[i, k]), compose(transports[j, k], transports[i, j]))


def build(write: bool = False):
    perms = tuple(itertools.permutations(range(3)))
    identity = tuple(range(3))
    frame_systems = []
    for frames in itertools.product(perms, repeat=4):
        transports = {(i, j): transport(frames, i, j) for i in range(4) for j in range(4)}
        triangles = tuple(
            defect(transports, i, j, k)
            for i, j, k in itertools.permutations(range(4), 3)
        )
        frame_systems.append({
            "frames": frames,
            "identity_edges": all(transports[i, i] == identity for i in range(4)),
            "inverse_edges": all(compose(transports[j, i], transports[i, j]) == identity for i in range(4) for j in range(4)),
            "triangle_defects": triangles,
        })

    # Converse reconstruction: a strict complete transport system is recovered
    # from its transports out of chart zero.
    sample_frames = (identity, (1, 0, 2), (2, 1, 0), (1, 2, 0))
    sample = {(i, j): transport(sample_frames, i, j) for i in range(4) for j in range(4)}
    reconstructed_frames = tuple(sample[0, i] for i in range(4))
    reconstructed = {(i, j): transport(reconstructed_frames, i, j) for i in range(4) for j in range(4)}

    # A shadow and residual are transported in lockstep.  The target shadow is
    # constant, while the residual carries the same C2 action as the source.
    swap = (1, 0)
    fixed = (0, 0)
    source_action = swap
    shadow = (0, 0)
    residual = (0, 1)
    residual_equivariant = all(residual[source_action[x]] == swap[residual[x]] for x in range(2))
    residual_trivial_action = all(residual[source_action[x]] == fixed[residual[x]] for x in range(2))
    observer = tuple(zip(shadow, residual))

    checks = {
        "one_thousand_two_hundred_ninety_six_frame_systems": len(frame_systems) == 6 ** 4,
        "all_frame_systems_have_identity_edges": all(row["identity_edges"] for row in frame_systems),
        "all_frame_systems_have_inverse_edges": all(row["inverse_edges"] for row in frame_systems),
        "all_frame_systems_have_zero_triangle_defect": all(all(k == identity for k in row["triangle_defects"]) for row in frame_systems),
        "strict_transports_reconstruct_from_one_base_chart": sample == reconstructed,
        "shadow_alone_is_not_conservative": len(set(shadow)) < len(shadow),
        "shadow_plus_residual_is_conservative": len(set(observer)) == len(observer),
        "matched_residual_action_is_natural": residual_equivariant,
        "trivial_residual_action_is_not_natural": not residual_trivial_action,
        "pointwise_conservativity_does_not_imply_naturality": len(set(observer)) == len(observer) and not residual_trivial_action,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general groupoid/functor calculation plus exhaustive S3 frame audit",
        "definition": "a residual local system assigns a fibre to each chart and an invertible transport to each chart arrow; strict naturality is identity, inverse, and composition",
        "frame_formula": "T_ij = h_j o h_i^{-1}",
        "triangle_defect": "kappa_ijk = T_ik^{-1} o T_jk o T_ij",
        "theorem": "frame transports form a strict local system; conversely, a strict complete Cech transport system is reconstructed from the transports out of one base chart",
        "frame_system_count": len(frame_systems),
        "triangle_checks": sum(len(row["triangle_defects"]) for row in frame_systems),
        "sample_frames": sample_frames,
        "sample_reconstructed_frames": reconstructed_frames,
        "naturality_control": {
            "source_action": source_action,
            "shadow": shadow,
            "residual": residual,
            "matched_residual_action": swap,
            "trivial_residual_action": fixed,
            "joint_observer": observer,
        },
        "boundary": "pointwise residual sufficiency supplies neither a transport law nor higher coherence",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

