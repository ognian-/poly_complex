"""Fresh review: independent cell formulas; no constructor/LP/source mutation."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
from copy import deepcopy
from math import ceil, floor
import json, gzip, hashlib, datetime, random

ROOT=Path('/home/ogi-agent/github/poly_complex')
INPUT=ROOT/'campaign-code/theory374/integral-history'
OUT=Path(__file__).resolve().parent
def read(p):
    b=Path(p).read_bytes()
    return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(n,x):(OUT/n).write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
def clean(d):return {a:n for a,n in d.items() if n}
V=list(product(range(3),repeat=4));VI={v:i for i,v in enumerate(V)}
SETS=[list(combinations(range(4),k)) for k in range(5)]
ZERO=(0,0,0,0)
def addr(v,I):return VI[tuple(v)]*len(SETS[len(I)])+SETS[len(I)].index(tuple(I))
def decode(k,a):v,i=divmod(a,len(SETS[k]));return V[v],SETS[k][i]
def differential(k,c,laurent=True):
    out=defaultdict(int)
    for (a,e),n in c.items():
        v,I=decode(k,a)
        for j,i in enumerate(I):
            J=I[:j]+I[j+1:];w=list(v);w[i]=(w[i]+1)%3
            ee=tuple(e[z]+int(z==i and v[i]==2) for z in range(4)) if laurent else ZERO
            out[addr(w,J),ee]+=n*(-1)**j;out[addr(v,J),e]-=n*(-1)**j
    return clean(out)
def finite_d(k,c):return {a:n for (a,e),n in differential(k,{(a,ZERO):n for a,n in c.items()},False).items()}
def delta(k,h):
    return clean({a:sum(h.get(b,0)*n for b,n in finite_d(k+1,{a:1}).items()) for a in range(81*len(SETS[k+1]))})
def koszul(c):
    out=defaultdict(int)
    for (I,e),n in c.items():
        for j,i in enumerate(I):
            J=I[:j]+I[j+1:];ee=tuple(e[z]+int(z==i) for z in range(4))
            out[J,ee]+=n*(-1)**j;out[J,e]-=n*(-1)**j
    return clean(out)
def q(I):
    return {(addr(tuple(dict(zip(I,x)).get(z,0) for z in range(4)),I),ZERO):1 for x in product(range(3),repeat=len(I))}
def qmap(c):
    out=defaultdict(int)
    for (I,e),n in c.items():
        for (a,f),m in q(I).items():out[a,tuple(e[z]+f[z] for z in range(4))]+=n*m
    return clean(out)
def pmap(k,c):
    out=defaultdict(int)
    for (a,e),n in c.items():
        v,I=decode(k,a)
        if all(v[i]==2 for i in I):out[I,e]+=n
    return clean(out)
def dec(rows,N):
    out={};last=-1
    for a,n in rows:
        assert type(a)is int and last<a<N
        n=F(n);assert n;out[a]=n;last=a
    return out
def trans(k,c,g):
    return {addr(tuple((v[i]+g[i])%3 for i in range(4)),I):n for a,n in c.items() for v,I in [decode(k,a)]}
CYC=[finite_d(4,{a:1}) for a in range(81)]+[{a:1 for a,e in q(I)} for I in SETS[3]]
def periods(c):return [sum(c.get(a,0)*n for a,n in z.items()) for z in CYC]
def check_higher(x):
    for r in x['q0_through_q4']:
        I=tuple(r['axes']);actual={(a,tuple(e)):n for a,e,n in r['terms']}
        assert actual==q(I)
        if I:assert differential(len(I),actual)==qmap(koszul({(I,ZERO):1}))
        assert pmap(len(I),actual)=={(I,ZERO):1}
    ns=0
    for k in range(1,5):
        for a in range(81*len(SETS[k])):
            c={(a,ZERO):1};assert pmap(k-1,differential(k,c))==koszul(pmap(k,c));ns+=1
    top=q((0,1,2,3));seams=differential(4,top)
    assert [[a,list(e),n]for(a,e),n in sorted(seams.items())]==x['allones_zero_downstairs_periods_nonzero_Laurent_seams']
    assert len(seams)==216 and not finite_d(4,{a:n for(a,e),n in top.items()})
    assert x['extension']['coinvariant_representative']==[1]*81
    c=x['cochain'];f=dec(c['invariant_rational_f'],324);J=dec(c['integral_J'],324);h=dec(c['full486_primitive'],486)
    assert f=={addr(v,(0,1,2)):F(1,27)for v in V}
    assert J=={addr(v,(0,1,2)):F(1)for v in V if v[:3]==(2,2,2)}
    assert delta(2,h)==clean({a:f.get(a,0)-J.get(a,0)for a in range(324)})
    assert periods(f)==periods(J)==[0]*81+[1,0,0,0]
    assert {tuple(r['translation'])for r in c['orbit']}==set(V)
    mean=defaultdict(F)
    for r in c['orbit']:
        g=tuple(r['translation']);jg=dec(r['integral_J'],324);hg=dec(r['primitive'],486)
        assert jg==trans(3,J,g) and hg==trans(2,h,g)
        assert trans(3,f,g)==f and delta(2,hg)==clean({a:f.get(a,0)-jg.get(a,0)for a in range(324)})
        assert periods(jg)==[0]*81+[1,0,0,0]
        for a,n in jg.items():mean[a]+=n/81
    assert clean(mean)==f and len({canon(r['integral_J'])for r in c['orbit']})==27
    return dict(q_squares=15,p_squares=ns,pq_squares=16,laurent_seam_terms=216,Ext4_vector='primitive all81ones',primitive_support=len(h),orbit=81,distinct=27)
def check_work2(row):
    f=dec(row['input_f'],324);w=list(map(F,row['weights']));assert len(w)==324 and min(w)>0
    pp=periods(f);assert list(map(str,pp))==row['periods']
    U=F(row['initial_upper_bound']);norms=[sum(abs(n)*w[a]for a,n in c.items())for c in CYC]
    boxes=[list(range(ceil(x-U*n),floor(x+U*n)+1))for x,n in zip(pp,norms)]
    assert boxes==row['integer_boxes']
    solved={}
    for b in row['solved_sectors']:
        n=b['integer_periods'];assert len(n)==85 and all(type(t)is int for t in n) and sum(n[:81])==0
        r=dec(b['primal'],324);y=list(map(F,b['dual']));assert len(y)==85
        rhs=[x-k for x,k in zip(pp,n)];assert periods(r)==rhs
        cy=defaultdict(F)
        for c,t in zip(CYC,y):
            for a,z in c.items():cy[a]+=t*z
        rad=max(abs(r.get(i,0))/w[i]for i in range(324))
        assert sum(abs(z)*w[a]for a,z in clean(cy).items())<=1
        assert sum(t*z for t,z in zip(rhs,y))==rad==F(b['radius'])
        assert tuple(n)not in solved;solved[tuple(n)]=rad
    final=F(row['feasible_radius']);n=row['selected_integer_periods'];J=dec(row['integral_J'],324);h=dec(row['full486_primitive'],486);r=dec(row['full324_residual'],324)
    assert all(z.denominator==1 for z in J.values()) and periods(J)==n
    dh=delta(2,h);assert clean({a:f.get(a,0)-J.get(a,0)-dh.get(a,0)for a in range(324)})==r
    assert max(abs(r.get(i,0))/w[i]for i in range(324))==final
    cuts={}
    for c in row['cut_families']:
        y=list(map(F,c['dual_period_coefficients']));assert len(y)==85
        cy=defaultdict(F)
        for z,t in zip(CYC,y):
            for a,nc in z.items():cy[a]+=t*nc
        cy=clean(cy);norm=sum(abs(z)*w[a]for a,z in cy.items())
        assert cy==dec(c['closed_native_cycle'],324) and str(norm)==c['weighted_cycle_norm'] and not finite_d(3,cy)
        cuts[c['name']]=(y,norm)
    pruned=set()
    for pr in row['cut_pruned_sectors']:
        nn=pr['integer_periods'];c=pr['exact_cut'];y,norm=cuts[c['cut']]
        val=abs(sum(t*(x-k)for t,x,k in zip(y,pp,nn)));inc=F(c['incumbent'])
        assert str(val)==c['value'] and str(norm)==c['norm'] and val>norm*inc and inc>=final
        assert tuple(nn)not in solved and tuple(nn)not in pruned;pruned.add(tuple(nn))
    if row['all_sectors_exhausted']:
        assert row['status']=='EXACT_GLOBAL_OPTIMUM' and all(len(b)==1 for b in boxes[:81])
        universe={tuple([b[0]for b in boxes[:81]]+list(t))for t in product(*boxes[81:])}
        assert set(solved)|pruned==universe and final==min(solved.values())
    else:assert row['status']!='EXACT_GLOBAL_OPTIMUM'
    return dict(input_tag=row['input_tag'],sectors=len(solved),cut_prunes=len(pruned),global_optimum=row['all_sectors_exhausted'],radius=str(final),primitive_support=len(h),all324equations=True,all85periods=True)
def check_state(x,higher):
    assert x['epsilon']=='1/4' and x['face_probability_mass']=='1/324' and x['normalization']==108
    c=higher['cochain'];J=dec(c['integral_J'],324);f=dec(c['invariant_rational_f'],324)
    atoms=[]
    for r in x['atoms']:
        g=tuple(r['translation']);j=trans(3,J,g);rho={a:F(3,4)+27*j.get(a,0)for a in range(324)}
        assert sum(rho.values())/324==1 and min(rho.values())==F(3,4)
        assert r['positive_density_nonconstant_addresses']==[[a,str(rho[a])]for a in sorted(j)]
        assert r['background_density']=='3/4' and r['normalized_trace']=='1' and r['lower_bound']=='3/4'
        assert periods(rho)==[0]*81+[F(189,4),F(81,4),F(81,4),F(81,4)]
        atoms.append(canon([[a,str(n)]for a,n in rho.items()]))
    assert len(atoms)==81 and len(set(atoms))==27
    mean={a:F(3,4)+27*f.get(a,0)for a in range(324)}
    assert sorted(set(map(str,mean.values())))==['3/4','7/4']
    assert F(111,4)-F(3,4)==27
    return dict(normalization=108,epsilon='1/4',compact_periods=['189/4','81/4','81/4','81/4'],puncture_periods_zero=81,distinct_densities=27,seam_jump=27,normal_fullB_maps='conditional on separately reviewed analytic producer')
def hostile(label,x,mut,checker):
    y=deepcopy(x);mut(y)
    try:checker(y)
    except (AssertionError,ValueError,KeyError):return dict(label=label,rejected=True)
    raise RuntimeError('Hostile accepted: '+label)
def main():
    higher=read(INPUT/'higher-extension-and-integral-selector-receipt-v1.json')
    hr=check_higher(higher);rows=read(INPUT/'new-work2-receipt-v1.json')['rows'];wr=[check_work2(r)for r in rows]
    state=read(INPUT/'finite-orbit-normal-face-state-receipt-v1.json');sr=check_state(state,higher)
    hostiles=[hostile('q_top_wrong_sign',higher,lambda y:y['q0_through_q4'][-1]['terms'][0].__setitem__(2,-1),check_higher),hostile('erase_Ext4',higher,lambda y:y['extension'].update(coinvariant_representative=[0]*81),check_higher),hostile('wrong_primitive',higher,lambda y:y['cochain']['full486_primitive'][0].__setitem__(1,'1'),check_higher),hostile('rational_mean_as_integer_output',higher,lambda y:y['cochain'].update(integral_J=y['cochain']['invariant_rational_f']),check_higher),hostile('wrong_orbit_translation_binding',higher,lambda y:y['cochain']['orbit'][0].update(translation=[1,0,0,0]),check_higher)]
    for i,r in enumerate(rows):
        if r['solved_sectors']:hostiles.append(hostile('wrong_dual.'+str(i),r,lambda y:y['solved_sectors'][0].update(dual=['0']*85),check_work2))
        hostiles.append(hostile('wrong_work2_primitive.'+str(i),r,lambda y:y['full486_primitive'][0].__setitem__(1,'7'),check_work2))
        if not r['all_sectors_exhausted']:hostiles.append(hostile('false_global_promotion.'+str(i),r,lambda y:y.update(status='EXACT_GLOBAL_OPTIMUM'),check_work2))
    hostiles.append(hostile('omit_probability_normalization',state,lambda y:y.update(normalization=1),lambda y:check_state(y,higher)))
    save('exact-receipt-v1.json',dict(schema='Theory374FreshIntegralSkepticalExactReview-v1',status='PASS',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),higher=hr,work2=wr,state=sr,hostiles=hostiles,independent_native_formulas=True,no_constructor_or_LP_or_Sage=True,automatic_promotions=0))
    print(json.dumps(dict(status='PASS',higher=hr,work2=wr,hostiles=len(hostiles))))
if __name__=='__main__':main()
