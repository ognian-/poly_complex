import json,importlib.util,copy
from pathlib import Path
P=Path(__file__).parent;s=importlib.util.spec_from_file_location('srv',P/'reconstruction_service_v1.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def inp(a,b,divisor=None):
 v=['0']*134;v[0]='2/3';v[1]='-5/7'
 if divisor is not None:v[2+2*divisor]='11/13'
 for i in range(4):
  for j in range(4):v[118+4*i+j]=str(m.Q(a)*(i==j)+m.Q(b)*m.S[i][j])
 return {'schema':m.SCHEMA,'marking':m.MARK,'coordinates':v}
cases=[]
for name,d,ok,complete in [('two-span',inp('2/3','-5/7'),True,True),('changed-divisor',inp('-11/7','13/19',8),True,True),('anti-pending',inp('1','2',12),True,False)]:
 o=m.run(d);assert(o['status']=='checked')==ok;assert o['projective_ideal_output_complete']==complete;cases.append({'name':name,'input':d,'output':o})
for name,edit in [('outside-full-span',lambda d:d['coordinates'].__setitem__(118+3,'1')),('mixed-Hodge',lambda d:d['coordinates'].__setitem__(38,'1')),('float',lambda d:d['coordinates'].__setitem__(0,0.5)),('bool',lambda d:d['coordinates'].__setitem__(0,True)),('wrong-marking',lambda d:d.__setitem__('marking','Picard19'))]:
 d=inp('1','0');edit(d)
 try:o=m.run(d)
 except (ValueError,TypeError)as e:o={'status':'rejected','reason':str(e)}
 assert o['status']=='rejected';cases.append({'name':name,'input':d,'output':o})
(P/'reconstruction-service-validation-v1.json').write_text(json.dumps({'schema':'Theory403ReconstructionValidation-v1','cases':cases,'passed':len(cases),'automatic_promotions':0},indent=2)+'\n');print('PASS',len(cases),'source-to-classconstruction/hostilecases')
