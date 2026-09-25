"""Whole-atlas source retrieval plus separately bound native construction goals.

No source card is an executable input. Only the small pinned catalogue and
explicit caller-supplied objects can instantiate constructors. Execution
requires a separately supplied goal, reviewer and evidence.
"""
import argparse,json
from copy import deepcopy
from pathlib import Path
from types import MappingProxyType
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory260_search import ConfiguredQuestionSearch
from theory260_live_search import contained_output_path
from theory261_extensions import engine
from theory261_search import digest

CURRENT={'atlas':'atlas-deltas/theory261/atlas/manifest.json',
 'grammar':'atlas-deltas/theory261/grammar-manifest.json',
 'coordinates':'theory261-coordinate-delta.json',
 'registry':'adjudication/theory261/operational-records-v1.jsonl.gz'}

def catalogue():
    d=json.loads((ROOT/'theory261-native-objects.json').read_text())
    for row in d['objects']:
        p=row['binding_evidence']
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('catalogue evidence changed')
    return [{k:deepcopy(v) for k,v in r.items() if k in ('id','type','value','names')}
            for r in d['objects']]

class AtlasObjectBoundSearch:
    def __init__(self,*,given=(),use_catalogue=True,config=None):
        self.native=engine((catalogue() if use_catalogue else [])+deepcopy(list(given)))
        self.source=ConfiguredQuestionSearch(deepcopy(config or CURRENT))
        pins=dict(self.source.pins)
        for p in ('apoly/theory261_live_search.py','theory261-native-objects.json'):
            pins[p]=file_sha(ROOT/p)
        self._pins=MappingProxyType(pins)
        self._issued={}

    def verify(self):
        for p,h in self._pins.items():
            if file_sha(ROOT/p)!=h:raise ValueError('live source changed: '+p)

    def propose(self,question,*,max_steps=4):
        self.verify()
        text=question if isinstance(question,str) else json.dumps(question,sort_keys=True)
        source=self.source.query(text)
        translated=self.native.translate(question)
        plan=self.native.plan(translated['goal'],max_steps=max_steps) if translated['status']=='bound' else None
        result=deepcopy({'schema':'Theory261LiveObjectEnvelope-v1','question':question,
          'source_retrieval':source,'translation':translated,'construction_plan':plan,
          'source_pins':dict(self._pins),'automatic_promotions':0,
          'channels':'whole-atlas advisory cards and explicitly bound constructor plans are separate',
          'generic_record_to_port_binding':False})
        result['envelope_digest']=digest(result)
        self._issued[result['envelope_digest']]=True
        if len(self._issued)>128:self._issued.pop(next(iter(self._issued)))
        return result

    def run(self,envelope,*,goal,reviewer,evidence,checker_budget=4):
        self.verify()
        d=envelope.get('envelope_digest')
        if d not in self._issued or digest({k:v for k,v in envelope.items() if k!='envelope_digest'})!=d:
            raise ValueError('envelope was not issued unchanged by this live instance; repropose after restart')
        if envelope.get('source_pins')!=dict(self._pins):raise ValueError('changed live envelope pins')
        translated=self.native.translate(envelope['question'])
        if translated!=envelope.get('translation') or translated.get('goal')!=goal:
            raise ValueError('question and independently requested goal differ')
        return self.native.execute(envelope['construction_plan'],goal=goal,reviewer=reviewer,
                                   evidence=evidence,checker_budget=checker_budget)

    def close(self):self.source.close()

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--question',required=True)
    p.add_argument('--given');p.add_argument('--no-catalogue',action='store_true');p.add_argument('--out')
    a=p.parse_args();out=contained_output_path(a.out) if a.out else None
    given=json.loads(Path(a.given).read_text()) if a.given else []
    e=AtlasObjectBoundSearch(given=given,use_catalogue=not a.no_catalogue)
    try:
        result=e.propose(a.question)
        if out:install(contained_output_path(out),json_data(result));print(out)
        else:print(json.dumps(result,indent=2))
    finally:e.close()

if __name__=='__main__':main()
