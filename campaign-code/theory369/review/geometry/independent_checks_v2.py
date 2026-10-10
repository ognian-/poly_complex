"""Independent receiver checks: no imports from the geometry constructor code."""
from fractions import Fraction as Q
from pathlib import Path
import itertools, json, re, hashlib, datetime

HERE=Path(__file__).parent
G=Path('campaign-code/theory369/geometry')
def pin(p):
    b=Path(p).read_bytes()
    return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def mul(a,b):
    c={}
    for x,v in a.items():
        for y,w in b.items():
            z=tuple(i+j for i,j in zip(x,y));c[z]=c.get(z,0)+v*w
    return {x:v for x,v in c.items() if v}
def plus(a,b):
    c=dict(a)
    for x,v in b.items():c[x]=c.get(x,0)+v
    return {x:v for x,v in c.items() if v}
def scale(a,v):return {x:v*w for x,w in a.items() if v*w}
def rank(a,p=None):
    a=[[x%p if p else Q(x) for x in r]for r in a];r=0
    for c in range(len(a[0])):
        k=next((i for i in range(r,len(a))if a[i][c]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r];v=pow(a[r][c],-1,p)if p else 1/a[r][c]
        a[r]=[(x*v)%p if p else x*v for x in a[r]]
        for i in range(len(a)):
            if i==r:continue
            v=a[i][c];a[i]=[(x-v*y)%p if p else x-v*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

# Different literal parser: signed monomial strings, not constructor AST code.
src=Path('theory329-scroll-receiver.json');literal=json.loads(src.read_text())['integral_cubic']
terms=[]
for raw in re.findall(r'[+-]?\s*[^+-]+',literal):
    raw=raw.replace(' ','');sgn=-1 if raw.startswith('-')else 1
    raw=raw.lstrip('+-');coef=sgn;ex=[0]*6
    for token in raw.split('*'):
        if token.startswith('x'):
            name,*power=token.split('^');ex[int(name[1:])]+=int(power[0])if power else 1
        else:coef*=int(token)
    assert sum(ex)==3;terms.append((ex,coef))
assert len(terms)==32
zero3=(0,0,0)
def lin(v):return {tuple(int(i==j)for i in range(3)):v[j]for j in range(3)if v[j]}
def restriction(rows,mod=None):
    cols=[lin(v)for v in zip(*rows)];out={}
    for ex,c in terms:
        t={zero3:c}
        for j,n in enumerate(ex):
            for _ in range(n):t=mul(t,cols[j])
        out=plus(out,t)
    return {x:v%mod for x,v in out.items()if v%mod}if mod else out

# Full canonical RREF traversal reconstructed independently; product coefficients
# are cached by the unordered tuple of three linear forms, not by point values.
author_inventory=json.loads((G/'finite329-allplanes-receipt-v1.json').read_text())
inventory=[]
for p in (2,3):
    linear=list(itertools.product(range(p),repeat=3));cache={}
    for vs in itertools.combinations_with_replacement(linear,3):
        t={zero3:1}
        for v in vs:t=mul(t,lin(v))
        cache[vs]={x:v%p for x,v in t.items()if v%p}
    got=[];count=0
    for piv in itertools.combinations(range(6),3):
        free=[(i,j)for j in range(6)if j not in piv for i in range(3)if j>piv[i]]
        for vals in itertools.product(range(p),repeat=len(free)):
            rows=[[int(j==piv[i])for j in range(6)]for i in range(3)]
            for (i,j),v in zip(free,vals):rows[i][j]=v
            cols=list(zip(*rows));out={}
            for ex,c in terms:
                vs=tuple(sorted(cols[j]for j,n in enumerate(ex)for _ in range(n)))
                out=plus(out,scale(cache[vs],c))
            count+=1
            if all(v%p==0 for v in out.values()):got.append(rows)
    previous=next(a for a in author_inventory['fields']if a['prime']==p)
    canon=lambda rows:json.dumps(rows,separators=(',',':'))
    assert {canon(r)for r in got}=={canon(e['RREF'])for e in previous['Fp_planes']}
    assert count==previous['all_Grassmann_Fp_points_checked']
    inventory.append({'p':p,'candidates':count,'planes':len(got),'set_matches':True})

# Rebuild the lifting Jacobian analytically from derivatives of the actual F.
lifting=json.loads((G/'finite329-firstorder-lifting-receipt-v1.json').read_text())
monos=sorted({tuple(sorted(t))for t in itertools.product(range(3),repeat=3)})
toexp=lambda m:tuple(m.count(i)for i in range(3))
lift_results=[]
for a in lifting['planes']:
    p=a['prime'];rows=a['RREF'];piv=a['pivots'];base=restriction(rows)
    coeff=[base.get(toexp(m),0)for m in monos]
    assert coeff==a['integer_restriction']
    cols=[lin(v)for v in zip(*rows)];jac_cols=[]
    for i,j in a['free_positions']:
        deriv={}
        for ex,c in terms:
            if not ex[j]:continue
            t={zero3:c*ex[j]};t=mul(t,lin([int(k==i)for k in range(3)]))
            for k,n in enumerate(ex):
                for _ in range(n-int(k==j)):t=mul(t,cols[k])
            deriv=plus(deriv,t)
        jac_cols.append([deriv.get(toexp(m),0)%p for m in monos])
    J=list(map(list,zip(*jac_cols)));rhs=[(-v//p)%p for v in coeff]
    assert J==a['firstorder_jacobian']
    r=rank(J,p);good=rank([row+[b]for row,b in zip(J,rhs)],p)==r
    assert r==a['jacobian_rank'] and good==a['linear_system_solvable']
    if good:assert not restriction(a['lift_mod_p_squared'],p*p)
    # Use basis-vector membership, independently of any receiver prose.
    contains=all(rank(rows+[list(int(k==j)for k in range(6))],p)==3 for j in(3,4))
    assert contains==a['contains_pinned_directrix']
    lift_results.append({'p':p,'pivots':piv,'rank':r,'good':good,'directrix':contains})

# A RREF cell is NOT its full open Grassmann chart. In a genuine lift, an
# entry that reduced to zero left of a pivot can acquire p times a parameter.
# Normalize only the invertible pivot minor; all nine nonpivot entries vary.
full_open_results=[]
for a in lifting['planes']:
    p=a['prime'];rows=a['RREF'];piv=a['pivots'];base=restriction(rows)
    coeff=[base.get(toexp(m),0)for m in monos]
    cols=[lin(v)for v in zip(*rows)];positions=[(i,j)for i in range(3)for j in range(6)if j not in piv]
    jac_cols=[]
    for i,j in positions:
        deriv={}
        for ex,c in terms:
            if not ex[j]:continue
            t={zero3:c*ex[j]};t=mul(t,lin([int(k==i)for k in range(3)]))
            for k,n in enumerate(ex):
                for _ in range(n-int(k==j)):t=mul(t,cols[k])
            deriv=plus(deriv,t)
        jac_cols.append([deriv.get(toexp(m),0)%p for m in monos])
    J=list(map(list,zip(*jac_cols)));rhs=[(-v//p)%p for v in coeff]
    aug=[[x%p for x in row]+[b]for row,b in zip(J,rhs)];rr=0;pc=[]
    for c in range(9):
        k=next((i for i in range(rr,10)if aug[i][c]),None)
        if k is None:continue
        aug[rr],aug[k]=aug[k],aug[rr];s=pow(aug[rr][c],-1,p)
        aug[rr]=[(x*s)%p for x in aug[rr]]
        for i in range(10):
            if i==rr:continue
            s=aug[i][c];aug[i]=[(x-s*y)%p for x,y in zip(aug[i],aug[rr])]
        pc.append(c);rr+=1
    good=all(any(row[:9])or row[9]==0 for row in aug)
    delta=[0]*9;newrows=None
    if good:
        for i,c in enumerate(pc):delta[c]=aug[i][9]
        newrows=[row[:]for row in rows]
        for(i,j),d in zip(positions,delta):newrows[i][j]+=p*d
        assert not restriction(newrows,p*p)
    full_open_results.append({'p':p,'reduction_RREF':rows,'pivots':piv,'all_nine_positions':positions,
        'rank':rr,'good':good,'fixed_cell_good':a['linear_system_solvable'],
        'directions_omitted_in_constructor':len(positions)-len(a['free_positions']),
        'lift_mod_p_squared':newrows,'delta':delta if good else None,
        'firstorder_jacobian':J,'rhs_mod_p':rhs})

# Universal full-jet polynomial identity via direct truncated time composition.
# Polynomials have independent symbols (r,r1,r2,r3,w,v1,v2,a1,a2,b1,b2).
names='r r1 r2 r3 w v1 v2 a1 a2 b1 b2'.split();N=len(names);Z=(0,)*N
v={n:{tuple(int(i==j)for i in range(N)):1}for j,n in enumerate(names)}
def sumP(*xs):
    out={}
    for x in xs:out=plus(out,x)
    return out
def prodP(*xs):
    out={Z:1}
    for x in xs:out=mul(out,x)
    return out
def powerP(x,n):return prodP(*([x]*n))
def time_mul(a,b):
    out=[{}for _ in range(4)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<4:out[i+j]=plus(out[i+j],mul(x,y))
    return out
z=[{},v['v1'],scale(v['a1'],Q(1,2)),scale(v['b1'],Q(1,6))]
w=[v['w'],v['v2'],scale(v['a2'],Q(1,2)),scale(v['b2'],Q(1,6))]
rt=[v['r'],{},{},{}];zp=[{Z:1},{},{},{}]
for i,key in enumerate(['r','r1','r2','r3']):
    if i:zp=time_mul(zp,z)
    if i:
        for k in range(4):rt[k]=plus(rt[k],scale(mul(v[key],zp[k]),Q(1,[1,1,2,6][i])))
ww=time_mul(rt,w)
def F(v1,v2,a1,a2,b1,b2):
    return(sumP(prodP(v1,v1,b2),scale(prodP(v1,v2,b1),-1),scale(prodP(v1,a1,a2),-3),scale(prodP(v2,a1,a1),3)),
        sumP(prodP(v1,v2,b2),scale(prodP(v2,v2,b1),-1),scale(prodP(v1,a2,a2),-3),scale(prodP(v2,a1,a2),3)))
f1,f2=F(*(v[n]for n in ['v1','v2','a1','a2','b1','b2']))
g1,g2=F(v['v1'],ww[1],v['a1'],scale(ww[2],2),v['b1'],scale(ww[3],6))
r,r1,r2,r3,w,v1,v2=(v[n]for n in ['r','r1','r2','r3','w','v1','v2'])
W=sumP(prodP(v1,v['a2']),scale(prodP(v2,v['a1']),-1))
L1=sumP(scale(prodP(r1,v1,v1,W),3),scale(prodP(r2,powerP(v1,4),v2),3),prodP(r3,w,powerP(v1,5)))
L2=sumP(prodP(sumP(scale(prodP(r,r1,v1,v2),-9),scale(prodP(r,r2,v1,v1,w),-6),scale(prodP(r1,r1,v1,v1,w),3)),W),
    prodP(sumP(scale(prodP(r,r2),3),scale(prodP(r1,r1),-12)),powerP(v1,3),v2,v2),
    prodP(sumP(prodP(r,r3),scale(prodP(r1,r2),-9)),powerP(v1,4),v2,w),
    prodP(sumP(prodP(r1,r3),scale(prodP(r2,r2),-3)),powerP(v1,5),w,w))
assert g1==sumP(prodP(r,f1),L1)
assert g2==sumP(prodP(r,r1,w,f1),prodP(r,r,f2),L2)

# Integer orbit rank and the correction to the labelled chamber statement.
S={1,2,3,4,5}
orbit=[[1 if (j*pow(a,-1,11))%11 in S else -1 for j in range(1,6)]for a in range(1,11)]
assert rank(orbit)==5
stable=lambda q:[(d,-d)for d in range(-8,9)if d>q-Q(1,2)and -d>-q-Q(1,2)]
assert stable(Q(1,3))==stable(Q(-1,3))==[(0,0)]
result={'schema':'Theory369IndependentGeometryControls-v2','status':'PASS',
    'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'code':pin(__file__),'literal_receiver':pin(src),'finite_inventory':inventory,
    'lift_results':lift_results,'full_open_Grassmann_chart_lifts':full_open_results,
    'universal_complete_jet_polynomial_identity':True,
    'independent_method':'literal signed-monomial parser, analytic Jacobian, direct truncated-time jet composition; no constructor imports',
    'CM11_integer_orbit_rank':5,'swapped_polarization_same_stability_chamber':True,
    'automatic_promotions':0,'Source_owners_opened':0,'native_ports_created':0}
(HERE/'independent-controls-v2.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
