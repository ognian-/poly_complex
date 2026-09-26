"""Current-parent scientist-aid search; fixed axes/roles, matched overlays."""
import json,time
from dataclasses import asdict
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory275_search_matched import MatchedRoleContentDriver
from theory274_search import build_case,mount,annotate
from atlas_search_driver_v3 import AtlasSearchQueryV3

def question(key,text,channels,tokens,roles,features,debt,sources):
    return {'id':key,'question':text,'channels':channels,'required_tokens':tokens,
      'roles':[{'name':name,'positive_tokens':ts} for name,ts in roles],
      'receiver':None,'adapter_source':None,'overlay_features':[features],
      'missing_input':debt,'sources':sources,
      'origin':'main frontier/source-conditioned before search; named seeds are known, not blind discovery'}

QUESTIONS=[
 question('actual-trace','What supplies the actual normalization compact-support trace rather than support-only evaluation?',
  [['t279-hodge','cycle','normalization'],['compact','trace','localization']],
  ['normalization','compact','trace','cycle'],[('actual cycle',['normalization','cycle']),('compact response',['compact','trace','localization'])],
  'normalization cycle compact trace relative localization',
  'Actual compact-support representative and native trace on the same normalization, not a genus or weight count.',
  ['theory279-hodge.md','theory275-hodge.md']),
 question('persistent-images','Which data distinguishes disconnected finite-image limits from the identity component?',
  [['t279-spectral','fourier','kernel'],['annihilator','component','isotropy']],
  ['fourier','component','kernel','trace'],[('finite spectral source',['fourier','kernel','spectral']),('persistent relation data',['annihilator','component','isotropy'])],
  'fourier component kernel trace persistent relation lattice',
  'A proved limit subgroup and its actual finite component data; finitely many matching moments are insufficient.',
  ['theory279-spectral.md']),
 question('paid-coordinates','Can a witnessed coordinate change expose native relator simplification while paying every move?',
  [['t279-AC','streaming','relator'],['nielsen','automorphism','target']],
  ['relator','native','automorphism','target'],[('relator compiler',['relator','streaming','compiler']),('paid transport',['nielsen','automorphism','target'])],
  'relator native automorphism target paid coordinate transport',
  'Invertible word substitution, conjugation expansion and literal target correction; no free basis change.',
  ['theory279-ac-proof.md','theory268-ac.md']),
 question('gamma-confluence','Which ingredients turn separated gamma poles into the same-germ confluent monodromy?',
  [['t273-mellin','germ','frobenius'],['monodromy','parameter','collision']],
  ['germ','parameter','collision','monodromy'],[('analytic germ',['germ','frobenius','continuation']),('confluence mechanism',['parameter','collision','monodromy'])],
  'germ parameter collision monodromy divided difference uniform contour',
  'Actual varying gamma packet, uniform contour estimates and same-solution monodromy, not just an ODE.',
  ['theory273-mellin.md']),
 question('native-coefficients','What native scalar or endomorphism data survives invisible completion?',
  [['t279-solid','native','endomorphism'],['coefficient','scalar','completion']],
  ['native','endomorphism','coefficient','completion'],[('native mapping receiver',['native','endomorphism','mapping']),('coefficient producer',['coefficient','scalar','completion'])],
  'native endomorphism coefficient completion scalar action',
  'Actual native scalar maps and a nonvanishing/faithfulness proof; section equality is insufficient.',
  ['theory279-solid.md','theory274-solid.md'])]
BUDGET={'hops':1,'beam_width':4,'top_per_channel':2,'max_inputs':2,
 'max_adapter_cost':2,'max_adapter_hops':1,'max_relaxed_axes':1,'chart_candidates':2}

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def freeze():
    from theory279_live_search_current import CURRENT,AtlasObjectBoundSearch
    conf=json.loads((ROOT/'search-current.json').read_text())
    assert conf['data']==CURRENT
    live=AtlasObjectBoundSearch(given=[],use_catalogue=False,config=CURRENT)
    try:
        paths=set(live._pins)|set(CURRENT.values())|{'apoly/theory280_search.py','apoly/theory275_search_matched.py',
         'apoly/theory275_search.py','apoly/theory274_search.py','apoly/atlas_search_driver_v2.py',
         'apoly/atlas_search_driver_v3.py','theory280-blind-halo.json'}
        paths.update(p for q in QUESTIONS for p in q['sources'])
        design={'schema':'Theory280RoleSearchDesign-v1','config':conf,'questions':QUESTIONS,'budget':BUDGET,
          'review_reservation':'first all-non-overlay admissible join per arm; if none, first admissible non-overlay singleton; otherwise explicit unfilled',
          'axes':'no adaptive axes; unconstrained receiver reading only, all source receivers retained; no semantic comparison inferred',
          'adapters':'empty and identical both arms','expected_arms':10,'automatic_promotions':0}
        install('theory280-search-design.json',json_data(design))
        paths.add('theory280-search-design.json')
        install('theory280-search-freeze.json',json_data({'schema':'Theory280SearchFreeze-v1','time':time.time(),
          'before_search_outcomes':True,'blind_to_manual_frontier':False,'pins':[pin(p) for p in sorted(paths)],'automatic_promotions':0}))
    finally:live.close()

def run():
    f=json.loads((ROOT/'theory280-search-freeze.json').read_text())
    for p in f['pins']:assert file_sha(ROOT/p['path'])==p['sha256'],p['path']
    d=json.loads((ROOT/'theory280-search-design.json').read_text())
    driver=MatchedRoleContentDriver(ROOT,d['config']['data']['atlas']);driver.repaired=True
    try:
        for q in QUESTIONS:
            request,overlay,adapters=build_case(q,BUDGET)
            request['external_checker']='Theory280-main-source-review-not-native-execution'
            overlay[0]['id']='t280-proposal-'+q['id'];overlay[0]['lineage']='t280-research-question'
            driver.roles=q['roles'];driver.overlay_role=0
            for on in [False,True]:
                path=f'theory280-search-{q["id"]}-{"on" if on else "off"}.json'
                assert not (ROOT/path).exists(),'completed arm not replayed'
                mount(driver,overlay if on else [],adapters)
                start=time.perf_counter();query=AtlasSearchQueryV3.from_dict(request);result=driver.run(query)
                overlay_ids=[r['id'] for r in overlay] if on else []
                select=next((r for r in result['multi_input'] if r['admissible'] and not set(r['ids'])&set(overlay_ids)),None)
                if select is None:select=next((r for section in ['strict','adapter_relaxed'] for r in result[section] if r['admissible'] and not set(r['ids'])&set(overlay_ids)),None)
                records=[]
                if select:
                    for rid in select['ids']:
                        rec=driver.record(rid);records.append(asdict(rec))
                def clean(obj):
                    if isinstance(obj,dict):return {k:clean(v) for k,v in obj.items()}
                    if isinstance(obj,(set,frozenset)):return sorted(obj)
                    if isinstance(obj,(list,tuple)):return [clean(v) for v in obj]
                    return obj
                install(path,json_data(clean({'question':q,'request':request,'with_overlay':on,'overlay':overlay if on else [],
                  'adapters':adapters,'result':result,'annotations':annotate(driver,result,overlay_ids),
                  'reserved':select,'reserved_records':records,'seconds':time.perf_counter()-start,
                  'source_bindings':0,'native_checker_calls':0,'automatic_promotions':0,'freeze':pin('theory280-search-freeze.json')})))
                print('Completed',q['id'],'on' if on else 'off',flush=True)
    finally:driver.close()

if __name__=='__main__':
    import sys
    freeze() if '--freeze' in sys.argv else run()
