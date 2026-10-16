"""Advisory contracts; root admission and public dispatcher test remain separate."""
from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(p,v):(D/p).write_text(json.dumps(v,indent=2)+'\n')
A='campaign-code/theory426/analytic/';I='campaign-code/theory426/integral-history/';G='campaign-code/theory426/root/'
runner=['campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh']
common=[A+'service_common_v1.py']
specs={}
def add(key,child,environment,positive,changed,deps,scope,evidence,max_input_bytes=32768):
 req=json.loads((R/positive).read_text())
 specs[key]=dict(child=child,environment=environment,input_schema=req['schema'],max_input_bytes=max_input_bytes,dependencies=[pin(p)for p in dict.fromkeys([child,*deps,*(runner if environment=='sage'else[])])],scope=scope,positive=pin(positive),changed=pin(changed),evidence=[pin(p)for p in evidence])
add('c49-period-coordinates',G+'c49_period_coordinates_v1.py','python',G+'period-requests/A-difference.json',G+'period-requests/mixed-inverse.json',[
'campaign-code/theory425/root/c49_old_loop_service_v1.py','campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json','campaign-code/theory425/root/ns-old-loop-saturation-output-v1.json',G+'prym-period-A2-output-v4.json',G+'prym-period-B54-output-v4.json'],
'Two named C49 periods and E0 pushforward on saturated old-six lattice only. Inverse is conditional uniqueness on supplied enclosures, never certifies their truth or existence; full98 and original marking absent.',[G+'period-coordinate-cli-checks-v1.json'],16000)
for key,file,scope,extras in [
('octic-pf','octic_pf_v1.py','Actual selected x2 forms on the retained two-sheet radial cycle; positive rho bounded by the CLI. Rank-two scalar ODE, not full marked Gauss-Manin.',[]),
('entropy-ancilla','entropy_ancilla_v1.py','Finite checks for the actual81 PF head and compatible geometric type-I ancillary tower. Infinite theorem requires finite relative entropy and commuting expectations; no arbitrary ancilla generator claim.',['campaign-code/theory416/analytic/quantum_haar_v1.py']),
('af-metric','af_metric_v1.py','Declared Haar-Lip seminorm on actual81 PF/UHF carrier with bounded Hermitian Pauli inputs; new quantum metric, no original cable or Work2 metric comparison.',['campaign-code/theory416/analytic/quantum_haar_v1.py']),
('gamma-selection','gamma_kernel_v1.py','Caller supplied positive Gamma-Thorin selection parameters; finite jets and corrected Mellin continuation. Source normalizer is not the original selected normalizer.',[]),
('pd-derham','pd_derham_v1.py','Classical PD de Rham quotient on F3[t,d]/d27 with ideal d9 and chosen polynomial gamma3. Same filtered complex can have different PD structures; no derived crystalline or Nygaard bridge.',[]),
('gem-cost','gem_cost_v1.py','External iid Gamma-GEM finite schedule prefix and analytic expected attempt/term bounds; bit complexity, physical clock and recorder cost remain open.',[])]:
 add(key,A+file,'sage',A+key+'-public-original-request-v1.json',A+key+'-public-changed-request-v1.json',common+extras,scope,[A+'public-checks-v1.json'])
add('signed22-source',I+'signed22_source_adapter_v1.py','python',I+'requests/correction-7.json',I+'requests/fill2-19.json',[I+'unit_elimination_v1.py','campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz','campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz',I+'d2-unit-factors-v1.json.gz',I+'d3-unit-factors-v1.json.gz',I+'d3T-unit-factors-v1.json.gz'],'Original fixed signed22 strand only: integral H1/H2 fillings and primitive-free rational cochain3 correction with bound36. No all-strand contraction, attachments, naturality, cups or original affine comparison.',[I+'signed22-source-adapter-checks-v1.json'],150000)
# Keep a second real changed simplex as a new literal caller request.
q=json.loads((R/(I+'requests/q8-changed.json')).read_text());q['from_choice']=-1;q['to_choice']=2
(D/'requests').mkdir(exist_ok=True);put('requests/q8-second.json',q)
add('q8-metric',I+'q8_metric_transport_v1.py','sage',I+'requests/q8-changed.json',str((D/'requests/q8-second.json').relative_to(R)),['campaign-code/theory424/integral-history/q8-integral-projection-v1.json','campaign-code/theory424/integral-history/q8-complementary-source-v1.json','campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'],'Retained Q8-associated rank8 lattice torus metrics under integral complementary-section shear; original arithmetic4-cell, Work2 metric and geometric marking absent.',[I+'auxiliary-cli-checks-v1.json'],12000)
add('cable-full-potential',I+'cable_moment_checker_v1.py','sage',I+'requests/cable-17-4.json',I+'requests/cable-83-5.json',[I+'cable_actual_potential_v1.py','campaign-code/theory414/analytic/cable-labels-output-v1.json','campaign-code/theory423/analytic/positive-port-output-v1.json'],'Actual degree-one Hplus with W(s)=1/4-1/[4(1+s)^2] on endpoint-flux derivative domain; supplied edge bubble moments. Earlier unperturbed dd* moments are not these Hplus moments. No global PF/core/clock intertwiner.',[I+'auxiliary-cli-checks-v1.json',I+'cable-qualification-v1.json'],2048)
add('boundary-density',I+'building_density_v1.py','python',I+'requests/density-4.json',I+'requests/density-11.json',[],'Actual P2(Q2) Haar pushforward by diag(2^n,2^n,1), finite n0..64. Exact density moments and entropy, not a normal invariant limit or AF amenability transfer.',[I+'auxiliary-cli-checks-v1.json'],1024)
put('dependency-lock-v1.json',dict(schema='Theory426ServiceDependencies-v1',services=specs,automatic_promotions=0))
lock=pin(str((D/'dependency-lock-v1.json').relative_to(R)));f=D/'checked_candidates_v1.py';text=f.read_text();import re
text=re.sub("LOCK_SHA='[^']+'","LOCK_SHA='"+lock['sha256']+"'",text);f.write_text(text)
impl=pin(str(f.relative_to(R)));rows=[]
for key,s in specs.items():
 rows.append(dict(id='t426-'+key+'-checked-v1',name='Theory426 '+key,family=key,capability='checked-instance',arguments=[key,'{input}'],implementation=impl,dependencies=[lock,*s['dependencies']],evidence=s['evidence']+([pin(str((D/'candidate-service-checks-v1.json').relative_to(R)))]if(D/'candidate-service-checks-v1.json').exists()else[]),environment='python',input_schema=s['input_schema'],output_schema='Theory426CheckedCandidateResponse-v1',max_input_bytes=s['max_input_bytes'],timeout_seconds=120,positive=s['positive'],changed=s['changed'],guards=[s['scope'],'Exact caller schema and finite parameter bounds, strict duplicate/nonfinite rejection.','Declared repository dependencies checked before and after execution; no atomic snapshot or A-B-A mutation history claim.','Child candidate admission flag is provenance only. Root registry admission is required; no automatic promotion.'],native_source_port=False,native_composable=False,root_adjudicated=False,automatic_promotions=0))
put('candidate-service-contract-proposals-v1.json',dict(schema='Theory426CandidateServiceContracts-v1',services=rows,native_ports=0,root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(status='CANDIDATE-ONLY',services=len(rows),lock=lock)))
