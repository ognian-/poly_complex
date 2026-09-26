"""Freeze the clean predecessor and unconditioned sentinel before corpus intake."""
from theory257_adjudication import ROOT, install, json_data, file_sha

if __name__=='__main__':
    paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'theory278-plan.md','theory278-blind-halo.md','theory278-blind-halo.json',
      'theory277.md','theory277-successor-planning.md','theory277-closure.json',
      'theory277-search-config.json','theory277-search-manual-snapshot.md',
      'atlas-deltas/theory277/atlas/manifest.json','atlas-deltas/theory277/grammar-manifest.json',
      'theory277-coordinate-delta.json','halo-deltas/theory277/manifest.json',
      'autonomous-campaigns-275-278.md']
    install('theory278-baseline.json',json_data({'schema':'Theory278Baseline-v1',
      'commit':'56c4207159f7116aa81ad7d44ff27d1cbebd8709','first_work':39067,
      'sequence':{'ordinal':4,'authorized_campaigns':4},'inherited_hard_obligations':15,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'chronology':'clean baseline observed; root planned and developed spectral questions while fresh blind agent saw only inherited registry/conditioned status; corpus and other agents follow blind freeze',
      'mirror_read_only':True,'automatic_promotions':0}))
