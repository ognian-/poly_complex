"""Published successor wrapper; held-out implementation remains byte-frozen."""
import argparse,json,gzip
from time import perf_counter
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory253_global_index import GlobalMechanismIndex
from theory258_search import QuestionSearch,TextIndex
from theory258_lowering import QuestionLowerer
from theory258_publication import OUT_ATLAS,OUT_GRAMMAR,OUT_COORD,REG

class LiveQuestionSearch(QuestionSearch):
    def __init__(self):
        start=perf_counter();meta=OUT_COORD;d=json.loads((ROOT/meta).read_text())
        self.global_index=GlobalMechanismIndex(ROOT,atlas_manifest=OUT_ATLAS,
            grammar_manifest=OUT_GRAMMAR,coordinate_meta=meta,
            reviewed_library='theory257-techniques-v2.json')
        self.lowerer=QuestionLowerer();rows=[]
        for rid,col,name,carrier,receiver,source,sha in self.global_index.atlas.connection.execute(
            'select id,collection,name,carrier,receiver,source,source_digest from records'):
            rows.append({'id':rid,'collection':col,'text':' '.join(str(s) for s in (name,carrier,receiver) if s and s!='unspecified'),
                         'source':{'path':source,'sha256':sha}})
        for r in self.global_index.grammar:
            h=self.global_index.handle(r['id'])
            rows.append({'id':r['id'],'collection':'grammar','text':' '.join([r.get('name',''),*r.get('input_sorts',[]),r.get('output_sort','')]),
                         'source':{'path':h.source,'sha256':h.source_sha256}})
        for r in self.global_index.coordinates:
            h=self.global_index.handle(r['id'])
            rows.append({'id':r['id'],'collection':'coordinates','text':' '.join(str(r.get(k,'')) for k in ('carrier','coordinate_type','observer','axes')),
                         'source':{'path':h.source,'sha256':h.source_sha256}})
        self.metadata=TextIndex(rows);self.registry_path=REG;self.registry_sha=file_sha(ROOT/REG)
        reviewed=[json.loads(x) for x in gzip.decompress((ROOT/REG).read_bytes()).splitlines()]
        self.reviewed=TextIndex([{'id':r['id'],'collection':r['collection'],'text':r['operative_claim'],'source':r['source_ref'],
          'relation_role':r['relation_role'],'retained_debt':r['retained_debt'],'authority':r['authority']} for r in reviewed],concepts=True)
        self.pins={p:file_sha(ROOT/p) for p in (OUT_ATLAS,OUT_GRAMMAR,meta,d['jsonl'],REG)}
        self.pins.update(self.lowerer.pins)
        self.pins['apoly/theory258_live_search.py']=file_sha(ROOT/'apoly/theory258_live_search.py')
        self.initialization_seconds=perf_counter()-start

def main():
    p=argparse.ArgumentParser();p.add_argument('--question',required=True);p.add_argument('--out');a=p.parse_args()
    e=LiveQuestionSearch()
    try:
        result=e.query(a.question);result['live_successor_not_frozen_heldout_rerun']=True
        if a.out:install(a.out,json_data(result));print(a.out)
        else:print(json.dumps(result,indent=2))
    finally:e.close()

if __name__=='__main__':main()
