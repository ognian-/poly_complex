"""Raw CLI and exact signed-class controls for separately callable constructor."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json,subprocess,sys,shutil
D=Path(__file__).parent;root=Path('campaign-code/theory406/root/marking')
SERVICE=root/'original_anti_divisor_service_v1.py';cat=root/'original-anti8-conic-catalog-v1.json'
data=json.loads(cat.read_text());A=data['anti_basis_8_by16'];P=data['anti_projector_16_by16']
def mv(M,v):return [sum(Q(a)*b for a,b in zip(row,v))for row in M]
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
base=dict(schema='Theory406OriginalAntiDivisorRequest-v1',embedding='explicit-complex-conic-catalog')
def req(v):return dict(base,original16=list(map(str,v)))
changed=[Q(2,3)*Q(A[2][j])-Q(5,11)*Q(A[7][j])for j in range(16)]
integral=[-3*Q(A[1][j])+2*Q(A[6][j])for j in range(16)]
unit=[Q(int(j==0))for j in range(16)];pureplus=[a-b for a,b in zip(unit,mv(P,unit))]
cases=[('changed-rational',req(changed),True),('changed-integral',req(integral),True),('opposite',req([-q for q in integral]),True),('mixed',req(unit),True),('pure-invariant',req(pureplus),True),('zero',req([0]*16),True)]
for name,index,value in [('bool',0,True),('float',0,0.5),('zero-denominator',0,'1/0'),('rational-bound',0,str(10**12+1))]:
 q=req(unit);q['original16'][index]=value;cases.append((name,q,False))
q=req(unit);q['embedding']='historical-unspecified-Hensel-labels';cases.append(('historical-embedding',q,False))
q=req(unit);q['extra']=1;cases.append(('extra-field',q,False))
q=req(unit);q['original16']=q['original16'][:-1];cases.append(('wrong-length',q,False))
receipts=[];outputs={}
for name,q,success in cases:
 p=D/f'service-{name}-request-v1.json';p.write_text(json.dumps(q,indent=2)+'\n')
 run=subprocess.run([sys.executable,str(SERVICE),'--input',str(p)],capture_output=True,text=True)
 out=json.loads(run.stdout if run.returncode==0 else run.stderr)
 assert (run.returncode==0)==success,(name,run.returncode,out)
 if success:
  x=list(map(Q,q['original16']));proj=mv(P,x);res=[a-b for a,b in zip(x,proj)]
  assert list(map(Q,out['constructed_original16']))==proj and list(map(Q,out['remaining_original16']))==res
  assert out['complete_requested_class']==(not any(res))
  coeff=[Q(0)]*96;h=Q(0)
  for cycle in out['cycles']:
   amount=Q(cycle['coefficient'])
   if 'catalog_index'in cycle:
    k=cycle['catalog_index'];coeff[k]+=amount
    for field in ['ideal_generators','field','coordinates','projective_weights']:
     assert cycle[field]==data['curves'][k][field]
   else:
    assert cycle['ideal_generators']==['z'];h+=amount
  assert h==-sum(coeff)
  built=[sum(q*Q(c['original16'][j])for q,c in zip(coeff,data['curves']))for j in range(16)]
  assert built==proj and out['exact_class_residual_zero']
  assert not out['native_composable']and not out['full_compact134']and not out['old_joint_Hensel_embedding']
  if name=='changed-integral':assert out['integral_on_integral_anti_input']
  if name=='pure-invariant':assert not out['cycles']and not out['complete_requested_class']
  outputs[name]=dict(coeff=coeff,hyperplane=h)
 op=D/f'service-{name}-response-v1.json';op.write_text(json.dumps(out,indent=2)+'\n')
 receipts.append(dict(case=name,status=out['status'],exit_code=run.returncode,request=pin(p),response=pin(op)))
assert outputs['opposite']['coeff']==[-q for q in outputs['changed-integral']['coeff']]
assert outputs['opposite']['hyperplane']==-outputs['changed-integral']['hyperplane']
for name,text in [('duplicate-key','{"schema":"Theory406OriginalAntiDivisorRequest-v1","schema":"x","embedding":"explicit-complex-conic-catalog","original16":[]}'),('nonfinite','{"schema":"Theory406OriginalAntiDivisorRequest-v1","embedding":"explicit-complex-conic-catalog","original16":[NaN]}')]:
 p=D/f'service-{name}-request-v1.json';p.write_text(text+'\n')
 run=subprocess.run([sys.executable,str(SERVICE),'--input',str(p)],capture_output=True,text=True);assert run.returncode==2
 out=json.loads(run.stderr);assert out['status']=='rejected'
 receipts.append(dict(case=name,status='rejected',exit_code=2,request=pin(p),reason=out['reason']))
# Detached fixture mutation tests the frozen catalog boundary, never root bytes.
fixture=D/'mutated-catalog-fixture-v1';fixture.mkdir(exist_ok=True)
for src in [SERVICE,cat,root/'conic-service-dependencies-v1.json']:shutil.copyfile(src,fixture/src.name)
mut=json.loads((fixture/cat.name).read_text());mut['curves'][0]['original16'][0]+=1
(fixture/cat.name).write_text(json.dumps(mut)+'\n')
run=subprocess.run([sys.executable,str(fixture/SERVICE.name),'--input',str(D/'service-changed-rational-request-v1.json')],capture_output=True,text=True)
assert run.returncode==2 and json.loads(run.stderr)['reason']=='Changed exact catalog'
receipts.append(dict(case='mutated-detached-catalog',status='rejected',exit_code=2,reason='Changed exact catalog'))
out=dict(schema='Theory406IndependentOriginalAntiDivisorServiceReview-v1',status='PASS',automatic_promotions=0,inputs=[pin(SERVICE),pin(cat),pin(root/'conic-service-dependencies-v1.json')],cases=receipts,all_constructed_classes_reconstructed_exactly=True,hyperplane_corrections_verified=True,opposite_sign_checked=True,partial_invariant_residual_retained=True,authority='Separately callable bounded signed rational divisor constructor on the original anti8 projection; no native composition or fullcompact134 adapter.')
(D/'independent-service-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(receipts),'raw CLI controls, exactclass sums and hyperplanecorrections; detachedmutationrejected',flush=True)
