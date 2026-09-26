"""Freeze main-owned source-payload review; no retrieval reruns."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def find(x,rid):
    if isinstance(x,dict):
        if x.get('id')==rid:return x
        for v in x.values():
            y=find(v,rid)
            if y is not None:return y
    elif isinstance(x,list):
        for v in x:
            y=find(v,rid)
            if y is not None:return y

def build():
    rows=[]
    for key in ['cycle','arithmetic','spectral','AC','hostile']:
        path=f'theory279-search-query-{key}.json'
        data=json.loads((ROOT/path).read_text())['result']
        for channel,cap in [('metadata',3),('reviewed_roles',1)]:
            for i,row in enumerate(data[channel]['portfolio'][:cap]):
                p=ROOT/row['source']['path'];assert file_sha(p)==row['source']['sha256']
                if p.suffix=='.jsonl':
                    obj=next((v for line in p.open() if (v:=find(json.loads(line),row['id'])) is not None),None)
                else:obj=find(json.loads(p.read_text()),row['id'])
                assert obj is not None,row['id']
                rows.append({'question':key,'channel':channel,'position':i,'id':row['id'],
                  'source':row['source'],'literal_payload':obj,'query_receipt':{'path':path,'sha256':file_sha(ROOT/path)},
                  'main_verdict_section':key,'authority':'source-reviewed contact, see main written verdict',
                  'source_to_object_binding':False,'automatic_promotions':0})
    assert len(rows)==18
    install('theory279-search-adjudication.json',json_data({'schema':'Theory279MainSourceReview-v1',
      'review':{'path':'theory279-search-adjudication.md','sha256':file_sha(ROOT/'theory279-search-adjudication.md')},
      'reserved_slots':20,'occupied_slots':18,'empty_slots':2,'rows':rows,
      'all_occupied_reservations_reviewed':True,'automatic_promotions':0,'first_origin_novelty':False}))

if __name__=='__main__':build()
