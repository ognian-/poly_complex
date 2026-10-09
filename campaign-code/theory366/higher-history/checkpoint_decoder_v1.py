"""Exact rational checkpoint codec for the actual named half-line recorder.

Finite, separately constant tails are inputs, not an assertion about arbitrary
infinite tapes or a numerical fluid observer. No atlas mutation occurs here.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory363/work2-fold'))
import halfline_recorder as R
B=R.B
def tail_code(prefix,tail):
    return R.code(prefix)+Q(1+3*R.NUM[tail],(B-1)*B**len(prefix))
def decode_tail(value):
    """Decide eventual constancy of a rational stream, with exact cycle rejection."""
    x=Q(value);seen=set();prefix=[]
    if not 0<x<1:raise ValueError('interior rational radix coordinate')
    while x not in seen:
        seen.add(x);digit=int(B*x);rest=B*x-digit
        if digit not in range(1,3*len(R.CELLS),3):raise ValueError('digit outside complete-cell alphabet')
        cell=R.CELLS[(digit-1)//3]
        if x==Q(digit,B-1):
            assert tail_code(prefix,cell)==value
            return tuple(prefix),cell
        prefix.append(cell);x=rest
    raise ValueError('rational code has nonconstant periodic tail')
def cell_at(desc,index):
    prefix,tail=desc
    return prefix[index] if index<len(prefix) else tail
def layout(control):
    sigma=Q(1,8*(len(R.CONTROLS)+1));order=[c for c in R.CONTROLS if c!='Rh']
    return ((Q(3,4),Q(1,4)) if control=='Rh' else (Q(1,8)+2*order.index(control)*sigma,Q(1,4))),sigma
def encode(control,tape,head,left_end,right_end):
    left=tuple(tape(j)for j in range(head-1,left_end-1,-1));right=tuple(tape(j)for j in range(head,right_end+1))
    lc=tail_code(left,tape(left_end-1));rc=tail_code(right,tape(right_end+1))
    lo,sigma=layout(control)
    return tuple([lo[0]+sigma*lc,lo[1]+sigma*rc,Q(1,4)])
def decode(point):
    if type(point)not in(tuple,list)or len(point)!=3 or point[2]!=Q(1,4):raise ValueError('literal checkpoint plane')
    control=None
    for c in R.CONTROLS:
        lo,sigma=layout(c)
        if lo[0]<point[0]<lo[0]+sigma and lo[1]<point[1]<lo[1]+sigma:
            if control is not None:raise ArithmeticError('overlapping control interiors')
            control=c;lc=(point[0]-lo[0])/sigma;rc=(point[1]-lo[1])/sigma
    if control is None:raise ValueError('no complete-cell control square')
    le,ri=decode_tail(lc),decode_tail(rc)
    def relative(j):return cell_at(le,-j-1)if j<0 else cell_at(ri,j)
    return control,relative,le,ri
def ready_alignment(point):
    """Recover the permanent absolute history seam, not a chosen origin alias."""
    ctl,tape,le,ri=decode(point)
    if ctl not in ('Rq','Rh'):raise ValueError('ready checkpoint required')
    if le[1][1:]!=(0,'#')or ri[1][1:]!=(0,'perp'):raise ValueError('initialized half-line tail guards')
    lo=-len(le[0])-2;hi=len(ri[0])+2
    cells=[tape(j)for j in range(lo,hi+1)]
    if any(c[1]for c in cells):raise ValueError('marks must be erased at a ready checkpoint')
    tags=[c[2]for c in cells]
    last_hash=max(j for j in range(lo,hi+1)if tape(j)[2]=='#')
    frontier=min(j for j in range(last_hash+1,hi+1)if tape(j)[2]=='perp')
    if any(tape(j)[2]!='#'for j in range(lo,last_hash+1)):raise ValueError('broken filled half-line')
    if any(tape(j)[2]not in R.INSTRUCTIONS for j in range(last_hash+1,frontier)):raise ValueError('missing ordered record')
    if any(tape(j)[2]!='perp'for j in range(frontier,hi+1)):raise ValueError('nonempty history beyond frontier')
    head=1-last_hash;n=frontier-last_hash-1
    if abs(head)>n:raise ValueError('initialized work-head displacement bound')
    return dict(control=ctl,head=head,completed_work_steps=n,ordered_history=[tape(j)[2]for j in range(last_hash+1,frontier)],last_hash_relative=last_hash,frontier_relative=frontier)
def initial(word,left_work=0,right_work=0):
    if any(a not in (0,1)for a in word):raise ValueError('literal binary work input')
    data={j:(a,0,'#'if j<2 else'perp')for j,a in enumerate(word)}
    def tape(j):return data.get(j,(left_work if j<0 else right_work,0,'#'if j<2 else'perp'))
    return data,tape
def run(word,max_steps=200,left_work=0,right_work=0):
    data,tape0=initial(word,left_work,right_work);ctl='Rq';head=0;micro=0;checkpoints=[];affine_checks=0
    def tape(j):return data.get(j,tape0(j))
    p=encode(ctl,tape,head,-3,len(word)+3);checkpoints.append(ready_alignment(p))
    while ctl!='Rh'and micro<max_steps:
        window=tuple(tape(head+j)for j in(-1,0,1));b=R.branch(ctl,window)
        if b is None:raise ArithmeticError('initialized state left admitted full table')
        nxt,e,w,row=R.step(ctl,window);old=p;oldlo,sigma=layout(ctl);newlo,_=layout(nxt)
        linear=tuple(map(Q,b['linear']));translation=tuple(map(Q,b['translation']))
        predicted=(newlo[0]+linear[0]*(old[0]-oldlo[0])+sigma*translation[0],newlo[1]+linear[1]*(old[1]-oldlo[1])+sigma*translation[1],Q(1,4))
        data.update(dict(zip([head-1,head,head+1],w)));head+=e;ctl=nxt;micro+=1
        p=encode(ctl,tape,head,min(min(data)-2,head-3),max(max(data)+2,head+3))
        assert p==predicted;affine_checks+=1
        dc,rt,le,ri=decode(p);assert dc==ctl
        for j in range(-len(le[0])-3,len(ri[0])+4):assert rt(j)==tape(head+j)
        if ctl in('Rq','Rh'):
            receipt=ready_alignment(p);assert receipt['head']==head
            assert receipt['completed_work_steps']==len(checkpoints)
            checkpoints.append(receipt)
    return dict(input=word,left_work_tail=left_work,right_work_tail=right_work,microsteps=micro,exact_branch_endpoint_checks=affine_checks,halted=ctl=='Rh',checkpoints=checkpoints,final_point=list(map(str,p)),head=head,control=ctl)
def main():
    fixtures=[]
    for length in range(0,6):
        for word in product((0,1),repeat=length):fixtures.append(run(list(word),max_steps=100))
    # Nonconstant work tails and all-zero nonhalting finite horizon are separate.
    fixtures +=[run([0,0,0,1],left_work=1,right_work=1),run([0]*8,max_steps=240)]
    hostiles=[]
    for label,p in [('wrong height',(Q(1,4),Q(1,4),Q(0))),('control seam',(Q(1,8),Q(1,4),Q(1,4)))]:
        try:decode(p);raise AssertionError('hostile accepted')
        except ValueError as e:hostiles.append(dict(label=label,rejection=str(e)))
    for label,q in [('forbidden digit',Q(2,B-1)),('nonconstant periodic tail',(Q(1,B)+Q(4,B*B))/(1-Q(1,B*B)))]:
        try:decode_tail(q);raise AssertionError('hostile accepted')
        except ValueError as e:hostiles.append(dict(label=label,rejection=str(e)))
    out=dict(schema='Theory366InitializedRationalCheckpointCodec-v1',automatic_promotions=0,fixtures=fixtures,hostiles=hostiles,total_exact_branch_endpoint_checks=sum(x['exact_branch_endpoint_checks']for x in fixtures),alphabet_size=16,base=B,source_table='actual 14592 named half-line branches',absolute_alignment='last # at absolute index1; instruction history occupies2..n+1; frontier2+n',full_tail_domain='rational streams with separately constant complete-cell tails; arbitrary infinite tails excluded',native_atlas_port=False,prescribed_force_or_numerical_fluid_observer=False,arbitrary_source_machine_compiler=False,original_poly_chain_comparison=False)
    (OUT/'checkpoint-codec-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('exact initialized codec',len(fixtures),'fixtures',out['total_exact_branch_endpoint_checks'],'branch squares; absolute alignment PASS')
if __name__=='__main__':main()
