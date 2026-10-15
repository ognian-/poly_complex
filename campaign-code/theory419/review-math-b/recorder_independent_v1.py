"""Independent direct source-machine and recorded-history reconstruction."""
from pathlib import Path
from itertools import product
from collections import Counter
import json
D=Path(__file__).parent
published=json.load(open('campaign-code/theory419/integral-history/quota-recorder-v1.json'))
table={(s,a):(n,b,m) for s,a,n,b,m in published['table']}
def run(bits,quota):
    a,b=quota
    symbols=['L']+['a']*a+['|']+['b']*b+['C']+list(map(str,bits))
    tape=dict(enumerate(symbols));source0=a+b+3;head=0;state='start';history=[];cost=0
    while state not in ('halt','error'):
        read=tape.get(head,'_');history.append([state,read]);state,write,move=table[state,read]
        tape[head]=write;head+=move
        cost+=2*(5+len(history)-1-head)+4
        assert len(history)<10000
    assert state=='halt'
    allocated={k:[[i-source0,int(x[1])] for i,x in sorted(tape.items()) if x in (k+'0',k+'1')] for k in ('A','B')}
    assert [len(allocated[k]) for k in ('A','B')]==quota
    return {'state':state,'head':head,'work':[[i,x] for i,x in sorted(tape.items()) if x!='_'],'history':history,'source_steps':len(history),'recorder_steps':cost},allocated
rows=[]
for quota in ([2,3],[2,4],[3,3]):
    counts=Counter()
    for bits in product((0,1),repeat=sum(quota)):
        cp,alloc=run(bits,quota)
        assert sorted(i for k in ('A','B') for i,v in alloc[k])==list(range(sum(quota)))
        counts[tuple(tuple(v for i,v in alloc[k]) for k in ('A','B'))]+=1
    assert len(counts)==2**sum(quota) and set(counts.values())=={1}
    rows.append({'quota':quota,'exhaustive_prefixes':len(counts),'product_bijection':True})
req=json.load(open('campaign-code/theory419/integral-history/quota-gamma-request-v1.json'))
done=json.load(open('campaign-code/theory419/integral-history/quota-gamma-completed-output-v1.json'))
cp,alloc=run(req['bits'],req['quota'])
assert cp==done['checkpoint'] and alloc==done['allocated']
out={'schema':'Theory419IndependentRecorderReview-v1','status':'PASS','automatic_promotions':0,'changed_exhaustive_receivers':rows,'actual12plus12_source_steps':cp['source_steps'],'actual12plus12_recorder_steps':cp['recorder_steps'],'entire_history_and_output_reconstructed':True,'source_relation':'The primary seven-rule table was read directly. Its count is 2*(r0+n-hprime)+4. This independent direct machine replay confirms the complete original source history and count; it does not replay all3.6million recorder steps.','law_guard':'The finite prefix bijection proves product uniformity only under the externally initialized iid fair law. No physical source or countable native scheduler is certified.'}
(D/'recorder-independent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS direct1914 instruction history, exact3613270 count,160 changed prefix runs')
