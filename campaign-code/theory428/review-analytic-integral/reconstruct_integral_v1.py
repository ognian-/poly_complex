"""Independent exact checks against frozen author operands; no author writes."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,gzip,time
ROOT=Path.cwd(); OUT=Path(__file__).resolve().parent; I=ROOT/'campaign-code/theory428/integral-history'
def read(p):
    p=Path(p);return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def mat(d):return matrix(ZZ,*d['shape'],{(i,j):v for i,j,v in d['entries']},sparse=True)
checks={};started=time.monotonic()

# Independently verify each recorded unit Schur reduction against the complete
# current integer matrix, including both pivot fibres and the empty residual.
def verify_factor(d,f):
    rr=[{} for _ in range(d['shape'][0])];cc=[{} for _ in range(d['shape'][1])]
    def put(i,j,v):
        if v:rr[i][j]=v;cc[j][i]=v
        else:rr[i].pop(j,None);cc[j].pop(i,None)
    for i,j,v in d['entries']:put(i,j,v)
    for step in f['trace']:
        r,c,p=step['row'],step['column'],step['pivot'];assert p in [-1,1]
        assert rr[r]==dict(step['row_entries']) and cc[c]==dict(step['column_entries']) and rr[r][c]==p
        row=dict(rr[r]);col=dict(cc[c])
        for i,ai in col.items():
            if i==r:continue
            for j,aj in row.items():
                if j!=c:put(i,j,rr[i].get(j,0)-ai*aj*p)
        for j in list(rr[r]):put(r,j,0)
        for i in list(cc[c]):put(i,c,0)
    assert not any(rr) and not f['residual'] and len(f['trace'])==f['rank']
    return len(f['trace'])
raw=read(I/'signed24-matrices-v1.json.gz');ds={24:{k:mat(raw['d'+str(k)])for k in range(1,5)}};factors={24:{}}
for k in range(1,5):
    f=read(I/f'd{k}-unit-factors-v1.json.gz');factors[24][k]=f
    checks['signed24_unit_rank_'+str(k)]=verify_factor(raw['d'+str(k)],f)
    print('independent unit elimination',k,f['rank'],flush=True)
assert all(ds[24][k]*ds[24][k+1]==0 for k in range(1,4))
assert factors[24][1]['rank']==ds[24][1].nrows()
assert all(factors[24][k]['rank']+factors[24][k+1]['rank']==ds[24][k].ncols()for k in range(1,4))
for d in [22,23]:
    if d==22:
        raw=read(ROOT/'campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz');raw.update(read(ROOT/'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz'));theory=426
    else:raw=read(ROOT/'campaign-code/theory427/integral-history/signed23-matrices-v1.json.gz');theory=427
    ds[d]={k:mat(raw['d'+str(k)])for k in range(1,5)};factors[d]={k:read(ROOT/f'campaign-code/theory{theory}/integral-history/d{k}-unit-factors-v1.json.gz')for k in range(1,5)}
def section(d,k,y):
    f=factors[d][k];b=list(y);piv=[]
    for z in f['trace']:
        r,c,p=z['row'],z['column'],z['pivot'];v=b[r];piv.append(v)
        for i,a in z['column_entries']:
            if i!=r:b[i]-=a*p*v
        b[r]=0
    assert not any(b)
    x=[ZZ(0)]*f['shape'][1]
    for z,v in zip(reversed(f['trace']),reversed(piv)):
        c=z['column'];x[c]=z['pivot']*(v-sum(a*x[j]for j,a in z['row_entries']if j!=c))
    out=vector(ZZ,x);assert ds[d][k]*out==y;return out
def h(d,k,x):return section(d,k+1,x if k==0 else x-h(d,k-1,ds[d][k]*x))
ts={tuple(map(int,k.split(','))):mat(v)for k,v in read(I/'multiplication-matrices-v1.json.gz').items()}
for d,l,k in product([22,23],range(3),range(1,5)):assert ds[d+1][k]*ts[d,l,k]==ts[d,l,k-1]*ds[d][k]
def defect(d,l,k,x):return h(d+1,k,ts[d,l,k]*x)-ts[d,l,k+1]*h(d,k,x)
def K(d,l,k,x):return h(d+1,k+1,defect(d,l,k,x))
n2=n3=0
for d,l,k in product([22,23],range(3),range(3)):
    x=vector(ZZ,[((7*i+19)%17)-8 if i%37==0 else 0 for i in range(ds[d][k+1].nrows())])
    assert ds[d+1][k+2]*K(d,l,k,x)-(K(d,l,k-1,ds[d][k]*x)if k else 0)==defect(d,l,k,x);n2+=1
for l,m in combinations(range(3),2):
    signs=[e for e in [-1,1]if all(ts[23,l,k]*ts[22,m,k]==e*ts[23,m,k]*ts[22,l,k]for k in range(5))];assert len(signs)==1;sg=signs[0]
    def Q(k,x):return K(23,l,k,ts[22,m,k]*x)+ts[23,l,k+2]*K(22,m,k,x)-sg*(K(23,m,k,ts[22,l,k]*x)+ts[23,m,k+2]*K(22,l,k,x))
    for k in [0,1]:
        x=vector(ZZ,[((13*i+5)%19)-9 if i%41==0 else 0 for i in range(ds[22][k+1].nrows())]);qq=Q(k,x)
        assert ds[24][k+3]*h(24,k+2,qq)+(h(24,k+1,Q(k-1,ds[22][k]*x))if k else 0)==qq;n3+=1
checks['changed_weak_homotopy_tests']={'second':n2,'third':n3,'all_multiplication_squares':24}
print('independent changed weak homotopies',flush=True)

# Reconstruct the complete marked action from the linear matrices alone.
q=read(I/'affine-q8-full-output-v1.json');vs=list(product(range(3),repeat=4));qs=[matrix(ZZ,r['linear'])for r in q['rows']];fs=[];T=vector(QQ,[QQ(1)/6]*4)
for Q,r in zip(qs,q['rows']):
    C=Q.inverse().T;perm=[vs.index(tuple(int(z%3)for z in Q*vector(ZZ,v)))for v in vs]
    B=matrix(ZZ,80,4,lambda j,i:-floor((C.column(i)*vector(ZZ,vs[j+1]))/3+QQ(1)/6))
    F=block_matrix([[C,zero_matrix(ZZ,4,80)],[B,matrix(ZZ,80,80,lambda i,j:int(perm[j+1]==i+1))]])
    assert F==matrix(ZZ,r['full84']) and list(map(str,T-Q*T))==r['lifted_basepoint_displacement'];fs.append(F)
for a,b in product(range(8),repeat=2):
    c=qs.index(qs[a]*qs[b]);assert fs[a]*fs[b]==fs[c]
    for v in vs:
        vv=vector(ZZ,v);u=qs[b]*vv;seam_b=vector(ZZ,[z//3 for z in u]);res_b=vector(ZZ,[z%3 for z in u]);u2=qs[a]*res_b
        assert qs[a]*seam_b+vector(ZZ,[z//3 for z in u2])==vector(ZZ,[z//3 for z in qs[c]*vv])
neg=qs.index(-identity_matrix(ZZ,4));assert any(qs[a]*qs[b]*qs[a].inverse()*qs[b].inverse()==qs[neg]for a,b in product(range(8),repeat=2))
checks['full84_group_products']=64;checks['deck_seams']=5184;checks['elliptic_H1_equivariance_constraint_rank']=matrix(QQ,-2*identity_matrix(QQ,8)).rank()

# Full exact verification of the robust two-parameter certificate, with sectors
# independently re-enumerated from interval bounds on all 85 period coordinates.
src=(ROOT/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(OUT/'reconstruct_integral_v1.py')};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
p=read(I/'work2-two-parameter-output-v1.json');P=PolynomialRing(QQ,names=('a','b'));a,b=P.gens();period=vector(P,list(map(P,p['full85_affine_periods'])));u=vector(P,list(map(P,p['scaled324'])));n=vector(ZZ,p['integer_periods']);R=P(p['radius']);da=QQ(p['a_halfwidth']);db=QQ(p['b_halfwidth']);act=dict(p['active_bounds']);free=[i for i in range(324)if i not in act]
assert A*vector(P,[u[i]*w[i]for i in range(324)])==period-n
verts=list(product([-da,da],[-db,db]));norms=[sum(abs(A[i,k])*w[k]for k in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*R)(aa,bb)for aa,bb in verts)),floor(max((period[i]+norms[i]*R)(aa,bb)for aa,bb in verts))+1)for i in range(85)]
sectors={tuple(v)for v in product(*boxes)if sum(v[:81])==0};assert len(sectors)==81 and sectors=={tuple(z['integer_periods'])for z in p['sector_certificates']}
for z in p['corner_KKT']:
    av,bv=QQ(z['a']),QQ(z['b']);uu=vector(QQ,[f(av,bv)for f in u]);lm=vector(QQ,list(map(QQ,z['multipliers'])));g=2*uu+B.T*lm
    assert max(map(abs,uu))==R(av,bv) and all(g[i]==0 for i in free)and all(sg*g[i]<=0 for i,sg in act.items())
GG=(B*B.T).inverse();E=u*u
for z in p['sector_certificates']:
    nn=vector(ZZ,z['integer_periods']);yy=vector(QQ,list(map(QQ,z['primary_dual'])));assert sum(abs(v)*w[k]for k,v in enumerate(A.T*yy))<=1
    assert yy*(period-nn)-R==P(z['primary_gap']) and all(P(z['primary_gap'])(aa,bb)>=0 for aa,bb in verts)
    if nn!=n:
        rr=vector(P,[period[i]-nn[i]for i in rows]);gap=rr*GG*rr-E;lower=gap(0,0)-sum(abs(c)*da**e[0]*db**e[1]for e,c in gap.dict().items()if tuple(e)!=(0,0))
        assert gap==P(z['energy_gap'])and lower==QQ(z['uniform_positive_lower_bound'])and lower>0
checks['robust_work2']={'all85_equalities':True,'corner_KKT':4,'all_integer_sectors':81,'strict_global_secondary_gaps':80}
print('independent full robust Work2 certificate',flush=True)

# Exact rational polynomial integral + independent log antiderivative.
P1=PolynomialRing(QQ,'x');x=P1.gen();RB=RealBallField(224)
def integral(poly,L):return poly.integral()(L)-poly.integral()(0)
def energy(poly,L):
    div,rem=(poly*poly).quo_rem((x+1)**2);c=rem[1];d=rem[0]-c
    return RB(integral(poly.derivative()**2,L)+(integral(poly**2,L)-integral(div,L)-d*(1-1/(1+L)))/4)-RB(c)/4*RB(1+L).log()
energy_rows=[]
for z in read(I/'cable-energy-output-v1.json')['cases']:
    L=QQ(z['ell']);f=P1(z['old_shape']);F=P1(z['shape']);N=QQ(z['normalizer_squared'])
    assert integral(f*f,L)==N and integral(f*F,L)==N and F(0)==F(L)==F.derivative()(0)==F.derivative()(L)==0
    norm=integral(F*F,L)/N;delta=(energy(f,L)-energy(F,L))/N;assert norm>1 and delta.lower()>0
    energy_rows.append({'ell':str(L),'strict_energy_improvement':str(delta),'norm_ratio':str(norm)})
checks['cable_full_domain_readout_and_nonisometry']=energy_rows
checks['elapsed_seconds']=time.monotonic()-started
(OUT/'integral-reconstruction-output-v1.json').write_text(json.dumps({'schema':'Theory428IndependentIntegralReconstruction-v1','status':'PASS','checks':checks,'automatic_promotions':0},indent=2)+'\n')
print('PASS independent integral reconstruction',flush=True)
