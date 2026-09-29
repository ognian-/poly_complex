"""Root intake manifest; mirrored sources are immutable inputs."""
from theory257_adjudication import ROOT,install,json_data,file_sha
import json
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
 paths=['theory323-corpus-hodge.json','theory323-corpus-comparison.json']
 for p in paths:json.loads((ROOT/p).read_text())
 install('theory323-corpus.json',json_data({'schema':'Theory323Corpus-v1',
  'source_packets':[pin(p) for p in paths],'report':pin('theory323-corpus.md'),
  'blind':pin('theory323-blind-halo.json'),'fresh_postblind_reader':True,
  'geometry_reader_reused_after_blind_freeze':True,'mirror_readonly':True,
  'source_ids':['1402.0074v2','math/0409116v1','1806.02688v1','math/0407402v1','2609.17148v1','2609.23884v2'],
  'orthogonal_reopening':'local I2/I4 wrapped category functor or bimodule; candidate only',
  'no_numeric_regulator_certificate':True,'automatic_promotions':0}))
if __name__=='__main__':build()
