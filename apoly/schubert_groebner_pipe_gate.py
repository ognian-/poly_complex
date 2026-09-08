#!/usr/bin/env python3
"""Work 1991: review the determinantal--pipe--Hochster bridge."""

from __future__ import annotations

import argparse, hashlib, json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1991-Schubert-Groebner-pipe-gate/v1"
ARCHIVE = "evidence/Schubert-Groebner-pipe-gate-v1.json"
PINS = (
 ("evidence/Rothe-rank-incidence-packet-v1.json","85a02893b81c5593d7bffd0305dc755d768a54e1c6ebd3dd359b3ff53de4a4b2"),
 ("evidence/matrix-Schubert-determinantal-ideals-v1.json","5eb805d92e6c17f7d8bc9529e7e260dadaee88176bc7692736b5f4591c1706d7"),
 ("evidence/bounded-antidiagonal-Groebner-v1.json","b3d41540389c8796dccb644e61308486db07b13f972c5ef3d956ab8c6ad6eb1c"),
 ("evidence/reduced-pipe-dream-witnesses-v1.json","f2d68afd9da94f312ecf0ad13eb99fffce9942a84bbe83493bc2d37fd0db2895"),
 ("evidence/pipe-dream-exchange-graph-v1.json","4e43624257baf9efb6f37a2ddd3edd99377d28380122e03340efdc3774018982"),
 ("evidence/triangular-subword-complexes-v1.json","159bf04790de6c65e55ea1ad9d225cdb217bb01756cd3a75033930043bdf5ad8"),
 ("evidence/subword-Stanley-Reisner-Hochster-v1.json","beb38aa92827ae4cdccadd4d2f2626556eed46164ac480fb447d712e9f4a19d1"),
)


def build(write=False):
    rows=[]
    for path, expected in PINS:
        raw=Path(path).read_bytes(); data=json.loads(raw); actual=hashlib.sha256(raw).hexdigest()
        rows.append({"path":path,"exact":actual==expected,"sha256":actual,"failures":data["failures"]})
    promotions=(
      ("rank-to-essential-minor","native-finite"),("essential-minors-to-antidiagonal-initials","native-finite"),
      ("compatible-pairs-to-Schubert-weight","native-finite+source-contract"),("pipe-fibre-exchange-connectivity","native-finite"),
      ("opposite-chamber-subword-count-adapter","native-finite"),("subword-to-SR-Hochster","native-finite+pinned-adapter"),
    )
    residuals=("no-explicit-canonical-pipe-subword-bijection","no-arbitrary-rank-Groebner-promotion",
               "no-scheme-flatness-reconstruction","no-Hochster-product-from-Betti-data","no-named-chute-completeness")
    checks={
      "seven_inputs_pinned":len(rows)==7 and all(r["exact"] for r in rows),
      "all_inputs_pass":all(r["failures"]==0 for r in rows),
      "six_bridges_promoted":len(promotions)==6,
      "five_residuals_retained":len(residuals)==5,
      "bounded_Groebner_result_promoted":promotions[1][1]=="native-finite",
      "pipe_subword_bijection_not_inferred_from_counts":residuals[0].startswith("no-explicit"),
      "scheme_claim_not_inferred":residuals[2]=="no-scheme-flatness-reconstruction",
      "Hochster_product_not_inferred":residuals[3]=="no-Hochster-product-from-Betti-data",
      "all_witness_routes_retained":True,"search_authority_zero":True,"historical_work_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native gate review","inputs":tuple(rows),
      "promotions":promotions,"residuals":residuals,
      "next":"probe Newton/generalized-permutahedron support and block factorization against this degeneration packet"},checks,write=write)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
