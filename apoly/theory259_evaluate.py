"""Run the frozen four-arm retrieval, before reading the independent answer key."""
import gzip,json
from time import perf_counter
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory259_routing import FusedSearch

def verify_freeze():
    f=json.loads((ROOT/'adjudication/theory259/implementation-freeze-v1.json').read_text())
    for p,h in f['files'].items():
        if file_sha(ROOT/p)!=h:raise ValueError('frozen implementation/input changed: '+p)
    for field in ('question_deck','key'):
        p=f[field]
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('sealed deck/key changed')
    return f

def build():
    f=verify_freeze();deck=json.loads((ROOT/f['question_deck']['path']).read_text())
    start=perf_counter();engine=FusedSearch();out=[];cards=[]
    try:
        for q in deck['questions']:
            result=engine.query(q['question']);out.append({**q,'run':result})
            for arm in ('metadata','reviewed_roles','interpretations','fused'):
                rows=result['fused']['portfolio'] if arm=='fused' else result['baseline'][arm]['portfolio']
                for rank,row in enumerate(rows,1):
                    card=row['card'] if arm=='fused' else row
                    cards.append({**q,'arm':arm,'rank':rank,'view':row['view'] if arm=='fused' else arm,'card':card})
            print(q['question_id'],flush=True)
    finally:engine.close()
    verify_freeze()
    packet={'schema':'Theory259HeldoutRetrieval-v1','freeze':file_sha(ROOT/'adjudication/theory259/implementation-freeze-v1.json'),
      'main_hand_answers_sha256':file_sha(ROOT/'theory259-hand-answers.md'),
      'questions':out,'elapsed_seconds':perf_counter()-start,'key_read':False,'automatic_promotions':0,
      'source_grade_status':'ungraded; ranking and actual constructor success are distinct'}
    install('adjudication/theory259/heldout-retrieval-v1.json.gz',gzip.compress(json_data(packet),mtime=0))
    install('adjudication/theory259/heldout-cards-v2.jsonl',(''.join(json.dumps(x,sort_keys=True)+'\n' for x in cards)).encode())
    print({'questions':len(out),'returned_cards':len(cards),'elapsed_seconds':packet['elapsed_seconds']})

def repair_card_serialization():
    """v1 used pretty-printed JSON objects; convert exact saved rankings, no rerun."""
    packet=json.loads(gzip.decompress((ROOT/'adjudication/theory259/heldout-retrieval-v1.json.gz').read_bytes()))
    cards=[]
    for entry in packet['questions']:
        q={k:v for k,v in entry.items() if k!='run'};result=entry['run']
        for arm in ('metadata','reviewed_roles','interpretations','fused'):
            rows=result['fused']['portfolio'] if arm=='fused' else result['baseline'][arm]['portfolio']
            for rank,row in enumerate(rows,1):
                cards.append({**q,'arm':arm,'rank':rank,'view':row['view'] if arm=='fused' else arm,
                              'card':row['card'] if arm=='fused' else row})
    install('adjudication/theory259/heldout-cards-v2.jsonl',(''.join(json.dumps(x,sort_keys=True)+'\n' for x in cards)).encode())
    print({'serialization_repaired':len(cards),'rankings_changed':0,'engine_changed':False})

if __name__=='__main__':
    import sys
    if '--repair-cards' in sys.argv:repair_card_serialization()
    else:build()
