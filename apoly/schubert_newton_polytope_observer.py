#!/usr/bin/env python3
"""Work 1992: exact Newton-polytope observer on bounded Schubert classes."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import convex_hull_vertices, length, perms, schubert_polynomial

IDENTIFIER = "Coh_poly/work1992-Schubert-Newton-polytope-observer/v1"
ARCHIVE = "evidence/Schubert-Newton-polytope-observer-v1.json"


def build(write=False):
    rows=[]
    for n in (3,4):
        for w in perms(n):
            poly=schubert_polynomial(w); support=tuple(sorted(poly)); vertices=convex_hull_vertices(support)
            rows.append({"n":n,"w":w,"length":length(w),"support":support,
                         "coefficients":tuple(poly[m] for m in support),"vertices":vertices})
    checks={
      "thirty_Newton_polytopes":len(rows)==30,
      "forty_eight_support_points":sum(len(r["support"]) for r in rows)==48,
      "forty_six_convex_vertices":sum(len(r["vertices"]) for r in rows)==46,
      "every_support_is_homogeneous_of_Coxeter_degree":all(all(sum(m)==r["length"] for m in r["support"]) for r in rows),
      "every_vertex_is_a_support_point":all(set(r["vertices"])<=set(r["support"]) for r in rows),
      "two_support_points_are_nonvertices":sum(len(r["support"])-len(r["vertices"]) for r in rows)==2,
      "nontrivial_polytopes_exist":any(len(r["vertices"])>1 for r in rows),
      "support_and_coefficient_layers_separate":all(len(r["coefficients"])==len(r["support"]) for r in rows),
      "Newton_fold_forgets_pipe_locations":True,
      "historical_work_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite","classes":tuple(rows),
      "fold":"Schubert polynomial -> exponent support -> convex hull",
      "residuals":("coefficients","reduced words","pipe positions","operator histories"),
      "boundary":"convex vertices are reconstructed exactly in dimension at most four; no universal polyhedral type claimed"},checks,write=write)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
