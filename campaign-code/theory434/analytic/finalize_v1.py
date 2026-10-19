from pathlib import Path
import json,hashlib,gzip
D=Path(__file__).parent
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,z):(D/n).write_text(json.dumps(z,indent=2)+'\n')
pub=json.load(open(D/'public-checks-v1.json'));assert pub['all_pass']and pub['calls']==40
contracts=[]
for receiver in dict.fromkeys(r['receiver']for r in pub['rows']):
 rr=[r for r in pub['rows']if r['receiver']==receiver];a=next(r for r in rr if r['case']=='original');b=next(r for r in rr if r['case']=='changed')
 contracts.append(dict(id='t434-analytic-'+str(len(contracts))+'-checked-v1',kind='checked-instance',actual_receiver=receiver,code=pin(D/'public_service_v1.py'),request=a['request'],positive_output=a['output'],changed_request=b['request'],changed_output=b['output'],public_invocation=a['command'],hostile_cases=['guard','boolean','extra','wrong-receiver','duplicate','nonfinite'],validation=pin(D/'public-checks-v1.json'),guard='Literal namedreceiver andboundedintegercase; alloriginalmathematical guards andremainingclaims areincludedinfullreceiverresult. Separatecallablechecker only.',root_adjudicated=False,native_composable=False,automatic_promotions=0))
save('candidate-contracts-v1.json',dict(schema='Theory434AnalyticCandidateContracts-v1',contracts=contracts,automatic_promotions=0))
inputs=[p for p in D.glob('*.py')]+[Path('campaign-code/theory416/analytic/quantum_haar_v1.py'),Path('campaign-code/theory414/analytic/cable-labels-output-v1.json'),Path('campaign-code/theory424/analytic/physical_gaussian_jet_v1.py')]
save('runtime-inputs-v1.json',dict(schema='Theory434AnalyticRuntimeInputs-v1',code_and_actualdata=[pin(p)for p in inputs],source_reads=pin(D/'source-execution-manifest-v1.json'),note='Batchchecker regeneratesownedoutputreceipts deterministically. Codecontainsabsoluterepositoryroot because Sagewrapper chroots andchangesworkingdirectory. Publicservice uses directSagePythonlauncher to preserve requestargv.',automatic_promotions=0))
coverage=json.load(open(D/'coverage-v1.json'));tests=json.load(open(D/'per-test-results-v1.json'))['tests'];assert len(tests)==25 and all(t['substantive_current_pass']for t in tests)
# Exhaustive local pin validation for own packet references; source pins are verified too.
files=['proposed-records-v1.json','per-test-results-v1.json','source-execution-manifest-v1.json','candidate-contracts-v1.json','prospective-feedback-v1.json'];checked=0
seen=set()
def walk(x):
 global checked
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   key=(x['path'],x['sha256'])
   if key not in seen:
    seen.add(key);assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},x['path'];checked+=1
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for f in files:walk(json.load(open(D/f)))
save('packet-validation-v1.json',dict(schema='Theory434AnalyticPacketValidation-v1',status='PASS',all25substantive=True,publiccalls40=True,distinctpinschecked=checked,coverage=coverage,hostiles=pin(D/'hostile-output-v1.json'),automatic_promotions=0))
save('advisory-packet-v1.json',dict(schema='Theory434AnalyticAdvisory-v1',baseline='5ba358b90c2a579fc842c9b36ede735048813032',automatic_promotions=0,root_adjudication_required=True,records=pin(D/'proposed-records-v1.json'),derivations=pin(D/'derivations-v1.md'),all25tests=pin(D/'per-test-results-v1.json'),coverage=pin(D/'coverage-v1.json'),sourceexecution=pin(D/'source-execution-manifest-v1.json'),publicservices=pin(D/'candidate-contracts-v1.json'),effort=pin(D/'effort-v1.json'),conditionedfour=pin(D/'conditioned-halo-v1.json'),validation=pin(D/'packet-validation-v1.json'),literalconsumers=pin(D/'literal-results-v1.json.gz'),sourceconsumers=pin(D/'source-consumer-results-v1.json.gz'),discoveryconsumers=pin(D/'discovery-consumer-results-v1.json.gz'),discussionconsumers=pin(D/'discussion-consumer-results-v1.json'),newquestions=pin(D/'new-discovery-questions-v1.json'),canonicalatlasmutations=0,canonicalledgerwrites=0,commits=0,fullparentclosures=0))
print('PASS finalpacket',checked,coverage)
