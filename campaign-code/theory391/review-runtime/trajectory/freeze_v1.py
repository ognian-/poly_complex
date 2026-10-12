from pathlib import Path
from hashlib import sha256
import json,copy,subprocess,datetime
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent

def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(name,x):
 p=D/name;b=(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n').encode()
 if p.exists():assert p.read_bytes()==b,('frozen collision',str(p))
 else:p.write_bytes(b)
 return pin(p)
if __name__=='__main__':
 cfg=read('search-current.json');reg=read('campaign-code/theory391/review-runtime/proposed-service-registry-v3.json')
 freeze('search-current-frozen-v1.json',cfg)
 paths=['AGENTS.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','apoly/checked_source_service.py','apoly/checked_source_service_qualified.py','apoly/theory389_interval_native.py','apoly/current_atlas_search_389.py','apoly/theory261_search.py',cfg['current_written_atlas']['path'],cfg['current_written_grammar']['path'],cfg['current_written_coordinates']['path'],'campaign-code/theory391/review-runtime/proposed-service-registry-v3.json','campaign-code/theory390/review-runtime/trajectory/evaluation-v1.json']
 base=freeze('baseline-v1.json',dict(schema='Theory391TrajectoryBaseline-v1',commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),pins=[pin(p)for p in paths],config=pin(D/'search-current-frozen-v1.json'),automatic_promotions=0,source_action_ordinal=23,blind=False,first_origin_claim=False))
 cases=[]
 def add(cid,family,data,expected,budget=1):cases.append(dict(id=cid,family=family,literal_input=data,expected_terminal=expected,checker_budget=budget))
 e=[dict(id='source',type='EulerRequest388',value=dict(schema='Theory388EulerRequest-v1',a='3/19',b='5/17',n=64,bits=128,budget=2000))]
 add('euler-valid','Euler-enclosure',e,'validated',3)
 e=copy.deepcopy(e);e[0]['value'].update(a='11/701',b='17/23',n=80,bits=160,budget=4000)
 add('euler-changed','Euler-enclosure',e,'validated',3);add('euler-changed-budget2','Euler-enclosure',e,'useful-partial',2)
 bad=copy.deepcopy(e);bad[0]['value']['a']='0';add('euler-hostile-zero','Euler-enclosure',bad,'invalid',3)
 glue=dict(schema='AdjacentCubeScaleGluingInput-v1',axes=[0,2],origin=[2,1,2,0]);add('gluing-changed-wrap','adjacent-cube-gluing',glue,'validated');add('gluing-hostile-degree4','adjacent-cube-gluing',dict(glue,axes=[0,1,2,3]),'invalid')
 chow=dict(schema='Theory391BoundedChowProjectorInput-v1',receiver='C7xC11-relative',base='C',t=-3,transport='diagonal-order2-quotient',coefficient_ring='Q',variance='cohomological-pushforward',codimension=8)
 add('chow-changed-signed-quotient','relative-product-Chow',chow,'validated');add('chow-integral-quotient-separator','relative-product-Chow',dict(chow,coefficient_ring='Z'),'separator');add('chow-hostile-variance','relative-product-Chow',dict(chow,variance='contravariant-pullback'),'invalid')
 pb=dict(schema='Theory391CanonicalPB-v1',initial=['2/9','7/9'],transition=[['3/8','5/8'],['4/11','7/11']],depth=2,spectrum_claim='canonical-PB');add('pb-changed-Markov','canonical-PB',pb,'validated');bad=copy.deepcopy(pb);bad['transition'][0]=['0','1'];add('pb-hostile-zero-mass','canonical-PB',bad,'invalid')
 ga=dict(schema='Theory391SharedGamma-v1',a='11/37',b='29/13',c='31/17',streams={'X':['A','B'],'Y':['A','C']},declare_independent=False,input_law='independent-unit-rate-Gamma-A-B-C');add('gamma-changed-shared','shared-Gamma-law',ga,'validated');add('gamma-hostile-independent','shared-Gamma-law',dict(ga,declare_independent=True),'invalid')
 co=dict(schema='Theory391ConducheInput-v1',blue=4,red=3,cycle_length=6);add('conduche-changed-long-cycle','addressed-Conduche',co,'validated');add('conduche-hostile-cycle4','addressed-Conduche',dict(co,cycle_length=4),'invalid')
 add('missing-original-H1-producer','original-H1',dict(schema='OriginalCM15H1MapsRequest-v1',required='four actual same-surface rational H1 maps'),'bounded-no-path')
 add('missing-original-physical-law','original-physical-law',dict(schema='OriginalPhysicalItineraryLawRequest-v1',required='actual physical path density and shared dependence maps'),'bounded-no-path')
 freeze('prospective-cases-v1.json',dict(schema='Theory391ProspectiveTrajectoryCases-v1',baseline=base,cases=cases,policies=['typed-overlap','shortest-known-route','hostile-priority'],question='Do new independently changed391 receiver contracts, current native Euler composition, useful partials and genuine coefficient separators preserve exact guards under equal checker budgets and hostile proposal ordering?',freeze_before_execution=True,inputs_changed_from_owner_fixtures=True,implementations_inspected_for_contracts=True,expected_labels_only_post_execution=True,training_performed=False,learned_model_used=False,automatic_promotions=0))
 print(json.dumps(dict(status='FROZEN',cases=len(cases),families=len({c['family']for c in cases}),baseline=base)))
