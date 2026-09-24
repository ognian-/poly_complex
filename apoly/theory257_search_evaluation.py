"""Frozen operational acceptance deck, not a novelty/general-recall trial."""
from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
from time import perf_counter
from theory257_adjudication import ROOT, file_sha, digest, install, json_data
from theory257_search import CampaignSearch, new_contracts, LIBRARY
from theory257_math_kernels import cyclic_lift, quotient_table, hall_slacks, fibre_kernel, p1_sdr

DECK='adjudication/theory257/operational-questions-v2.json'


def questions():
    rows=[]
    # Constants and branch choices are frozen before any search output.
    for ci,contract in enumerate(new_contracts()):
        for variant in [0,1]:
            left,right=contract['roles']['subject'],contract['roles']['context']
            obj={'source':{'sort':left['sorts'][0],'category':left['category'],'axes':{'coefficient':'Q'}},
                 'context':{'sort':right['sorts'][0],'category':right['category'],'axes':{'coefficient':'Q'}},
                 'target':{'sort':'ReceiverLocalWitness','category':'desired-target','axes':{'coefficient':'Q'}}}
            state={'id':f'OP{ci+1:02}-{variant}','question':contract['move']['kind'],
                   'objects':obj,'relations':[[contract['relations'][0][0],'context','source']],
                   'guards':{x:'unknown' for x in contract['required_guards']},
                   'events':[],'branches':[],'budgets':{'exact_checker_calls':1,'manual_review_cards':4}}
            # Exact finite inputs, not inherited success flags.
            if ci in [0,1]:
                n=7 if variant==0 else 8
                state['objects']['source']['data']={'n':n,'operation':'addition-mod-n'}
                state['objects']['context']['data']={'quotient':'sign' if variant==0 else 'mod2'}
            elif ci==2: state['objects']['source']['data']={'n':10,'c':4,'a':3 if variant==0 else 6}
            elif ci==3: state['objects']['context']['data']={'q':[0,0,1,1,1], 'chain_map_supplied':variant==1}
            elif ci==4: state['objects']['context']['data']={'d_h':2,'d_v':3,'degree_preserved':variant==1,'f':5}
            elif ci==5: state['objects']['source']['data']={'coefficient_sidecar':variant==1}
            elif ci==6:
                state['objects']['source']['data']={'left':['3/4','1/4'] if variant==0 else ['1/4','3/4'],
                                                  'right':['1/4','3/4']}
                state['objects']['context']['data']={'edges':[[0,0],[1,0],[1,1]]}
            elif ci==7: state['objects']['context']['data']={'actual_UCP_map_supplied':False,'only_name':True}
            coefficient=('F7' if variant==0 else 'Z/8') if ci in [0,1] else (
                'Z/10' if ci==2 else 'Z' if ci in [3,4,5] else 'Q' if ci==6 else 'C')
            for item in state['objects'].values(): item['axes']['coefficient']=coefficient
            rows.append({'state':state,'family':contract['family'],'intended_contract':contract['id'],
                         'test_kind':'operational-positive-or-informative-partial','variant':variant,'kernel_index':ci})
    for i,kind in enumerate(['null','wrong-sort','wrong-coefficient','refuted-guard',
                             'missing-relation','unrelated-incidence','missing-map','wrong-category']):
        state=deepcopy(rows[4]['state']);state['id']='OH'+str(i+1);state['question']='residual incidence comparison '+kind
        if kind=='null': state['objects']={'source':{'sort':'BirdSong','category':'unrelated'},'target':{'sort':'EulerRecipe','category':'desired-target'}};state['relations']=[]
        elif kind=='wrong-sort': state['objects']['source']['sort']='TypedPacket'
        elif kind=='wrong-coefficient': state['objects']['context']['axes']['coefficient']='F2'
        elif kind=='refuted-guard': state['guards']['same-abelian-coefficient-context']='refuted'
        elif kind=='missing-relation': state['relations']=[]
        elif kind=='unrelated-incidence': state['relations']=[['incidence','context','source']]
        elif kind=='missing-map': del state['objects']['source']['data']
        elif kind=='wrong-category': state['objects']['source']['category']='citation'
        rows.append({'state':state,'family':'hostile-'+kind,'intended_contract':None,
                     'test_kind':'hostile','kind':kind,'kernel_index':None})
    assert len(rows)==24
    packet={'schema':'Theory257OperationalDeck-v2','questions':rows,
       'protocol':'theory257-search-evaluation-plan.md','protocol_sha256':file_sha(ROOT/'theory257-search-evaluation-plan.md'),
       'scope':'source-family acceptance, not independent discovery or global recall',
       'portfolio_cap':4,'exact_probes_per_question':1,'automatic_promotions':0,
       'pre-execution_correction':'v1 used Q as placeholder for every coefficient; v2 uses the actual modular/integral/complex coefficient context before any run'}
    install(DECK,json_data(packet));return packet


def target_probe(question):
    s=question['state'];ci=question['kernel_index'];v=question.get('variant')
    guards={};res={};outcome='missing-native-input'
    if ci in [0,1]:
        n=s['objects']['source']['data']['n']
        q=[min(i,(-i)%n) for i in range(n)] if v==0 else [i%2 for i in range(n)]
        r=quotient_table(q,[[(i+j)%n for j in range(n)] for i in range(n)])
        res={'descends':r['descends'],'strict_pairs':len(r['strict_pairs']),
             'witness_count':r['witness_count']}
        guards={'surjective-on-declared-carrier':'certified',
                'input-fibre-constancy':'certified' if r['descends'] else 'refuted'}
        outcome='exact-positive' if r['descends'] else 'narrowed-hypothesis'
    elif ci==2:
        x=s['objects']['source']['data'];res=cyclic_lift(x['n'],x['c'],x['a'])
        guards={'same-abelian-coefficient-context':'certified'}
        outcome='exact-positive' if res['lifts'] else 'exact-counterexample'
    elif ci==3:
        res=fibre_kernel(s['objects']['context']['data']['q'])
        res['boundary_maps_missing']=True
        # A boolean supplied in a problem is not a native chain-map witness.
        guards={'signed-chain-map':'unknown','coefficient-ring-fixed':'certified'}
    elif ci==4:
        res={'scalar_commutation':2*3==3*2,'native_bicomplex_map_missing':True}
        guards={'commutes-with-horizontal':'unknown','commutes-with-vertical':'unknown','bidegree-preserved':'unknown'}
    elif ci==5:
        res=p1_sdr() if v==1 else {'native_coefficient_sidecar_missing':True}
        guards={'integral-chain-map':'unknown','coefficient-sidecar-provided':'unknown'}
        outcome='narrowed-hypothesis' if v==1 else 'missing-native-input'
    elif ci==6:
        d=s['objects']['source']['data'];edges=s['objects']['context']['data']['edges']
        res={'Hall_slacks':hall_slacks(list(map(F,d['left'])),list(map(F,d['right'])),edges)}
        guards={'nonnegative-equal-mass':'certified'}
        outcome='exact-counterexample' if any(F(x['slack'])<0 for x in res['Hall_slacks']) else 'exact-positive'
    elif ci==7: res={'actual_UCP_map_missing':True};guards={'actual-UCP-map':'unknown'}
    else: res={'hostile_query':'no target-side proof attempted','kind':question.get('kind')}
    return {'result':res,'guard_updates':guards,'outcome':outcome,
            'authority':'main-reviewed finite test or explicit missing witness; never a benchmark completion'}


def intended_candidates(portfolio, intended):
    # A hostile has no intended positive contract. Missing dictionary keys
    # must not turn None == None into a positive recovery.
    return [] if intended is None else [x for x in portfolio if x.get('contract_id')==intended]


def run(*, calibration_only=False, version='v3'):
    packet=json.loads((ROOT/DECK).read_text());engine=CampaignSearch(calibration_only=calibration_only)
    out=[];start=perf_counter()
    try:
        for question in packet['questions']:
            state=deepcopy(question['state']);state['source_versions']=engine.pins()
            arms={}
            for name,reviewed in [('baseline',False),('reviewed',True)]:
                first=engine.run(state,reviewed=reviewed,round_id=state['id']+':'+name)
                arms[name]={'first':first}
                # This records a manual receiver judgment, not score-driven promotion.
                eligible=intended_candidates(first['portfolio'],question['intended_contract'])
                if eligible:
                    probe=target_probe(question)
                    event={'id':state['id']+':'+name+':probe','candidate_id':eligible[0]['id'],
                           'outcome':probe['outcome'],'evidence':'theory257-portable-kernels.md and frozen exact target fixture',
                           'guard_updates':probe['guard_updates'],'native_probe_result':probe['result'],
                           'issuer':'Theory257 main receiver-local review'}
                    second=engine.feedback(first,event,reviewed=reviewed,round_id=state['id']+':'+name+':feedback')
                    arms[name].update({'probe':probe,'feedback':second})
                arms[name]['new_mechanisms']=[x['contract_id'] for x in first['portfolio'] if x.get('contract_id','').startswith('T257.')]
                arms[name]['intended_visible']=bool(eligible)
            out.append({'id':state['id'],'family':question['family'],'test_kind':question['test_kind'],'arms':arms})
        result={'schema':'Theory257OperationalComparison-'+version,'deck_sha256':file_sha(ROOT/DECK),
          'library_sha256':file_sha(ROOT/LIBRARY),'code_sha256':file_sha(Path(__file__)),
          'initialization_seconds':engine.initialization_seconds,'comparison_seconds':perf_counter()-start,
          'questions':out,'atlas_coverage':engine.index.coverage(),
          'review_registry_count':len(engine.interfaces.records),
          'review_registry_digest':engine.interfaces.registry_digest,
          'review_registry_file_sha256':engine.pins().get('adjudication/theory257/operational-records-v1.jsonl.gz'),
          'source_scope':'full atlas queried; reviewed registry '+str(len(engine.interfaces.records))+' records',
          'evaluation_scope':'Repeated integration regression on the frozen deck after independent wrapper/provenance fixes; not a fresh blind trial',
          'provenance_results':{arm:sum(len(report.get('partials',[])) for x in out for report in x['arms'][arm]['first']['reports'] if report.get('source_digest')==engine.interfaces.registry_digest) for arm in ('baseline','reviewed')},
          'summary':{arm:{'intended_in_portfolio':sum(x['arms'][arm]['intended_visible'] for x in out),
                     'exact_or_missing_input_probes':sum('probe' in x['arms'][arm] for x in out)} for arm in ['baseline','reviewed']},
          'automatic_promotions':0,'novel_mathematical_discoveries_claimed':0,
          'measurement_correction':'v1 counted eight null intended IDs against absent contract_id keys and ran spurious generic probes; v2 excludes those matches. Recovery by newly added ID is capability acceptance, not an unbiased usefulness statistic.'}
        install('adjudication/theory257/operational-comparison-'+version+'.json',json_data(result))
        print(result['summary'])
    finally: engine.close()


if __name__=='__main__':
    import argparse
    from pathlib import Path
    p=argparse.ArgumentParser();p.add_argument('--freeze',action='store_true');p.add_argument('--calibration-only',action='store_true');p.add_argument('--version',default='v3');a=p.parse_args()
    print(len(questions()['questions'])) if a.freeze else run(calibration_only=a.calibration_only,version=a.version)
