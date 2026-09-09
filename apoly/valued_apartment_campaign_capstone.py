#!/usr/bin/env python3
"""Work 2296: audit and close Works 2259--2296."""
from __future__ import annotations

import argparse,json,re,subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2296-valued-apartment-campaign-capstone/v1"
ARCHIVE="evidence/Valued-apartment-campaign-capstone-v1.json"
WORKS=tuple(range(2259,2297))
PRIMARY=(
"Valued-apartment-campaign-charter-v1.json","Valued-apartment-source-contract-v1.json","Valued-apartment-exact-laboratory-v1.json","Triple-tame-apartment-overlap-v1.json","Strict-apartment-transition-cocycle-v1.json","Isotropy-section-carry-cocycle-v1.json","Nonnormal-residual-descent-hostile-v1.json","Action-groupoid-kan-completion-v1.json","Groupoid-valued-metric-gluing-v1.json","Metric-quotient-path-separation-v1.json","Finite-metric-completion-cross-term-v1.json","Residual-carrier-comparison-v1.json","Overlapping-relation-disks-v1.json","Cech-curvature-overlap-cocycle-v1.json","Rational-relation-filling-sieve-v1.json","Integral-torsion-filling-refinement-v1.json","Relation-disk-proof-history-fibre-v1.json","Two-adic-polynomial-valuation-v1.json","Coefficient-lifted-newton-wall-v1.json","Two-adic-angular-cancellation-fibre-v1.json","Coefficient-translated-apartment-v1.json","Coefficient-addressed-clipping-fold-v1.json","Two-adic-dvr-precision-tower-v1.json","Ramified-value-group-tower-v1.json","Ramification-tower-fold-naturality-v1.json","Perfectoid-valued-apartment-source-port-v1.json","Condensed-valued-comparison-nerve-v1.json","Pro-Cech-relative-fibre-v1.json","Valued-apartment-cross-lineage-adapters-v1.json","Valued-apartment-relative-fibre-synthesis-v1.json","Finite-valued-apartment-relative-fibre-theorem-v1.json","Valued-apartment-prospective-questions-v1.json","Valued-apartment-reflective-search-v1.json","Valued-apartment-independent-reconstruction-v1.json","Valued-apartment-formal-gate-v1.json","Valued-apartment-promoted-grammar-v1.json","Valued-apartment-promoted-atlas-v1.json","Valued-apartment-theory104-v1.json")


def build(write=False):
 target=ROOT/ARCHIVE;final_mode=target.exists()
 receipts=tuple(json.loads((ROOT/"evidence"/p).read_text()) for p in PRIMARY)
 messages=subprocess.run(("git","log","--format=%s"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
 counts={w:messages.count(f"Work {w}") for w in WORKS}
 docs={w:(ROOT/f"work-{w}.md").read_text() for w in WORKS}
 atlas=json.loads((ROOT/"evidence/Valued-apartment-promoted-atlas-v1.json").read_text());grammar=json.loads((ROOT/"evidence/Valued-apartment-promoted-grammar-v1.json").read_text());formal=json.loads((ROOT/"evidence/Valued-apartment-formal-gate-v1.json").read_text());review=json.loads((ROOT/"evidence/Valued-apartment-independent-reconstruction-v1.json").read_text())
 checks={
  "thirty_eight_Work_documents_complete":len(docs)==38 and all("Status: complete" in text for text in docs.values()),
  "all_predecessor_commits_exactly_once":all(counts[w]==1 for w in range(2259,2296)),
  "capstone_commit_present_when_final":counts[2296]==1 if final_mode else counts[2296] in (0,1),
  "all_primary_receipts_pass":all(r["failures"]==0 and r["passed"]==r["check_count"] for r in receipts),
  "all_primary_identifiers_unique":len({r["identifier"] for r in receipts})==len(receipts),
  "zero_historical_replays":all(r.get("historical_work_replays",0)==0 for r in receipts),
  "formal_spine_warning_free":formal["failures"]==0 and formal["theorem_count"]==36,
  "search_review_complete":len(review["routes"])==1152 and len(review["promotions"])==14 and len(review["rejected_upgrades"])==6,
  "grammar_count_exact":len(grammar["productions"])==1224,
  "atlas_counts_exact":atlas["global_counts"]=={"edges":2987,"higher_cells":2955,"nodes":1814,"proof_routes":39744,"residual_signatures":1517},
  "theory_and_capstone_present":all((ROOT/p).exists() for p in ("theory-104.md","valued-apartment-relative-fibre-capstone.md")),
  "successor_frontier_present":(ROOT/"witt-cech-effectivity-partial-holonomy-frontier.md").exists(),
  "source_exact_search_formal_separated":all(word in (ROOT/"valued-apartment-relative-fibre-campaign-ledger.md").read_text() for word in ("Search","source","exact","formal")),
  "broad_nonclaims_retained":"does not claim global stack effectivity" in (ROOT/"valued-apartment-relative-fibre-capstone.md").read_text(),
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  "campaign":"ValuedApartmentCocycleRelativeFibre","works":WORKS,"commit_counts":counts,
  "primary_receipts":PRIMARY,"theorem":"FiniteValuedApartmentCocycleRelativeFibre",
  "global_counts":atlas["global_counts"],"formal_theorems":formal["theorem_count"],
  "successor":"WittCechEffectivityPartialApartmentHolonomy",
  "historical_work_replays":0,"authority":"campaign completion audit",
 },checks,write=write)


if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)

