"""Faithful ordered-prefix observer on the actual admitted recorder state space.

This is a local raw-state receiver, with no atlas mutation or source theorem cast.
The full observer is an inverse system, not one finite truncation.
"""
import json, sys, hashlib
from pathlib import Path
from itertools import product
from collections import defaultdict

ROOT = Path.cwd()
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'campaign-code/theory363/work2-fold'))
import halfline_recorder as R

def multiply(a,b,depth=None):
    out=defaultdict(int)
    for u,c in a.items():
        for v,d in b.items():
            if depth is None or len(u+v)<=depth: out[u+v]+=c*d
    return {w:c for w,c in out.items() if c}

def magnus(word,depth=None):
    p={():1}
    for letter in word:
        p=multiply(p,{():1,(letter,):1},depth)
    return p

def decode_positive(p):
    if p.get(())!=1 or any(type(c)is not int or c<0 for c in p.values()):
        raise ValueError('positive free-word expansion required')
    degree=max(map(len,p),default=0)
    top=[w for w,c in p.items() if len(w)==degree and c]
    if len(top)!=1 or p[top[0]]!=1 or magnus(top[0])!=p:
        raise ValueError('not the complete expansion of one positive word')
    return top[0]

def observe(control,tape,head,radius):
    """Literal pointed finite-cell window; full observer consists of all radii."""
    if control not in R.CONTROLS or type(head)is not int or type(radius)is not int or radius<1:
        raise ValueError('literal recorder control, head and positive window radius')
    cells=tuple(tape(head+j)for j in range(-radius,radius+1))
    if any(c not in R.NUM for c in cells):raise ValueError('literal complete-cell alphabet')
    letters=tuple(R.NUM[c]for c in cells)
    return dict(control=control,word=letters,magnus=magnus(letters))

def update_observation(obs,radius):
    """Radius n+1 gives the exact successor radius n, all six original rule rows."""
    if type(radius)is not int or radius<1:raise ValueError('positive radius')
    word=decode_positive(obs['magnus'])
    if word!=tuple(obs['word']) or len(word)!=2*radius+3:
        raise ValueError('complete radius n+1 input, not a fixed-degree shadow')
    cells=[R.CELLS[i]for i in word]
    ctl=obs['control'];n=radius+1
    step=R.step(ctl,tuple(cells[n-1:n+2]))
    if step is None:return None
    nxt,e,w,row=step
    cells[n-1:n+2]=w
    result=tuple(R.NUM[c]for c in cells[n+e-radius:n+e+radius+1])
    return dict(control=nxt,word=result,magnus=magnus(result),move=e,row=row)

def enc(p):return [[list(w),v]for w,v in sorted(p.items(),key=lambda z:(len(z[0]),z[0]))]

def test():
    old=json.load(open(ROOT/'campaign-code/theory364/work2-fold/recorder-history-prism-metric-v1.json'))
    words=[tuple(w)for w in old['positive_history_pair']['words']]
    ps=[magnus(w)for w in words]
    assert magnus(words[0],2)==magnus(words[1],2)
    assert magnus(words[0],3)!=magnus(words[1],3)
    assert [decode_positive(p)for p in ps]==words
    # The initial radius observer reads full complete cells, not only the history tags.
    def tape(word):
        return lambda j:(0,int(j==-1),'#'if j<0 else word[j]if j<len(word)else'perp')
    observations=[observe('Si0',tape(w),0,5)for w in words]
    assert observations[0]['magnus']!=observations[1]['magnus']
    # Changed producer: check the observer update on every native branch with
    # genuinely different unrelated work/mark/history tails. This does not rerun
    # or reinterpret the previous all-tail inverse theorem.
    branches=json.load(open(ROOT/'campaign-code/theory363/work2-fold/halfline-full-branches-v1.json'))
    checks=0;rows=defaultdict(int)
    for k,b in enumerate(branches):
        cells={j:R.CELLS[(k*7+j*5)%len(R.CELLS)]for j in range(-3,4)}
        cells.update({j:tuple(c)for j,c in zip([-1,0,1],b['input'])})
        source=lambda j:cells[j]
        obs=observe(b['control'],source,0,3)
        actual=R.step(b['control'],tuple(cells[j]for j in[-1,0,1]))
        nxt,e,w,row=actual;out=dict(cells);out.update(dict(zip([-1,0,1],w)))
        expected=observe(nxt,lambda j:out[j],e,2)
        got=update_observation(obs,2)
        assert got['control']==expected['control'] and got['word']==expected['word']
        assert got['magnus']==expected['magnus']
        checks+=1;rows[row]+=1
    # Constructive fixed-depth collision at every depth: swapping recursive
    # Prouhet words raises the first distinguishing Magnus degree by at least1.
    hostile=[];a=('i0',);b=('i1',)
    for depth in range(1,7):
        a,b=a+b,b+a
        assert a!=b and magnus(a,depth)==magnus(b,depth)
        hostile.append(dict(depth=depth,length=len(a),left=list(a),right=list(b),equal_at_depth=True))
    # An ordinary all-tail product is not a formal completion: its X coefficient
    # for repeated X prefixes is n and does not stabilize.
    divergent=[magnus(('i0',)*k,1)[('i0',)]for k in [1,2,4,8,16]]
    result=dict(schema='Theory365FaithfulOrderedRecorderPrefix-v1',automatic_promotions=0,
        input_receiver='actual control and pointed bi-infinite tape of work/mark/history cells',
        literal_admitted_pair=old['positive_history_pair'],finite_positive_expansions=[enc(p)for p in ps],
        first_distinguishing_degree=3,complete_positive_word_faithful=True,
        actual_complete_cell_pair=[dict(control=o['control'],word=list(o['word']))for o in observations],
        full_tail_observer='all coherent complete-cell radius windows represented by full free-word polynomials',
        exact_update_checks=checks,row_counts=dict(rows),input_radius=3,output_radius=2,
        all_radius_proof='radius n+1 determines the changed3-cell window and every shifted radius n cell since |e|<=1',
        fixed_depth_hostiles=hostile,ordinary_infinite_product_nonconvergence=divergent,
        initialized_machine_reachability=False,finite_observer_uniform_faithfulness=False,
        native_operational_atlas_port=False,group_ring_flatness_or_original_chain_map=False)
    (OUT/'free-history-receipt-v1.json').write_text(json.dumps(result,indent=2)+'\n')
    print('admitted pair separates in degree3; actual updates',checks,'rows',dict(rows),flush=True)

if __name__=='__main__':test()
