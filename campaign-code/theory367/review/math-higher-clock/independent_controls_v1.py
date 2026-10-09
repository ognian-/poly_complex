"""Fresh receiver-local reconstruction. Writes only this review directory.

Inherited A(k,l), original native boundary/period operators and recorder table
are necessary operands; the new kernel correction, shuffle and checks below
are independently implemented. No author main() is run and no atlas is edited.
"""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from itertools import combinations, product
from math import gcd
import sys, json, hashlib, sympy as S

ROOT=Path.cwd(); OUT=Path(__file__).resolve().parent
for p in ['apoly','campaign-code/theory367/higher-history','campaign-code/theory363/work2-fold','campaign-code/theory361/work2-frontier']:
    sys.path.insert(0,str(ROOT/p))
import theory351_geometry as A
import theory352_geometry as W
import theory353_geometry as B
import theory348_integral as N
import theory349_integral as P
import theory359_work2 as Stars
import initialized_reachability_v1 as Reach
import halfline_recorder as R

def collect(chain):
    d=defaultdict(int)
    for c,v in chain:d[v]+=c
    return {v:c for v,c in d.items() if c}
def rows(d):return tuple((c,v) for v,c in d.items() if c)
def bd(chain):
    return collect((c*(-1)**j,v[:j]+v[j+1:]) for c,v in chain for j in range(len(v)))
def neg(chain):return tuple((-c,v) for c,v in chain)
def cone(chain,apex):return tuple((c,(apex,)+v) for c,v in chain)
def shift(chain):return tuple((c,tuple((u,t+1,e) for u,t,e in v)) for c,v in chain)
def factor_key(v):
    if all(a[0]==0 for a in v):return ('pole',0)
    if all(a[0]==1 for a in v):return ('pole',1)
    floor=v[0][2]//1
    return ('map',tuple((u,e,t-floor) for u,e,t in v))
def mapped_dict(chain,boundary=False):
    out=defaultdict(int)
    for c,(a,b) in chain:
        for j in range(len(a)) if boundary else [None]:
            aa=a if j is None else a[:j]+a[j+1:]
            bb=b if j is None else b[:j]+b[j+1:]
            out[(len(aa)-1,factor_key(aa),factor_key(bb))]+=c*(1 if j is None else (-1)**j)
    return {v:c for v,c in out.items() if c}
def full_map(chain,K,axis=0,reduced=None):
    result=[]
    for c,v in chain:
        if reduced:
            r,s=reduced
            a=tuple((1-u,r*e,r*K*t) for u,t,e in v)
            b=tuple((u,s*e,-s*K*t) for u,t,e in v)
        else:
            moving=tuple((u,e,(1 if axis==0 else -1)*K*t) for u,t,e in v)
            fixed=tuple((Q(0),Q(1),Q(0)) for _ in v)
            a,b=(moving,fixed) if axis==0 else (fixed,moving)
        result.append(((1 if axis==0 else -1)*c,(a,b)))
    return tuple(result)
def independent_five(k,l,m):
    K=k*l*m
    def lift(chain,offset=0):
        return tuple((c,tuple((u,(t+offset)/K,e) for u,e,t in maps[0])) for c,maps in chain)
    D=lift(A.four_filler(k*l,m,axis=0))+neg(lift(A.four_filler(k,l*m,axis=0)))+neg(lift(A.cover_push(A.four_filler(l,m,axis=0),k)))
    for j in range(m):D+=lift(A.four_filler(k,l,axis=0),j*k*l)
    boundary=bd(D);side={s:[] for s in ['p0','p1','t0','t1','other']}
    for v,c in boundary.items():
        s='p0' if all(a[0]==0 for a in v) else 'p1' if all(a[0]==1 for a in v) else 't0' if all(a[1]==0 for a in v) else 't1' if all(a[1]==1 for a in v) else 'other'
        side[s].append((c,v))
    assert not side['other'] and not collect(shift(side['t0'])+tuple(side['t1']))
    polar=[];corners=[];qs=[]
    for u,s in [(Q(0),'p0'),(Q(1),'p1')]:
        pc=tuple(side[s]); q=bd(pc)
        q0=tuple((c,v) for v,c in q.items() if all(a[1]==0 for a in v))
        q1=tuple((c,v) for v,c in q.items() if all(a[1]==1 for a in v))
        assert len(q)==len(q0)+len(q1) and not collect(shift(q0)+q1)
        assert not bd(q0) and sum(c for c,v in q0)==0
        j=cone(q0,(u,Q(0),Q(1)))
        closed=pc+neg(j)+shift(j)
        assert not bd(closed) and sum(c for c,v in closed)==0
        polar+=cone(closed,(u,Q(0),Q(1)));corners+=j;qs.append(len(q0))
    phase=tuple(side['t0'])+tuple(corners);assert not bd(phase)
    c=cone(phase,(Q(0),Q(0),Q(1)))
    E=tuple(polar)+c+neg(shift(c));assert bd(E)==boundary
    assert not mapped_dict(full_map(E,K))
    closed=D+neg(E);assert not bd(closed)
    G=cone(closed,(Q(0),Q(0),Q(1)))
    for axis,reduced in [(0,None),(1,None),(0,(2,5))]:
        actual=full_map(G,K,axis,reduced)
        assert mapped_dict(actual,True)==mapped_dict(A.triple_residual(k,l,m,axis=axis,reduced=reduced))
    # Wrong single unshifted apex can leave a nonzero full-map seam.
    wrong=cone(phase,(Q(0),Q(0),Q(1)))+neg(cone(shift(phase),(Q(0),Q(0),Q(1))))
    return G,dict(powers=[k,l,m],D=len(D),E=len(E),G=len(G),corners=qs,
                  wrong_unshifted_apex_residual=len(mapped_dict(full_map(wrong,K))),
                  complete_map_boundaries_axes_and_coprime_conic=True)

def shuffle(a,b):
    result=[]
    for c,x in a:
        for d,y in b:
            p,q=len(x)-1,len(y)-1
            for inds in combinations(range(p+q),p):
                inds=set(inds); i=j=inv=nb=0; pairs=[(x[0],y[0])]
                for pos in range(p+q):
                    if pos in inds:i+=1;inv+=nb
                    else:j+=1;nb+=1
                    pairs.append((x[i],y[j]))
                result.append((c*d*(-1)**inv,(tuple(x for x,y in pairs),tuple(y for x,y in pairs))))
    return tuple(result)
def factor_bd(a):return tuple((c*(-1)**j,x[:j]+x[j+1:]) for c,x in a for j in range(len(x)))
def shuffled_terms(terms):return tuple((c*d,x) for c,a,b in terms for d,x in shuffle(a,b))
def tensor_bd(terms):
    return tuple(v for c,a,b in terms if a and b for v in [(c,factor_bd(a),b),(c*(-1)**(len(a[0][1])-1),a,factor_bd(b))])
def tensor_dict(terms):
    result=defaultdict(int)
    for c,a,b in terms:
        for d,x in a:
            for e,y in b:result[(len(x)-1,factor_key(x),len(y)-1,factor_key(y))]+=c*d*e
    return {v:c for v,c in result.items() if c}

def laurent():
    T,Y=S.symbols('T Y');a,b=Y-1,T-1
    C=[None,S.Matrix([[a],[0],[b]]),S.Matrix([[0,a,0],[b,T,-a],[0,b,0]]),S.Matrix([[b,0,-a]])]
    D=[None,S.Matrix([[a],[b]]),S.Matrix([[-a*b/T,a*a/T],[-b*b/T,a*b/T]]),S.Matrix([[b,-a]])]
    i=[S.eye(1),S.Matrix([[1,0,0],[0,0,1]]),S.Matrix([[1,-a/T,0],[0,-b/T,1]]),S.eye(1)]
    p=[S.eye(1),S.Matrix([[1,0],[-b/T,a/T],[0,1]]),S.Matrix([[1,0],[0,0],[0,1]]),S.eye(1)]
    h=[S.zeros(1,3),S.Matrix([[0,0,0],[0,1/T,0],[0,0,0]]),S.zeros(3,1),S.zeros(1,0)]
    def zero(m):return all(S.cancel(x)==0 for x in m)
    for n in range(1,4):assert zero(C[n]*p[n-1]-p[n]*D[n]) and zero(D[n]*i[n-1]-i[n]*C[n])
    for n in range(4):
        assert zero(i[n]*p[n]-S.eye([1,2,2,1][n]))
        dh=h[n]*C[n+1] if n<3 else S.zeros([1,3,3,1][n]);hd=C[n]*h[n-1] if n else S.zeros(1)
        assert zero(S.eye([1,3,3,1][n])-p[n]*i[n]-dh-hd)
    aug=[None]+[m.subs({T:1,Y:1}) for m in C[1:]]
    ranks=[1,3,3,1]
    H=[ranks[n]-(aug[n].rank() if n else 0)-(aug[n+1].rank() if n<3 else 0) for n in range(4)]
    assert H==[1,2,2,1]
    return dict(full_Laurent_equations=True,actual_derived_augmentation=H,split_Koszul_plus_suspension=[1,3,3,1],regular_pair_argument_written=True)

def native():
    def dec(v):return {int(a):Q(c) for a,c in v}
    mixed=json.loads((ROOT/'campaign-code/theory367/higher-history/mixed-multistar-receipt-v1.json').read_text())
    counts=[];hostiles=[]
    for row in mixed['rows']:
        base,f,g,h,c=map(dec,[row['base'],row['f'],row['g'],row['h'],row['primitive_integral_dual']])
        assert all(v.denominator==1 for v in c.values()); c={a:int(v) for a,v in c.items()}
        assert not N.boundary(3,c) and gcd(*[abs(v) for v in c.values()])==1
        assert P.arithmetic_delta(2,h)==N.add((g,1),(f,-1)) and P.periods(g)==P.periods(f)
        radius=abs(P.centered(N.evaluate(f,c)))/sum(abs(v) for v in c.values())
        assert radius==N.inf_norm(g)==Q(row['global_modular_radius'])
        stars=[Stars.star(v) for v in row['roots']];cut=Q(0);nc=0
        for eps in product((-1,0,1),repeat=len(stars)):
            if not any(eps) or next(e for e in eps if e)!=1:continue
            cycle=N.add(*[(s,e) for s,e in zip(stars,eps) if e]);weight=sum(map(abs,cycle.values()))
            if weight:cut=max(cut,abs(N.evaluate(base,cycle))/weight);nc+=1
        assert cut==Q(row['all_selected_signed_subset_cuts_bound'])
        if cut<Q(row['unmodded_radius']):hostiles.append(dict(name=row['name'],lower=str(cut),optimum=row['unmodded_radius']))
        counts.append(nc)
    glob=json.loads((ROOT/'campaign-code/theory367/higher-history/global84-window-receipt-v1.json').read_text()); gr=[]
    for row in glob['rows']:
        base,g,h,j,c=map(dec,[row['base'],row['g'],row['h'],row['J'],row['actual_closed_primitive_dual']])
        assert all(v.denominator==1 for v in c.values()); c={a:int(v) for a,v in c.items()}
        assert not N.boundary(3,c) and gcd(*[abs(v) for v in c.values()])==1
        assert g==N.add((base,1),(P.arithmetic_delta(2,h),1),(j,1))
        assert all((v-P.periods(base)[k]).denominator==1 for k,v in P.periods(g).items())
        upper=N.inf_norm(g);lower=abs(P.centered(N.evaluate(base,c)))/sum(map(abs,c.values()))
        assert upper==Q(row['exact_upper']) and lower==Q(row['centered_global_lower']) and upper-lower==Q(row['exact_gap'])
        assert all(lo<=off<=hi for off,(lo,hi) in zip(row['offsets'],row['exact_window_bounds'])) and len(row['offsets'])==84
        assert not row['global_optimum_proved']
        gr.append(dict(fixture=row['fixture'],upper=str(upper),lower=str(lower),gap=str(upper-lower),all85_periods_checked=True))
    return dict(mixed_rows=len(mixed['rows']),signed_subset_hostiles=hostiles,enumerated_cuts_per_row=counts,global84=gr)

def checkpoints():
    def layout(control):
        sigma=Q(1,72);order=[c for c in R.CONTROLS if c!='Rh']
        return ((Q(3,4),Q(1,4)) if control=='Rh' else (Q(1,8)+2*order.index(control)*sigma,Q(1,4))),sigma
    def point(control,tape,head,left,right):
        def code(cells,tail):
            return sum(Q(1+3*R.NUM[c],R.B**(i+1)) for i,c in enumerate(cells))+Q(1+3*R.NUM[tail],(R.B-1)*R.B**len(cells))
        le=[tape(j) for j in range(head-1,left-1,-1)];ri=[tape(j) for j in range(head,right+1)]
        lo,sigma=layout(control)
        return (lo[0]+sigma*code(le,tape(left-1)),lo[1]+sigma*code(ri,tape(right+1)),Q(1,4))
    fixtures=[];endpoint=None
    for word,lt,rt,target in [([0]*9+[1],0,0,10),([0]*8+[1,0],1,1,9),([0,0,1,0,1,0,1,0,0],1,0,3),([0]*11,0,0,8)]:
        data={j:(a,0,'#' if j<2 else 'perp') for j,a in enumerate(word)}
        def tape(j):return data.get(j,(lt if j<0 else rt,0,'#' if j<2 else 'perp'))
        head=0;ctl='Rq';left=-4;right=len(word)+4;initial=point(ctl,tape,head,left,right);n=mic=0;p=initial
        while n<target and ctl!='Rh':
            start=mic
            while True:
                window=tuple(tape(head+j) for j in [-1,0,1]);nxt,e,changed,_=R.step(ctl,window);branch=R.branch(ctl,window)
                lo,sigma=layout(ctl);nlo,_=layout(nxt);sx,sy=map(Q,branch['linear']);tx,ty=map(Q,branch['translation'])
                predicted=(nlo[0]+sx*(p[0]-lo[0])+sigma*tx,nlo[1]+sy*(p[1]-lo[1])+sigma*ty,Q(1,4))
                data.update(zip([head-1,head,head+1],changed));head+=e;ctl=nxt
                right=max(right,head+3);left=min(left,head-3);p=point(ctl,tape,head,left,right);assert p==predicted;mic+=1
                if ctl in ['Rq','Rh']:break
            assert mic-start==2*n+7-2*head;n+=1
            got=Reach.certify(p,initial);assert got['work_steps']==n and got['microsteps']==mic and got['head']==head
        fixtures.append(dict(input=word,left_tail=lt,right_tail=rt,ready_steps=n,microsteps=mic,all_prefixes_reconstructed=True))
        endpoint=p
    stopped=[]
    for label,kwargs in [('work',{'max_work_steps':1}),('micro',{'max_microsteps':3})]:
        try:Reach.certify(endpoint,**kwargs)
        except Reach.BudgetStop:stopped.append(label)
        else:raise AssertionError('budget not enforced')
    lo,sigma=layout('Rq');periodic=(Q(1,R.B)+Q(4,R.B**2))/(1-Q(1,R.B**2))
    try:Reach.bounded_point_guard((lo[0]+sigma*periodic,lo[1]+sigma*Q(1,48),Q(1,4)))
    except ValueError as e:periodic_rejection=str(e)
    else:raise AssertionError('periodic hostile accepted')
    # Bool budget acceptance confirms the contract must validate caller budgets.
    data=lambda j:(0,0,'#' if j<2 else 'perp');init=point('Rq',data,0,-4,4)
    bool_budget_accepted=Reach.certify(init,max_work_steps=True,max_microsteps=True)['status']=='certified-reachable'
    return dict(fixtures=fixtures,budget_stops=stopped,nonconstant_periodic_rejection=periodic_rejection,
                bool_budget_accepted_by_mathematical_function=bool_budget_accepted,foreign_parser_runtime_guard_required=True)

def main():
    out=dict(schema='Theory367IndependentHigherClockControls-v1',automatic_promotions=0)
    five=[]
    for triple in [(4,2,3),(3,4,2),(2,4,5),(1,4,3),(4,1,3),(4,3,1)]:
        _,row=independent_five(*triple);five.append(row)
    assert any(row['wrong_unshifted_apex_residual'] for row in five)
    out['independent_new_power_kernel_corrections']=five
    # Full nonlinear test maps have deliberately varying radial exponents.
    shuffle_rows=[]
    for p,q in [(5,2),(2,5),(4,3),(3,4)]:
        x=tuple((Q(i,p),Q(i+1),Q(2*i,p+1)) for i in range(p+1))
        y=tuple((Q(q-i,q),Q(i+2),Q(-i,q+2)) for i in range(q+1))
        terms=((3,((1,x),),((-2,y),)),)
        lhs=mapped_dict(shuffled_terms(terms),True);rhs=mapped_dict(shuffled_terms(tensor_bd(terms)))
        assert lhs==rhs
        wrong=tensor_bd(terms)
        wrong=tuple(((-c if j==1 else c),a,b) for j,(c,a,b) in enumerate(wrong))
        assert lhs!=mapped_dict(shuffled_terms(wrong))
        shuffle_rows.append(dict(dimensions=[p,q],all_shuffles=len(shuffled_terms(terms)),whole_maps=True,wrong_Koszul_sign_rejected=True))
    out['independent_shuffle_signs']=shuffle_rows
    # New actual receiver fixture: only one ruling triple has nonzero Z4.
    f,g,h=[2,1],[2,1],[3,1]
    G,row=independent_five(3,2,2);moving=tuple((c,maps[0]) for c,maps in full_map(G,12))
    sphere=W.sphere_cycle();_,H=B.reduction_terms(f,g,h)
    terms=((1,moving,sphere),)+H
    assert tensor_dict(tensor_bd(terms))==tensor_dict(B.associativity_terms(f,g,h))
    out['new_actual_seven_tensor_fixture']=dict(powers=f,after=g,third=h,expanded_count=B.expanded_count(terms),full_tensor_boundary=True,original_Work2_C4_added=0)
    out['Laurent']=laurent();out['native_Work2']=native();out['initialized_reachability']=checkpoints()
    (OUT/'independent-controls-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:(v if k not in ['native_Work2','initialized_reachability'] else {a:b for a,b in v.items() if a not in ['fixtures','enumerated_cuts_per_row']}) for k,v in out.items()},indent=2))
if __name__=='__main__':main()
