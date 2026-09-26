"""Pin the successor's inputs, without copying or changing the mirror."""
from theory257_adjudication import ROOT, install, json_data, file_sha
import json

def build():
    paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory274-plan.md','theory273.md',
      'theory273-closure.json','halo-deltas/theory273/manifest.json']
    cfg=json.loads((ROOT/'search-current.json').read_text())
    paths+=list(cfg['data'].values())
    paths+=['../poly-assist/wave-36.md','../poly-assist/wave-36-track6-assembly.md',
      '../poly-assist/derived/arxiv/packets/wave36-track6-packets.jsonl']
    pins=[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths]
    install('theory274-baseline.json',json_data({'schema':'Theory274Baseline-v1',
      'commit':'edbb7273ac0c3ef3e5a08277ed281c5ee6b76edc','pins':pins,
      'inherited_hard_obligations':15,'automatic_promotions':0,
      'mirror_read_only':True,'source_versions_are_evidence_not_authority':True}))

if __name__=='__main__':build()
