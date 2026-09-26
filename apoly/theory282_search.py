"""Receiver-scoped role experiment, no production ranking change."""
import json,time
from dataclasses import asdict
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory275_search_matched import MatchedRoleContentDriver
from theory274_search import build_case,mount
from theory280_search import question,BUDGET
from atlas_search_driver_v3 import AtlasSearchQueryV3

QUESTIONS=[
 question('corner','Which construction evaluates oriented corner intersections of an actual compact cycle?',
 [['t281-hodge','compact','cycle'],['intersection','corner','orientation']],['compact','intersection','orientation'],
 [('receiver',['compact','cycle']),('producer',['intersection','orientation','corner'])],'',
 'Actual local intersection values including boundary, not ambient periods.',['theory281-hodge.md','theory281-hodge-clarification.md']),
 question('matrix-heat','Which actual nonamenable matrix trace retains named corner data beyond the scalar spectral measure?',
 [['t281-spectral','trace','group'],['matrix','corner','spectral']],['trace','matrix','spectral'],
 [('receiver',['trace','group']),('producer',['matrix','corner','spectral'])],'',
 'Actual positive group operator with named projections; scalar spectral equality not enough.',['theory281-spectral.md','theory281-spectral-clarification.md']),
 question('pinch','What constructs an actual Mellin continuation when opposed poles pinch a separating contour?',
 [['t281-mellin','contour','gamma'],['pinch','residue','multiplicity']],['contour','residue','multiplicity'],
 [('receiver',['gamma','contour']),('producer',['pinch','residue','multiplicity'])],'',
 'Opposed poles and actual residue continuation, not harmless left-pole collisions.',['theory281-mellin.md'])]

# Main read these exact parent proofs. These annotations apply to one question,
# not to every use of a source; zero means retained partial, never rejection.
ROLES={
 'corner':{'t281-hodge':('premise',0,'closed compact chain; no oriented local values')},
 'matrix-heat':{'t281-spectral':('premise',0,'actual group trace; gapless scalar family'),
                't281-native':('partial-producer',6,'actual finite dihedral trace; wrong group and no slots')},
 'pinch':{'t281-mellin':('partial-producer',6,'native contour residual; no opposed-pole pinch'),
          't281-spectral':('premise',0,'actual Mellin strip, different spectral receiver')}}

class Driver(MatchedRoleContentDriver):
    scoped=False
    question_id=''
    def _token_score(self,record,query,channel_tokens=()):
        v=super()._token_score(record,query,channel_tokens)
        if self.scoped and tuple(channel_tokens)==tuple(query.channels[1]):
            v+=ROLES.get(self.question_id,{}).get(record.id,('',0,''))[1]
        return v

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def freeze():
    from theory281_live_search_current import CURRENT
    conf=json.loads((ROOT/'search-current.json').read_text());assert conf['data']==CURRENT
    paths=set(CURRENT.values())|{'apoly/theory282_search.py','apoly/theory275_search_matched.py','apoly/theory274_search.py','apoly/theory280_search.py','theory282-blind-halo.json'}
    paths.update(p for q in QUESTIONS for p in q['sources'])
    install('theory282-search-design.json',json_data({'schema':'Theory282ScopedSearch-v1','config':conf,
      'questions':QUESTIONS,'budget':BUDGET,'roles':ROLES,'before_search_outcomes':True,
      'manual_frontier_known':True,'arms':'identical universe, empty adapters/overlays; only scoped partial-source bonuses',
      'reservation':'first admissible join, else first admissible singleton; no refill after reading',
      'pins':[pin(p) for p in sorted(paths)],'automatic_promotions':0}))
def clean(x):
    if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
    if isinstance(x,(list,tuple,set,frozenset)):return [clean(v) for v in x]
    return x
def run():
    d=json.loads((ROOT/'theory282-search-design.json').read_text())
    for r in d['pins']:assert file_sha(ROOT/r['path'])==r['sha256']
    driver=Driver(ROOT,d['config']['data']['atlas']);driver.repaired=True
    try:
        for q in QUESTIONS:
            req,_,_=build_case(q,BUDGET);req['external_checker']='Theory282 manual receiver-local reading'
            driver.roles=q['roles'];driver.overlay_role=0;driver.question_id=q['id'];mount(driver,[],[])
            for on in (False,True):
                p=f'theory282-search-{q["id"]}-{"on" if on else "off"}.json'
                assert not(ROOT/p).exists()
                driver.scoped=on;start=time.perf_counter();r=driver.run(AtlasSearchQueryV3.from_dict(req))
                sel=next((x for x in r['multi_input'] if x['admissible']),None)
                if sel is None:sel=next((x for k in ['strict','adapter_relaxed'] for x in r[k] if x['admissible']),None)
                records=[asdict(driver.record(x)) for x in sel['ids']] if sel else []
                install(p,json_data(clean({'question':q,'on':on,'request':req,'result':r,'reserved':sel,
                  'reserved_records':records,'seconds':time.perf_counter()-start,'native_checker_calls':0,
                  'automatic_promotions':0,'source_bindings':0})))
                print(q['id'],on,sel['ids'] if sel else None,flush=True)
    finally:driver.close()
if __name__=='__main__':
    import sys
    freeze() if '--freeze' in sys.argv else run()
