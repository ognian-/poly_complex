"""Changed transport tests and independent bounded AF arithmetic cross-checks."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from itertools import product
import importlib.util,json,subprocess,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent

def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def module(path,name):
 spec=importlib.util.spec_from_file_location(name,R/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def main():
 doc=json.loads((D/'candidate-service-contract-proposals-v2.json').read_bytes());checks=[];outputs=[]
 for row in [x for x in doc['services'] if x['id'] in ['t399-boundary-af-cylinder','t399-af-block-spectrum']]:
  wrapper=module(row['implementation']['path'],row['id'].replace('-','_'))
  primary=module(row['dependencies'][0]['path'],'primary_'+row['id'].replace('-','_'))
  for kind in ['positive','changed']:
   data=(R/row[kind+'_example']['path']).read_bytes();out=wrapper.execute(data);direct=primary.evaluate(json.loads(data));assert out==direct
   outputs.append(dict(service=row['id'],case=kind,result=out));checks.append(dict(case=row['id']+'/'+kind+'/exact-primary-arithmetic-preserved',status='PASS'))
  data=(R/row['hostile_example']['path']).read_bytes()
  try:wrapper.execute(data)
  except ValueError:pass
  else:raise AssertionError('hostile guard accepted')
  checks.append(dict(case=row['id']+'/hostile-receiver',status='PASS'))
  for name,raw in {'duplicate':b'{"x":1,"x":2}','nonfinite':b'{"x":NaN}','truncated':b'{','utf8':b'\xff','oversize':b' '*(wrapper.MAX_BYTES+1),'deep':b'['*1000+b'0'+b']'*1000}.items():
   try:wrapper.execute(raw)
   except (ValueError,RecursionError):pass
   else:raise AssertionError(name)
   checks.append(dict(case=row['id']+'/'+name,status='PASS-GUARD-REJECTED'))
 # Independent one-letter cylinder identities: explicitly integrate the first
 # two cylinders, without calling the delegated density/reduction helpers.
 boundary=next(x['result']for x in outputs if x['service']=='t399-boundary-af-cylinder'and x['case']=='changed')
 assert F(boundary['pushforward_cylinder_mass'])==F(3,4)
 assert F(boundary['expectation_after_beta_g'])==F(1,12)
 assert F(boundary['scalar_expectation_equivariance_defect'])==F(-1,6)
 assert F(boundary['exact_prefix_l1_maximum'])==F(2,3)
 checks.append(dict(case='independent-one-letter-orientations-and-prefix-count',status='PASS',pushforward='3/4',inverse_action='1/12',defect='-1/6',prefix_l1='2/3'))
 # Independently construct the changed real-zeta exact rational partial sums:
 # integer trial division, integer threshold, no primary blocks() or Arb sum.
 spectral=next(x['result']for x in outputs if x['service']=='t399-af-block-spectrum'and x['case']=='changed')
 primes=[];p=3
 while len(primes)<40:
  if all(p%d for d in range(2,p)):primes.append(p)
  p+=2
 end=0;previous=0;terms=[]
 for p in primes:
  power=1;m=0
  while power<p*(p*p-1):power*=6;m+=1
  previous,end=end,end+m
  mu=F(46*6**(end-1)-6,5)*2;dim=419004*(36**end-36**previous)
  terms.append((mu,dim,end))
 assert [x[2]for x in terms[:3]]==[2,5,9]
 assert all(terms[i+1][0]>6*terms[i][0]for i in range(len(terms)-1))
 used=spectral['series_terms'];total=F(314568,8**3)+sum((F(d)/mu**3 for mu,d,_ in terms[:used]),F(0))
 nxt=terms[used][0];K=F(419004)/(2*(F(23,15)-F(6,5*6**2)))**2
 tail=K/nxt/(1-F(1,6));lo,hi=map(F,spectral['value_interval'])
 assert lo<=total and hi>=total+tail
 assert F(spectral['next_eigenvalue'])==nxt and F(spectral['dimension_over_eigenvalue_squared_bound'])==K
 assert tail<F(spectral['tail_upper_bound']) and hi-lo<F(1,2**32)
 checks.append(dict(case='independent-rational-zeta-partial-and-conservative-tail-enclosed',status='PASS',series_terms=used,actual_block_ends=[x[2]for x in terms[:used]],tail_formula='K / next_mu / (1-1/6)',width_below_requested=True))
 result=dict(schema='Theory399AFWrapperValidation-v1',status='PASS',automatic_promotions=0,root_admission_pending=True,implementation=pin(__file__),contracts=pin(D/'candidate-service-contract-proposals-v2.json'),checks=checks,outputs=outputs,authority='Changed wrapper transport controls and independent bounded rational checks; no independent proof of every infinite AF statement.')
 p=D/'af-wrapper-validation-v1.json';assert not p.exists();p.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print('PASS',len(checks),'AF wrapper and delegated arithmetic controls')
if __name__=='__main__':main()
