from pathlib import Path
import subprocess,json,time
D=Path(__file__).resolve().parent
spec=[('local','local_coefficients_v1.py',dict(schema='X3LocalInput-v1',power=2,character=[-1,1,1,1]),dict(schema='X3LocalInput-v1',power=3,character=[-1,-1,1,1])),('law','source_law_prism_v1.py',dict(schema='InitializedPrismInput-v1',probability=[1,3],steps=12,frontier=2),dict(schema='InitializedPrismInput-v1',probability=[2,5],steps=16,frontier=3)),('jets','jets_v1.py',dict(schema='MixedJetsInput-v1',initial=0,scale=3),dict(schema='MixedJetsInput-v1',initial=1,scale=5)),('exterior','exterior_nonunimodular_v1.py',dict(schema='NonunimodularExteriorInput-v1',a=4,b=6,c=10,q=2),dict(schema='NonunimodularExteriorInput-v1',a=6,b=9,c=12,q=3)),('transpose','transpose_framing_v1.py',dict(schema='TransposeFramingInput-v1',modulus=14,ray=4),dict(schema='TransposeFramingInput-v1',modulus=21,ray=-5)),('sevenary','sevenary_v1.py',dict(schema='SevenaryInput-v1',power=2,axes=[0,1]),dict(schema='SevenaryInput-v1',power=3,axes=[0,1]))]
rows=[]
for name,script,pos,change in spec:
 key=next(k for k,v in pos.items()if type(v)is int);cases=[('positive-cli',pos,0),('changed-cli',change,0),('hostile-array',[],2),('hostile-bool',{**pos,key:True},2),('hostile-float',{**pos,key:2.0},2),('hostile-extra',{**pos,'extra':0},2)]
 for label,z,want in cases:
  inp=D/f'dispatch-{name}-{label}-input-v1.json';out=D/f'dispatch-{name}-{label}-output-v1.json';inp.write_text(json.dumps(z));cmd=['python',str(D/'services_v1.py'),'--service',name,'--input',str(inp)];t=time.monotonic();p=subprocess.run(cmd,capture_output=True,text=True,timeout=200);out.write_text(p.stdout);assert p.returncode==want,(name,label,p.returncode,p.stderr);r=json.loads(p.stdout);assert r['status']==('checked'if want==0 else'guard-rejected');rows.append(dict(service=name,case=label,command=cmd,exit=p.returncode,seconds=time.monotonic()-t,input=str(inp),output=str(out)))
 print(name,'six public cases passed',flush=True)
(D/'public-dispatcher-tests-v1.json').write_text(json.dumps(dict(rows=rows,checks=len(rows),automatic_promotions=0),indent=2))
