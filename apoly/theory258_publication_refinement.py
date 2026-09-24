"""Preserve the pre-final-review publication evidence before guard refinement."""
from theory257_adjudication import ROOT,file_sha,install,json_data

def capture():
    paths=['atlas-deltas/theory258/grammar.jsonl','atlas-deltas/theory258/grammar-manifest.json',
      'atlas-deltas/theory258/atlas/manifest.json','theory258-closure-panel.json',
      'theory258-artifact-manifest.json','apoly/theory258_publication.py']
    out='adjudication/theory258/publication-pre-review-v1.json'
    if (ROOT/out).exists():raise ValueError('pre-review snapshot already frozen')
    install(out,json_data({'schema':'Theory258PrePublicationReview-v1',
      'reason':'preserve the first validated publication before independent receiver-guard and request-authority refinement',
      'records':[{'path':p,'sha256':file_sha(ROOT/p),'exact_utf8':(ROOT/p).read_text()} for p in paths],
      'original_live_smoke':'adjudication/theory258/live-search-smoke-v1.json',
      'automatic_promotions':0,'frozen_heldout_implementation_changed':False}))

if __name__=='__main__':capture()
