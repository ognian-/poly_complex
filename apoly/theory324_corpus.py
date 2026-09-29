"""Aggregate reviewed role packets without recasting their source authority."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
paths=['theory324-corpus-hodge.md','theory324-corpus-hodge.json','theory324-corpus-comparison.md','theory324-corpus-comparison.json']
a=json.loads((ROOT/paths[1]).read_text());b=json.loads((ROOT/paths[3]).read_text())
sources=[{'path':r['path'],'sha256':r['sha256'],'id':r['id']} for r in a['sources']]
sources += [{'path':r['raw_path'],'sha256':r['raw_sha256'],'id':r['id']} for r in b['primary_readings']]
for r in sources:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
install('theory324-corpus.json',json_data({'schema':'Theory324Corpus-v1',
 'role_packets':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
 'sources':sources,'source_count':len(sources),'mirror_read_only':True,
 'blind_first':{'path':'theory324-blind-halo.json','sha256':file_sha(ROOT/'theory324-blind-halo.json')},
 'fresh_comparison_reader':True,'orthogonal_reopening':'actual two-fibre collision blocks uniform single-fibre local category application',
 'source_theorems_independently_reproved':False,'automatic_promotions':0}))
