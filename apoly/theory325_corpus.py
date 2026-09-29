"""Aggregate source-scoped, read-only role packets after main review."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
paths=['theory325-corpus-hodge.md','theory325-corpus-hodge.json','theory325-corpus-comparison.md','theory325-corpus-comparison.json']
a=json.loads((ROOT/paths[1]).read_text());b=json.loads((ROOT/paths[3]).read_text())
sources=[{'path':r['raw_path'],'sha256':r['raw_sha256'],'id':r['id']} for r in a['sources']+b['primary_readings']]
for r in sources:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
install('theory325-corpus.json',json_data({'schema':'Theory325Corpus-v1','role_packets':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
 'sources':sources,'source_count':len(sources),'mirror_read_only':True,'blind_first':{'path':'theory325-blind-halo.json','sha256':file_sha(ROOT/'theory325-blind-halo.json')},
 'fresh_comparison_reader':True,'orthogonal_reopening':'relative-log module pairing rather than false compact-support/log equivalence',
 'source_theorems_independently_reproved':False,'automatic_promotions':0}))
