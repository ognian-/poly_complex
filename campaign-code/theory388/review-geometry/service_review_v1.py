from sage.all import *
from pathlib import Path
import json,hashlib,copy,importlib.util
P=Path(__file__).parent;G=P.parent/'geometry';spec=importlib.util.spec_from_file_location('service',G/'cm11_guarded_service_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
one=[int(i==0)for i in range(25)];two=[int(i==1)for i in range(25)];three=[2*one[i]-3*two[i]for i in range(25)]
base={'schema':'theory388-CM11-marked-request-v1','producer_sha256':m.EXPECTED_COMPOSITION,'divisor_rows':[one],'curve_rows':[one]}
changed=copy.deepcopy(base);changed['divisor_rows']=[three,two];changed['curve_rows']=[two,three]
x=json.load(open(G/'CM11-integral-composition-v1.json'));y=json.load(open(G/'CM11-order-pairing-v1.json'));L=matrix(QQ,x['divisor_norm_lattice_basis']);W=matrix(ZZ,y['curve_pairing_lattice_basis']);H=matrix(QQ,x['norm_gram']);T=matrix(QQ,x['norm_action']);receipts=[]
for name,p in [('positive',base),('changed',changed)]:
 ans=m.execute(p);D=matrix(ZZ,p['divisor_rows']);C=matrix(ZZ,p['curve_rows']);assert matrix(ZZ,ans['pairing'])==C*W*L.T*D.T and matrix(ZZ,ans['rosati_gram'])==D*H*D.T and matrix(QQ,ans['divisor_images_frobenius'])==D*T
 (P/f'service-{name}-input-v1.json').write_text(json.dumps(p,indent=2)+'\n');(P/f'service-{name}-output-v1.json').write_text(json.dumps(ans,indent=2)+'\n');receipts.append({'name':name,'status':'exact-output-verified'})
for name,change in [('metric',lambda p:p.update(metric=[[1]])),('digest',lambda p:p.update(producer_sha256='0'*64)),('bool',lambda p:p['divisor_rows'][0].__setitem__(0,True)),('float',lambda p:p['divisor_rows'][0].__setitem__(0,1.0)),('bound',lambda p:p['divisor_rows'][0].__setitem__(0,1001)),('empty',lambda p:p.update(curve_rows=[]))]:
 p=copy.deepcopy(base);change(p)
 try:m.execute(p);raise AssertionError(name+' accepted')
 except ValueError as e:receipts.append({'name':name,'status':'guard-rejected','reason':str(e)})
try:json.loads('{"schema":"x","schema":"y"}',object_pairs_hook=m.pairs);raise AssertionError('duplicate accepted')
except ValueError as e:receipts.append({'name':'duplicate-key','status':'guard-rejected','reason':str(e)})
# Authenticate both actual producer files by redirecting module path into an isolated copied directory.
tmp=P/'service-hostile-producers';tmp.mkdir(exist_ok=True)
for name in ['CM11-integral-composition-v1.json','CM11-order-pairing-v1.json']:(tmp/name).write_bytes((G/name).read_bytes())
m.P=tmp
for filename in ['CM11-integral-composition-v1.json','CM11-order-pairing-v1.json']:
 original=(tmp/filename).read_bytes();(tmp/filename).write_bytes(original+b' ')
 try:m.execute(base);raise AssertionError(filename+' tamper accepted')
 except ValueError as e:receipts.append({'name':'changed-byte-'+filename,'status':'guard-rejected','reason':str(e)})
 (tmp/filename).write_bytes(original)
for filename in ['CM11-integral-composition-v1.json','CM11-order-pairing-v1.json']:(tmp/filename).unlink()
tmp.rmdir()
result={'schema':'theory388-geometry-service-admissions-v1','automatic_promotions':0,'services':[{'id':'cm11_guarded_service_v1','entrypoint':str(G/'cm11_guarded_service_v1.py'),'recommendation':'admit-separately-callable-pinned-producer-adapter','native_composable':False,'actual_geometric_producer_authenticated':True,'both_producer_digests_authenticated':True,'receipts':receipts,'scope':'Integral linear combinations in declared actual curve and norm-divisor lattices; computes pairings, pullback Rosati form, Frobenius images and theta degree. Dependent divisor rows yield positive semidefinite singular Gram, with metric_rank reported; no positivity beyond independent rows claimed.','excluded_promotions':['whole NS saturation','new geometric producer','Chow descent','native global composition']} ]}
(P/'service-admissions-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',len(receipts),'service cases')
