"""Independent formula reconstruction: no constructor, optimization or Sage."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations,product
from collections import defaultdict
from copy import deepcopy
import json,sys
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
V=list(product(range(3),repeat=4));sets=[list(combinations(range(4),k))for k in range(5)];zero=(0,0,0,0)
def address(v,I):return V.index(v)*len(sets[len(I)])+sets[len(I)].index(I)
def decode(k,a):v,i=divmod(a,len(sets[k]));return V[v],sets[k][i]
def clean(d):return {a:n for a,n in d.items()if n}
def boundary(k,c):
    d=defaultdict(int)
    for (a,e),n in c.items():
        v,I=decode(k,a)
        for j,i in enumerate(I):
            J=I[:j]+I[j+1:];w=tuple((x+int(z==i))%3 for z,x in enumerate(v));f=tuple(e[z]+int(z==i and v[i]==2)for z in range(4))
            d[address(w,J),f]+=n*(-1)**j;d[address(v,J),e]-=n*(-1)**j
    return clean(d)
def finite_boundary(k,a):
    d=defaultdict(int)
    for (b,e),n in boundary(k,{(a,zero):1}).items():d[b]+=n
    return clean(d)
def delta(k,h):
    return {a:n for a in range(81*len(sets[k+1]))if(n:=sum(h.get(b,0)*m for b,m in finite_boundary(k+1,a).items()))}
def dcochain(rows):return {a:Q(n)for a,n in rows}
def check_higher(x):
    q={tuple(r['axes']):{(a,tuple(e)):n for a,e,n in r['terms']}for r in x['q0_through_q4']}
    for I,c in q.items():
        expected={(address(tuple(dict(zip(I,vs)).get(i,0)for i in range(4)),I),zero):1 for vs in product(range(3),repeat=len(I))}
        if c!=expected:raise ValueError('Fullsignedsubdivisionbinding')
        if I:
            d=defaultdict(int)
            for j,i in enumerate(I):
                for (a,e),n in q[I[:j]+I[j+1:]].items():
                    f=tuple(e[z]+int(z==i)for z in range(4));d[a,f]+=n*(-1)**j;d[a,e]-=n*(-1)**j
            if boundary(len(I),c)!=clean(d):raise ValueError('SignedLaurentcomparison')
    top=q[0,1,2,3];seams=boundary(4,top)
    if [[a,list(e),n]for(a,e),n in sorted(seams.items())]!=x['allones_zero_downstairs_periods_nonzero_Laurent_seams']:raise ValueError('Actual216Laurentseams')
    if x['extension']['coinvariant_representative']!=[1]*81:raise ValueError('ActualnonzeroExtrepresentative')
    c=x['cochain'];f=dcochain(c['invariant_rational_f']);j=dcochain(c['integral_J']);h=dcochain(c['full486_primitive'])
    if delta(2,h)!=clean({a:f.get(a,0)-j.get(a,0)for a in range(324)}):raise ValueError('Full324primitiveequations')
    cyc=[finite_boundary(4,a)for a in range(81)]+[{address(tuple(dict(zip(I,vs)).get(i,0)for i in range(4)),I):1 for vs in product(range(3),repeat=3)}for I in sets[3]]
    expected=[0]*81+[1,0,0,0]
    for r in(c['invariant_rational_f'],c['integral_J']):
        v=dcochain(r)
        if[sum(v.get(a,0)*n for a,n in z.items())for z in cyc]!=expected:raise ValueError('Full85periods')
    if any(n.denominator!=1 for n in j.values()):raise ValueError('Integeroutput')
    mean=defaultdict(Q)
    for r in c['orbit']:
        jj=dcochain(r['integral_J']);hh=dcochain(r['primitive'])
        if delta(2,hh)!=clean({a:f.get(a,0)-jj.get(a,0)for a in range(324)}):raise ValueError('Translatedprimitive')
        if[sum(jj.get(a,0)*n for a,n in z.items())for z in cyc]!=expected:raise ValueError('Translated85periods')
        for a,n in jj.items():mean[a]+=n/81
    if clean(mean)!=f:raise ValueError('Exactorbitaverage')
    if len({json.dumps(r['integral_J'])for r in c['orbit']})!=27:raise ValueError('Distinctorbit27')
    return dict(status='PASS',all15signedq_squares=True,all324primitive_equations=True,all85periods=True,all81translated_equations=True,distinct_integer_orbit=27,Ext4_coinvariant=[1]*81)
x=json.loads((O/'higher-extension-and-integral-selector-receipt-v1.json').read_bytes());higher=check_higher(x);hostiles=[]
for name,mut in [('flipKoszulorientation',lambda y:y['q0_through_q4'][-1]['terms'][0].__setitem__(2,-1)),('erasehigherclass',lambda y:y['extension'].update(coinvariant_representative=[0]*81)),('alterprimitive',lambda y:y['cochain']['full486_primitive'][0].__setitem__(1,'1')),('replaceintegerbyaverage',lambda y:y['cochain'].update(integral_J=y['cochain']['invariant_rational_f']))]:
    y=deepcopy(x);mut(y)
    try:check_higher(y)
    except(ValueError,AssertionError)as e:hostiles.append(dict(name=name,rejected=True,reason=str(e)))
    else:raise AssertionError('Hostileaccepted')
# The prior independent checker is itself an input; use its check definition on
# changed certificates, without executing or replaying its prior pilot receipt.
old=R/'campaign-code/theory373/integral-history/check_new_work2_v1.py';ns={'__file__':str(old)}
exec(compile(old.read_text().split('receipt=json.loads')[0],str(old),'exec'),ns)
new=json.loads((O/'new-work2-receipt-v1.json').read_bytes());checks=[ns['check'](r)for r in new['rows']]
for i,r in enumerate(new['rows']):
    if not r['all_sectors_exhausted']:
        y=deepcopy(r);y.update(status='EXACT_GLOBAL_OPTIMUM')
        try:ns['check'](y)
        except ValueError as e:hostiles.append(dict(name='falsepartialpromotion.'+str(i),rejected=True,reason=str(e)))
        else:raise AssertionError('Cutoffpromotionaccepted')
out=dict(schema='Theory374IndependentFormulaCertificates-v1',status='PASS',higher=higher,changed_work2=checks,hostiles=hostiles,no_constructor_or_LP_or_Sage=True,prior_checker_used_on_changed_inputs_only=True,automatic_promotions=0)
(O/'independent-reconstruction-receipt-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(out))
