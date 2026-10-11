from pathlib import Path
import importlib.util,json,copy,subprocess,hashlib
R=Path.cwd();O=R/'campaign-code/theory381/review-integral';B=R/'campaign-code/theory381/integral-history';N=R/'campaign-code/theory381/root/nygaard'
def mod(p,n):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
f=mod(N/'lattice_flag_homotopy_v1.py','rf');e=mod(B/'exterior_principal_v1.py','ext');t=mod(B/'cubical_ternary_v1.py','ter');g=mod(B/'sl3_flag_building_v1.py','sl3')
I=[[1,0,0],[0,1,0],[0,0,1]];P=[[251,0,0],[0,251,0],[0,0,251]];Z=[[0]*3 for _ in range(3)]
x=dict(schema=f.SCHEMA,prime=251,retained_exponent=8,source_dimensions=[3,3,3],target_dimensions=[3,3,3],source_differentials=[Z,Z],target_differentials=[Z,Z],map=[Z,Z,Z],lower_homotopy=[Z,Z],source_flags=[[I,I,I],[P,P,P]],target_flags=[[I,I,I],[P,P,P]],source_operator=[I,I,I],target_operator=[I,I,I])
y=f.check(x);assert y['solution_exists'] and y['affine_Zp_rank']==18
x['prime']=257
try:f.check(x);raise AssertionError('max prime guard missed')
except ValueError:pass
b=e.execute(dict(schema='ExteriorPrincipalInput-v1',linear_form=[20,19,-20],content=20,through_degree=6,power=-5));assert b['module_torsion_invariants']==[20]*4
assert t.execute(dict(schema='CubicalTernaryInput-v1',power=3,axes=[2,3]))['status']=='checked'
assert g.execute(dict(schema='SL3FlagBuildingInput-v1',line=[1000,0,0],plane_normal=[0,1000,0],subgroup_element=[[1,100,0],[0,1,0],[0,0,1]]))['status']=='checked'
rows=[]
for service,script,runner,inputs in [('ternary',B/'cubical_ternary_v1.py','python',['ternary-positive-cli-input-v1.json','ternary-changed-cli-input-v1.json']),('exterior',B/'exterior_principal_v1.py','./campaign-code/theory361/run-python.sh',['exterior-positive-cli-input-v1.json','exterior-changed-cli-input-v1.json']),('flag',B/'sl3_flag_building_v1.py','python',['flag-positive-input-v1.json','flag-changed-input-v1.json']),('lattice',N/'lattice_flag_homotopy_v1.py','./campaign-code/theory361/run-python.sh',['flags-positive-input-v1.json','flags-changed-input-v1.json'])]:
 for inp in inputs:
  p=script.parent/inp;r=subprocess.run([runner,str(script),'--input',str(p)],capture_output=True,text=True,timeout=40);out=json.loads(r.stdout);assert r.returncode==0 and out['status']=='checked';rows.append(dict(service=service,input=inp,exit=r.returncode,status=out['status'],output_sha256=hashlib.sha256(r.stdout.encode()).hexdigest()))
# Root malformed inputs: correctly rejected content and outside-byte bound.
for name,content in [('array','[]'),('json','{'),('depth','['*8000+'0'+']'*8000),('overbyte',' '*1_000_001)]:
 p=O/f'root-boundary-{name}-v1.json';p.write_text(content);r=subprocess.run(['./campaign-code/theory361/run-python.sh',str(N/'lattice_flag_homotopy_v1.py'),'--input',str(p)],capture_output=True,text=True,timeout=40)
 try:out=json.loads(r.stdout);status=out['status']
 except Exception:status='uncaught'
 rows.append(dict(service='lattice',input=p.name,exit=r.returncode,status=status,stderr_tail=r.stderr[-400:]));assert r.returncode==2 and status=='guard-rejected'
# Missing local file is an invocation error; record separately from mathematical rejection.
p=O/'deliberately-nonexistent-input.json';assert not p.exists();r=subprocess.run(['./campaign-code/theory361/run-python.sh',str(N/'lattice_flag_homotopy_v1.py'),'--input',str(p)],capture_output=True,text=True,timeout=40)
rows.append(dict(service='lattice',input='missing-file',exit=r.returncode,status='invocation-error',stderr_tail=r.stderr[-400:]))
out=dict(schema='Theory381PublicBoundaryReview-v1',maximal_rank_length_stages_prime_exponent_operator_case={'solution_exists':True,'affine_Zp_rank':18,'unknowns':54,'equations':81},additional_maximal_bounds_checked=['exterior coefficients20 content20 degree6 power-5','ternary power3 axes2,3','SL3 vector1000 matrix100'],invocations=rows,automatic_promotions=0)
(O/'public-boundary-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS public boundary review',flush=True)
