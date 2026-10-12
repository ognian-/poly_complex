"""Reconstruct actual metric certificate and inspect real repository imports."""
from sage.all import *
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).parent
sys.path.insert(0,str(ROOT/'apoly'));import theory348_metric as actual
q=json.loads((ROOT/'campaign-code/theory392/root/experiments/joint-adjoint-metric-v1.json').read_text())
nv,nw=486,324;B=matrix(QQ,nv,nw,{(i,j):v for j,col in enumerate(actual.columns(3)) for i,v in col},sparse=True);d=B.transpose()
K=[matrix(QQ,nv,sparse=True),matrix(QQ,nw,sparse=True)]
def outer(x,y):return x.column()*y.row()
for term in q['projected_low_rank_terms']:
    side=0 if term['side']=='source' else 1;n=[nv,nw][side]
    x=vector(QQ,n,{int(i):QQ(v) for i,v in term['projected_x'].items()});y=vector(QQ,n,{int(i):QQ(v) for i,v in term['projected_y'].items()})
    ell=QQ(term['eigenvalue']);L=B*d if side==0 else d*B
    assert L*x==ell*x and L*y==ell*y
    c=QQ(term['coefficient']);K[side]+=(c/2 if ell else c)*outer(x,y)
    if ell:
        op=d if side==0 else B;K[1-side]+=c/(2*ell)*outer(op*x,op*y)
H=[identity_matrix(QQ,nv)+K[0],identity_matrix(QQ,nw)+K[1]]
assert H[1]*d==d*H[0]
G=[];T=[]
for k,n,u in [(2,nv,QQ(1)/5),(3,nw,-QQ(2)/9)]:
    M=identity_matrix(QQ,n);M[0,0]+=u*u;M[0,1]=M[1,0]=u;G.append(M)
    S=matrix(QQ,n,sparse=True)
    for j in range(n):
        o,a=actual.cells._decode(k,j);o=list(o);o[0]=(o[0]+1)%3;S[actual.cells._address(tuple(o),a),j]=1
    T.append(S)
assert all(T[i].transpose()*H[i]*T[i]==H[i] for i in range(2))
cost=sum((v*v for i in range(2) for v in (G[i]-H[i]).list()),QQ(0));assert cost==QQ(q['minimum_squared_distance'])
reyn=[sum((T[i]**(-j)*G[i]*T[i]**j for j in range(3)),zero_matrix(QQ,[nv,nw][i]))/3 for i in range(2)]
assert (reyn[1]*d-d*reyn[0]).rank()==12
Aold=G[0].inverse()*B*G[1];assert (Aold*T[1]-T[0]*Aold).rank()==8
print('PASS actual metric cost',cost,flush=True)
# Import closure belongs to both services because wrapper imports both routes eagerly.
sys.path.insert(0,str(ROOT/'campaign-code/theory392/root'))
before=set(sys.modules);import retained_scale_service_v1 as service
inp=json.loads((ROOT/'campaign-code/theory392/root/experiments/service-periodic-changed-input-v1.json').read_text());assert service.execute(inp)['status']=='checked'
deps=set()
for name,m in sys.modules.items():
    p=getattr(m,'__file__',None)
    if p:
        p=Path(p).resolve()
        if p.is_relative_to(ROOT) and p.suffix=='.py' and name in set(sys.modules)-before:deps.add(str(p.relative_to(ROOT)))
# Initial metric imports could have loaded shared periodic dependencies; scan reachable import closure separately in review.
reg=json.loads((ROOT/'campaign-code/theory392/root/proposed-service-registry-v1.json').read_text())
rows=[r for r in reg['services'] if r['id'] in ['t392-periodic-cube-scale-gluing','t392-retained-cylinder-jones-tower']]
missing={r['id']:sorted(deps-({r['implementation']['path']}|{p['path'] for p in r['dependencies']})) for r in rows}
assert not any(missing.values()),missing
(OUT/'actual-metric-dependencies-v1.json').write_text(json.dumps(dict(schema='Theory392IndependentActualMetricDependencies-v1',automatic_promotions=0,metric_cost=str(cost),reynolds_defect=12,joint_defect=0,original_adjoint_defect=8,newly_loaded_repo_modules=sorted(deps),missing_declared_dependencies=missing,dispatcher_not_admitted=True),indent=2)+'\n')
