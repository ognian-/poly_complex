from pathlib import Path
from fractions import Fraction as F
import json,subprocess,copy,sys,importlib.util
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory411/integral-history'));import partition_dispatcher_v1 as P
PROGRAM=R/'campaign-code/theory430/integral-history/checked_services_v1.py';rows=[]
def call(label,o,outer,inner=None):
 p=D/(label+'-request-v1.json');p.write_text(json.dumps(o,indent=2)+'\n');r=subprocess.run(['python',str(PROGRAM),str(p)],capture_output=True,text=True,cwd=R)
 (D/(label+'-stdout-v1.json')).write_text(r.stdout);(D/(label+'-stderr-v1.txt')).write_text(r.stderr);z=json.loads(r.stdout);assert z['status']==outer,(label,z)
 if inner is not None:assert z['result']['status']==inner,(label,z)
 rows.append(dict(name=label,exit_code=r.returncode,outer_status=z['status'],inner_status=z.get('result',{}).get('status')));return z
base=json.loads((R/'campaign-code/theory430/integral-history/requests/joint-valid-0.json').read_bytes())

def reference(x):
 l=x['left'];r=x['right'];groups=l['partition'];v=[l['counts'][i]if i in groups[l['history'][0]]else 0 for i in range(81)]
 for h in l['history'][1:]:v=[sum(P.TRANSITION[i][j]*v[j]for j in range(81))if i in groups[h]else 0 for i in range(81)]
 mu=[F(z,sum(v))for z in v];nu=[F(0)if any(j in r['conditioned_vertices']for j in g)else F(1,len(g))for i in range(81)for g in [next(g for g in r['partition']if i in g)]]
 assert sum(mu)==sum(nu)==1;d=[min(a,b)for a,b in zip(mu,nu)];t=1-sum(d);atoms=[(d[i]if i==j else F(0))+((mu[i]-d[i])*(nu[j]-d[j])/t if t else F(0))for i in range(81)for j in range(81)]
 assert sum(atoms)==1
 # Verify actual row/column marginals, not just an output pair.
 assert all(sum(atoms[81*i+j]for j in range(81))==mu[i]for i in range(81));assert all(sum(atoms[81*i+j]for i in range(81))==nu[j]for j in range(81))
 prefix=0
 for k,b in enumerate(x['bits'],1):
  prefix=2*prefix+int(b);lo=F(prefix,2**k);hi=F(prefix+1,2**k);cdf=F(0)
  for i,mass in enumerate(atoms):
   end=cdf+mass
   if mass and cdf<=lo and hi<=end:return dict(status='PASS',pair=list(divmod(i,81)),consumed_bits=k)
   cdf=end
 return dict(status='REFINE',pair=None,consumed_bits=len(x['bits']))
for k,bits in enumerate(['001101011001011001110101','111000101011100101010101','']):
 o=copy.deepcopy(base);o['input']['bits']=bits;o['input']['left']['counts']=[1+(i+2*k)%7 for i in range(81)];ref=reference(o['input']);z=call('joint-independent-%d'%k,o,'PASS',ref['status']);got=z['result'];assert all(got[p]==ref[p]for p in ['pair','consumed_bits']);assert got['host_tape_mutations_after_initialization']==0
# Conditional-DPP intensities with two unconditioned blocks are not a probability vector.
o=copy.deepcopy(base);parts=[[0],[1],list(range(2,81))];o['input']['right']['partition']=parts;o['input']['right']['conditioned_vertices']=[0];call('joint-nonprobability-intensity',o,'PASS','REJECT')
o=copy.deepcopy(base);o['input']['bits']='02';call('joint-invalid-bit',o,'GUARD_REJECTED')
# Fresh Whitney and cup-i service inputs, independent coefficient checks.
o=json.loads((R/'campaign-code/theory430/integral-history/requests/whitney-valid-0.json').read_bytes());o['input']['cochain324']=[(i*7)%13-6 for i in range(324)];o['input']['cube']=14;o['input']['cone_axis']=2;o['input']['cone_side']=1;o['input']['local_point']=['1/2','1/2','3/4','1/2'];z=call('whitney-new-cone',o,'PASS');forms=z['result']['rational3form_coefficients'];assert all(F(v)==0 for a,v in forms.items()if a!='0,1,3');assert F(forms['0,1,3'])==8*z['result']['cellular_integration_recovers_face_coefficient']
o['input']['local_point']=['1/2']*4;call('whitney-puncture-hostile',o,'GUARD_REJECTED')
o=dict(schema='Theory430IntegralServiceRequest-v1',operation='twisted-sq2-defect',receiver='original-puncture-module-mod2',claim='scoped-checked-instance',input={'cochain3':[{'face':list(f),'labels':[[23,2,-3,0,1]]}for f in [(0,1,3,5),(1,2,4,6),(0,2,3,6),(0,3,5,6)]]});call('cupi-new-cochain',o,'PASS');o['input']['cochain3'][0]['labels']=[[23,2,-3,0,1],[23,2,-3,0,1]];call('cupi-duplicate-label-hostile',o,'GUARD_REJECTED')
(D/'integral-public-cases-output-v2.json').write_text(json.dumps(dict(schema='Theory430IndependentIntegralPublicCases-v1',status='PASS',case_count=len(rows),cases=rows,qualifications=['Joint wrapper outerPASS says request was checked; inspect nestedresult.status for PASS/REFINE/REJECT.','Conditional-DPP inclusion intensities must sum to1 to be probability marginals; the actual machine checks and rejects other totals.','Fresh machine outputs independently match finite maximal-coupling CDF from actual source transition and alteredcounts.'],automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows),'independent public integral inputs',flush=True)
