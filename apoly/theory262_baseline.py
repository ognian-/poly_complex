"""Freeze the explicitly authorized extended campaign, not an ontology."""
from datetime import datetime, timezone
from theory257_adjudication import ROOT,file_sha,install,json_data

def main():
    paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'theory261.md','theory261-publication.json','theory262-plan.md',
      'atlas-deltas/theory261/atlas/manifest.json','atlas-deltas/theory261/grammar-manifest.json',
      'theory261-coordinate-delta.json','benchmark-clients/manifest-v31.json',
      'adjudication/theory261/coverage-v1.json','adjudication/theory261/operational-records-v1.jsonl.gz',
      'theory253-filtered-spc.md','env-lean/EnvLean/FilteredSPC253.lean',
      'theory260-equipment-mathematics.md','apoly/theory260_equipment.py',
      'theory261-general-roos-transfer.md','theory261-hodge-reopening.md',
      'theory131-chain-datum-audit.md','theory248-semistable.md',
      'apoly/theory261_live_search.py','apoly/theory261_search.py']
    d={'schema':'Theory262Baseline-v1','baseline':'a2a15ffcd221b500a7f80146a6ccfe6a7800609e',
      'works':[38491,38530],'started_utc':datetime.now(timezone.utc).isoformat(),
      'pins':{p:file_sha(ROOT/p) for p in paths},'automatic_promotions':0,
      'historical_reviewed_source_roles':139935,'fixed_census':279845,
      'review_strategy':'new disjoint mechanism-targeted roles, no automatic percentage quota',
      'inherited_open':['global nonsplit E11 chain cocycles and Atiyah supertrace',
        'genuine singular higher-Chow boundary and same-family comparison',
        'completed/solid corrected Roos realization',
        'shared FilteredSPC compiler, longer-chain client, native pre-enumeration history grade',
        'noninvertible squares, internal-Hom and weighted/family construction witnesses',
        'structural object binding, not metadata-driven executable promotion']}
    install('theory262-baseline.json',json_data(d))

if __name__=='__main__':main()
