"""Advisory changed-signed/unbalanced native Work2 constructors, no optimizer."""
from pathlib import Path
from fractions import Fraction as Q
import json
import theory348_integral as n
import theory349_integral as p
import theory359_work2 as w
import theory360_group_higher as old
OUT=Path(__file__).resolve().parent
B0,B1,L,R=old.stars()
def dec(rows,degree):return w.decode_derived(degree,rows)
def enc(x):return w.old_flow.encode(x)
def exact_coefficient(v):
    if type(v) not in (int,Q,str):raise ValueError('literal exact integer/rational coefficient; no bool/float')
    q=Q(v)
    if type(v) is str and str(q)!=v:raise ValueError('canonical exact rational string')
    if max(abs(q.numerator).bit_length(),q.denominator.bit_length())>256:raise ValueError('exact ingress coefficient bound256bits')
    return q

def full_input(base,dense=True):
    h0={a:Q((a*19)%37-18,61) for a in range(486) if (a*19)%37!=18} if dense else {}
    j0={a:(a*13)%17-8 for a in range(324) if (a*13)%17!=8} if dense else {}
    f=n.add((base,1),(p.arithmetic_delta(2,h0),1),(j0,1))
    return f,h0,j0

def exact_finish(base,g,hpart,lower_cycle,f=None,h0=None,j0=None):
    if any(x is None for x in (f,h0,j0)) and not all(x is None for x in (f,h0,j0)):raise ValueError('supply the complete actualf,h0,J0 triple')
    if f is None:f,h0,j0=full_input(base)
    n.chain_guard(3,f,integral=False);n.chain_guard(2,h0,integral=False);n.chain_guard(3,j0,integral=True)
    if f!=n.add((base,1),(p.arithmetic_delta(2,h0),1),(j0,1)):raise ValueError('actual all324 supplied input identity')
    h=n.add((hpart,1),(h0,-1));integer={a:-v for a,v in j0.items()}
    if g!=n.add((f,1),(p.arithmetic_delta(2,h),1),(integer,1)):raise ArithmeticError('all324 exact correction equations')
    before,after=p.periods(f),p.periods(g)
    if any((after[k]-before[k]).denominator!=1 for k in before):raise ArithmeticError('all85 period equations')
    if n.boundary(3,lower_cycle):raise ArithmeticError('closed integral native dual')
    weight=sum(abs(v) for v in lower_cycle.values());period=n.evaluate(f,lower_cycle)
    lower=abs(p.centered(period))/weight
    if lower!=n.inf_norm(g):raise ArithmeticError('global modular lower does not attain upper')
    return dict(schema='Theory361ChangedWork2Construction-v1',automatic_promotions=0,authority='advisory exact scoped construction plus written cone proof; root adjudication required',f=enc(f),h0=enc(h0),J0=enc(j0),g=enc(g),h=enc(h),J=enc(integer),lower_cycle=enc(lower_cycle),input_cycle_period=str(period),centered_cycle_period=str(p.centered(period)),cycle_l1=weight,exact_global_modular_optimum=str(lower),all324literal_equations=True,primitive_dimension=486,all85periods_retained=True,retained_four_cells=0,arbitrary84_optimum_supplied=False,polynomial_all_degree_claim=False)

def mixed_cone(left,right,f=None,h0=None,j0=None):
    if type(left) is not dict or type(right) is not dict or any(type(a) is not int for a in list(left)+list(right)):raise ValueError('literal actual outer-face amplitude maps')
    left={a:exact_coefficient(v) for a,v in left.items()};right={a:exact_coefficient(v) for a,v in right.items()}
    if set(left)!=set(L) or set(right)!=set(R) or any(v<=0 for v in list(left.values())+list(right.values())):raise ValueError('actual14positive amplitudes before sign reversal')
    total=sum(left.values(),Q(0))
    if sum(right.values(),Q(0))!=total or not 0<total<=Q(1,2) or left[0]!=right[8]:raise ValueError('mixedcone total/common-sink guards')
    certs={tuple(int(t) for t in row['name'].split('-')[-2:]):row for row in json.loads((OUT/'mixed-pair-certificates.json').read_text())}
    aa=dict(left);bb=dict(right);coupling=[(0,8,aa.pop(0))];bb.pop(8)
    for i in sorted(aa):
        for j in sorted(bb):
            t=min(aa[i],bb[j])
            if t:coupling.append((i,j,t));aa[i]-=t;bb[j]-=t
    if any(aa.values()) or any(bb.values()):raise ArithmeticError('6x6 residual coupling')
    gs=[];hs=[]
    for i,j,t in coupling:
        row=certs[(i,j)];g=dec(row['g'],3);h=dec(row['h'],2);base={i:B0[i],j:-B1[j]}
        if row['exact_upper']!='1/8' or p.arithmetic_delta(2,h)!=n.add((g,1),(base,-1)) or p.periods(g)!=p.periods(base):raise ArithmeticError('exact37 mixed atom inventory')
        if any(g.get(a,0)!=c*Q(1,8) for a,c in B0.items()):raise ArithmeticError('positive star0 saturation')
        if any(g.get(a,0)!=-c*Q(1,8) for a,c in B1.items()):raise ArithmeticError('negative star1 saturation')
        gs.append((g,t));hs.append((h,t))
    base=n.add(({a:B0[a]*t for a,t in left.items()},1),({a:-B1[a]*t for a,t in right.items()},1))
    out=exact_finish(base,n.add(*gs),n.add(*hs),B0,f,h0,j0)
    out.update(family='balanced-opposite-sign-common-sink',left=enc(left),right=enc(right),total=str(total),phase_parameter_rank=12,coupling=[[i,j,str(t)] for i,j,t in coupling],retained_choices='noncanonical residual6x6transport and finite primitives')
    return out

def uniform_cone(A,B,f=None,h0=None,j0=None):
    A=exact_coefficient(A);B=exact_coefficient(B)
    if not A>0 or B==0 or max(A,abs(B))>Q(1,2) or (B>0 and A+B>Q(1,2)):raise ValueError('uniform amplitude/centered dual guards')
    cert={r['name']:r for r in json.loads((OUT/'uniform-boundary-certificates-v2.json').read_text())}
    if B<0:
        if -B<=A:terms=[('A1B0',A+B),('A1Bm1',-B)];cycle=B0
        else:terms=[('A1Bm1',A),('A0B1',-B-A)];cycle={a:-c for a,c in B1.items()}
    elif B<=Q(3,4)*A:terms=[('A1B0',A-Q(4,3)*B),('A1B3q4',Q(4,3)*B)];cycle=B0
    elif A<=Q(3,4)*B:terms=[('A0B1',B-Q(4,3)*A),('A3q4B1',Q(4,3)*A)];cycle=B1
    else:
        terms=[('A1B3q4',Q(16,7)*(A-Q(3,4)*B)),('A3q4B1',Q(16,7)*(B-Q(3,4)*A))];cycle=n.add((B0,1),(B1,1))
    gs=[];hs=[]
    for name,t in terms:
        row=cert[name];g=dec(row['g'],3);h=dec(row['h'],2)
        # Negative B-only ray carries the opposite sign.
        if B<0 and name=='A0B1':t=-t
        gs.append((g,t));hs.append((h,t))
    base=n.add(({a:B0[a]*A/Q(7) for a in L},1),({a:B1[a]*B/Q(7) for a in R},1))
    out=exact_finish(base,n.add(*gs),n.add(*hs),cycle,f,h0,j0)
    expected=max(A/Q(8),B/Q(8),(A+B)/Q(14)) if B>0 else max(A,-B)/Q(8)
    if Q(out['exact_global_modular_optimum'])!=expected:raise ArithmeticError('derived piecewise expression')
    out.update(family='uniform-unbalanced-and-opposite-sign',A=str(A),B=str(B),phase_parameter_rank=2,formula='max(A/8,B/8,(A+B)/14) for B>0; max(A,-B)/8 for B<0',boundary_decomposition=[[name,str(t)] for name,t in terms])
    return out

def check_all():
    results=[]
    for A,B in [(Q(1,10),Q(1,40)),(Q(1,10),Q(1,8)),(Q(1,20),Q(1,5)),(Q(1,10),Q(-1,10)),(Q(1,10),Q(-1,5))]:results.append(uniform_cone(A,B))
    left={a:Q(i+1,200) for i,a in enumerate(L)};right={a:Q(7-i,200) for i,a in enumerate(R)}
    # Common face0 has1/200 and face8 has4/200; choose genuine dense unequal leaves withequal special face.
    right[8]=left[0];right[115]+=Q(3,200)
    results.append(mixed_cone(left,right))
    negatives=[]
    for label,fn in [('mixedsinkmismatch',lambda:mixed_cone(left,{**right,8:right[8]+Q(1,200),115:right[115]-Q(1,200)})),('positivewrapguard',lambda:uniform_cone(Q(2,5),Q(2,5))),('denseinputtamper',lambda:uniform_cone(Q(1,10),Q(1,40),f={0:Q(1)},h0={},j0={})),('floatparameter',lambda:uniform_cone(0.1,Q(1,40))),('boolparameter',lambda:uniform_cone(True,Q(1,40))),('incompletetriple',lambda:uniform_cone(Q(1,10),Q(1,40),f={0:Q(1)}))]:
        try:fn();raise AssertionError('hostile accepted')
        except ValueError as e:negatives.append(dict(label=label,rejected=str(e)))
    for i,r in enumerate(results):(OUT/('native-changed-construction-'+str(i)+'.json')).write_text(json.dumps(r,indent=2)+'\n')
    (OUT/'exact-cone-checks.json').write_text(json.dumps(dict(automatic_promotions=0,fixtures=[dict(family=r['family'],optimum=r['exact_global_modular_optimum'],phase_rank=r['phase_parameter_rank']) for r in results],hostiles=negatives),indent=2)+'\n')
    print('exactcones',[(r['family'],r['exact_global_modular_optimum']) for r in results])

if __name__=='__main__':check_all()
