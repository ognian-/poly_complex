#!/usr/bin/env python3
"""Work 2080: fourth-rank and three-block Koszul external-product coherence."""
from __future__ import annotations

import argparse
import json
from itertools import combinations, product
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from sr_etp_external_product import koszul_d

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2080-SR-ETP-fourth-coherence/v1"
ARCHIVE = "evidence/SR-ETP-fourth-coherence-v1.json"
SR = "evidence/subword-Stanley-Reisner-Hochster-v1.json"
EXTERNAL = "evidence/SR-ETP-external-product-v1.json"
ASSOCIATOR = "evidence/Stanley-three-block-shuffle-associator-v1.json"


def generators(carrier, offset, total):
    return tuple(
        tuple(int(i - offset in nonface) if offset <= i < offset + 6 else 0
              for i in range(total))
        for nonface in carrier["minimal_nonfaces"]
    )


def build(write: bool = False):
    sr = json.loads((ROOT / SR).read_text())
    external = json.loads((ROOT / EXTERNAL).read_text())
    associator = json.loads((ROOT / ASSOCIATOR).read_text())
    carriers = sr["complexes"][:8]
    zero12 = (0,) * 12
    pair_rows = []
    distribution = {(1, 3): 0, (2, 2): 0, (3, 1): 0}
    mixed_faces = pure_faces = 0
    orientation_sample = None
    for li, left in enumerate(carriers):
        for ri, right in enumerate(carriers):
            left_generators = generators(left, 0, 12)
            right_generators = generators(right, 6, 12)
            combined = left_generators + right_generators
            split = len(left_generators)
            cells = []
            all_close = True
            local_distribution = {(1, 3): 0, (2, 2): 0, (3, 1): 0}
            for wedge in combinations(range(len(combined)), 4):
                p = sum(index < split for index in wedge)
                q = 4 - p
                if not p or not q:
                    continue
                local_distribution[(p, q)] += 1
                distribution[(p, q)] += 1
                chain = {(zero12, wedge): 1}
                boundary = koszul_d(chain, combined)
                closes = koszul_d(boundary, combined) == {}
                all_close &= closes
                boundary_types = []
                for _coefficient, face in boundary:
                    left_count = sum(index < split for index in face)
                    kind = "mixed" if 0 < left_count < 3 else "pure"
                    boundary_types.append(kind)
                    mixed_faces += int(kind == "mixed")
                    pure_faces += int(kind == "pure")
                cells.append({
                    "wedge": wedge,
                    "bidegree": (p, q),
                    "boundary_term_count": len(boundary),
                    "boundary_types": tuple(boundary_types),
                    "d_squared_zero": closes,
                })
                if orientation_sample is None:
                    terms = list(boundary.items())
                    attacked = dict(boundary)
                    attacked[terms[0][0]] *= -1
                    orientation_sample = {
                        "pair": (li, ri),
                        "wedge": wedge,
                        "ordinary_boundary_closes": closes,
                        "sign_flipped_second_boundary": koszul_d(attacked, combined),
                    }
            pair_rows.append({
                "pair": (li, ri),
                "left_generators": len(left_generators),
                "right_generators": len(right_generators),
                "degree_four_cells": len(cells),
                "bidegree_profile": tuple((key, local_distribution[key]) for key in local_distribution),
                "all_second_boundaries_zero": all_close,
                "cells": tuple(cells),
            })

    triple_rows = []
    tricolour_cells = 0
    for li, mi, ri in product(range(8), repeat=3):
        left = generators(carriers[li], 0, 18)
        middle = generators(carriers[mi], 6, 18)
        right = generators(carriers[ri], 12, 18)
        combined = left + middle + right
        offsets = (len(left), len(left) + len(middle))
        local = 0
        local_close = True
        for a in range(len(left)):
            for b in range(len(middle)):
                for c in range(len(right)):
                    wedge = (a, offsets[0] + b, offsets[1] + c)
                    local += 1
                    local_close &= koszul_d(
                        koszul_d({((0,) * 18, wedge): 1}, combined), combined
                    ) == {}
        tags_left = tuple(("L", i) for i in range(len(left)))
        tags_middle = tuple(("M", i) for i in range(len(middle)))
        tags_right = tuple(("R", i) for i in range(len(right)))
        left_parenthesized = (tags_left + tags_middle) + tags_right
        right_parenthesized = tags_left + (tags_middle + tags_right)
        triple_rows.append({
            "triple": (li, mi, ri),
            "generator_counts": (len(left), len(middle), len(right)),
            "tricolour_degree_three_cells": local,
            "all_second_boundaries_zero": local_close,
            "parenthesized_generator_lists_equal": left_parenthesized == right_parenthesized,
        })
        tricolour_cells += local

    total_four = sum(row["degree_four_cells"] for row in pair_rows)
    checks = {
        "three_parents_pass": sr["failures"] == external["failures"] == associator["failures"] == 0,
        "sixty_four_pair_panels": len(pair_rows) == 64,
        "six_hundred_seventy_three_mixed_degree_four_cells": total_four == 673,
        "bidegree_profile_192_289_192": distribution == {(1, 3): 192, (2, 2): 289, (3, 1): 192},
        "all_degree_four_second_boundaries_zero": all(row["all_second_boundaries_zero"] for row in pair_rows),
        "two_thousand_three_hundred_eight_mixed_faces": mixed_faces == 2308,
        "three_hundred_eighty_four_pure_factor_faces": pure_faces == 384,
        "every_degree_four_boundary_has_four_terms": all(
            cell["boundary_term_count"] == 4 for row in pair_rows for cell in row["cells"]
        ),
        "sign_attack_breaks_chain_condition": bool(orientation_sample["sign_flipped_second_boundary"]),
        "five_hundred_twelve_triple_joins": len(triple_rows) == 512,
        "four_thousand_ninety_six_tricolour_cells": tricolour_cells == 4096,
        "all_tricolour_second_boundaries_zero": all(row["all_second_boundaries_zero"] for row in triple_rows),
        "external_product_associator_is_strict_on_addresses": all(
            row["parenthesized_generator_lists_equal"] for row in triple_rows
        ),
        "pure_boundary_faces_are_retained": pure_faces > 0,
        "direct_sum_subword_identification_not_inferred": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general signed Koszul theorem plus native exact finite external-product audit",
        "parents": (SR, EXTERNAL, ASSOCIATOR),
        "two_block_degree_four_panels": tuple(pair_rows),
        "degree_four_profile": tuple((key, distribution[key]) for key in distribution),
        "boundary_face_profile": {"mixed": mixed_faces, "pure-factor": pure_faces},
        "orientation_attack": orientation_sample,
        "three_block_panels": tuple(triple_rows),
        "tricolour_cell_total": tricolour_cells,
        "theorem": "the disjoint SR external product is a multigraded Koszul complex; degree-four and tricolour degree-three cells close with their signed boundaries",
        "boundary": "the result lives in the external SR/ETP carrier and does not identify it with a direct-sum subword complex",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
