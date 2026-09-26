"""Pin the clean predecessor and actual blind boundary without replaying history."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

if __name__=='__main__':
    paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'theory277-plan.md','theory277-blind-halo.md','theory277-blind-halo.json',
      'theory276.md','theory276-closure.json','search-current.json','search-manual.md',
      'atlas-deltas/theory276/atlas/manifest.json','atlas-deltas/theory276/grammar-manifest.json',
      'theory276-coordinate-delta.json','halo-deltas/theory276/manifest.json',
      'autonomous-campaigns-275-278.md']
    install('theory277-baseline.json',json_data({'schema':'Theory277Baseline-v1',
      'commit':'c94227d06f53c51fafcf741b5cd1ff0f49ddc5b5','first_work':39041,
      'sequence':{'ordinal':3,'authorized_campaigns':4},'inherited_hard_obligations':15,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'chronology':'baseline was clean; blind agent read only permitted inherited specs/receipts; root prepared scope and spectral draft during blind pass without exposing it to that agent; corpus and other agent executions follow blind freeze',
      'mirror_read_only':True,'automatic_promotions':0}))
