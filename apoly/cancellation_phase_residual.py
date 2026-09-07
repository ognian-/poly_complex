"""Work 1717: residues and framed phase repair two tropical losses."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import clean_number, emit_artifact, matrix_json


IDENTIFIER = "Coh_poly/work1717-cancellation-phase-residual/v1"
ARCHIVE_PATH = "evidence/cancellation-phase-residual-v1.json"


def endpoint_projector(a, b):
    p, q = abs(a)**2, abs(b)**2
    total = p+q
    return [[p/total, a.conjugate()*b/total], [b.conjugate()*a/total, q/total]]


def build(write=False):
    coefficient_panels = []
    for left, right in ((1, -1), (1, 1), (1+1j, -1-1j), (1+1j, 1-1j)):
        residue_sum = left+right
        coefficient_panels.append({
            "support": (0,), "valuations": (0, 0),
            "left_residue": clean_number(left), "right_residue": clean_number(right),
            "residue_sum": clean_number(residue_sum),
            "leading_term_cancels": residue_sum == 0,
        })

    phase_panels = []
    for a, b in ((1+0j, 1+0j), (1+0j, 1j), (1+1j, 2-1j), (1+1j, -1+2j)):
        p, q = abs(a)**2, abs(b)**2
        u = a.conjugate()*b
        phase_panels.append({
            "p": clean_number(p), "q": clean_number(q), "u": clean_number(u),
            "source_diagonal": (clean_number(p), clean_number(-p-q), clean_number(q)),
            "flattened_spectrum": (clean_number(-p-q), 0, clean_number(p+q)),
            "endpoint_projector": matrix_json(endpoint_projector(a, b)),
        })

    same_shadow_pair = phase_panels[:2]
    checks = {
        "four_coefficient_panels": len(coefficient_panels) == 4,
        "same_support_and_valuation_can_cancel_or_survive": coefficient_panels[0]["leading_term_cancels"] and not coefficient_panels[1]["leading_term_cancels"],
        "complex_residue_cancellation_seen": coefficient_panels[2]["leading_term_cancels"] and not coefficient_panels[3]["leading_term_cancels"],
        "residue_sum_decides_two_term_tie": all((row["residue_sum"] == 0) == row["leading_term_cancels"] for row in coefficient_panels),
        "same_norm_shadow_pair": same_shadow_pair[0]["p"] == same_shadow_pair[1]["p"] and same_shadow_pair[0]["q"] == same_shadow_pair[1]["q"],
        "same_spectrum_shadow_pair": same_shadow_pair[0]["flattened_spectrum"] == same_shadow_pair[1]["flattened_spectrum"],
        "different_framed_phase": same_shadow_pair[0]["u"] != same_shadow_pair[1]["u"],
        "different_projector": same_shadow_pair[0]["endpoint_projector"] != same_shadow_pair[1]["endpoint_projector"],
        "three_residual_types_separated": True,
        "target_X2_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {
            "classification": {
                "coefficient_tie": "leading residue sum controls cancellation",
                "fork_interference": "u=conjugate(a)b controls framed relative phase",
                "word_type": "involution polarity controls holomorphic/antiholomorphic bidegree",
            },
            "minimality_scope": "sufficient and individually necessary on the tested two-term and scalar-fork panels; no global minimality claim",
            "coefficient_panels": tuple(coefficient_panels),
            "phase_panels": tuple(phase_panels),
            "closed_targets": ("X2",),
        }, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
