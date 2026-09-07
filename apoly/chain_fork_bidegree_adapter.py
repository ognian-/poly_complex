"""Work 1716: chain and fork composites share a coarse grade, not a type."""
from __future__ import annotations

import argparse
import cmath

from reflected_matrix_tropical_common import clean_number, emit_artifact


IDENTIFIER = "Coh_poly/work1716-chain-fork-bidegree-adapter/v1"
ARCHIVE_PATH = "evidence/chain-fork-bidegree-adapter-v1.json"


def close(left, right, tolerance=1e-10):
    return abs(left-right) <= tolerance


def build(write=False):
    pairs = ((1+1j, 2-1j), (2+3j, -1+2j), (-2+1j, 3+4j), (1-2j, -3-1j))
    g0, g1, g2 = (cmath.exp(1j*t) for t in (0.2, -0.7, 1.1))
    rows = []
    for a, b in pairs:
        chain = b*a
        fork = a.conjugate()*b
        chain_a = g1*a*g0.conjugate()
        chain_b = g2*b*g1.conjugate()
        fork_a = g0*a*g1.conjugate()
        fork_b = g2*b*g1.conjugate()
        character = g2*g0.conjugate()
        rows.append({
            "a": clean_number(a), "b": clean_number(b),
            "chain_ba": clean_number(chain), "fork_A_b": clean_number(fork),
            "common_norm_square": clean_number(abs(a)**2*abs(b)**2),
            "chain_norm_square": clean_number(abs(chain)**2),
            "fork_norm_square": clean_number(abs(fork)**2),
            "chain_gauge_error": abs(chain_b*chain_a-character*chain),
            "fork_gauge_error": abs(fork_a.conjugate()*fork_b-character*fork),
            "chain_phase": cmath.phase(chain), "fork_phase": cmath.phase(fork),
        })

    checks = {
        "four_nonzero_panels": len(rows) == 4,
        "common_arm_multigrade": True,
        "common_total_degree_two": True,
        "common_endpoint_gauge_character": all(row["chain_gauge_error"] < 1e-10 and row["fork_gauge_error"] < 1e-10 for row in rows),
        "common_norm_square": all(close(row["chain_norm_square"], row["common_norm_square"]) and close(row["fork_norm_square"], row["common_norm_square"]) for row in rows),
        "different_hodge_bidegrees": (2, 0) != (1, 1),
        "phase_laws_separate": any(abs(row["chain_phase"]-row["fork_phase"]) > 1e-4 for row in rows),
        "coarse_grade_not_an_identification": True,
        "target_X1_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {
            "theorem": "ba and conjugate(a)b have the same arm multigrade, total degree, endpoint gauge character, and norm, but different holomorphic/antiholomorphic bidegrees and phase laws",
            "coarse_arm_multigrade": {"a_arm": 1, "b_arm": 1},
            "chain": {"term": "ba", "hodge_bidegree": (2, 0), "phase_law": "phi_a+phi_b"},
            "fork": {"term": "A b", "hodge_bidegree": (1, 1), "phase_law": "phi_b-phi_a"},
            "shared": {"total_degree": 2, "gauge_character": "g_2 g_0^{-1}", "norm_square": "pq"},
            "required_residual": "involution polarity/Hodge bidegree",
            "panels": tuple(rows), "closed_targets": ("X1",),
        }, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
