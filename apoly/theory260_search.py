"""Two explicit search channels: whole-atlas retrieval and supplied-input plans.

Neither a retrieved source card nor a role review supplies a constructor input.
The unchanged parent portfolio remains available; the structured caller can
also ask for a bounded program. This is not a hidden increase in review budget:
the two channels have separately reported caps and execution uses a shared
primitive-checker budget controlled by the caller.
"""
import argparse,fcntl,gzip,json,tempfile
from pathlib import Path
from time import perf_counter
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory253_global_index import GlobalMechanismIndex
from theory258_search import QuestionSearch,TextIndex
from theory258_lowering import QuestionLowerer
from theory259_routing import FusedSearch,ReceiverRouter
from theory260_planner import plan,execute

PARENT={'atlas':'atlas-deltas/theory259/atlas/manifest.json',
 'grammar':'atlas-deltas/theory259/grammar-manifest-v2.json',
 'coordinates':'theory259-coordinate-delta.json',
 'registry':'adjudication/theory259/operational-records-v1.jsonl.gz'}
CURRENT={'atlas':'atlas-deltas/theory260/atlas/manifest.json',
 'grammar':'atlas-deltas/theory260/grammar-manifest.json',
 'coordinates':'theory260-coordinate-delta.json',
 'registry':'adjudication/theory260/operational-records-v1.jsonl.gz'}

class ConfiguredQuestionSearch(QuestionSearch):
    def __init__(self,config):
        start=perf_counter();meta=config['coordinates'];d=json.loads((ROOT/meta).read_text())
        cache=Path(tempfile.gettempdir())/'poly-complex-atlas-cache'/('theory260-'+file_sha(ROOT/config['atlas'])[:16])
        cache.mkdir(parents=True,exist_ok=True)
        with (cache/'constructor.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            self.global_index=GlobalMechanismIndex(ROOT,atlas_manifest=config['atlas'],
              grammar_manifest=config['grammar'],coordinate_meta=meta,
              reviewed_library='theory257-techniques-v2.json',cache_dir=cache)
        self.lowerer=QuestionLowerer();rows=[]
        for rid,col,name,carrier,receiver,source,sha in self.global_index.atlas.connection.execute(
          'select id,collection,name,carrier,receiver,source,source_digest from records'):
            rows.append({'id':rid,'collection':col,'text':' '.join(str(s) for s in (name,carrier,receiver) if s and s!='unspecified'),
              'source':{'path':source,'sha256':sha}})
        for r in self.global_index.grammar:
            h=self.global_index.handle(r['id']);rows.append({'id':r['id'],'collection':'grammar',
              'text':' '.join([r.get('name',''),*r.get('input_sorts',[]),r.get('output_sort','')]),
              'source':{'path':h.source,'sha256':h.source_sha256}})
        for r in self.global_index.coordinates:
            h=self.global_index.handle(r['id']);rows.append({'id':r['id'],'collection':'coordinates',
              'text':' '.join(str(r.get(k,'')) for k in ('carrier','coordinate_type','observer','axes')),
              'source':{'path':h.source,'sha256':h.source_sha256}})
        self.metadata=TextIndex(rows);self.registry_path=config['registry'];self.registry_sha=file_sha(ROOT/self.registry_path)
        reviewed=[json.loads(x) for x in gzip.decompress((ROOT/self.registry_path).read_bytes()).splitlines()]
        self.reviewed=TextIndex([{'id':r['id'],'collection':r['collection'],'text':r['operative_claim'],
          'source':r['source_ref'],'relation_role':r['relation_role'],'retained_debt':r['retained_debt'],
          'authority':r['authority']} for r in reviewed],concepts=True)
        self.pins={p:file_sha(ROOT/p) for p in (*config.values(),d['jsonl'])}
        self.pins.update(self.lowerer.pins)
        self.initialization_seconds=perf_counter()-start

class AtlasConstructiveSearch(FusedSearch):
    def __init__(self,*,current=True):
        self.config=CURRENT if current else PARENT
        self.parent=ConfiguredQuestionSearch(self.config);self.router=ReceiverRouter()
        self.registry=self.config['registry'];self.pins={**self.parent.pins,**self.router.pins}
        for p in ('apoly/theory260_planner.py','apoly/theory260_equipment.py',
                  'apoly/theory260_receivers.py','apoly/theory260_reflection.py','apoly/theory260_search.py'):
            self.pins[p]=file_sha(ROOT/p)

    def propose(self,question,*,given=None,goal=None,max_steps=4,limit=4):
        old=self.query(question)
        p=plan(question,given or [],goal=goal,max_steps=max_steps,limit=limit)
        return {'schema':'Theory260AtlasConstructiveEnvelope-v1','question':question,
          'source_retrieval':old,'construction_plans':p,'source_pins':self.pins,
          'review_caps':{'source_portfolio':4,'structured_program_portfolio':limit},
          'portfolios_are_not_one_equal_budget_arm':True,
          'inputs':'explicitly supplied by a structured caller; never extracted from retrieved record text',
          'automatic_promotions':0,'guard_updates':{},
          'nonclaims':['no generic record-to-port bindings','no theorem from matching source roles',
                       'no guarantee that absence within the displayed program budget means nonexistence']}

    def run(self,envelope,candidate,*,reviewer,evidence,checker_budget=4):
        if envelope.get('source_pins')!=self.pins:raise ValueError('search implementation/source pins changed')
        if (envelope.get('question')!=envelope.get('construction_plans',{}).get('question')
                or envelope.get('question')!=envelope.get('source_retrieval',{}).get('question')):
            raise ValueError('outer/source/construction question mismatch')
        for p,h in self.pins.items():
            if file_sha(ROOT/p)!=h:raise ValueError('pinned source changed: '+p)
        return execute(envelope['construction_plans'],candidate,reviewer=reviewer,
                       evidence=evidence,checker_budget=checker_budget)

def main():
    p=argparse.ArgumentParser();p.add_argument('--question',required=True)
    p.add_argument('--given',help='JSON list of explicit id/type/value input objects')
    p.add_argument('--goal');p.add_argument('--parent',action='store_true');p.add_argument('--out')
    a=p.parse_args();e=AtlasConstructiveSearch(current=not a.parent)
    try:
        given=json.loads(Path(a.given).read_text()) if a.given else []
        result=e.propose(a.question,given=given,goal=a.goal)
        if a.out:install(a.out,json_data(result));print(a.out)
        else:print(json.dumps(result,indent=2))
    finally:e.close()

if __name__=='__main__':main()
