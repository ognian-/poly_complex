"""Actual current-atlas proposal -> requested construction -> main feedback."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory263_live_search import AtlasObjectBoundSearch

def build():
    e=AtlasObjectBoundSearch();rows=[]
    try:
        for interface,name in [('prescribed-comparison','t263-swap'),('metric-fold','t263-shortcut'),
          ('leaf-tree','t263-leaf-rank-one'),('filtered-roos-transport','t263-two-order')]:
            q={'interface':interface,'inputs':[name]}
            envelope=e.propose(q);goal=e.native.bind(interface,[name]).to_dict()
            r=e.run(envelope,goal=goal,reviewer='Theory263 main',
              evidence='native argument and independent frozen instance adjudication',checker_budget=2)
            assert r['status']=='constructed'
            rows.append({'question':q,'envelope':envelope,'result':r,'feedback':
              {'status':'retain-exact-scoped-construction','automatic_promotions':0,
               'scope':'bound supplied packet only; retrieved historical cards were not operands'}})
        q={'interface':'prescribed-comparison','inputs':['t263-conflict']}
        env=e.propose(q);goal=e.native.bind('prescribed-comparison',['t263-conflict']).to_dict()
        r=e.run(env,goal=goal,reviewer='Theory263 main',evidence='incompatible prescribed legs',checker_budget=2)
        assert r['status']=='obstructed'
        rows.append({'question':q,'envelope':env,'result':r,
          'feedback':{'status':'retain-scoped-leg-obstruction','automatic_promotions':0}})
        bad=deepcopy(env);bad['question']['inputs']=['t263-swap'];tamper=False
        try:e.run(bad,goal=goal,reviewer='main',evidence='hostile',checker_budget=1)
        except ValueError:tamper=True
        wrong=e.native.bind('prescribed-comparison',['t263-swap']).to_dict();different=False
        try:e.run(env,goal=wrong,reviewer='main',evidence='hostile',checker_budget=1)
        except ValueError:different=True
        unknown=e.propose('Construct the missing resolved octic join and prove every rational Hodge class algebraic.')
        source_only=unknown['construction_plan'] is None and unknown['translation']['status']!='bound'
        assert tamper and different and source_only
        install('theory263-live-smoke.json',json_data({'schema':'Theory263LiveFeedback-v1',
          'rounds':rows,'constructed':4,'scoped_obstructed':1,'tamper_rejected':tamper,
          'different_goal_rejected':different,'unbound_geometry_stays_source_only':source_only,
          'unbound_geometry_proposal':unknown,'source_pins':dict(e._pins),
          'automatic_promotions':0,'generic_source_card_bindings':0}))
        print('4 constructions,1 scoped obstruction,3 authority guards passed')
    finally:e.close()

if __name__=='__main__':build()
