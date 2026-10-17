from pathlib import Path
import json,copy,subprocess,hashlib
D=Path(__file__).parent
VERSION='v1'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,z):(D/n).write_text(json.dumps(z,indent=2,sort_keys=True)+'\n')
base={
'gamma':('gamma_signed_v1.py',dict(schema='Theory431GammaSignedRequest-v1',receiver='original-k1-r2-b3over4-Gamma-Thorin-signed-Hankel',alpha='3/2',x='1/2',cutoff='128'),dict(alpha='2',x='1/8'),('alpha','1')),
'period':('period_complex_v1.py',dict(schema='Theory431PeriodComplexRequest-v1',receiver='actual-octic-beta-scalar-principal-complex-continuation',sector=1,center='1',displacement=['1/8','1/8'],terms=16,inverse_radius='1/16'),dict(sector=2,center='2',displacement=['-1/8','1/4'],terms=20),('sector',0)),
'cm':('cm_trace_v1.py',dict(schema='Theory431CMTraceRequest-v1',receiver='actual-DGR-xi6-f3-degree3-Ek-cross-trace',profile='one-one',map_pair=[0,1],differential='dX/(2Y)',sixth_root_branch='principal-algebraic'),dict(profile='exceptional',map_pair=[0,1]),('sixth_root_branch','unmarked')),
'entropy':('entropy_support_v1.py',dict(schema='Theory431EntropySupportRequest-v1',receiver='actual81-head-Gamma-DX-kernel-leakage-fixed-reference',head_indices=[0,40,41],regularization='1/1000000'),dict(head_indices=[0,1,40,80],regularization='1/10000000'),('head_indices',[0,1,2])),
'af':('cable_rate_v1.py',dict(schema='Theory431CableRateRequest-v1',receiver='actual324-ddstar-plus-W-endpoint-flux-full-data',level=10,time='1',euler_steps=256,spectral_cutoff='4'),dict(level=12,time='1/2',euler_steps=512,spectral_cutoff='8'),('level',0)),
'pd':('witt_lift_v1.py',dict(schema='Theory431WittLiftRequest-v1',receiver='actual-root-weight1-Z81-detector-horizontal-lift',thickness=28,multiplicities=[2,2],nonroot_power=1),dict(thickness=30,multiplicities=[1,3],nonroot_power=4),('multiplicities',[1,1])),
'physical':('physical_radial_v1.py',dict(schema='Theory431PhysicalRadialRequest-v1',receiver='actual12-common-time-endpoints-stationary-stream-B(r)y+C(r)',pair=[0,2]),dict(pair=[6,8]),('pair',[0,1])),
'bits':('inverse_gamma_v1.py',dict(schema='Theory431InverseGammaRequest-v1',receiver='positive-Gamma-Beta-inverse-unread-prefixes',mode='Beta',shapes=['3/2','2/3'],prefixes=['0110101011010101100100101010110101011010010011011010101010101010','1010010110010101011010010010101011010010101010101010101010101010'],source_ids=['gamma-left','gamma-right'],dyadic_bits=10,fresh_independent_streams=True),dict(mode='Gamma',shapes=['5/2'],prefixes=['1110101011010101100100101010110101011010010011011010101010101010'],source_ids=['changed-fresh-Gamma'],dyadic_bits=12),('fresh_independent_streams',False)),
'npt':('npt_stationary_v1.py',dict(schema='Theory431NPTStationaryRequest-v1',receiver='actual-M27-plus-M27-q2over5-dephase17over10-reset1-product-boundary',delta='1/1000000',corner_weight='499862471/1000000000'),dict(delta='1/10000000',corner_weight='24993123543/50000000000'),('delta','0'))}
paths=[D/'service_common_v1.py']+[D/x[0]for x in base.values()]+[Path(p)for p in['campaign-code/theory416/analytic/quantum_haar_v1.py','campaign-code/theory414/analytic/cable-labels-output-v1.json','campaign-code/theory429/analytic/physical-output-v1.json','campaign-code/theory401/analytic/james-roynette-yor-0708.3932v2.pdf','campaign-code/theory429/analytic/sources/geisser-hesselholt-2005.pdf','campaign-code/theory430/analytic/sources/8.7.E1.txt','campaign-code/theory430/analytic/sources/5.12.E1.txt','campaign-code/theory431/root/dgr-flex-universal-output-v1.json','../poly-assist/sources/arxiv/2609.15902v1/source/main.tex','../poly-assist/sources/arxiv/2609.28986v1/source/Kahler_RCD.tex','../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex']]
save('runtime-inputs-v1.json',dict(schema='Theory431AnalyticRuntimeInputs-v1',dependencies=[pin(p)for p in paths],automatic_promotions=0))
rows=[]
for family,(code,original,changed,guard)in base.items():
 for case in ['original','changed','guard','boolean','extra','wrong-receiver','duplicate','nonfinite']:
  z=copy.deepcopy(original)
  if case=='changed':z.update(changed)
  if case=='guard':z[guard[0]]=guard[1]
  if case=='boolean':
   key=next((k for k,v in z.items()if type(v)is int),None)
   if key:z[key]=True
   else:z[guard[0]]=True
  if case=='extra':z['undeclared']=0
  if case=='wrong-receiver':z['receiver']='changed-unrelated-receiver'
  raw=json.dumps(z,indent=2)+'\n'
  if case=='duplicate':raw=raw.replace('{','{"schema":"duplicate",',1)
  if case=='nonfinite':raw=raw.replace('{','{"bad":NaN,',1)
  req=D/(family+'-public-'+case+'-request-'+VERSION+'.json');req.write_text(raw);cmd=['bash','campaign-code/theory361/run-python.sh',str(D/code),str(req)];p=subprocess.run(cmd,capture_output=True,text=True)
  output=D/(family+'-public-'+case+'-output-'+VERSION+'.json');output.write_text(p.stdout);(D/(family+'-public-'+case+'-stderr-'+VERSION+'.txt')).write_text(p.stderr)
  try:r=json.loads(p.stdout);status=r.get('status');nested=r.get('result_status')
  except Exception:status='INVALID-JSON';nested=None
  expected='PASS'if case in['original','changed']else'REJECT';ok=status==expected and p.returncode==(0 if expected=='PASS'else 2)
  if family=='bits'and case in['original','changed']:ok=ok and nested=='ENCLOSED'
  rows.append(dict(service=family,case=case,command=cmd,request=pin(req),output=pin(output),expected=expected,observed=status,nested_status=nested,returncode=p.returncode,pass_=ok));print(family,case,status,ok,flush=True)
 save('public-checks-'+VERSION+'.json',dict(schema='Theory431AnalyticPublicChecks-v1',rows=rows,calls=len(rows),all_pass=all(r['pass_']for r in rows),automatic_promotions=0))
