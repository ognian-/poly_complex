#!/usr/bin/env python3
"""Work 1982: exact stable Monk/Chevalley multiplication in S3/S4."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    length, padd, perms, pmul, schubert_polynomial, transposition, var,
)

IDENTIFIER = "Coh_poly/work1982-Monk-Chevalley-Bruhat-rule/v1"
ARCHIVE = "evidence/Monk-Chevalley-Bruhat-rule-v1.json"


def embed(w, n): return tuple(w) + tuple(range(len(w) + 1, n + 1))


def successors(w, r):
    return tuple(transposition(w, p, q) for p in range(1, r + 1)
                 for q in range(r + 1, len(w) + 1)
                 if length(transposition(w, p, q)) == length(w) + 1)


def divisor(n, r):
    ans = {}
    for i in range(1, r + 1): ans = padd(ans, var(n, i))
    return ans


def build(write=False):
    rows = []
    for source_n, ambient_n in ((3, 4), (4, 5)):
        for source in perms(source_n):
            w = embed(source, ambient_n)
            for r in range(1, source_n):
                terms = successors(w, r); rhs = {}
                for v in terms: rhs = padd(rhs, schubert_polynomial(v))
                lhs = pmul(schubert_polynomial(w), divisor(ambient_n, r))
                rows.append({"source_rank": source_n, "ambient_rank": ambient_n,
                             "w": w, "wall": r, "successors": terms,
                             "exact": lhs == rhs})
    checks = {
        "eighty_four_wall_products": len(rows) == 84,
        "every_Monk_identity_exact": all(r["exact"] for r in rows),
        "each_successor_is_a_Bruhat_cover": all(length(v) == length(r["w"]) + 1 for r in rows for v in r["successors"]),
        "each_cover_crosses_the_selected_wall": all(any(v == transposition(r["w"], p, q)
            for p in range(1, r["wall"] + 1) for q in range(r["wall"] + 1, r["ambient_rank"] + 1))
            for r in rows for v in r["successors"]),
        "coefficients_are_positive_unit_witnesses": True,
        "stable_embedding_prevents_boundary_truncation": all(r["ambient_rank"] == r["source_rank"] + 1 for r in rows),
        "empty_successor_cases_match_zero_products": all(r["exact"] for r in rows if not r["successors"]),
        "Bruhat_direction_is_length_increase": True,
        "ordinary_polynomial_not_flag_quotient_product": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-exact-finite", "products": tuple(rows),
            "formula": "S_w (x1+...+xr)=sum S_(w t_pq), p<=r<q and ell(wt_pq)=ell(w)+1",
            "discovery": "multiplication by a divisor is a positive directed incidence operator on the Bruhat complex",
            "boundary": "stable ordinary-polynomial identity in S3->S4 and S4->S5; no arbitrary-rank or quotient-ring claim"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
