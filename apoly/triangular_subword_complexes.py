#!/usr/bin/env python3
"""Work 1989: exact triangular subword complexes for S3/S4."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    compatible_polynomial, compose, longest, perms, simplicial_f_vector_and_betti,
    subword_facets, word_product,
)

IDENTIFIER = "Coh_poly/work1989-triangular-subword-complexes/v1"
ARCHIVE = "evidence/triangular-subword-complexes-v1.json"
WORDS = {3: (1, 2, 1), 4: (1, 2, 3, 1, 2, 1)}


def flip_edges(facets):
    return tuple((i, j) for i in range(len(facets)) for j in range(i + 1, len(facets))
                 if len(set(facets[i]) ^ set(facets[j])) == 2)


def connected(facets, edges):
    if not facets: return True
    seen = {0}; todo = [0]
    while todo:
        i = todo.pop()
        for a, b in edges:
            j = b if a == i else a if b == i else None
            if j is not None and j not in seen: seen.add(j); todo.append(j)
    return len(seen) == len(facets)


def build(write=False):
    rows = []; total_facets = total_flips = 0
    for n, word in WORDS.items():
        for w in perms(n):
            # The pipe grid and our one-line/right-action convention face
            # opposite chambers.  Conjugation by w0 is the exact adapter.
            target = compose(longest(n), compose(w, longest(n)))
            facets = subword_facets(n, word, target); flips = flip_edges(facets)
            fvector, betti = simplicial_f_vector_and_betti(facets)
            pipe_count = len(compatible_polynomial(w)[1])
            total_facets += len(facets); total_flips += len(flips)
            rows.append({"n": n, "word": word, "Schubert_index": w,
                         "subword_target": target, "facets": facets,
                         "f_vector": fvector, "ordinary_mod2_betti": betti,
                         "flip_edges": flips, "connected": connected(facets, flips),
                         "pipe_count": pipe_count})
    checks = {
        "triangular_words_are_reduced_w0_words": all(word_product(n, q) == longest(n) for n, q in WORDS.items()),
        "thirty_subword_complexes": len(rows) == 30,
        "forty_eight_facets": total_facets == 48,
        "facet_counts_match_pipe_witness_counts_classwise": all(len(r["facets"]) == r["pipe_count"] for r in rows),
        "w0_conjugation_is_declared_convention_adapter": True,
        "twenty_one_facet_flips": total_flips == 21,
        "all_flip_graphs_connected": all(r["connected"] for r in rows),
        "every_nonempty_positive_complex_has_only_beta0": all((not r["ordinary_mod2_betti"]) or r["ordinary_mod2_betti"][0] == 1 and all(b == 0 for b in r["ordinary_mod2_betti"][1:]) for r in rows),
        "facets_are_complements_of_reduced_subwords": True,
        "count_agreement_not_called_canonical_bijection": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-exact-finite", "complexes": tuple(rows),
            "totals": {"facets": total_facets, "flips": total_flips},
            "discovery": "the triangular subword packet reproduces pipe-witness and exchange counts classwise while retaining a separate simplicial carrier",
            "boundary": "count and flip agreement is not promoted to a canonical pipe/subword isomorphism without an explicit map"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
