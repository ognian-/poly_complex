from pathlib import Path
from fractions import Fraction as Q
import json,subprocess,gzip,hashlib,copy
D=Path(__file__).parent;ROOT=D.parents[2];MD=ROOT/'campaign-code/theory407/root/marking'
data=json.loads((MD/'compact-original-marking-data-v1.json').read_text())
cat=json.loads((ROOT/'campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json').read_text())
res=json.loads((MD/'resonant-branch-marking-v1.json').read_text())
tau=json.loads((MD/'tauplus-conic-marking-v1.json').read_text())
K=[[Q(x) for x in r]for r in data['K16_basis_original20']]
def to20(v):return [sum(Q(v[i])*K[i][j]for i in range(16)) for j in range(20)]
reqbase=json.loads((MD/'compact-zero-input-v1.json').read_text())
rows=[];receipts=[]
def call(name,script,req):
 p=D/(name+'-input-v1.json');p.write_text(req if isinstance(req,str)else json.dumps(req))
 cmd=['python3','-B',str(script),'--input',str(p)]
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=60)
 out=json.loads(r.stdout);rows.append(dict(name=name,command=cmd,input=req,output=out,exit_code=r.returncode))
 receipts.append(dict(name=name,status=out['status'],exit_code=r.returncode,input_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),output_sha256=hashlib.sha256(r.stdout.encode()).hexdigest()))
 return out
def reconstruct_divisors(out):
 a=[[Q(0),Q(0)]for _ in range(22)];ends=[Q(0),Q(0)];six=[[Q(0)]*6 for _ in range(2)];branch=[{} for _ in range(2)]
 for cyc in out['signed_ideal_cycles']:
  name=cyc['cycle_id'];q=Q(cyc['coefficient'])
  if name in ['pointS_times_A','S_times_pointA']:ends[['pointS_times_A','S_times_pointA'].index(name)]+=q;continue
  j=int(cyc['elliptic_factor_divisor'][1])-1
  if name.startswith('anti'):
   d=cyc['source_divisor']
   if 'catalog_index'in d:
    v=to20(cat['curves'][d['catalog_index']]['original16'])
    for i in range(20):a[i][j]+=q*v[i]
   a[20][j]+=q;a[21][j]+=q
  elif name.startswith('tauplus'):six[j][int(name.split('conic')[1].split('-')[0])]+=q
  elif name.startswith('boundary'):a[20+int(name[8])][j]+=q
  elif name.startswith('branchminus2'):branch[j][-2]=branch[j].get(-2,Q(0))+q
  elif name.startswith('branch'):
   n=int(name[6:].split('-F')[0]);branch[j][n]=branch[j].get(n,Q(0))+q
  else:raise AssertionError(name)
 for j in range(2):
  assert sum(six[j][:3])==0 and sum(six[j][3:])==0
  c=[six[j][0],-six[j][2],six[j][3],-six[j][5]]
  for n in range(4):
   for i in range(20):a[i][j]+=c[n]*Q(tau['difference_original20'][n][i])
  assert sum(branch[j].values())==0
  for n,x in enumerate([-1,0,1,2]):
   for i in range(20):a[i][j]+=branch[j].get(x,0)*Q(res['branch_difference_original20'][n][i])
 return ends,a
for n,v in enumerate(data['full134_Hodge40_basis']):
 req=copy.deepcopy(reqbase);req['end_classes']=v[:2];req['divisor_tensors']=[v[2+2*i:4+2*i]for i in range(22)];req['transverse_tensor']=[v[46+4*i:50+4*i]for i in range(22)]
 out=call('compact-basis%02d'%n,MD/'compact_original_service_v1.py',req)
 assert out['status']=='checked' and out['complete_requested_class'] and not out['native_composable']
 if n<38:
  ends,A=reconstruct_divisors(out)
  assert ends==list(map(Q,req['end_classes'])) and A==[[Q(x)for x in r]for r in req['divisor_tensors']]
for name,edit in [('float',lambda r:r['end_classes'].__setitem__(0,0.5)),('boolean',lambda r:r['end_classes'].__setitem__(0,True)),('wrongmark',lambda r:r.__setitem__('source_marking','unimodular-integral')),('wrongembedding',lambda r:r.__setitem__('embedding','old-4177')),('Wboundary',lambda r:r['transverse_tensor'][21].__setitem__(0,'1'))]:
 req=copy.deepcopy(reqbase);edit(req);assert call('compact-hostile-'+name,MD/'compact_original_service_v1.py',req)['status']=='rejected'
raw=json.dumps(reqbase);raw=raw[:-1]+',"schema":"duplicate"}';assert call('compact-hostile-duplicate',MD/'compact_original_service_v1.py',raw)['status']=='rejected'
special=D/'special82_reviewed_service_v1.py';zero={'receiver':'special-a1over3-normalized82','coordinates':['0']*82}
for name,vals in [('positive',{56:'1',80:'2'}),('changed',{61:'-3/5',81:'7/2'}),('zero',{})]:
 req=copy.deepcopy(zero)
 for k,v in vals.items():req['coordinates'][k]=v
 out=call('special-'+name,special,req);assert out['status']=='checked' and out['coefficient_field']['relations'][2]=='zeta3-zeta12^4' and len(out['ambient_equations'])==3
for name,edit in [('wrongreceiver',lambda r:r.__setitem__('receiver','original134')),('float',lambda r:r['coordinates'].__setitem__(0,0.5)),('large',lambda r:r['coordinates'].__setitem__(0,'1000001')),('extra',lambda r:r.__setitem__('schema','unknown'))]:
 req=copy.deepcopy(zero);edit(req);assert call('special-hostile-'+name,special,req)['status']=='rejected'
with gzip.open(D/'public-control-transcripts-v1.json.gz','wt')as f:json.dump(rows,f)
out={'schema':'Theory407GeometryPublicReviewControls-v1','status':'PASS','automatic_promotions':0,'compact_all_Hodge_basis_requests':40,'new_divisor_class_reconstructions_from_emitted_cycles':38,'compact_hostiles':6,'special_changed_valid_and_zero':3,'special_hostiles':4,'receipts':receipts}
(D/'public-control-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(receipts),'public CLI calls')
