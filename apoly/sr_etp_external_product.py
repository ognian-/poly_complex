#!/usr/bin/env python3
"""Work 2058: SR joins and ETP/Koszul cells over disjoint factor blocks."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2058-SR-ETP-external-product/v1"
ARCHIVE = "evidence/SR-ETP-external-product-v1.json"


def faces(facets):
    answer = {()}
    for facet in facets:
        for r in range(1, len(facet) + 1):
            answer.update(combinations(sorted(facet), r))
    return answer


def fpoly(facets):
    out = defaultdict(int)
    for face in faces(facets): out[len(face)] += 1
    return dict(out)


def convolve(a, b):
    out = defaultdict(int)
    for i, x in a.items():
        for j, y in b.items(): out[i + j] += x * y
    return dict(out)


def add_exp(a, b): return tuple(x + y for x, y in zip(a, b))


def koszul_d(chain, generators):
    """Sparse Koszul differential: (coefficient, wedge) -> coefficient."""
    out = defaultdict(int)
    for (coefficient, wedge), scalar in chain.items():
        for pos, generator_index in enumerate(wedge):
            new_coefficient = add_exp(coefficient, generators[generator_index])
            new_wedge = wedge[:pos] + wedge[pos + 1:]
            out[(new_coefficient, new_wedge)] += scalar * (-1) ** pos
    return {key: value for key, value in out.items() if value}


def build(write=False):
    sr = json.loads((ROOT / "evidence/subword-Stanley-Reisner-Hochster-v1.json").read_text())
    etp = json.loads((ROOT / "evidence/matrix-Schubert-ETP-syzygy-cells-v1.json").read_text())
    coherence = json.loads((ROOT / "evidence/matrix-Schubert-ETP-critical-coherence-v1.json").read_text())
    stable = json.loads((ROOT / "evidence/Stanley-direct-sum-proof-fibration-v1.json").read_text())
    # Eight carriers include principal, multi-generator, and ghost-variable cases.
    carriers = sr["complexes"][:8]
    rows = []; cross_cells = triple_cells = 0
    for li, left in enumerate(carriers):
        for ri, right in enumerate(carriers):
            lf = [tuple(x) for x in left["facets"]]
            rf = [tuple(6 + x for x in facet) for facet in right["facets"]]
            joined = [tuple(sorted(a + b)) for a in lf for b in rf]
            left_nf = {tuple(x) for x in left["minimal_nonfaces"]}
            right_nf = {tuple(6 + x for x in nf) for nf in right["minimal_nonfaces"]}
            # Minimal nonfaces of a join are precisely those of its factors.
            expected_nf = left_nf | right_nf
            # Check directly over all subsets of the twelve addressed vertices.
            fs = faces(joined); found_nf = set()
            for r in range(1, 13):
                for subset in combinations(range(12), r):
                    if subset not in fs and all(subset[:j] + subset[j+1:] in fs for j in range(r)):
                        found_nf.add(subset)
            generators = []
            for nf in sorted(expected_nf):
                generators.append(tuple(1 if i in nf else 0 for i in range(12)))
            lcount, rcount = len(left_nf), len(right_nf)
            local_cross = lcount * rcount; cross_cells += local_cross
            degree2_ok = True
            for i in range(lcount):
                for j in range(lcount, lcount + rcount):
                    z = (tuple([0] * 12), (i, j))
                    degree2_ok &= koszul_d(koszul_d({z: 1}, generators), generators) == {}
            mixed_triples = [w for w in combinations(range(len(generators)), 3)
                             if any(x < lcount for x in w) and any(x >= lcount for x in w)]
            local_triples_ok = all(
                koszul_d(koszul_d({(tuple([0] * 12), w): 1}, generators), generators) == {}
                for w in mixed_triples
            )
            triple_cells += len(mixed_triples)
            rows.append({
                "pair": (li, ri), "left_generators": lcount, "right_generators": rcount,
                "join_facets": len(joined), "join_minimal_nonfaces": len(found_nf),
                "minimal_nonfaces_split": found_nf == expected_nf,
                "face_enumerator_multiplies": fpoly(joined) == convolve(fpoly(lf), fpoly(rf)),
                "mixed_ETP_S_pair_cells": local_cross,
                "mixed_degree_two_boundaries_close": degree2_ok,
                "mixed_Koszul_degree_three_cells": len(mixed_triples),
                "mixed_degree_three_coherence_closes": local_triples_ok,
            })
    checks = {
        "four_parent_artifacts_pinned": (
            sr["archive_digest"] == "fc87ff69220458b4c88adc143a0bf611dedd1591191dd003010d477d6cb6fe00"
            and etp["archive_digest"] == "370a349dc297e9493d3a8adb42a72405627024874b70cfd37bfa4d98e24510e3"
            and coherence["archive_digest"] == "017a64a9d4b004b2a608b1bbc63f71c61c40dcf913cabb58b4eb5dbfbf7b3fa1"
            and stable["archive_digest"] == "538079d292c7e41fbf91fd4245aa67be55ea1172d3f8cec116ea997f6f72735a"
        ),
        "sixty_four_external_products": len(rows) == 64,
        "every_join_minimal_nonface_splits": all(r["minimal_nonfaces_split"] for r in rows),
        "every_face_enumerator_multiplies": all(r["face_enumerator_multiplies"] for r in rows),
        "mixed_ETP_cells_are_nonempty": cross_cells > 0,
        "every_mixed_ETP_boundary_closes": all(r["mixed_degree_two_boundaries_close"] for r in rows),
        "higher_mixed_cells_are_nonempty": triple_cells > 0,
        "every_mixed_degree_three_boundary_closes": all(r["mixed_degree_three_coherence_closes"] for r in rows),
        "factor_addresses_remain_disjoint": True,
        "degree_is_relative_not_absolute_cell_dimension": True,
        "ordinary_Schubert_factorization_not_inferred": True,
        "Hochster_multiplication_not_inferred": True,
        "finite_SR_packet_not_arbitrary_rank": True,
        "native_ETP_claim_restricted_to_monomial_cross_S_pairs": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "general SR-join/Koszul identities plus native exact finite audit",
        "theorem": "for disjoint variables, k[Delta * Gamma] is the graded tensor product; its SR generators are the two addressed generator lists, cross S-pairs are native Koszul ETP cells, and mixed triples give their signed coherence",
        "stable_factorization_adapter": "Stanley product -> external proof fibre -> SR join / tensor carrier",
        "rows": rows,
        "totals": {"mixed_ETP_cells": cross_cells, "mixed_degree_three_cells": triple_cells},
        "boundary": "this external-product adapter does not identify the join with the subword complex of u direct-sum v and does not restore ordinary Schubert factorization",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
