"""Actual changed CLI/qualification boundary controls, no interval-proof replay."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys,importlib.util
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 contracts=json.loads((D/'candidate-service-contract-proposals-v1.json').read_bytes());row=contracts['services'][0]
 for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:core.read_pin(ref)
 checks=[];outputs=[]
 for kind in ('positive','changed','hostile'):
  raw=core.read_pin(row[kind+'_example']);out,code=core.execute(row,json.loads(raw));expected='guard-rejected'if kind=='hostile'else'checked'
  assert out['status']==expected
  if code==0:
   assert out['output']['regular_value_semantics']['request_identified_as_original_law_fibre']is False
   assert out['output']['whole_law_identity_claim']is False and out['output']['eighth_residue_disjoint']is True
   assert all('requested rational'in x for x in out['output']['matched'][2:])
   p=subprocess.run([sys.executable,'-B',row['implementation']['path']],input=raw,cwd=R,capture_output=True)
   assert p.returncode==0 and json.loads(p.stdout)==out['output'] and not p.stderr
  checks.append(dict(case=kind,status='PASS',output=out,exit_code=code));outputs.append(out)
 inputs={'duplicate':b'{"schema":"x","schema":"x"}', 'truncated':b'{"schema":', 'invalid-utf8':b'\xff', 'nonfinite':b'{"x":NaN}', 'oversize':b' '*2049, 'deep-array':b'['*1000+b'0'+b']'*1000}
 for name,raw in inputs.items():
  p=subprocess.run([sys.executable,'-B',row['implementation']['path']],input=raw,cwd=R,capture_output=True)
  out=json.loads(p.stdout);assert p.returncode==2 and out['status']=='guard-rejected'and not p.stderr
  checks.append(dict(case=name,status='PASS-GUARD-REJECTED',output=out,exit_code=p.returncode))
 # Same primary arithmetic result; only explicit interface qualification changes.
 source=R/row['dependencies'][0]['path'];spec=importlib.util.spec_from_file_location('original_sixscale',source);primary=importlib.util.module_from_spec(spec);spec.loader.exec_module(primary)
 for i,kind in enumerate(('positive','changed')):
  original=primary.execute(primary.parse(core.read_pin(row[kind+'_example'])));wrapped=outputs[i]['output']
  assert all(wrapped[k]==v for k,v in original.items()if k not in ('schema','matched','authority'))
 checks.append(dict(case='primary-arithmetic-exactly-retained',status='PASS',modified_fields=['schema','matched','authority'],added_fields=['regular_value_semantics','whole_law_identity_claim']))
 out=dict(schema='Theory399SixScaleCLIReview-v1',status='PASS',automatic_promotions=0,independent_mathematical_proof_claim=False,checks=checks,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),implementation=pin(__file__),root_admission_pending=True,source_review=pin('campaign-code/theory399/analytic-review/review-v1.md'))
 target=D/'six-scale-cli-validation-v1.json';assert not target.exists();target.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS',len(checks),'CLI/qualification checks')
if __name__=='__main__':main()
