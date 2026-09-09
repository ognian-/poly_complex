#!/usr/bin/env python3
"""Work 2264: quotient sections create an isotropy-valued 2-cocycle."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import carry3, carry_cocycle, section3

IDENTIFIER = "Coh_poly/work2264-isotropy-section-carry-cocycle/v1"
ARCHIVE = "evidence/Isotropy-section-carry-cocycle-v1.json"


def build(write: bool = False):
    pairs = tuple(product(range(3), repeat=2)); triples = tuple(product(range(3), repeat=3))
    nonzero = tuple((a, b, carry3(a, b)) for a, b in pairs if carry3(a, b))
    checks = {
        "section_is_right_inverse": all(section3(a) % 3 == a for a in range(3)),
        "carry_is_isotropy_valued": all(carry3(a, b) in (0, 3) for a, b in pairs),
        "section_is_not_homomorphism": carry3(2, 2) == 3,
        "normalized_on_units": all(carry3(0, a) == carry3(a, 0) == 0 for a in range(3)),
        "two_cocycle_identity_all_27_triples": all(carry_cocycle(a, b, c) for a, b, c in triples),
        "corrected_composition_reconstructs_integer_sum": all(section3(a+b) + carry3(a,b) == section3(a) + section3(b) for a,b in pairs),
        "nontrivial_carries_retained": len(nonzero) == 3,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "NormalizedZmod3SectionIsotropyTwoCocycle",
        "extension": "3Z -> Z -> Z/3Z",
        "cocycle": "kappa(a,b)=s(a)+s(b)-s(a+b)",
        "nonzero_carries": nonzero,
        "meaning": "quotient representative composition closes up to an isotropy 2-cell",
        "scope": "finite quotient-section model, not all apartment stabilizers",
        "historical_work_replays": 0,
        "authority": "exhaustive exact group-extension calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

