"""Current atlas wrapper, separate from the frozen parent-only held-out engine."""
import argparse,gzip,json,fcntl,tempfile
from pathlib import Path
from time import perf_counter
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory253_global_index import GlobalMechanismIndex
from theory258_search import QuestionSearch,TextIndex
from theory258_lowering import QuestionLowerer
from theory259_routing import FusedSearch,ReceiverRouter
from theory259_publication import OUT_ATLAS,OUT_GRAMMAR,OUT_COORD,REG

class CurrentQuestionSearch(QuestionSearch):
    def __init__(self):
        start=perf_counter();meta=OUT_COORD;d=json.loads((ROOT/meta).read_text())
        # Isolate this live wrapper from the inherited unlocked cache builder,
        # and serialize cold construction across all current wrapper clients.
        cache=Path(tempfile.gettempdir())/'poly-complex-atlas-cache'/'theory259-live'
        cache.mkdir(parents=True,exist_ok=True)
        with (cache/'constructor.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            self.global_index=GlobalMechanismIndex(ROOT,atlas_manifest=OUT_ATLAS,
              grammar_manifest=OUT_GRAMMAR,coordinate_meta=meta,
              reviewed_library='theory257-techniques-v2.json',cache_dir=cache)
        self.lowerer=QuestionLowerer();rows=[]
        for rid,col,name,carrier,receiver,source,sha in self.global_index.atlas.connection.execute(
          'select id,collection,name,carrier,receiver,source,source_digest from records'):
            rows.append({'id':rid,'collection':col,'text':' '.join(str(s) for s in (name,carrier,receiver) if s and s!='unspecified'),
              'source':{'path':source,'sha256':sha}})
        for r in self.global_index.grammar:
            h=self.global_index.handle(r['id']);rows.append({'id':r['id'],'collection':'grammar',
              'text':' '.join([r.get('name',''),*r.get('input_sorts',[]),r.get('output_sort','')]),'source':{'path':h.source,'sha256':h.source_sha256}})
        for r in self.global_index.coordinates:
            h=self.global_index.handle(r['id']);rows.append({'id':r['id'],'collection':'coordinates',
              'text':' '.join(str(r.get(k,'')) for k in ('carrier','coordinate_type','observer','axes')),
              'source':{'path':h.source,'sha256':h.source_sha256}})
        self.metadata=TextIndex(rows);self.registry_path=REG;self.registry_sha=file_sha(ROOT/REG)
        reviewed=[json.loads(x) for x in gzip.decompress((ROOT/REG).read_bytes()).splitlines()]
        self.reviewed=TextIndex([{'id':r['id'],'collection':r['collection'],'text':r['operative_claim'],'source':r['source_ref'],
          'relation_role':r['relation_role'],'retained_debt':r['retained_debt'],'authority':r['authority']} for r in reviewed],concepts=True)
        self.pins={p:file_sha(ROOT/p) for p in (OUT_ATLAS,OUT_GRAMMAR,meta,d['jsonl'],REG)}
        self.pins.update(self.lowerer.pins);self.pins['apoly/theory259_live_search.py']=file_sha(ROOT/'apoly/theory259_live_search.py')
        self.initialization_seconds=perf_counter()-start

class LiveFusedSearch(FusedSearch):
    def __init__(self):
        self.parent=CurrentQuestionSearch();self.router=ReceiverRouter();self.registry=REG
        self.pins={**self.parent.pins,**self.router.pins}

def main():
    p=argparse.ArgumentParser();p.add_argument('--question',required=True);p.add_argument('--out');a=p.parse_args()
    e=LiveFusedSearch()
    try:
        r=e.query(a.question)
        # Keep executable run identity unchanged; the CLI envelope carries scope.
        out={'schema':'Theory259LiveSearchEnvelope-v1','run':r,
             'scope':'current 83961-role registry and current publication, not a heldout rerun','automatic_promotions':0}
        if a.out:install(a.out,json_data(out));print(a.out)
        else:print(json.dumps(out,indent=2))
    finally:e.close()

if __name__=='__main__':main()
