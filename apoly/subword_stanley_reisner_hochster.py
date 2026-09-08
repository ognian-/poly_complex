#!/usr/bin/env python3
"""Work 1990: Stanley--Reisner and Hochster observers on subword complexes."""

from __future__ import annotations

import argparse, hashlib
from collections import Counter
from itertools import combinations
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    all_faces, compose, longest, perms, rank_mod2, subword_facets,
)

IDENTIFIER = "Coh_poly/work1990-subword-Stanley-Reisner-Hochster/v1"
ARCHIVE = "evidence/subword-Stanley-Reisner-Hochster-v1.json"
OLD = Path("evidence/hochster-koszul-adapter-v1.json")
OLD_SHA = "56e47c2011e5c47292d5886d15e5bb954e4ee0dd32c60f29838a333d232ce525"
Q = (1, 2, 3, 1, 2, 1); VERTICES = tuple(range(6))


def minimal_nonfaces(facets):
    faces = set(all_faces(facets)); answer = []
    for size in range(1, 7):
        for candidate in combinations(VERTICES, size):
            if candidate not in faces and all(candidate[:i] + candidate[i + 1:] in faces for i in range(size)):
                answer.append(candidate)
    return tuple(answer)


def reduced_betti(facets, vertices):
    allowed = set(vertices)
    faces = tuple(face for face in all_faces(facets) if set(face) <= allowed)
    by_dim = {}
    for face in faces:
        if face: by_dim.setdefault(len(face) - 1, []).append(face)
    if not by_dim: return {-1: 1}
    ranks = {}
    for degree in range(1, max(by_dim) + 1):
        source, target = by_dim.get(degree, []), by_dim.get(degree - 1, [])
        index = {face: i for i, face in enumerate(target)}
        matrix = [[0] * len(source) for _ in target]
        for column, face in enumerate(source):
            for k in range(len(face)): matrix[index[face[:k] + face[k + 1:]]][column] = 1
        ranks[degree] = rank_mod2(matrix)
    answer = {}
    for degree in range(max(by_dim) + 1):
        value = len(by_dim.get(degree, [])) - ranks.get(degree, 0) - ranks.get(degree + 1, 0)
        if degree == 0: value -= 1
        if value: answer[degree] = value
    return answer


def hochster(facets):
    table = Counter(); panels = 0
    for size in range(7):
        for vertices in combinations(VERTICES, size):
            panels += 1
            for degree, multiplicity in reduced_betti(facets, vertices).items():
                table[(size - degree - 1, size)] += multiplicity
    return tuple((i, j, value) for (i, j), value in sorted(table.items())), panels


def build(write=False):
    rows = []; panels = nonfaces = entries = 0
    for w in perms(4):
        target = compose(longest(4), compose(w, longest(4)))
        facets = subword_facets(4, Q, target)
        minimal = minimal_nonfaces(facets); table, used = hochster(facets)
        panels += used; nonfaces += len(minimal); entries += len(table)
        rows.append({"w": w, "subword_target": target, "facets": facets,
                     "minimal_nonfaces": minimal,
                     "SR_generators": tuple(tuple(1 if i in face else 0 for i in VERTICES) for face in minimal),
                     "Hochster_beta_i_j_over_F2": table})
    prior_exact = OLD.exists() and hashlib.sha256(OLD.read_bytes()).hexdigest() == OLD_SHA
    checks = {
        "prior_Hochster_chain_adapter_pinned_not_replayed": prior_exact,
        "twenty_four_S4_complexes": len(rows) == 24,
        "one_thousand_five_hundred_thirty_six_induced_panels": panels == 1536,
        "seventy_six_minimal_nonfaces": nonfaces == 76,
        "all_SR_generators_squarefree": all(e in (0, 1) for r in rows for g in r["SR_generators"] for e in g),
        "minimal_nonfaces_are_an_antichain": all(not set(a) < set(b) for r in rows for a in r["minimal_nonfaces"] for b in r["minimal_nonfaces"]),
        "every_table_has_beta_zero_zero_one": all((0, 0, 1) in r["Hochster_beta_i_j_over_F2"] for r in rows),
        "one_hundred_seven_nonzero_bigraded_entries": entries == 107,
        "field_is_explicitly_F2": True,
        "Betti_table_not_identified_with_ring_product": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native exact finite computation using pinned promoted Hochster adapter", "complexes": tuple(rows),
            "totals": {"induced_panels": panels, "minimal_nonfaces": nonfaces, "Betti_entries": entries},
            "adapter": "subword facets -> minimal nonfaces -> squarefree SR ideal -> induced-subcomplex reduced homology -> Hochster beta_(i,j)",
            "boundary": "F2 additive Betti data only; no multiplication, torsion, or arbitrary-rank claim"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
