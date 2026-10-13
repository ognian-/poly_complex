"""Prospective exact-core execution, without forging a root admission or editing defaults."""
from pathlib import Path
import json,sys,hashlib,copy,subprocess
from fractions import Fraction as Q
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent/'replay-output-v2';D.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,obj):
 p=D/name;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n');return pin(p)
def clone(v):return copy.deepcopy(v)

def main():
 cp=R/sys.argv[1];contracts=json.loads(cp.read_text());rows=contracts['services'];by={r['arguments'][1]:r for r in rows}
 inherited,_,_,_=qualified.load(R/'theory395-search-current-v1.json')
 assert len(inherited)==192 and not {r['id']for r in rows}&{r['id']for r in inherited}
 snapshots=[pin(cp),pin(R/'theory395-search-current-v1.json'),pin(R/'theory395-search-manual-v1.md'),pin(R/'apoly/checked_source_service.py'),pin(R/'apoly/checked_source_service_qualified.py')]
 for r in rows:
  for p in [r['implementation'],*r['dependencies'],*r['evidence'],*[r[k]for k in ['positive_example','changed_example','hostile_example']]]:
   core.read_pin(p);snapshots.append(p)
 unique={p['path']:p for p in snapshots}
 save('input-pins-v1.json',dict(schema='Theory396RuntimeInputPins-v1',pins=list(unique.values()),inherited_service_count=192,candidate_count=3))
 cases=[]
 def add(name,key,data,expected='checked'):cases.append(dict(id=name,service=key,input=data,expected=expected))
 for key,r in by.items():
  for kind in ['positive','changed','hostile']:
   add(key+'-'+kind,key,json.loads((R/r[kind+'_example']['path']).read_text()),'guard-rejected'if kind=='hostile'else'checked')
 base={k:json.loads((R/r['positive_example']['path']).read_text())for k,r in by.items()}
 for key,z in base.items():
  for tag,field,value in [('wrong-receiver','receiver','unsupplied-geometric-receiver'),('extra-field','extra',0)]:
   p=clone(z);p[field]=value;add(key+'-'+tag,key,p,'guard-rejected')
  p=clone(z);p.pop('receiver');add(key+'-missing-receiver',key,p,'guard-rejected')
  p=clone(z);p['schema']='WrongSchema';add(key+'-wrong-schema',key,p,'preflight-rejected')
 for key,field,value,tag in [
 ('af','component',True,'bool-component'),('af','base_correction',True,'bool-correction'),
 ('af','copy_order',[0,0,2,3,4,5],'duplicate-order'),('af','base_unit',[-1,0],'negative-base'),
 ('af','matrix',[{'row':True,'col':0,'value':'1'}],'bool-copy-index'),
 ('af','matrix',[{'row':0,'col':0,'value':'1/0'}],'zero-denominator'),
 ('af','matrix',[{'row':0,'col':0,'value':'1'}]*2,'duplicate-sparse'),
 ('af','matrix',[{'row':0,'col':0,'value':1}],'numeric-rational'),
 ('bar','weights',['0','1/2','1/2'],'nonfaithful'),('bar','weights',['1/2']*3,'unnormalized'),
 ('bar','word',[{'degree':0,'basis_index':0}]*5,'arity-five'),
 ('bar','word',[{'degree':True,'basis_index':0}]*2,'bool-degree'),
 ('bar','word',[{'degree':3,'basis_index':0}]*2,'degree-three'),
 ('bar','sign_convention','unsigned','unsigned'),
 ('zeta','trace','normalized-PF-state','PF-trace'),('zeta','absolute_bits',True,'bool-bits'),
 ('zeta','absolute_bits',81,'precision-budget'),('zeta','s',{'real':'0','imag':'0'},'removable-excluded'),
 ('zeta','s',{'real':'1','imag':'0'},'real-pole'),('zeta','s',{'real':'5','imag':'0'},'domain-budget'),
 ('zeta','s',{'real':'3','imag':'1/0'},'rational-zero-denominator'),
 ('zeta','mode','heat-integral-at-all-s','unqualified-integral')]:
  z=clone(base[key]);z[field]=value;add(key+'-'+tag,key,z,'guard-rejected')
 for idx,(component,order)in enumerate([(0,[5,4,3,2,1,0]),(3,[0,2,4,1,3,5]),(7,[0,3,2,1,4,5])]):
  z=clone(base['af']);z['component']=component;z['copy_order']=order;z['base_unit']=[1,0]
  z['matrix']=[dict(row=i,col=j,value=str(Q((i+2)*(j+1)-7,11)))for i in range(6)for j in range(6)]
  add('af-independent-dense-'+str(idx),'af',z)
 z=clone(base['bar']);z['weights']=['1/7','2/7','4/7'];z['word']=[dict(degree=1,basis_index=3),dict(degree=0,basis_index=4)];add('bar-independent-nonzero','bar',z)
 for mode in ['zeta','heat-mellin']:
  z=clone(base['zeta']);z['s']=dict(real='4',imag='-3');z['mode']=mode;z['absolute_bits']=80;add('zeta-independent-'+mode,'zeta',z)
 save('frozen-cases-v1.json',dict(schema='Theory396ProspectiveRuntimeCases-v1',contracts=pin(cp),cases=cases,authority='Review-only prospective dispatcher; exact public core, no registry admission'))
 outcomes=[]
 for c in cases:
  save('inputs/'+c['id']+'.json',c['input']);r=by[c['service']]
  try:
   result,code=core.execute(r,qualified.strict_input(core.canonical(c['input'])));status=result['status']
  except (ValueError,TypeError,RecursionError)as e:result=dict(status='preflight-rejected',reason=str(e));code=2;status=result['status']
  assert status==c['expected'],(c['id'],status,result)
  if status=='checked':assert result['output']['automatic_promotions']==0
  output=save('outputs/'+c['id']+'.json',dict(result=result,exit_code=code))
  outcomes.append(dict(id=c['id'],service=r['id'],expected=c['expected'],status=status,output=output))
  print(c['id'],status,flush=True)
 hostile_raw={'duplicate-key':b'{"schema":"x","schema":"x"}','nonfinite':b'{"x":NaN}','truncated':b'{"schema":','deep':b'['*1500+b'0'+b']'*1500,'invalid-utf8':b'\xff','oversize':b' '*16385+b'{}'}
 raw_results=[]
 for name,raw in hostile_raw.items():
  p=D/'inputs'/('raw-'+name+'.json');p.write_bytes(raw)
  try:
   if len(raw)>16384:raise ValueError('Input byte budget')
   core.execute(rows[0],qualified.strict_input(raw))
   status='accepted'
  except(ValueError,UnicodeError,RecursionError)as e:status='rejected';reason=str(e)
  assert status=='rejected'
  # Direct adapter also tested, separately from the public preflight.
  cmd=['./campaign-code/theory361/run-python.sh',rows[0]['implementation']['path'],'--service','af','--input',str(p)]
  res=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=60)
  value=json.loads(res.stdout);assert res.returncode==2 and value['status']=='rejected',(name,res.stdout,res.stderr)
  raw_results.append(dict(case=name,public_preflight=status,reason=reason,direct_exit=res.returncode,direct=value,input=pin(p)))
 # Legitimate public registry must still reject every unadmitted candidate identity.
 public=[]
 for row in rows:
  cmd=[sys.executable,'apoly/checked_source_service_qualified.py','--config','theory395-search-current-v1.json','execute',row['id'],'--input',row['positive_example']['path']]
  res=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=60)
  value=json.loads(res.stderr);assert res.returncode==2 and value['reason']=='Unknown exact checked-service identity'
  public.append(dict(id=row['id'],exit_code=res.returncode,output=value))
 # Independent six-by-six arithmetic, without importing primary expectation functions.
 independent=[];fixture=json.loads((R/'campaign-code/theory395/continuity-review/intermediate-af-repair-v1.json').read_text())
 for c in cases:
  if c['id'].startswith('af-independent-'):
   z=c['input'];comp=fixture['all_nine_actual_components'][z['component']];d=len(comp['vertex_indices']);labels=[v//(6//d)for v in z['copy_order']]
   X=[[Q(0)for j in range(6)]for i in range(6)]
   for t in z['matrix']:X[t['row']][t['col']]=Q(t['value'])
   def A(X):return [[X[i][j]if labels[i]==labels[j]else Q(0)for j in range(6)]for i in range(6)]
   def B(X):return [[sum(X[3*(i//3)+r][3*(j//3)+r]for r in range(3))/3 if i%3==j%3 else Q(0)for j in range(6)]for i in range(6)]
   ar,ra=A(B(X)),B(A(X));out=json.loads((D/'outputs'/(c['id']+'.json')).read_text())['result']['output']
   for field,M in [('endpoint_expectation',A(X)),('binary_expectation',B(X)),('endpoint_binary_commutator',[[ar[i][j]-ra[i][j]for j in range(6)]for i in range(6)])]:
    got={(v['copy_row'],v['copy_col']):Q(v['value'])for v in out[field]};assert got=={(i,j):M[i][j]for i in range(6)for j in range(6)if M[i][j]}
   assert out['whole_PF_value']=='0'
   independent.append(dict(id=c['id'],compared_exact_matrix_entries=108,offdiagonal_PF_value='0',status='PASS'))
 bar=json.loads((D/'outputs/bar-independent-nonzero.json').read_text())['result']['output']
 assert bar['F_n']==dict(degree=0,values=['4/49','0','4/49','0','4/49','0'])
 assert bar['d_F_n']==dict(degree=1,values=['-4/49','-4/49','-4/49','0','0','0','0'])
 assert bar['suspended_Hom_differential_F_n']==dict(degree=1,values=['0']*7)
 independent.append(dict(id='bar-independent-nonzero',hand_derivation='h_x(edge0)=(-6/7,1/7,1/7); weighted product with vertex2 gives (4/7)(1/7)=4/49, constant in X at Y vertex0; d_Y gives -4/49 on each Y edge. The suspended Hom differential is zero.',status='PASS'))
 for p in unique.values():core.read_pin(p)
 save('runtime-results-v1.json',dict(schema='Theory396ProspectiveRuntimeReview-v1',status='PASS',contracts=pin(cp),case_count=len(cases),outcomes=outcomes,raw_guard_controls=raw_results,public_unadmitted_controls=public,independent_arithmetic=independent,automatic_promotions=0,public_admission_performed=False,registry_mutated=False))

if __name__=='__main__':main()
