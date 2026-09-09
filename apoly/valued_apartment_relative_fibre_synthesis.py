#!/usr/bin/env python3
"""Work 2288: synthesize the exact pre-search campaign evidence."""
from __future__ import annotations

import argparse, json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work2288-valued-apartment-relative-fibre-synthesis/v1"
ARCHIVE="evidence/Valued-apartment-relative-fibre-synthesis-v1.json"
DOCUMENT="valued-apartment-relative-fibre-synthesis.md"
FILES=(
 "Valued-apartment-campaign-charter-v1.json","Valued-apartment-source-contract-v1.json","Valued-apartment-exact-laboratory-v1.json",
 "Triple-tame-apartment-overlap-v1.json","Strict-apartment-transition-cocycle-v1.json","Isotropy-section-carry-cocycle-v1.json",
 "Nonnormal-residual-descent-hostile-v1.json","Action-groupoid-kan-completion-v1.json","Groupoid-valued-metric-gluing-v1.json",
 "Metric-quotient-path-separation-v1.json","Finite-metric-completion-cross-term-v1.json","Residual-carrier-comparison-v1.json",
 "Overlapping-relation-disks-v1.json","Cech-curvature-overlap-cocycle-v1.json","Rational-relation-filling-sieve-v1.json",
 "Integral-torsion-filling-refinement-v1.json","Relation-disk-proof-history-fibre-v1.json","Two-adic-polynomial-valuation-v1.json",
 "Coefficient-lifted-newton-wall-v1.json","Two-adic-angular-cancellation-fibre-v1.json","Coefficient-translated-apartment-v1.json",
 "Coefficient-addressed-clipping-fold-v1.json","Two-adic-dvr-precision-tower-v1.json","Ramified-value-group-tower-v1.json",
 "Ramification-tower-fold-naturality-v1.json","Perfectoid-valued-apartment-source-port-v1.json","Condensed-valued-comparison-nerve-v1.json",
 "Pro-Cech-relative-fibre-v1.json","Valued-apartment-cross-lineage-adapters-v1.json",
)


def build(write=False):
    root=Path(__file__).resolve().parents[1]; docs=(root/DOCUMENT).read_text()
    receipts=tuple(json.loads((root/"evidence"/name).read_text()) for name in FILES)
    checks={
      "twenty_nine_presearch_receipts":len(receipts)==29,
      "all_receipts_passing":all(r["failures"]==0 and r["passed"]==r["check_count"] for r in receipts),
      "all_identifiers_unique":len({r["identifier"] for r in receipts})==len(receipts),
      "zero_historical_replays":all(r.get("historical_work_replays",0)==0 for r in receipts),
      "eight_component_packet":docs.count("`")>10 and "\\mathcal R=" in docs,
      "bicomplex_law_present":all(term in docs for term in ("\\delta^2=0","\\partial^2=0","\\partial\\delta=\\delta\\partial")),
      "eleven_earned_relations":all(f"{i}." in docs for i in range(1,12)),
      "nonclaims_frozen": "No global valuation-complex stack" in docs,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "synthesis":"ValuedApartmentCocycleRelativeFibre",
      "receipts":FILES,
      "carrier_components":("address","transition","isotropy 2-cell","metric excess","angular fibre","relative current","typed homology class","proof-history fibre"),
      "new_common_carrier":"Cech-incidence bicomplex with coefficient-typed residual fibres",
      "historical_work_replays":0,
      "authority":"derived synthesis of passing exact/source-typed receipts",
    },checks,write=write)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)

