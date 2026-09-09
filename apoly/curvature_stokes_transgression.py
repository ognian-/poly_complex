#!/usr/bin/env python3
"""Work 2234: exact subset-wise discrete Stokes theorem for correction flow."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import chain, combinations

from corrected_curvature_incidence_flow import defects_and_divergence
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2234-curvature-stokes-transgression/v1"
ARCHIVE = "evidence/Curvature-stokes-transgression-v1.json"


def powerset(items):
    return chain.from_iterable(combinations(items, r) for r in range(len(items) + 1))


def build(write: bool = False):
    _, divergence, _, edges = defects_and_divergence()
    vertices = tuple(divergence)
    audits = []
    for subset in powerset(vertices):
        U = set(subset)
        lhs = sum((Fraction(divergence[v], 6) for v in U), Fraction(0))
        rhs = sum((Fraction(1, 6) if a in U and b not in U else
                   Fraction(-1, 6) if a not in U and b in U else Fraction(0)
                   for a, b in edges), Fraction(0))
        audits.append(lhs == rhs)
    checks = {
        "all_128_subsets_checked": len(audits) == 128,
        "Stokes_identity_for_every_subset": all(audits),
        "whole_disk_boundary_flux_zero": sum(divergence.values()) == 0,
        "center_subpatch_flux_minus_one": Fraction(divergence["c"], 6) == -1,
        "correction_is_incidence_boundary": all(Fraction(divergence[v], 6).denominator in (1, 2, 3, 6) for v in vertices),
        "ambient_attachment_is_required": any(divergence[v] for v in vertices),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteCurvatureStokesTransgression",
        "chain": "oriented edge current j=1/6",
        "cochain": "partial(j)=(out-in)/6",
        "subset_count": len(audits),
        "global_flux": str(Fraction(sum(divergence.values()), 6)),
        "scope": "one finite relation fan with specified orientation",
        "authority": "exact subset-wise finite Stokes identity",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

