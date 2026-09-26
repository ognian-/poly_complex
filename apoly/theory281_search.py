"""Scoped source-kind annotations: matched fresh experiment, not a default."""
import json,time
from dataclasses import asdict
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory275_search_matched import MatchedRoleContentDriver
from theory274_search import build_case,mount
from theory280_search import question,BUDGET
from atlas_search_driver_v3 import AtlasSearchQueryV3

# Source-reviewed scopes, not lexical inference of the whole atlas's authority.
SOURCE_ROLES={
 't280-hodge':('producer','theory280-hodge.md','proper product trace formula; not its evaluated value'),
 't280-solid':('producer','theory280-solid.md','faithful D action; not full End'),
 't280-spectral':('producer','theory280-spectral.md','persistent abelian subgroup laws; not nonabelian'),
 't280-AC':('producer','theory280-ac-proof.md','paid coordinate transport; not Pareto optimality'),
 't280-mellin':('producer','theory280-mellin.md','one-parameter actual germ; not independent collision parameters'),
 'T145-HOSTILE-16':('obstruction','theory280-search-review.md','circle summability hostile, not compact-support trace'),
 'T152-NEGATIVE-06':('obstruction','theory280-search-review.md','rejected Satake/WD comparison, not Gamma confluence'),
 'T238-SUCCESSOR-06':('question','theory280-search-review.md','open fusion/completion ask, not native scalar producer'),
 't204-theorem-e5ffffeb16187847dc24':('premise','theory280-search-review.md','linear filler already supplied, not AC producer'),
 'Rpresentation-factor':('obstruction','theory280-search-review.md','relator-kernel residual, not native word compiler')}
QUESTIONS=[
 question('trace-representative','Which construction supplies compact representatives for an actual product trace?',
  [['t280-hodge','normalization','trace'],['compact','representative','period']],
  ['compact','representative','trace'],[('receiver',['normalization','trace']),('producer',['compact','representative','period'])],
  '', 'Actual representatives and product pullbacks, not existence by duality.', ['theory280-hodge.md']),
 question('scalar-inverse','What supplies native inverse maps beyond a faithful completed coefficient action?',
  [['t280-solid','scalar','native'],['inverse','completion','cofiber']],
  ['native','inverse','completion'],[('receiver',['scalar','native']),('producer',['inverse','completion','cofiber'])],
  '', 'Native cofiber or inverse construction; faithful action alone is not a field.', ['theory280-solid.md']),
 question('nonabelian-mellin','Which actual nonabelian positive trace has a Mellin gamma-factor heat construction?',
  [['t280-spectral','trace','spectral'],['mellin','heat','gamma']],
  ['trace','heat','mellin'],[('receiver',['trace','spectral']),('producer',['mellin','heat','gamma'])],
  '', 'Actual group operator and integrable kernel-subtracted heat, not scalar resemblance.', ['theory280-spectral.md']),
 question('cap-alternative','What produces an alternative paid word certificate after a resource cap rejects the cheapest proposal?',
  [['t280-AC','paid','relator'],['pareto','resource','alternative']],
  ['paid','resource','alternative'],[('receiver',['paid','relator']),('producer',['pareto','resource','alternative'])],
  '', 'Retained fully paid alternative, not an unexpanded macro.', ['theory280-ac-proof.md'])]

class SourceRoleDriver(MatchedRoleContentDriver):
    source_roles_on=False
    def _token_score(self,record,query,channel_tokens=()):
        score=super()._token_score(record,query,channel_tokens)
        if not self.source_roles_on:return score
        source=SOURCE_ROLES.get(record.id)
        if source and tuple(channel_tokens)==tuple(query.channels[1]):
            score += {'producer':12,'premise':0,'obstruction':-12,'question':-12}[source[0]]
        return score

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def freeze():
    from theory280_live_search_current import CURRENT
    conf=json.loads((ROOT/'search-current.json').read_text());assert conf['data']==CURRENT
    paths=set(CURRENT.values())|{'apoly/theory281_search.py','apoly/theory275_search_matched.py',
       'apoly/theory275_search.py','apoly/theory274_search.py','apoly/theory280_search.py','theory281-blind-halo.json'}
    paths.update(v[1] for v in SOURCE_ROLES.values())
    install('theory281-search-design.json',json_data({'schema':'Theory281ReadingRoles-v1','config':conf,
      'questions':QUESTIONS,'source_roles':SOURCE_ROLES,'budget':BUDGET,'before_outcomes':True,
      'arms':'same atlas/questions/empty overlays/empty adapters; only reviewed source-kind score changes',
      'reservation':'first admissible all-source join, else first admissible singleton, else unfilled',
      'roles_are_scoped_not_universal':True,'all_negative_sources_remain_in_universe':True,
      'origin':'main frontier-conditioned questions; not blind mechanism discovery',
      'pins':[pin(p) for p in sorted(paths)],'automatic_promotions':0}))

def clean(x):
    if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
    if isinstance(x,(list,tuple,set,frozenset)):return [clean(v) for v in x]
    return x

def run():
    d=json.loads((ROOT/'theory281-search-design.json').read_text())
    for row in d['pins']:assert file_sha(ROOT/row['path'])==row['sha256'],row
    driver=SourceRoleDriver(ROOT,d['config']['data']['atlas']);driver.repaired=True
    try:
        for q in QUESTIONS:
            request,_,_=build_case(q,BUDGET);request['external_checker']='Theory281-manual-source-adjudication'
            driver.roles=q['roles'];driver.overlay_role=0;mount(driver,[],[])
            for on in [False,True]:
                p=f'theory281-search-{q["id"]}-{"on" if on else "off"}.json'
                assert not(ROOT/p).exists(),'do not replay completed arm'
                driver.source_roles_on=on;start=time.perf_counter();result=driver.run(AtlasSearchQueryV3.from_dict(request))
                select=next((r for r in result['multi_input'] if r['admissible']),None)
                if select is None:select=next((r for k in ['strict','adapter_relaxed'] for r in result[k] if r['admissible']),None)
                records=[asdict(driver.record(rid)) for rid in select['ids']] if select else []
                install(p,json_data(clean({'question':q,'source_roles_on':on,'request':request,'result':result,
                  'reserved':select,'reserved_records':records,'seconds':time.perf_counter()-start,
                  'role_annotations':{r['id']:SOURCE_ROLES.get(r['id'],['unreviewed',None,None]) for r in records},
                  'source_bindings':0,'checker_calls':0,'automatic_promotions':0})))
                print(q['id'],on,select['ids'] if select else None,flush=True)
    finally:driver.close()

if __name__=='__main__':
    import sys
    freeze() if '--freeze' in sys.argv else run()
