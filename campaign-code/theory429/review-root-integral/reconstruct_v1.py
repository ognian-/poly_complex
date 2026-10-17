"""Independent selective exact reconstruction; does not rerun/mutate adviser code."""
from sage.all import *
from pathlib import Path
from itertools import product
import json, gzip, hashlib, sys

D = Path(__file__).resolve().parent
R = D.parents[2]
I = R / 'campaign-code/theory429/integral-history'
O = R / 'campaign-code/theory429/root'
used = set()
def read(p):
    p = Path(p); used.add(p)
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix == '.gz' else p.read_bytes())
def pin(p):
    b=p.read_bytes(); return dict(path=str(p.relative_to(R)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
out={}

# Reconstruct the declared Riemann forms in original coordinates.  Milne's
# convention is -E, so positivity is tested as E*J in the stored convention.
a=read(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json')
q=[matrix(QQ,r['linear']) for r in a['rows']]
c=read(O/'quaternion-carrier-output-v1.json')
B=matrix(QQ,c['original_lattice_basis']); eye=identity_matrix(QQ,4)
assert B == matrix(QQ,[eye.column(0), q[1].column(0), q[2].column(0), (q[1]*q[2]).column(0)]).T
assert B.det()==2
types=[]
for z in c['cases']:
    C,E=matrix(QQ,z['C']),matrix(ZZ,z['E']); n=ZZ(z['norm'])
    assert C*C == -n*eye and E.T == -E and C.T*E*C == n*E
    H=E*C
    assert H.is_symmetric() and all(H[:k,:k].det()>0 for k in range(1,5))
    assert all(g*C==C*g and g.T*E*g==E for g in q)
    smith=E.smith_form(transformation=False).diagonal()
    typ=[abs(int(smith[0])),abs(int(smith[2]))]; assert typ==z['polarization_type'];types.append(typ)
J=matrix(QQ,c['cases'][0]['C'])
assert matrix(QQ,[B.column(0),J*B.column(0),B.column(2),J*B.column(2)]).T.det()==-2
assert QQ(256)*(1-4+16)**3/(16*9)==QQ(35152)/9
out['carrier']=dict(polarization_types=types, orientation=-1, basis_index=2, E0_j='35152/9')

# Independent closed average from the literal strip rule; four unit labels
# prove denominator exactly three and full compact projection index 3^4.
labels=list(product(range(3),repeat=4))
K=matrix(QQ,80,4,lambda j,i: sum(int(labels[j+1][i]<x[i])-int(x[i]>0) for x in labels)/81)
assert K==matrix(QQ,80,4,lambda j,i:-QQ(labels[j+1][i])/3)
E=block_matrix([[eye,zero_matrix(QQ,4,80)],[K,zero_matrix(QQ,80)]])
assert E*E==E and E.rank()==4 and K.denominator()==3
assert (3*K).change_ring(GF(3)).rank()==4
assert all(matrix(QQ,z['full84'])*E==E*matrix(QQ,z['full84']) for z in a['rows'])
s=read(I/'q8-splitting-output-v1.json')
for z in s['rows']:
    H=matrix(ZZ,z['section_shear'])
    for row in a['rows']:
        f=matrix(ZZ,row['full84'])
        assert f[4:,:4]+f[4:,4:]*H==H*f[:4,:4]
out['translation']=dict(projector_rank=4, denominator=3, integral_graph_compact_index=81, integral_Q8_choices_checked=len(s['rows']))

# The 36-graph algebra computation is independent of any full phi98 matrix.
z=read(O/'c49-smaller-envelope-output-v1.json')
cs={(r['phi'],r['s'],r['p']):QQ(r['coefficient']) for r in z['graph_coefficients']}
sq={}
for x,u in cs.items():
    for y,v in cs.items():
        k=((x[0]+y[0])%4,(x[1]+y[1])%3,(x[2]+y[2])%3)
        sq[k]=sq.get(k,0)+u*v
assert {k:v for k,v in sq.items() if v}==cs
old=read(R/'campaign-code/theory424/root/ns-ribbon-homology-output-v2.json')
h,s,p=[matrix(QQ,t['matrix']) for t in old['deck_generators']]; one=identity_matrix(QQ,98)
A7=(one+h)*(one+s+s*s)/6;g=s*p*p;A9=(one+h)*(one+g+g*g)/6
A0=(one+h)*sum((s**i*p**j for i,j in product(range(3),repeat=2)),zero_matrix(QQ,98))/18
v=read(R/'campaign-code/theory427/root/expanded-prym-lattice-output-v1.json')
S=matrix(QQ,v['saturated_basis']); P=matrix(QQ,v['actual_phi_on_saturation'])
assert (S+P*S)*A7/2 + S*A9 - (S+P*S)*A0/2 == S
assert [A7.rank(),A9.rank(),A0.rank()]==[14,18,2]
assert EllipticCurve(QQ,[0,10,0,9,0]).j_invariant()==QQ(1556068)/81
out['C49']=dict(formal_idempotent=True, S8_fixed=True, inherited_deck_ranks=[14,18,2], geometric_new_rank='8+18-2=24', quotient_j='1556068/81')

# Unit elimination certificates are reconstructed as actual row/column Schur
# eliminations rather than trusting the recorded rank fields.
dm=read(I/'signed25-matrices-v1.json.gz'); ranks=[]; dms=[]
for k in range(1,5):
    m=dm['d'+str(k)]; M=matrix(ZZ,*m['shape'],{(i,j):v for i,j,v in m['entries']},sparse=True);dms.append(M)
    rows={i:{} for i in range(M.nrows())}; cols={j:{} for j in range(M.ncols())}
    for (i,j),v in M.dict().items(): rows[i][j]=int(v);cols[j][i]=int(v)
    f=read(I/f'd{k}-unit-factors-v1.json.gz')
    for t in f['trace']:
        r,c,p=t['row'],t['column'],t['pivot']
        assert p in (-1,1) and rows[r][c]==p
        assert sorted(rows[r].items())==sorted(map(tuple,t['row_entries']))
        assert sorted(cols[c].items())==sorted(map(tuple,t['column_entries']))
        for i,b in list(cols[c].items()):
            if i==r:continue
            for j,aij in list(rows[r].items()):
                nv=rows[i].get(j,0)-b*aij//p
                if nv: rows[i][j]=nv;cols[j][i]=nv
                else: rows[i].pop(j,None);cols[j].pop(i,None)
        for j in list(rows[r]): cols[j].pop(r,None)
        rows[r].clear();cols[c].clear()
    assert not any(rows.values())
    assert len(f['trace'])==f['rank'];ranks.append(len(f['trace']))
assert all(dms[k]*dms[k+1]==0 for k in range(3))
assert ranks[0]==dms[0].nrows() and all(ranks[k]+ranks[k+1]==dms[k].ncols() for k in range(3))
out['strand25']=dict(unit_ranks=ranks, all_differential_squares=True, H0_through_H3_zero=True)
print('carrier, translations, C49, strand25 PASS',flush=True)

# Reconstruct actual original cubical boundary and every serialized stochastic
# chain map.  The separate initialized machine stages are source inputs.
sys.path.insert(0,str(R/'apoly')); import theory348_integral as C
ds={k:matrix(QQ,C.CELL_COUNTS[k-1],C.CELL_COUNTS[k],{(i,j):v for j,col in enumerate(C.boundary_columns(k)) for i,v in col.items()},sparse=True) for k in [1,2,3]}
def dec(z):return matrix(QQ,z['rows'],z['cols'],{(i,j):QQ(v) for i,j,v in z['entries']},sparse=True)
chain=[]
for i in range(2):
    z=read(I/f'coupling-chain-{i}-matrices-v1.json.gz');F0,H0,F1=[dec(z[k]) for k in ['F0','H0','F1']]
    assert ds[1]*H0==F0-identity_matrix(QQ,81)
    assert F1-identity_matrix(QQ,324)==H0*ds[1]
    assert ds[1]*F1==F0*ds[1] and F1*ds[2]==ds[2]
    assert all(sum(F0.column(i))==1 for i in range(81)) and all(v>=0 for v in F0.list())
    mixed=next(v for v in F0.list() if 0<v<1);assert mixed-mixed**2>0
    chain.append(dict(denominator=int(F0.denominator()),negative_edge_coefficients=sum(v<0 for v in F1.dict().values()),strict_degree0_cup_failure=True))
out['chain_transport']=chain

# Independent validation of complete saved Work2 certificates; no optimization
# solver is rerun and no selected-chamber claims substitute for sector bounds.
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text()
ns={'__file__':str(D/'reconstruct_v1.py')};exec(src[:src.index('out=[]')],ns)
A,Ar,rr=[ns[k] for k in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);T=Ar*diagonal_matrix(w);Inv=(T*T.T).inverse()
PP=PolynomialRing(QQ,'s');sv=PP.gen(); files=[I/'work2-next-v1.json']+[I/f'work2-phase-{k:02d}-v1.json' for k in range(2,11)]
norms=[sum(abs(A[i,j])*w[j] for j in range(324)) for i in range(85)]
last=None; work=[]
for path in files:
    z=read(path);lo,hi=map(QQ,z['globally_certified_interval']);radius=PP(z['radius']);u=vector(PP,list(map(PP,z['scaled324'])));p=vector(PP,list(map(PP,z['full85_periods'])));n=vector(ZZ,z['integer_periods'])
    assert lo<hi and (last is None or lo==last);last=hi
    assert A*vector(PP,[u[j]*w[j] for j in range(324)])==p-n
    lm=vector(PP,list(map(PP,z['multipliers'])));grad=2*u+T.T*lm;act=dict(z['active_bounds'])
    for j in range(324):
        assert all(-radius(t)<=u[j](t)<=radius(t) for t in [lo,hi])
        if j in act:
            assert u[j]==act[j]*radius and all(act[j]*grad[j](t)<=0 for t in [lo,hi])
        else:assert grad[j]==0
    boxes=[range(ceil(min((p[i]-norms[i]*radius)(t) for t in [lo,hi])),floor(max((p[i]+norms[i]*radius)(t) for t in [lo,hi]))+1) for i in range(85)]
    sectors={tuple(v) for v in product(*boxes) if sum(v[:81])==0}
    saved={tuple(v['integer_periods']) for v in z['all_sector_duals']}
    assert sectors==saved and len(sectors)==81
    for v in z['all_sector_duals']:
        yy=vector(QQ,list(map(QQ,v['dual'])));nn=vector(ZZ,v['integer_periods'])
        assert sum(abs(vv)*w[j] for j,vv in enumerate(A.T*yy))<=1
        gap=yy*(p-nn)-radius;assert all(gap(t)>=0 for t in [lo,hi])
    assert u*u==PP(z['energy'])
    assert len(z['all80_secondary_gaps'])==80
    for v in z['all80_secondary_gaps']:
        nn=z['all_sector_duals'][v['index']]['integer_periods'];rhs=vector(PP,[p[i]-nn[i] for i in rr]);gap=rhs*Inv*rhs-u*u
        assert gap==PP(v['gap']);ts=[lo,hi]
        if gap.degree()==2 and gap[2]>0:
            t=-gap[1]/(2*gap[2])
            if lo<t<hi:ts.append(t)
        mn=min(gap(t) for t in ts);assert mn==QQ(v['exact_minimum']) and mn>0
    work.append(dict(path=str(path.relative_to(R)),interval=[str(lo),str(hi)],sectors=81,secondary_gaps=80))
    print(path.name,'PASS',flush=True)
out['Work2']=work
out.update(schema='Theory429IndependentRootIntegralReconstruction-v1',status='PASS',inputs=[pin(p) for p in sorted(used)],automatic_promotions=0)
(D/'reconstruction-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('ALL SELECTIVE EXACT RECONSTRUCTIONS PASS',flush=True)
