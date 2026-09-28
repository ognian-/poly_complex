"""Frozen current-source question portfolio; retrieval has no theorem authority."""
import json,time
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory297_live_search_current import AtlasObjectBoundSearch,CURRENT

def build():
    questions=json.loads((ROOT/'theory298-search-questions.json').read_text())
    live=AtlasObjectBoundSearch(use_catalogue=False);rows=[]
    try:
        for q in questions['questions']:
            t=time.perf_counter();r=live.source.query(q['text'],limit=3)
            rows.append({'question':q,'result':r,'seconds':time.perf_counter()-t})
            print(q['id'],rows[-1]['seconds'],flush=True)
    finally:live.close()
    install('theory298-source-probes.json',json_data({'schema':'Theory298SourceProbes-v1',
       'questions':{'path':'theory298-search-questions.json','sha256':file_sha(ROOT/'theory298-search-questions.json')},
       'configuration':CURRENT,'queries':rows,'automatic_promotions':0}))

if __name__=='__main__':build()
