from pathlib import Path
import json,subprocess,copy,hashlib,ast
D=Path(__file__).resolve().parent
CASES={
'exterior-second':('exterior_second_v1.py',dict(schema='ExteriorSecondInput-v1',rank=2,a=2,b=3,power=2),dict(rank=3,a=6,b=10,power=5),[dict(a=True),dict(rank=4),dict(power=0)]),
'fiveary':('cubical_fiveary_v1.py',dict(schema='CubicalFivearyInput-v1',power=2,axes=[0,1]),dict(power=3,axes=[1,3]),[dict(power=True),dict(axes=[0,0]),dict(axes=[0,1,2])]),
'building-chains':('building_chains_v1.py',dict(schema='BuildingChainsInput-v1',dimension=2,gamma=[[1,1,0],[0,1,0],[0,0,1]],delta=[[1,0,0],[1,1,0],[0,0,1]]),dict(dimension=1,gamma=[[1,3,0],[0,1,0],[0,0,1]],delta=[[1,0,0],[-2,1,0],[0,0,1]]),[dict(dimension=True),dict(gamma=[[2,0,0],[0,1,0],[0,0,1]]),dict(delta=[[1,0,0],[0,0,0],[0,0,1]])]),
'eml-projective':('eml_projective_v1.py',dict(schema='EMLProjectiveInput-v1',left=[2,3],right=[5,7]),dict(left=[-7,11],right=[9,-13]),[dict(left=[1,0]),dict(left=[0,1]),dict(right=[True,1])]),
'source376-branch':('source376_projective_branch_v1.py',dict(schema='Source376ProjectiveBranchInput-v1',radix=49,left_digit=1,read_digit=1,write_digit=3,direction=1,left=[1,48],right=[1,48]),dict(direction=-1,write_digit=5),[dict(radix=8),dict(left=[0,1]),dict(direction=True)])}
BOUNDS={
'exterior-second':{'rank':[2,3],'parameters_a_b_power':[1,30],'coefficient_ring':'Z'},
'fiveary':{'power':[1,3],'axes_subset_of':[0,1,2,3],'maximum_cell_degree':2,'coordinate_base':[0,0,0,0]},
'building-chains':{'matrix_size':[3,3],'matrix_integer_absolute_bound':20,'determinant':1,'simplex_dimension':[0,2],'cosets':7},
'eml-projective':{'pair_integer_absolute_bound':1000000,'denominators':'nonzero','left_numerator':'nonzero for the included reciprocal check','coefficient_field':'Q'},
'source376-branch':{'radix':'odd 3..99','digits':'odd 1..radix-2','direction':[-1,0,1],'pair_integer_absolute_bound':1000000,'domain':'full closed left/read prefix rectangle','allowed_full_instruction_membership':'external literal source-table premise; three concrete allowed positive states pinned in source-controls-v1.json'}}
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def dependencies(p,seen=None):
 seen=set()if seen is None else seen;p=Path(p)
 if str(p)in seen:return seen
 seen.add(str(p))
 for node in ast.walk(ast.parse(p.read_text())):
  if isinstance(node,ast.Call)and isinstance(node.func,ast.Attribute)and node.func.attr=='run_path'and node.args and isinstance(node.args[0],ast.Constant)and isinstance(node.args[0].value,str):dependencies(node.args[0].value,seen)
 return seen
rows=[];services=[]
for name,(script,base,changed,hostile)in CASES.items():
 names=[]
 for suffix,patch,expected in [('positive',{},0),('changed',changed,0)]+[(f'hostile{i}',h,2)for i,h in enumerate(hostile)]:
  data={**base,**patch};fi=D/f'{name}-{suffix}-input-v1.json';fo=D/f'{name}-{suffix}-output-v1.json';fi.write_text(json.dumps(data,indent=2));cmd=['./campaign-code/theory361/run-python.sh',str(D/script),'--input',str(fi)];p=subprocess.run(cmd,capture_output=True,text=True);assert p.returncode==expected,(name,suffix,p.returncode,p.stderr);out=json.loads(p.stdout);assert out['status']==('checked'if expected==0 else'guard-rejected');fo.write_text(json.dumps(out,indent=2));rows.append(dict(service=name,case=suffix,command=cmd,exit=p.returncode,output=str(fo),input=str(fi),status=out['status']));names.append(dict(role=suffix,input=str(fi),output=str(fo)))
 services.append(dict(id='t383-'+name,implementation=str(D/script),public_invocation=['./campaign-code/theory361/run-python.sh',str(D/script),'--input','INPUT.json'],input_schema=base['schema'],fixtures=names,resource_bounds=dict(input_bytes=10000,**BOUNDS[name],runtime_claim='Finite declared domain only; no uniform bit-complexity or runtime theorem.'),dependencies=[pin(p)for p in sorted(dependencies(D/script))]+[pin('campaign-code/theory361/run-python.sh')],runtime='Python 3 with Sage 10.9 for exact integer matrices; invocation is repository-root relative',native_composable=False,registered=False,automatic_promotions=0))
(D/'public-service-tests-v1.json').write_text(json.dumps(dict(rows=rows,checks=len(rows),all_passed=True),indent=2));(D/'public-services-v1.json').write_text(json.dumps(dict(services=services,native_ports=0,automatic_promotions=0),indent=2));print('public invocations',len(rows),'services',len(services))
