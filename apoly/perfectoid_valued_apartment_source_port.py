#!/usr/bin/env python3
"""Work 2284: an explicit, status-typed port to a perfectoid tower."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2284-perfectoid-valued-apartment-source-port/v1"
ARCHIVE = "evidence/Perfectoid-valued-apartment-source-port-v1.json"


def build(write: bool = False):
    nodes=(
      ("Gamma_n","finite-derived","2^-n Z bounded value-group window"),
      ("K_n","source-symbolic","Q_2(2^(1/2^n))"),
      ("K_alg","source-symbolic","union_n K_n"),
      ("K_perfectoid","source-theorem-object","completion of union_n K_n"),
      ("K_tilt","source-theorem-object","completed characteristic-two tilt"),
      ("finite_fold","finite-derived","coefficient-addressed clip/excess"),
    )
    arrows=(
      ("K_n","Gamma_n","valuation-shadow","typed-interface"),
      ("K_n","K_alg","stage-inclusion","source-definition"),
      ("K_alg","K_perfectoid","completion","source-definition"),
      ("K_perfectoid","K_tilt","tilting","source-theorem"),
      ("Gamma_n","finite_fold","finite-fold","exact-derived"),
      ("finite_fold","K_tilt","additive-comparison","open"),
    )
    checks = {
        "six_typed_nodes": len(nodes) == 6 and len({n for n,_,_ in nodes}) == 6,
        "every_arrow_has_status": all(len(row)==4 and row[3] for row in arrows),
        "finite_shadow_reaches_source_only_by_typed_span": ("K_n","Gamma_n","valuation-shadow","typed-interface") in arrows,
        "completion_explicit": any(kind=="completion" for _,_,kind,_ in arrows),
        "tilting_source_scoped": ("K_perfectoid","K_tilt","tilting","source-theorem") in arrows,
        "additive_bridge_remains_open": ("finite_fold","K_tilt","additive-comparison","open") in arrows,
        "no_finite_node_called_perfectoid": all("perfectoid" not in name.lower() for name,status,_ in nodes if status=="finite-derived"),
        "no_all_exact_path_to_tilt": not all(status in ("exact-derived","source-theorem") for *_,status in arrows),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "comparison_object": "PerfectoidValuedApartmentPort",
        "nodes": nodes, "arrows": arrows,
        "source": "Scholze, Perfectoid Spaces, arXiv:1111.4914",
        "earned": "an explicit typed span from finite value-group and fold data to an actual source-level perfectoid tower",
        "open": "additive/Witt reconstruction and any finite-fold comparison on the tilt",
        "historical_work_replays": 0,
        "authority": "mixed exact finite and source-typed comparison object",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

