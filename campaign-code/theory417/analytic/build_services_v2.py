from pathlib import Path
import json,hashlib,subprocess
D=Path(__file__).parent

def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
baseM={'schema':'Theory417OffsetMellinRequest-v1','receiver':'original-k1-r2-Gamma-selected-law','u':'4','shape':'1','offset':1,'absolute_error':'1/100'}
baseN={'schema':'Theory417NormalAncillaryEntropyRequest-v1','receiver':'actual81-matrix-unit-head-UHF-Gamma-DX-coupling','window':'1/2','time':'10','ancilla_kind':'arbitrary-von-Neumann-spatial','state_kind':'normal-finite-Araki-relative-entropy'}
baseG=json.load(open(D/'gamma-gem-prefix-output-v1.json'))['cases'][0]['request']
specs=[('offset-mellin','selected_offset_mellin_v1.py','t417-original-selected-offset-Mellin',[(baseM,'PASS'),(dict(baseM,u='6',shape='1',offset=2),'PASS'),(dict(baseM,u='2'),'REJECT')],'Original selected law q=shape+offset, offsets1..3, 2offset<u<=12; exactstrip guard andactualnormalizer; finitebudget refusal allowed.'),('normal-entropy','normal_ancillary_entropy_v2.py','t417-normal-ancillary-entropy-window',[(baseN,'PASS'),(dict(baseN,window='2/5',time='7/2'),'PASS'),(dict(baseN,state_kind='singular-state'),'REJECT')],'Actual normal UHF semigroup, arbitrary spatial ancillary algebra, normal finite-Araki-entropy premise; window(0,4],time[0,10000]; no instantaneous MLSI.'),('gem-prefix','gamma_gem_prefix_v2.py','t417-noninteger-Gamma-GEM-prefix',[(baseG,'PASS'),(dict(baseG,u='5/2',selection_shape='2/3'),'PASS'),(dict(baseG,prefixes=dict(baseG['prefixes'],G='0'*24)),'REJECT')],'Original finiteGEM with rational nonintegeralpha, namedindependentuniformstream premise; deterministicprefix only givescontainment; selectedaccept/reject/morebits, no infinite-tail inference.')]
services=[]
for stem,script,sid,cases,contract in specs:
 checks=[]
 for i,(req,expected)in enumerate(cases):
  tag=['positive','changed','hostile'][i];request=D/f'{stem}-{tag}-request-v1.json';response=D/f'{stem}-{tag}-cli-output-v1.json';request.write_text(json.dumps(req,indent=2)+'\n')
  cmd=['./campaign-code/theory361/run-python.sh',str(D/script),str(request)];p=subprocess.run(cmd,text=True,capture_output=True);response.write_text(p.stdout)
  out=json.loads(p.stdout);assert out['status']==expected and p.returncode==(0 if expected=='PASS' else 2),(script,p.stdout,p.stderr)
  checks.append({'request':pin(request),'response':pin(response),'status':expected,'exit_code':p.returncode,'command':cmd});print('PASS public',stem,tag,flush=True)
 services.append({'id':sid,'script':pin(D/script),'invocation':'./campaign-code/theory361/run-python.sh '+str(D/script)+' REQUEST.json','contract':contract,'checks':checks,'native_composable':False,'service_admission_required':True,'automatic_promotions':0})
# Actual parser hostile: duplicate keys cannot silently change a declared receiver.
parser=[]
for stem,script,_,cases,_ in specs:
 req=cases[0][0];text=json.dumps(req);bad=text[:-1]+',"receiver":"hostile-changed-receiver"}';p=D/f'{stem}-duplicate-request-v1.json';p.write_text(bad+'\n');out=subprocess.run(['./campaign-code/theory361/run-python.sh',str(D/script),str(p)],text=True,capture_output=True);response=D/f'{stem}-duplicate-output-v1.json';response.write_text(out.stdout);assert out.returncode==2 and json.loads(out.stdout)['status']=='REJECT';parser.append({'request':pin(p),'response':pin(response),'exit_code':out.returncode})
(D/'service-candidates-v1.json').write_text(json.dumps({'schema':'Theory417AnalyticServiceCandidates-v1','services':services,'duplicate_key_hostiles':parser,'separately_callable':True,'native_composable':False,'automatic_promotions':0},indent=2)+'\n')
