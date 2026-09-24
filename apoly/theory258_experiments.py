"""Frozen-question evaluation and separately labelled constructor acceptance."""
import argparse,json
from theory257_adjudication import ROOT,file_sha,install,json_data,digest
from theory258_lowering import QuestionLowerer,NATIVE_FORMS
from theory258_search import QuestionSearch

def frozen_code():
    d=json.loads((ROOT/'adjudication/theory258/lowering-freeze-v1.json').read_text())
    if not all(file_sha(ROOT/p)==h for p,h in d['files'].items()):raise ValueError('implementation freeze changed')
    return d

def heldout():
    frozen_code();path='theory258-blind-questions.json'
    deck=json.loads((ROOT/path).read_text());e=QuestionSearch(require_new_registry=True)
    try:
        rows=[{'id':r['question_id'],'client_id':r['client_id'],'result':e.query(r['question'],4)} for r in deck['questions']]
        packet={'schema':'Theory258HeldoutThreeArmRun-v1','question_file':path,'question_sha256':file_sha(ROOT/path),
          'implementation_freeze_sha256':file_sha(ROOT/'adjudication/theory258/lowering-freeze-v1.json'),
          'main_answers_pre_key_sha256':file_sha(ROOT/'theory258-heldout-main-answers.md'),
          'questions':rows,'review_cap_per_arm':4,'optional_checker_cap_per_question_per_arm':1,
          'actual_constructor_calls_in_ranking_run':0,'constructor_acceptance_separate':True,
          'key_read':False,'automatic_promotions':0,'initialization_seconds':e.initialization_seconds}
        install('adjudication/theory258/heldout-search-v1.json',json_data(packet))
        print([(r['id'],[c['descriptor_id'] for c in r['result']['interpretations']['portfolio']]) for r in rows])
    finally:e.close()

def acceptance():
    frozen_code();path='adjudication/theory258/constructor-native-v1.json'
    cases=json.loads((ROOT/path).read_text())['cases'];out=[]
    for c in cases:
        e=QuestionLowerer();p=e.propose(NATIVE_FORMS[c['kind']]['description'])
        card=next(x for x in p['portfolio'] if x['native_kind']==c['kind'])
        a=e.instantiate(p,card['id'],c['payload'],reviewer='Theory258 main supplied-data adjudication',
                        evidence=path+'#'+c['id'])
        f=e.feedback(p,a)
        assert a['result']==c['result'] and f['original_question_discharged'] is False
        out.append({'id':c['id'],'family':c['kind'],'source_packet':{'path':path,'sha256':file_sha(ROOT/path)},
          'proposal':p,'adjudication':a,'feedback':f})
    packet={'schema':'Theory258ConstructorAcceptance-v1','cases':out,'case_count':len(out),
      'families':5,'actual_constructor_calls':len(out),'extra_feedback_constructor_calls':0,
      'scope':'known-input capability acceptance; not blind discovery or metadata baseline speedup',
      'automatic_promotions':0}
    install('adjudication/theory258/constructor-feedback-v1.json',json_data(packet))
    print({'native_cases':len(out),'actual_calls':len(out),'families':5})

def heldout_probes():
    frozen_code();path='adjudication/theory258/heldout-search-v1.json'
    run=json.loads((ROOT/path).read_text());byid={q['id']:q['result']['interpretations'] for q in run['questions']}
    inputs={
      'T258-Q05':('signed_chain_fold',{'source':{'ranks':[3,2],'boundaries':[[[-1,0],[1,-1],[0,1]]],'coefficient':'Z'},
          'target':{'ranks':[2,1],'boundaries':[[[-1],[1]]],'coefficient':'Z'},
          'targets':[[0,1,0],[0,0]],'signs':[[1,1,1],[1,-1]],'coefficient':'Z'}),
      'T258-Q09':('quotient_descent',{'quotient':[0,1,2,2,1],'target_size':3,'operation':[[(i+j)%5 for j in range(5)] for i in range(5)]}),
      'T258-Q10':('rational_hall_transport',{'left':['1/4','1/2','1/4'],'right':['1/4','1/4','1/2'],
         'support':[[0,0],[1,0],[1,1],[2,1],[2,2]]})}
    out=[]
    for qid,(kind,payload) in inputs.items():
        e=QuestionLowerer();packet=byid[qid]
        card=next(c for c in packet['portfolio'] if c['native_kind']==kind)
        a=e.instantiate(packet,card['id'],payload,reviewer='Theory258 main finite-input translation',
             evidence='theory258-heldout-main-answers.md#'+qid)
        out.append({'id':qid,'question_source_sha256':run['question_sha256'],'family':kind,
          'manual_translation':'supplied public finite data; no generic atlas record coercion',
          'adjudication':a,'feedback':e.feedback(packet,a)})
    assert out[0]['adjudication']['result']['kernel']=={'ranks':[1,1],'boundaries':[[[1]]],'coefficient':'Z'}
    assert not out[1]['adjudication']['result']['functional_descent']
    assert out[2]['adjudication']['result']['status']=='obstructed'
    install('adjudication/theory258/heldout-probes-v1.json',json_data({
      'schema':'Theory258HeldoutNativeProbes-v1','run_source':{'path':path,'sha256':file_sha(ROOT/path)},
      'probes':out,'actual_constructor_calls':3,'max_per_question':1,'automatic_promotions':0,
      'unprobed_questions':'nine retained as manual argument/missing-native-receiver; no implicit execution',
      'comparison_scope':'receiver capability on fresh heldout inputs, not a baseline execution speedup'}))
    print({'heldout_native_probes':3,'statuses':[r['adjudication']['result']['status'] for r in out]})

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['heldout','acceptance','heldout-probes']);a=p.parse_args()
    {'heldout':heldout,'acceptance':acceptance,'heldout-probes':heldout_probes}[a.mode]()
