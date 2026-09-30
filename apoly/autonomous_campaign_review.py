"""Prospective contacts, bounded sketches and grouped deterministic feedback.

No training, source-to-port casting or automatic mathematical promotion.
"""
import argparse
import importlib
import json
from copy import deepcopy
from time import perf_counter
from theory257_adjudication import ROOT, file_sha, install, json_data

def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p): return json.loads((ROOT/p).read_text())

def questions(n):
    tag=f'theory{n}'; spec=read(tag+'-questions.json')
    config=read(tag+'-baseline.json')['data']
    from theory323_source import DirectQuestionSearch
    source=DirectQuestionSearch(config)
    rows=[]
    try:
        for q in spec['questions']:
            result=source.query(q['text'],limit=2)
            rows.append({**q,'result':result})
    finally: source.close()
    install(tag+'-source-probes.json',json_data({'schema':f'Theory{n}ProspectiveQuestions-v1',
       'baseline':pin(tag+'-baseline.json'),'frozen_questions':pin(tag+'-questions.json'),
       'questions':rows,'chronology':'before concrete new constructors and promotion',
       'automatic_promotions':0}))
    print('PASS prospective contacts',n,len(rows),flush=True)

def probes(n):
    tag=f'theory{n}';m=importlib.import_module(tag+'_interfaces');spec=read(tag+'-publication-spec.json')
    from theory303_probe import example_payloads
    events=[];hostiles=[]
    for c in spec['components']:
        if 'module' not in c: continue
        mod=importlib.import_module(c['module']);row=next(r for r in m.SPECS if r[0]==c['executor'])
        def execute(label,p,budget=1):
            given,request,goal=example_payloads((c['slug'],row[0],row[1],row[2],p))
            engine=m.engine(given);plan=engine.plan(goal)
            assert engine.translate(request)['goal']==goal
            outcome=engine.execute(plan,goal=goal,reviewer=f'Theory{n} main',
              evidence='written receiver-local proof and exact literal checks; retained residual',checker_budget=budget)
            prefix=f'search-examples/t{n}-'+label
            for suffix,obj in [('inputs',given),('request',request),('goal',goal)]:install(prefix+'-'+suffix+'.json',json_data(obj))
            return {'family':c['slug'],'label':label,'prefix':prefix,'question':request,
              'proposal':plan,'probe':outcome,'first_origin_discovery':False,
              'concrete_AST_post_manual_proof':True,'automatic_promotions':0}
        for mode in c['modes']:
            e=execute(c['slug']+'-'+mode,mod.fixture(mode));assert e['probe']['status']=='constructed',e;events.append(e)
        for extra in c.get('extra_fixtures',[]):
            packet=mod.fixture(extra['mode']);packet.update(deepcopy(extra['updates']))
            e=execute(c['slug']+'-'+extra['label'],packet)
            assert e['probe']['status']=='constructed',e;events.append(e)
        p=mod.fixture(c['modes'][0]);p['promote_to_global_theorem']=True
        e=execute(c['slug']+'-global-hostile',p);assert e['probe']['status']=='no-certificate',e;hostiles.append(e)
        e=execute(c['slug']+'-zero-budget',mod.fixture(c['modes'][0]),0)
        assert e['probe']['status']=='budget-stop',e;hostiles.append(e)
    install(tag+'-native-probes.json',json_data({'schema':f'Theory{n}NativeProbes-v1','events':events,
       'hostiles':hostiles,'supplied_native_rules':len(m.engine([])._rules),
       'supplied_native_interfaces':len(m.engine([])._interfaces),'source_record_bindings':0,
       'automatic_promotions':0}))
    from theory245_sketch_v3 import Seed, Rule, port
    from theory317_discovery import Bounded
    from theory295_sketch import serial
    sketches=[]
    for c in spec['components']:
        if 'module' not in c:continue
        def p(s,coef=c['coefficient']):return port(s,coefficient=coef,obj=c['slug'],branch='declared',realization='bounded native receiver')
        start=p(c['input_sort']);need=p(c['missing_producer']);target=p(c['output_sort'])
        rule=Rule(c['slug'],(start,need),target,'guarded-construction',c['proof'],'main reviewed written proof')
        seed=Seed(c['slug']+'-input',start,c['proof'],'actual exposed input');calls=[0]
        before=Bounded([seed],[rule],budget=calls).solve(target,depth=4)
        after=Bounded([seed,Seed(c['slug']+'-producer',need,c['proof'],'actual manual producer')],[rule],budget=calls).solve(target,depth=4)
        wrong=Bounded([seed,Seed('wrong',p(c['missing_producer'],'wrong-coefficient'),c['proof'],'hostile')],[rule],budget=calls)
        rejected=wrong.solve(target,depth=4)
        assert before and all(x['holes'] for x in before)
        assert any(not x['holes'] and not x['debt'] for x in after)
        assert not any(not x['holes'] and not x['debt'] for x in rejected) and calls[0]<=64
        sketches.append({'family':c['slug'],'before':serial(before),'after':serial(after),
          'hostile':serial(rejected),'hard_rejections':serial(wrong.rejections),'calls':calls[0],
          'feedback':'manual producer supplied; broader residual retained','proof':pin(c['proof']),
          'first_origin_discovery':False})
    install(tag+'-sketch-feedback.json',json_data({'schema':f'Theory{n}SketchFeedback-v1',
       'families':sketches,'depth':4,'hole_cap':2,'call_cap':64,'automatic_promotions':0}))
    episodes=[{'id':f't{n}-'+e['label'],'origin_family':e['family'],
       'source':pin(tag+'-native-probes.json'),'question':e['question'],'proposal':e['proposal'],
       'probe':e['probe'],'feedback':'post-proof supplied execution; residual and authority unchanged',
       'automatic_promotions':0} for e in events+hostiles]
    install(tag+'-trajectories.jsonl',b''.join(json.dumps(e,sort_keys=True).encode()+b'\n' for e in episodes))
    install(tag+'-policy.json',json_data({'schema':f'Theory{n}Policy-v1','raw_episodes':len(episodes),
       'origin_group_count':len({e['origin_family'] for e in episodes}),'effective_sample_size':None,
       'companions_grouped_not_independent':True,'trajectories':pin(tag+'-trajectories.jsonl'),
       'training_enabled':False,'RL_enabled':False,'weights_written':False,'readiness_gate':'closed',
       'temporal_and_lineage_learned_holdouts':'not run: no model trained; no gain claim',
       'equal_checker_budget_learned_gain':None,'leakage_audit':'all execution companions post-proof; not held-out discoveries',
       'deterministic_hostile_rejections':len(hostiles),'automatic_promotions':0}))
    print('PASS native probes and grouped policy',n,len(events),len(hostiles),len(sketches),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int);p.add_argument('action',choices=('questions','probes'))
    a=p.parse_args();globals()[a.action](a.theory)
