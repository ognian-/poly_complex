"""Frozen bounded source portfolio, followed separately by supplied probes."""
import json,time
from dataclasses import asdict
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory275_search_matched import MatchedRoleContentDriver
from theory274_search import build_case,mount
from theory280_search import question,BUDGET
from atlas_search_driver_v3 import AtlasSearchQueryV3
from theory282_search import clean

QUESTIONS=[
 question('opposed','Which exact construction separates opposed pole collisions from failure of a vertical contour?',
 [['mellin','gamma','pole'],['opposed','contour','separation']],['pole','contour','separation'],
 [('receiver',['gamma','pole']),('producer',['opposed','separation','contour'])],'',
 'Actual supplied pole occurrences, not a copied convergence certificate.',['theory282-search.md','theory282-search-independent-review.md']),
 question('canonical','Which native construction lifts a quotient class canonically despite nonunique endomorphism representatives?',
 [['native','quotient','endomorphism'],['commutator','canonical','lift']],['native','lift','endomorphism'],
 [('receiver',['native','endomorphism']),('producer',['canonical','commutator','lift'])],'',
 'Actual mapping extension, not an abstract vector-space replacement.',['theory282-solid.md']),
 question('frame','What spectral transport retains a matrix frame beyond all diagonal corner measures?',
 [['matrix','spectral','trace'],['framed','corner','transport']],['matrix','spectral','corner'],
 [('receiver',['matrix','spectral']),('producer',['framed','corner','transport'])],'',
 'A framed receiver, not scalar spectral equality.',['theory282-spectral.md'])]
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def freeze():
    from theory282_live_search_current import CURRENT
    conf=json.loads((ROOT/'search-current.json').read_text());assert conf['data']==CURRENT
    paths=set(CURRENT.values())|{'apoly/theory283_search.py','apoly/theory275_search_matched.py',
      'apoly/theory274_search.py','apoly/theory280_search.py','apoly/theory282_search.py','theory283-blind-halo.json'}
    paths.update(p for q in QUESTIONS for p in q['sources'])
    install('theory283-search-design.json',json_data({'schema':'Theory283SearchDesign-v1','config':conf,
      'questions':QUESTIONS,'budget':BUDGET,'before_search_outcomes':True,'manual_frontier_known':True,
      'arms':'one frozen source portfolio, not a ranking comparison',
      'reservation':'first admissible join else singleton, no outcome-driven refill',
      'pins':[pin(p) for p in sorted(paths)],'automatic_promotions':0}))
def run():
    d=json.loads((ROOT/'theory283-search-design.json').read_text())
    for p in d['pins']:assert file_sha(ROOT/p['path'])==p['sha256']
    driver=MatchedRoleContentDriver(ROOT,d['config']['data']['atlas']);driver.repaired=True
    try:
        for q in QUESTIONS:
            req,_,_=build_case(q,BUDGET);req['external_checker']='Theory283 main receiver reading'
            driver.roles=q['roles'];driver.overlay_role=0;mount(driver,[],[])
            start=time.perf_counter();r=driver.run(AtlasSearchQueryV3.from_dict(req))
            sel=next((x for x in r['multi_input'] if x['admissible']),None)
            if sel is None:sel=next((x for k in ['strict','adapter_relaxed'] for x in r[k] if x['admissible']),None)
            records=[asdict(driver.record(x)) for x in sel['ids']] if sel else []
            install(f'theory283-search-{q["id"]}.json',json_data(clean({'question':q,'request':req,'result':r,
              'reserved':sel,'reserved_records':records,'seconds':time.perf_counter()-start,
              'native_checker_calls':0,'source_bindings':0,'automatic_promotions':0})))
            print(q['id'],sel['ids'] if sel else None,flush=True)
    finally:driver.close()
if __name__=='__main__':
    import sys
    freeze() if '--freeze' in sys.argv else run()
