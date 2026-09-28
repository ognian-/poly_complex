"""Frozen predecessor retrieval, not a substitute for the pending blind halo."""
import json
import time
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory304_live_search_current import AtlasObjectBoundSearch,CURRENT
from theory305_baseline import QUESTIONS


def build():
    frozen_path='theory305-search-questions.json'
    frozen=json.loads((ROOT/frozen_path).read_text())
    assert frozen['questions']==[{'id':k,'text':v} for k,v in QUESTIONS]
    assert frozen['configuration']==CURRENT and frozen['per_arm_limit']==3
    assert frozen['backend']=='theory304_live_search_current'
    target='theory305-source-probes.json'
    if (ROOT/target).exists():raise ValueError('frozen run already exists')
    pins={path:file_sha(ROOT/path) for path in CURRENT.values()}
    rows=[];started=time.monotonic()
    live=AtlasObjectBoundSearch(use_catalogue=False,config=CURRENT)
    try:
        for key,text in QUESTIONS:
            result=live.source.query(text,limit=3)
            assert all(len(result[arm]['portfolio'])<=3 for arm in ('metadata','reviewed_roles'))
            rows.append({'question':{'id':key,'text':text},'result':result})
            print('Retrieved',key,flush=True)
    finally:live.close()
    assert all(file_sha(ROOT/path)==digest for path,digest in pins.items())
    install(target,json_data({'schema':'Theory305SourceProbes-v1',
        'questions':{'path':frozen_path,'sha256':file_sha(ROOT/frozen_path)},
        'configuration':CURRENT,'configuration_pins':pins,
        'producer':{'path':'apoly/theory305_source_probe.py','sha256':file_sha(ROOT/'apoly/theory305_source_probe.py')},
        'queries':rows,'elapsed_seconds':time.monotonic()-started,
        'source_contact_count':sum(len(row['result'][a]['portfolio']) for row in rows for a in ('metadata','reviewed_roles')),
        'interpretation':'main-agent predecessor retrieval; not blind benchmark or new-native discovery',
        'source_record_bindings':0,'automatic_promotions':0}))


if __name__=='__main__':build()
