"""Frozen predecessor retrieval; no current mathematical results are visible."""
import json,time
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory305_live_search_current import AtlasObjectBoundSearch,CURRENT
from theory306_baseline import QUESTIONS

def build():
    p='theory306-search-questions.json';f=json.loads((ROOT/p).read_text())
    assert f['questions']==[{'id':k,'text':v} for k,v in QUESTIONS]
    assert f['configuration']==CURRENT and f['per_arm_limit']==3
    pins={p:file_sha(ROOT/p) for p in CURRENT.values()}
    rows=[];start=time.monotonic();live=AtlasObjectBoundSearch(use_catalogue=False,config=CURRENT)
    try:
        for key,text in QUESTIONS:
            result=live.source.query(text,limit=3)
            rows.append({'question':{'id':key,'text':text},'result':result})
            print('Retrieved',key,flush=True)
    finally:live.close()
    assert all(file_sha(ROOT/p)==h for p,h in pins.items())
    install('theory306-source-probes.json',json_data({'schema':'Theory306SourceProbes-v1',
      'questions':{'path':p,'sha256':file_sha(ROOT/p)},'configuration':CURRENT,
      'configuration_pins':pins,'queries':rows,'elapsed_seconds':time.monotonic()-start,
      'source_contact_count':sum(len(r['result'][a]['portfolio']) for r in rows for a in ('metadata','reviewed_roles')),
      'interpretation':'predecessor source contacts for manual reading; no constructor or theorem inferred',
      'source_record_bindings':0,'automatic_promotions':0}))

if __name__=='__main__':build()
