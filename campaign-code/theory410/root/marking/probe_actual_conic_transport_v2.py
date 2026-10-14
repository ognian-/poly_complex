from sage.all import *
from pathlib import Path
import json, hashlib
from collections import deque

D=Path(__file__).parent
def read(p): return json.loads(Path(p).read_text())
def pin(p):
    b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
gp='campaign-code/theory408/root/marking/integral-gluing-output-v1.json'
hp='campaign-code/theory409/root/marking/reciprocal-symmetry-output-v1.json'
ap='campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'
tp='campaign-code/theory409/root/marking/retained-target-integral-recipes-v1.json'
cat=read(cp);glue=read(gp);anti=read(ap)['curves'];rows=cat['generators'];N=matrix(QQ,glue['primitive_NS_original22']);GN=matrix(QQ,glue['primitive_NS_Gram'])
byid={x['id']:x for x in rows};h=vector(QQ,[0]*20+[1,1]);tau=matrix(QQ,glue['tauplus_conic_original22']);lines=matrix(QQ,glue['branch_lines_original22']).stack(matrix(QQ,[[0]*20+[1,0]]))
key=lambda c:(c['field']['g_polynomial'],c['field']['g_root_index'],c['word']['h'],c['word']['g'],c['word']['sigma'])
lookup={key(c):i for i,c in enumerate(anti)}
source=[];gimage=[];simage=[]
for i,c in enumerate(anti):
    k=list(key(c));kg=k.copy();ks=k.copy();kg[-2]=(kg[-2]+1)%4;ks[-1]=(ks[-1]+1)%3
    source.append(vector(QQ,rows[i]['original22']));gimage.append(vector(QQ,rows[lookup[tuple(kg)]]['original22']));simage.append(vector(QQ,rows[lookup[tuple(ks)]]['original22']))
for i in range(6):
    source.append(tau[i]);gimage.append(2*h-tau[i]);simage.append(tau[(i//3)*3+(i+1)%3])
for i in range(6):
    source.append(lines[i]);gimage.append(lines[4-i] if i<5 else lines[i]);simage.append(lines[i])
X=N.solve_left(matrix(QQ,source));Yg=N.solve_left(matrix(QQ,gimage));Ys=N.solve_left(matrix(QQ,simage));G=X.solve_right(Yg);S=X.solve_right(Ys);H=matrix(QQ,read(hp)['primitive_NS_action'])
assert X*G==Yg and X*S==Ys and G**4==1 and S**3==1 and H**2==1
for A in [G,S,H]:assert A*GN*A.transpose()==GN and all(a in ZZ for a in A.list())
targets=[tuple(vector(QQ,t['NS_coordinates']))for t in read(tp)['targets']]
seen={tuple(vector(QQ,x['NS_coordinates'])):dict(seed=x['id'],word=[])for x in rows}
queue=deque(seen)
while queue:
    v=queue.popleft()
    for name,A in [('g',G),('sigma',S),('h',H)]:
        w=tuple(vector(QQ,v)*A)
        if w not in seen:
            assert len(seen)<10000
            seen[w]=dict(seed=seen[v]['seed'],word=seen[v]['word']+[name]);queue.append(w)
result=dict(schema='Theory410ActualConicTransport-v1',status='PASS',automatic_promotions=0,inputs=[pin(p)for p in [cp,gp,hp,ap,tp]],surface_automorphisms={'g':'(t,u,z,V)->(-t,i*u,z,-i*V)','sigma':'(t,u,z,V)->(t,zeta3*u,z,V)','h':'(t,u,z,V)->(2*z,sqrt(2)*u,t,2*sqrt(2)*V)'},primitive_NS_actions={k:[[str(v)for v in row]for row in A]for k,A in [('g',G),('sigma',S),('h',H)]},class_orbit_size=len(seen),targets=[dict(index=i,NS_coordinates=list(map(str,v)),actual_transport=seen.get(v),found=v in seen)for i,v in enumerate(targets)],bounded_conclusion='Orbit of the174 equation classes under these three actual surface automorphisms only; missing targets remain inverse questions. A found class requires forward ideal transport and exact containment verification before acceptance.',changed_receiver='Full174 equation catalog, after completed NS index1; prior index4 reciprocal search is not replayed.')
(D/'actual-conic-transport-output-v2.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS actual orbit',len(seen),'target transports',[x['actual_transport']for x in result['targets']],flush=True)
