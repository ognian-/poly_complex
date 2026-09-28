"""Frozen predecessor contacts; new Theory311 proofs remain invisible."""
import json,time
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory310_live_search_current import AtlasObjectBoundSearch,CURRENT
from theory311_baseline import QUESTIONS
def build():
    path='theory311-search-questions.json';f=json.loads((ROOT/path).read_text())
    assert f['questions']==[{'id':k,'text':v} for k,v in QUESTIONS] and f['configuration']==CURRENT
    pins={p:file_sha(ROOT/p) for p in CURRENT.values()};rows=[];start=time.monotonic()
    live=AtlasObjectBoundSearch(use_catalogue=False,config=CURRENT)
    try:
        for k,v in QUESTIONS:
            rows.append({'question':{'id':k,'text':v},'result':live.source.query(v,limit=2)})
            print('Retrieved',k,flush=True)
    finally:live.close()
    assert all(file_sha(ROOT/p)==h for p,h in pins.items())
    install('theory311-source-probes.json',json_data({'schema':'Theory311SourceProbes-v1',
      'questions':{'path':path,'sha256':file_sha(ROOT/path)},'configuration':CURRENT,
      'configuration_pins':pins,'queries':rows,'elapsed_seconds':time.monotonic()-start,
      'source_contact_count':sum(len(r['result'][a]['portfolio']) for r in rows for a in ('metadata','reviewed_roles')),
      'source_record_bindings':0,'automatic_promotions':0}))
if __name__=='__main__':build()
