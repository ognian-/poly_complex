#!/usr/bin/env python3
"""Work 2270: compare, without identifying, three residual carriers."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import clip_excess

IDENTIFIER = "Coh_poly/work2270-residual-carrier-comparison/v1"
ARCHIVE = "evidence/Residual-carrier-comparison-v1.json"


def build(write: bool = False):
    values = tuple(range(5)); charts = tuple(range(3))
    quotient = set(values)
    addressed = {(a, *clip_excess(r)) for a in charts for r in values}
    excess = {clip_excess(r)[1] for r in values}
    transporters = {(a,b,r) for a in charts for b in charts for r in values}
    forget_address = {(c,e) for _,c,e in addressed}
    checks = {
        "metric_quotient_has_five_points": len(quotient) == 5,
        "addressed_fold_has_fifteen_states": len(addressed) == 15,
        "mapping_cone_style_excess_has_four_values": len(excess) == 4,
        "transporter_groupoid_has_forty_five_arrows": len(transporters) == 45,
        "address_forgetting_is_three_to_one": len(addressed) == 3 * len(forget_address),
        "excess_alone_has_collisions": len(excess) < len(quotient),
        "transporter_retains_more_than_metric_quotient": len(transporters) > len(quotient),
        "carriers_not_cardinality_identical": len({len(quotient),len(addressed),len(excess),len(transporters)}) == 4,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteResidualCarrierSeparation",
        "carrier_sizes": {"metric quotient": len(quotient), "addressed split": len(addressed),
                          "excess image": len(excess), "transporters": len(transporters)},
        "comparison": "forgetful maps exist, but no carrier identification is supported",
        "roles": {"metric quotient": "point separation", "mapping-cone excess": "lost tail",
                  "transporter": "chart change and isotropy", "addressed split": "local reconstruction"},
        "historical_work_replays": 0,
        "authority": "exact finite carrier comparison",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

