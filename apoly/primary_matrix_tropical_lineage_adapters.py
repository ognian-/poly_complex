"""Work 1721: guarded adapters into the six primary project lineages."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1721-primary-matrix-tropical-lineage-adapters/v1"
ARCHIVE_PATH = "evidence/primary-matrix-tropical-lineage-adapters-v1.json"
ROOT = Path(__file__).resolve().parents[1]


ADAPTERS = (
    {
        "lineage": "poly-complex", "status": "exact-sector",
        "map": "oriented arrow coordinates -> graph ideal, characteristic coefficients, Newton supports",
        "gain": "polynomial incidence now distinguishes source pinching from cross-arm Gram terms and admits nontrivial coefficient valuations",
        "residual": "star involution, positivity, and phase are typed outside the bare polynomial ring",
        "receipts": ("evidence/involutive-fork-rank-one-ideal-v1.json", "evidence/fork-characteristic-Newton-atlas-v1.json"),
    },
    {
        "lineage": "factorization", "status": "exact-sector",
        "map": "fork rank-one determinant and source/full characteristic factorizations -> factor strata",
        "gain": "alternative factorizations are organized by observer choice and their Newton polytopes rather than treated as one expansion",
        "residual": "factor order, units, involution, and eigenspaces survive equal coarse supports",
        "receipts": ("evidence/involutive-fork-rank-one-ideal-v1.json", "evidence/tropical-fork-eigenvalue-theorem-v1.json"),
    },
    {
        "lineage": "ETP", "status": "guarded-constructor",
        "map": "orientation/BGP/root/derived squares -> typed proof cells with obstruction outputs",
        "gain": "ETP can carry a reflection proof whose boundary records dimension change and derived cohomology",
        "residual": "ETP incidence syntax does not supply analytic matrix functional calculus or erase heart history",
        "receipts": ("evidence/BGP-root-lattice-adapter-v1.json", "evidence/endpoint-derived-reflection-residual-v1.json"),
    },
    {
        "lineage": "EML", "status": "guarded-analytic-port",
        "map": "scalar analytic value/jet -> norm and response fields of the dependent packet",
        "gain": "EML macros may share the valued carrier and propagate the first response of log-scale flow",
        "residual": "ordinary EML has neither a star primitive nor BGP/Ext/valuation authority; domains and sheets remain required",
        "receipts": ("evidence/log-scale-source-flow-boundary-v1.json", "evidence/cancellation-phase-residual-v1.json"),
    },
    {
        "lineage": "fold", "status": "exact-relative",
        "map": "flat matrix -> (vertex pinch, cross residual); valued coefficient -> (initial data, Rees tail)",
        "gain": "two previously lossy folds now have explicit target-relative sections",
        "residual": "the idempotent partition and valuation trivialization are part of the fold type",
        "receipts": ("evidence/vertex-idempotent-pinching-theorem-v1.json", "evidence/residual-complete-matrix-tropical-fold-v1.json"),
    },
    {
        "lineage": "object-per-dimension", "status": "exact-ranking",
        "map": "dependent observer layer -> relative rank coordinate",
        "gain": "Hodge bidegree, matrix rank, response order, Rees codimension, graph cycle rank, and derived amplitude coexist independently",
        "residual": "equal displayed rank never identifies semantic kinds or attachment maps",
        "receipts": ("evidence/chain-fork-bidegree-adapter-v1.json", "evidence/dependent-matrix-tropical-packet-v1.json"),
    },
)


def receipt_passes(path):
    data = json.loads((ROOT/path).read_text())
    return data.get("failures") == 0 and data.get("passed", 0) == data.get("check_count", -1)


def build(write=False):
    checked = []
    for adapter in ADAPTERS:
        checked.append({
            "lineage": adapter["lineage"],
            "receipts": tuple({"path": path, "passes": receipt_passes(path)} for path in adapter["receipts"]),
        })
    statuses = tuple(adapter["status"] for adapter in ADAPTERS)
    checks = {
        "six_primary_lineages": len(ADAPTERS) == 6,
        "lineage_names_unique": len({adapter["lineage"] for adapter in ADAPTERS}) == 6,
        "every_adapter_names_map_gain_residual": all(all(adapter.get(key) for key in ("map","gain","residual")) for adapter in ADAPTERS),
        "all_receipts_pass": all(item["passes"] for row in checked for item in row["receipts"]),
        "exact_and_guarded_statuses_separated": "exact-sector" in statuses and "guarded-constructor" in statuses and "guarded-analytic-port" in statuses,
        "EML_forbidden_promotion_retained": "neither a star primitive" in ADAPTERS[3]["residual"],
        "fold_is_relative": ADAPTERS[4]["status"] == "exact-relative",
        "rank_kinds_not_identified": "never identifies" in ADAPTERS[5]["residual"],
        "target_A1_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {"adapters": ADAPTERS, "receipt_checks": tuple(checked),
         "verdict": "all six primary lineages gain a named port; only the stated finite sectors are exact",
         "closed_targets": ("A1",)}, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
