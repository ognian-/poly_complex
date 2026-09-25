"""Current publication selection; unchanged mathematical planner and ranking.

V1 remains reproducible. This wrapper selects the append-only corrected jet
declaration and campaign metadata, and inherits the detached-pin boundary.
"""
import argparse,json
from copy import deepcopy
from pathlib import Path
from types import MappingProxyType
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory259_routing import ReceiverRouter
from theory260_search import ConfiguredQuestionSearch,PARENT
from theory260_live_search import AtlasConstructiveLiveSearch,contained_output_path

CURRENT_V2={'atlas':'atlas-deltas/theory260/atlas/manifest-v2.json',
 'grammar':'atlas-deltas/theory260/grammar-manifest-v2.json',
 'coordinates':'theory260-coordinate-delta.json',
 'registry':'adjudication/theory260/operational-records-v1.jsonl.gz'}

class AtlasConstructiveCurrentSearch(AtlasConstructiveLiveSearch):
    def __init__(self,*,current=True):
        self.config=deepcopy(CURRENT_V2 if current else PARENT)
        self.parent=ConfiguredQuestionSearch(self.config);self.router=ReceiverRouter()
        self.registry=self.config['registry'];self.pins={**self.parent.pins,**self.router.pins}
        for path in ('apoly/theory260_planner.py','apoly/theory260_equipment.py',
                     'apoly/theory260_receivers.py','apoly/theory260_reflection.py',
                     'apoly/theory260_search.py','apoly/theory260_live_search.py',
                     'apoly/theory260_live_search_v2.py'):
            self.pins[path]=file_sha(ROOT/path)
        self._original_pins=MappingProxyType(dict(self.pins))

    def propose(self,question,*,given=None,goal=None,max_steps=4,limit=4):
        result=super().propose(question,given=given,goal=goal,max_steps=max_steps,limit=limit)
        result['live_boundary']['implementation']='apoly/theory260_live_search_v2.py'
        result['live_boundary']['publication_selection']='Theory260 append-only v2; no strategy change'
        result['live_boundary']['superseded_declared_binding']='P44384 must use corrected P44393 or explicit implicit-jet construction'
        return result

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--question',required=True)
    p.add_argument('--given');p.add_argument('--goal');p.add_argument('--parent',action='store_true');p.add_argument('--out')
    a=p.parse_args(argv)
    try:output=contained_output_path(a.out) if a.out is not None else None
    except (ValueError,OSError,RuntimeError) as exc:p.error(str(exc))
    given=json.loads(Path(a.given).read_text()) if a.given else []
    e=AtlasConstructiveCurrentSearch(current=not a.parent)
    try:
        result=e.propose(a.question,given=given,goal=a.goal)
        if output is None:print(json.dumps(result,indent=2))
        else:install(contained_output_path(output),json_data(result));print(output)
    finally:e.close()

if __name__=='__main__':main()
