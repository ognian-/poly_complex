"""Changed public partial-status transport; exact checker remains unchanged."""
from pathlib import Path
from unittest.mock import patch
import json,sys,subprocess,copy,importlib.util
from freeze_cases_v1 import pin,read,freeze
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(R/'apoly'));sys.path.insert(0,str(R/'campaign-code/theory390/root'))
import checked_source_service as core
import positive_public_service_v1 as wrapper

def main():
 p=read('campaign-code/theory390/root/experiments/edge-input-v1.json');bad=copy.deepcopy(p);bad['metric'][0][0]='-1'
 infeasible=dict(schema='PositiveChainSectionInput-v1',degrees=[0,0],small_degrees=[0,0],boundary=[['0','0'],['0','0']],small_boundary=[['0','0'],['0','0']],metric=[['1','0'],['0','1']],projection=[['3/4','1/4'],['1/4','3/4']],feasible_section=[['3/2','-1/2'],['-1/2','3/2']])
 row=dict(id='t390-positive-chain-candidate-transport',input_schema='PositiveChainSectionInput-v1',output_schema='PositiveChainSectionResult-v1',implementation=pin('campaign-code/theory390/root/positive_public_service_v1.py'),environment='sage',arguments=['--input','{input}'],max_input_bytes=1000000,timeout_seconds=60)
 frozen=freeze('positive-wrapper-cases-v1.json',dict(schema='Theory390PositiveWrapperCases-v1',freeze_before_execution=True,candidate_contract=row,pins=[row['implementation'],pin('campaign-code/theory390/root/positive_chain_service_v1.py'),pin('apoly/checked_source_service.py')],literal_cases=[dict(id='actual-edge',input=p,expected='checked'),dict(id='actual-unique-infeasible',input=infeasible,expected='checked'),dict(id='actual-hostile-metric',input=bad,expected='guard-rejected')],mock_branch='Patch only numerical checker return to inconclusive; then mock only child transport stdout to check dispatcher classification. This is a branch test, not a discovered numerical-exhaustion witness.',automatic_promotions=0))
 results=[]
 for c in read(D/'positive-wrapper-cases-v1.json')['literal_cases']:
  r,code=core.execute(row,c['input']);assert r['status']==c['expected'],(c['id'],r)
  if c['id']=='actual-unique-infeasible':assert r['output']['status']=='infeasible-certified'and r['output']['infeasibility_proved']
  if c['id']=='actual-edge':assert r['output']['status']=='checked'and r['output']['exact_KKT_certificate']
  results.append(dict(case=c['id'],mocked=False,receipt=freeze(c['id']+'-positive-wrapper-output-v1.json',r)))
 raw=dict(schema='PositiveChainSectionResult-v1',status='inconclusive',reason='Explicit mock of bounded active-face proposal exhaustion',automatic_promotions=0,infeasibility_proved=False)
 with patch.object(wrapper,'mathematical_check',return_value=raw):out=wrapper.execute(p)
 assert out['status']=='budget-stop-no-exact-cone-certificate'and out['mathematical_status']=='inconclusive'and out['feasible_optimum_certified']is False and raw['status']=='inconclusive'
 with patch.object(core.subprocess,'run',return_value=subprocess.CompletedProcess(args=[],returncode=0,stdout=json.dumps(out),stderr='')):
  r,code=core.execute(row,p)
 assert r['status']=='checked-partial'and code==0
 results.append(dict(case='mock-inconclusive-public-branch',mocked=True,receipt=freeze('mock-inconclusive-positive-wrapper-output-v1.json',dict(raw_mock=raw,wrapped=out,dispatcher=r,numerical_exhaustion_witness=False))))
 for p in read(D/'positive-wrapper-cases-v1.json')['pins']:assert pin(p['path'])==p
 freeze('positive-wrapper-validation-v1.json',dict(schema='Theory390PositiveWrapperValidation-v1',status='PASS',cases=frozen,runner=pin(Path(__file__)),results=results,actual_cases=3,mock_branch_tests=1,mock_not_numerical_witness=True,public_registry_admission=False,checked_partial_classification_verified=True,exact_feasible_infeasible_guards_preserved=True,automatic_promotions=0))
 print(json.dumps(dict(status='PASS',actual=3,mock_partial_branch=1)))
if __name__=='__main__':main()
