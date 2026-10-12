"""Freeze prospective changed requests before action ordering/execution."""
from pathlib import Path
from hashlib import sha256
import json,copy,subprocess,datetime
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent

def read(p): return json.loads((R/p).read_text())
def pin(p):
 p=Path(p);p=p.relative_to(R)if p.is_absolute()else p;b=(R/p).read_bytes()
 return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(name,data):
 p=D/name;b=(json.dumps(data,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
 if p.exists():assert p.read_bytes()==b,('append-only collision',p)
 else:p.write_bytes(b)
 return pin(p)

if __name__=='__main__':
 cfg=read('search-current.json');paths=['AGENTS.md','atlas-trajectory-synthesis-protocol.md','search-current.json','search-manual.md','campaign-code/theory389/successor-review/source-followups-v1.json','campaign-code/theory390/root/service-proposals-v1.json','campaign-code/theory390/geometry/service-proposals-v1.json','campaign-code/theory390/integral-history/native_tag_service_v1.py','apoly/theory389_interval_native.py','apoly/current_atlas_search_389.py','apoly/theory261_search.py',cfg['current_written_atlas']['path'],cfg['current_written_grammar']['path'],cfg['current_written_coordinates']['path'],cfg['checked_source_services']['manifest']['path']]
 baseline=freeze('baseline-v1.json',dict(schema='Theory390TrajectoryBaseline-v1',commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),pins=[pin(p)for p in paths],automatic_promotions=0,authority='advisory evaluation only; candidate services not admitted',source_action_ordinal=23))
 cases=[]
 def add(cid,family,data,expected,budget=1):
  cases.append(dict(id=cid,family=family,literal_input=data,expected_terminal=expected,checker_budget=budget))
 e=[dict(id='source',type='EulerRequest388',value=dict(schema='Theory388EulerRequest-v1',a='9/607',b='13/17',n=128,bits=192,budget=8000))]
 add('euler-changed-full','Euler-enclosure',e,'validated',3);add('euler-changed-budget-two','Euler-enclosure',e,'useful-partial',2)
 bad=copy.deepcopy(e);bad[0]['value']['a']='0';add('euler-hostile-zero','Euler-enclosure',bad,'invalid',3)
 p=read('campaign-code/theory390/root/experiments/edge-input-v1.json');p['metric']=[['2','3','0'],['3','5','0'],['0','0','7']]
 add('positive-changed-metric','positive-chain-section',p,'validated');bad=copy.deepcopy(p);bad['metric'][0][0]='-2';add('positive-hostile-indefinite','positive-chain-section',bad,'invalid')
 c=dict(schema='MetricCompressionDefectInput-v1',metric=[['4','1','0'],['1','3','1'],['0','1','2']],embedding=[['1','0'],['0','0'],['0','2']])
 add('compression-changed-metric','marked-compression',c,'validated');bad=copy.deepcopy(c);bad['embedding'][2]=['0','0'];add('compression-hostile-rank','marked-compression',bad,'invalid')
 c=dict(schema='ActualCubeScaleInput-v1',axes=[1,2],origin=[1,2,1,0]);add('cube-changed-address','addressed-cube',c,'validated');add('cube-hostile-orientation','addressed-cube',dict(c,axes=[2,1]),'invalid')
 c=dict(schema='K3ActualExtensionRequest-v1',receiver='theory389-literal-K3-D-C0-minus-C1',polarization_type=[2,3,1,1],extension='nonzero-xi-tensor-s');add('k3-changed-polarization','actual-K3-extension',c,'validated');add('k3-hostile-full-p','actual-K3-extension',dict(c,claim_full_p=True),'invalid')
 c=dict(n=11,q=2,a=1,primitive_factors=[11]);add('primitive-changed-eleven','primitive-arithmetic-orbit',c,'validated');add('primitive-hostile-action','primitive-arithmetic-orbit',dict(c,q=1),'invalid')
 c=dict(schema='Theory390TagRecorderInput-v1',word='010110');add('tag-changed-word','tag-recorder',c,'validated');add('tag-hostile-alphabet','tag-recorder',dict(c,word='0102'),'invalid')
 add('missing-original-physical-itinerary','original-physical-itinerary',dict(schema='OriginalPhysicalItineraryLawRequest-v1',receiver='original physical density',required='density-derived path cylinders and retained conditional law'),'bounded-no-path')
 add('missing-original-H1-producer','original-H1-domain',dict(schema='OriginalH1DomainRequest-v1',receiver='original physical operator',required='closed domain, boundary and Sobolev producer'),'bounded-no-path')
 freeze('prospective-cases-v1.json',dict(schema='Theory390ProspectiveTrajectoryCases-v1',baseline=baseline,question='For these new exact receiver requests, does typed execution preserve receiver guards and every alternative under arbitrary hostile priority scores, supply useful Euler partials at budget2, and abstain on missing original physical producers?',cases=cases,policies=['typed-overlap','shortest-known-route','hostile-priority'],hostile_priority_contract='Scores rank proposals only. Every known proposal and every rejection is recorded. Forge raw certificate, wrong-rule-order and unsupported native service casts; deterministic structural gates decide eligibility before checking. No proposal deletes another.',freeze_before_constructor_selection=True,implementations_inspected_for_literal_contracts=True,blind=False,changed_inputs_not_preexisting_fixtures=True,expected_labels_for_post_execution_assertions_only=True,training_performed=False,supervised_residual='No admissible historical adjudicated family-separated state-action training set has been established in this bounded suite; no fabricated supervised score or ESS.',automatic_promotions=0))
 print(json.dumps(dict(status='FROZEN',cases=len(cases),families=len({x['family']for x in cases}))))
