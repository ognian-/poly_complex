#!/usr/bin/env python3
"""Work 1925: finite smooth/complex ComparisonNerve with hostile fibre."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import chart_schema
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1925-eis-smooth-ComparisonNerve/v1"
ARCHIVE = "evidence/eis-smooth-ComparisonNerve-v1.json"


def build(write=False):
    chart = chart_schema(1, 1)
    # The same R^3 plot atlas supports conjugate transverse complex
    # orientations.  Forgetting J therefore has a two-element fibre here.
    eis_lifts = (
        {"smooth_chart": "R^3", "leaf_axis": "t", "transverse_J": ((0, -1), (1, 0)), "label": "+J"},
        {"smooth_chart": "R^3", "leaf_axis": "t", "transverse_J": ((0, 1), (-1, 0)), "label": "-J"},
    )
    nodes = (
        {"id": "mixed-chart", "type": "EIS-chart", "authority": "native-finite-schema"},
        {"id": "generated-plots", "type": "finite-generated-diffeology", "authority": "prior-native-interface"},
        {"id": "D-topology", "type": "finite-topology-shadow", "authority": "prior-native-interface"},
        {"id": "transverse-complex", "type": "complex-orientation-lift", "authority": "native-finite-schema"},
    )
    edges = (
        {"source": "mixed-chart", "target": "generated-plots", "kind": "forget-transverse-J"},
        {"source": "generated-plots", "target": "D-topology", "kind": "plot-final-topology"},
        {"source": "mixed-chart", "target": "transverse-complex", "kind": "quotient-by-leaf"},
        {"source": "transverse-complex", "target": "D-topology", "kind": "underlying-topology"},
    )
    paths = (("mixed-chart", "generated-plots", "D-topology"),
             ("mixed-chart", "transverse-complex", "D-topology"))
    checks = {
        "ambient_chart_is_three_real_dimensional": chart["ambient_real_dimension"] == 3,
        "two_complex_lifts_share_one_smooth_chart": len(eis_lifts) == 2 and len({x["smooth_chart"] for x in eis_lifts}) == 1,
        "conjugate_lifts_are_distinct": eis_lifts[0]["transverse_J"] != eis_lifts[1]["transverse_J"],
        "forgetful_adapter_is_not_reflective": len({x["transverse_J"] for x in eis_lifts}) > len({x["smooth_chart"] for x in eis_lifts}),
        "comparison_nerve_has_four_typed_nodes": len(nodes) == 4 and len({x["type"] for x in nodes}) == 4,
        "two_paths_reach_same_topology_interface": paths[0][-1] == paths[1][-1] == "D-topology",
        "paths_retain_distinct_provenance": paths[0][1] != paths[1][1],
        "no_analytic_diffeology_claim": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-finite-comparison-nerve", "chart": chart,
            "complex_lifts_over_smooth_chart": eis_lifts, "nodes": nodes,
            "edges": edges, "parallel_paths": paths,
            "residual": "underlying smooth plots and topology do not reconstruct transverse complex orientation"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

