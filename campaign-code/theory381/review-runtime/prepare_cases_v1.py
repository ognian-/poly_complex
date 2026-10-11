"""Fresh literal receiver questions, frozen before root installs public services."""
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
CAMPAIGN=HERE.parent
def pin(path):
    path=Path(path);path=path if path.is_absolute() else ROOT/path
    raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def write(path,value):
    assert not path.exists(),path
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
def load(path):return json.loads((CAMPAIGN/path).read_text())
families=[];cases=[]
def case(key,role,question,data,status='checked',terminal=None):
    f=next(x for x in families if x['id']==key)
    path=HERE/'inputs'/(key+'--'+role+'.json');write(path,data)
    cases.append(dict(id=key+'--'+role,family=key,lineage=f['lineage'],canonical_family=f['canonical_family'],role=role,question=question,input=pin(path),expected_status=status,expected_terminal=terminal or ('invalid' if status=='guard-rejected' else 'validated')))
def family(key,lineage,canonical,description,environment,positive,changed,hostile,prospective):
    families.append(dict(id=key,lineage=lineage,canonical_family=canonical,description=description,environment=environment,input_schema=positive['schema'],arguments=['--input','{input}'],prospective_implementation=pin(CAMPAIGN/prospective)))
    for role,data in [('positive',positive),('changed',changed),('hostile',hostile)]:case(key,role,description,data,'guard-rejected' if role=='hostile' else 'checked')

lattice=dict(schema='CM11DivisorLatticeInput-v1',prime=23,coefficient_prime=2,marking='retained-polarization-trace-generator')
family('CM11-divisor-lattice','CM11-Tate','CM11-retained-local-constructions','Compute actual CM11 integral divisor lattice and finite residue fixed-class excess in retained local marking','sage',lattice,dict(lattice,prime=67,coefficient_prime=23),dict(lattice,prime=23,coefficient_prime=23),'review-geometry/cm11_divisor_lattice_v2.py')
bar=dict(schema='CM11BarCochainInput-v1',prime=23,modulus=8,group_domain='Z_2^10',i=0,j=3,g=[1,0,0,0,0,0,0,0,0,0],h=[1,0,0,0,0,0,0,0,0,0])
family('CM11-etale-bar-homotopy','CM11-bar','CM11-retained-local-constructions','Check actual CM11 Frobenius bar homotopy including integral binomial contribution at a finite residue','python',bar,dict(bar,prime=67,modulus=16,i=0,j=2,g=[-1,2,0,1,0,0,0,0,0,0],h=[3,0,1,0,0,0,0,0,0,0]),dict(bar,group_domain='F_2^10'),'review-geometry/cm11_bar_cochains_v2.py')
cube=dict(schema='CubicalTernaryInput-v1',power=3,axes=[1])
family('t381-cubical-ternary','integral-cubical-coherence','cubical-power-coherence','Construct integral cubical associativity defect T and third comparison Q on retained original axes','python',cube,dict(cube,power=2,axes=[0,3]),dict(cube,power=True),'integral-history/cubical_ternary_v1.py')
exterior=dict(schema='ExteriorPrincipalInput-v1',linear_form=[1,-2],content=2,through_degree=3,power=-2)
family('t381-exterior-principal','integral-exterior','exterior-principal-quotient','Compute primitive exterior principal quotient syzygies, presentation torsion and signed semilinear power map','sage',exterior,dict(exterior,linear_form=[2,-1,3],content=3,through_degree=2,power=0),dict(exterior,linear_form=[2,4]),'integral-history/exterior_principal_v1.py')
flag=dict(schema='SL3FlagBuildingInput-v1',line=[1,2,3],plane_normal=[1,1,-1],subgroup_element=[[1,2,0],[0,1,0],[0,0,1]])
family('t381-SL3-flag-building','SL3-index-seven','SL3-index-seven-correspondence','Transport an incident rational full flag through the index seven SL3 correspondence and check equivariance','python',flag,dict(flag,line=[2,-1,1],plane_normal=[1,1,-1],subgroup_element=[[1,0,2],[0,1,0],[0,0,1]]),dict(flag,subgroup_element=[[1,1,0],[0,1,0],[0,0,1]]),'integral-history/sl3_flag_building_v1.py')
bridge=dict(schema='Theory381RationalGammaBridgeInput-v1',shapes=['1/3','5/2','7/4'],labels=['first','second','third'],total='11/5',common_rate='5/3',bits=256,cutoff_bits=48,max_attempts=128,minimum_total='1/1024',absolute_error='1/1048576',seed=8381)
family('rational-conditional-Gamma-bridge','rational-Gamma','rational-Gamma-conditional-coupling','Normalize retained common rate rational Gamma interval samples to a prescribed exact total with denominator failure guard','sage',bridge,dict(bridge,shapes=['2/3','7/5','9/4'],total='13/7',seed=8382),dict(bridge,common_rate='1e1000000000'),'analytic/rational_gamma_bridge_v1.py')
case('rational-conditional-Gamma-bridge','partial','Retain a completed first Gamma interval when the second uniform hits the declared cutoff, without producing normalized masses',dict(bridge,shapes=[1,1],labels=['completed','unfinished'],total=1,common_rate=1,bits=64,cutoff_bits=1,max_attempts=1,minimum_total='1/2',absolute_error=1,seed=3),'checked-partial','useful-partial')
case('rational-conditional-Gamma-bridge','small-total','Retain all component enclosures when the denominator lower bound does not permit normalization',load('analytic/bridge-small-total-input-v1.json'),'checked-partial','useful-partial')
stein=dict(schema='Theory381OriginalDampedSteinInput-v1',clock='5/4',observers=['1/2','3'],subdivisions=32,cutoff_bits=24)
family('original-damped-Stein-Gram','original-Thorin-FoxH','original-Thorin-damped-Gram','Enclose original Thorin Laplace jets and same sample damped Stein Gram entries while retaining infinite undamped mean','sage',stein,dict(stein,clock='7/3',observers=['1/4','2','5'],subdivisions=48),dict(stein,observers=[0,1]),'analytic/original_damped_stein_v1.py')
lift=load('root/nygaard/flags-positive-input-v1.json');changed=load('root/nygaard/cm11-p67-flag-input-v1.json')
family('retained-lattice-flag-homotopy','marked-lattice-homotopy','CM11-retained-local-constructions','Solve one retained integral homotopy respecting all marked lattice flags simultaneously','sage',lift,changed,dict(lift,prime=4),'root/nygaard/lattice_flag_homotopy_v1.py')
case('retained-lattice-flag-homotopy','separator','Certify joint marked flag incompatibility despite individually liftable retained lower homotopies',load('root/nygaard/flags-joint-obstruction-input-v1.json'),'checked','separator')
families.append(dict(id='missing-native-producer',lineage='native-source-boundary',canonical_family='missing-native-control',description='No unsupplied native geometric source constructor is admitted',environment=None,input_schema='UnavailableNativeGeometricSource-v1',control_only=True))
case('missing-native-producer','hostile','Construct an unsupplied native Hodge surface H1 map and compose checked lattice answers',dict(schema='UnavailableNativeGeometricSource-v1',request='Actual Hodge surface H1 map and native composition'),'bounded-no-path','bounded-no-path')
families.pop()
baseline=json.loads((ROOT/'theory381-baseline.json').read_text())
write(HERE/'case-freeze-v1.json',dict(schema='Theory381RuntimeQuestionFreeze-v1',status='FROZEN-BEFORE-REGISTRY-INSTALLATION-AND-PUBLIC-EXECUTION',frozen_at_utc=datetime.now(timezone.utc).isoformat(),evaluator=pin(Path(__file__)),repository_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),campaign_baseline=pin('theory381-baseline.json'),current_search=baseline['current_search'],inherited_registry=baseline['checked_services'],atlas=baseline['written_atlas'],grammar=baseline['written_grammar'],coordinates=baseline['coordinates'],families=families,cases=cases,policies=['typed-schema-then-id','lexical-overlap-then-id'],checker_budget_per_question=2,automatic_promotions=0,no_learning=True,native_runtime_rules=427,native_runtime_interfaces=439,prospective_implementation_policy='Semantic receiver questions frozen now; final reviewed implementations and root admission are pinned before calls. Prospective geometry v2 lacks public schema adaptation; no invocation made.',correlated_family_policy='Both CM11 services and CM11-applied full-lattice service grouped together conservatively; both SL3 written results share one family, not independent data. No learned training or ESS claimed.',partial_design='Seed3 first64bit prefix above1/2 and second below1/2 inherited known bit sequence; no new checker executed before freeze. Small-total source fixture is a deliberately exposed hostile guard example, not an independent blind test.',non_claims=['native Source composition','promotion from ranking','learned generalization','test blindness to source fixture construction']))
print(json.dumps(dict(status='FROZEN',families=len(families),cases=len(cases))))
